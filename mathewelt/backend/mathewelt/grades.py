"""Schulnoten: Klassenarbeiten und Tests eintragen und neben den Lernstand der App legen.

Die Lernstandsstufen der App sind keine Schulnoten. Der Vergleich zeigt nur, wie sicher
das Kind in den Themen der Arbeit in den zwei Wochen davor in der App war.
"""

from __future__ import annotations

import json
import re
from datetime import date, timedelta

GRADE_RE = re.compile(r"^[1-6][+-]?$")
WINDOW_DAYS = 14
# Prozent richtig beim ersten Versuch -> ungefähre Stufe (wie in der Lernzielkontrolle)
STUFEN = [(95, "sehr gut", 1), (80, "gut", 2), (65, "befriedigend", 3), (50, "ausreichend", 4),
          (30, "mangelhaft", 5), (0, "ungenügend", 6)]


def _stufe(rate: int | None):
    if rate is None:
        return None, None
    for limit, name, num in STUFEN:
        if rate >= limit:
            return name, num
    return "ungenügend", 6


def _grade_num(g: str) -> float:
    base = float(g[0])
    return base - 0.3 if g.endswith("+") else base + 0.3 if g.endswith("-") else base


def _compare(mw, row) -> dict:
    day = date.fromisoformat(row["day"])
    start = day - timedelta(days=WINDOW_DAYS)
    end = day - timedelta(days=1)
    topics = json.loads(row["topics"] or "[]")
    stats = [t for t in mw.topic_stats(start, end) if not topics or t["id"] in topics]
    n = sum(t["n"] for t in stats)
    fc = sum(t["first_correct"] for t in stats)
    rate = round(fc / n * 100) if n else None
    name, num = _stufe(rate)
    fri = mw.db.one("SELECT day, result FROM sessions WHERE kind='friday' AND status='completed' AND day BETWEEN ? AND ? "
                    "ORDER BY day DESC LIMIT 1", (start.isoformat(), end.isoformat()))
    fri_info = None
    if fri:
        r = json.loads(fri["result"] or "{}")
        fri_info = {"day": fri["day"], "grade": r.get("grade"), "first_correct": r.get("first_correct"), "total": r.get("total")}
    diff = None
    if num is not None:
        d = _grade_num(row["grade"]) - num
        diff = "passt" if abs(d) < 1 else ("Schule schlechter als in der App" if d > 0 else "Schule besser als in der App")
    return {"from": start.isoformat(), "to": end.isoformat(), "tasks": n, "rate": rate, "stufe": name,
            "friday": fri_info, "verdict": diff,
            "per_topic": [{"name": t["name"], "n": t["n"], "rate": round(t["first_correct"] / t["n"] * 100) if t["n"] else None}
                          for t in stats]}


def listing(mw) -> dict:
    names = {r["id"]: r["name"] for r in mw.db.q("SELECT id, name FROM topics")}
    rows = mw.db.q("SELECT * FROM school_grades ORDER BY day DESC, id DESC")
    return {"grades": [{**dict(r), "topics": json.loads(r["topics"] or "[]"),
                        "topic_names": [names.get(t, t) for t in json.loads(r["topics"] or "[]")],
                        "app": _compare(mw, r)} for r in rows],
            "window_days": WINDOW_DAYS}


def add(mw, body: dict, user: str) -> dict:
    from .service import MathError
    try:
        day = date.fromisoformat(str(body.get("day", "")))
    except ValueError:
        raise MathError("Bitte ein Datum angeben.") from None
    if day > mw.clock.today():
        raise MathError("Das Datum liegt in der Zukunft.")
    title = str(body.get("title") or "").strip()[:80]
    if not title:
        raise MathError("Bitte angeben, was es war (z. B. „Klassenarbeit Brüche“).")
    grade = str(body.get("grade") or "").strip().replace("–", "-")
    if not GRADE_RE.match(grade):
        raise MathError("Note bitte als 1 bis 6, gern mit + oder − (z. B. 2-).")
    known = {r["id"] for r in mw.db.q("SELECT id FROM topics")}
    topics = [t for t in body.get("topics") or [] if t in known]
    note = str(body.get("note") or "").strip()[:200]
    cur = mw.db.x("INSERT INTO school_grades(day,title,topics,grade,note,created_at,created_by) VALUES(?,?,?,?,?,?,?)",
                  (day.isoformat(), title, json.dumps(topics), grade, note, mw.clock.iso(), user))
    mw.audit(user, "school_grade", {"day": day.isoformat(), "title": title, "schulnote": grade})
    return {"id": cur.lastrowid, **listing(mw)}


def delete(mw, gid: int, user: str) -> dict:
    row = mw.db.one("SELECT * FROM school_grades WHERE id=?", (gid,))
    if row:
        mw.db.x("DELETE FROM school_grades WHERE id=?", (gid,))
        mw.audit(user, "school_grade_delete", {"day": row["day"], "title": row["title"], "schulnote": row["grade"]})
    return listing(mw)
