"""Wochenziele: kleine, erreichbare Ziele für die laufende Woche (Montag bis Sonntag).

Die Ziele ergeben sich aus dem, was die App ohnehin weiß, und brauchen keine Einstellung:
    * Sterne: an fast jedem Lerntag der Woche einen Stern (bei 4 oder 5 Lerntagen darf einer fehlen)
    * je eingeschaltetes Fach: so viele Sterne, wie das Fach diese Woche Lerntage im Plan hat (bei 4 oder 5 darf
      einer fehlen). Ohne Plan in dieser Woche gibt es für das Fach kein Ziel. 0.1.31: Diese Fächer sind freiwillig,
      ihre Ziele sind deshalb Bonusziele und zählen nicht für „alle Wochenziele geschafft“.
    * Fehlerheft (alle Fächer): bis zu 3 fällige Aufgaben richtig wiederholen (nur wenn diese Woche etwas fällig ist)
    * Lehrstoff der Woche: 10 Aufgaben aus dem Schwerpunkt beim ersten Versuch richtig (nur mit Schwerpunkt)
    * Blitzrunde: 3 Runden

Wie alles andere wird der Fortschritt immer aus den gespeicherten Ergebnissen berechnet.
Sterne gibt es dafür keine, aber Abzeichen (siehe badges.py).
"""

from __future__ import annotations

from datetime import date, timedelta

from .clock import iso_week, week_monday

LEHRSTOFF_TARGET = 10
BLITZ_TARGET = 3
FEHLERHEFT_TARGET = 3


def week_goals(mw, day: date | None = None) -> dict:
    day = day or mw.clock.today()
    mon = week_monday(day)
    sun = mon + timedelta(days=6)
    a, b = mon.isoformat(), sun.isoformat()
    goals = []

    learning = [mon + timedelta(days=i) for i in range(5) if mw.day_info(mon + timedelta(days=i))["kind"]]
    if learning:
        stars = mw.db.one("SELECT COUNT(*) c FROM star_ledger WHERE subject_id='mathe' AND reason IN ('daily','friday') AND delta>0 "
                          "AND day BETWEEN ? AND ?", (a, b))["c"]
        target = len(learning) - (1 if len(learning) >= 4 else 0)
        goals.append({"code": "sterne", "icon": "star", "title": f"{target} Stern{'e' if target != 1 else ''} sammeln",
                      "value": stars, "target": target})

    subject_goals = _subject_goals(mw, learning, a, b)
    if subject_goals and goals:
        goals[0]["title"] = "Mathe: " + goals[0]["title"]
    goals += subject_goals

    fixed = mw.db.one("SELECT COUNT(*) c FROM tasks t JOIN sessions s ON s.id=t.session_id WHERE s.day BETWEEN ? AND ? "
                      "AND t.first_correct=1 AND t.data LIKE '%\"review_id\":%'", (a, b))["c"]
    fixed += mw.db.one("SELECT COUNT(*) c FROM lw_tasks t JOIN lw_sessions s ON s.id=t.session_id WHERE s.day BETWEEN ? AND ? "
                       "AND t.fh_id IS NOT NULL AND t.done=1 AND t.first_correct=1", (a, b))["c"]
    due = mw.db.one("SELECT COUNT(*) c FROM review_items WHERE status='open' AND due_day<=?", (b,))["c"]
    due += mw.db.one("SELECT COUNT(*) c FROM lw_review r JOIN subjects s ON s.id=r.subject_id "
                     "WHERE r.status='open' AND r.due_day<=? AND s.enabled=1", (b,))["c"]
    if fixed or due:
        target = min(FEHLERHEFT_TARGET, fixed + due)
        goals.append({"code": "fehlerheft", "icon": "magnifier",
                      "title": f"{target} Aufgabe{'n' if target != 1 else ''} aus dem Fehlerheft richtig wiederholen",
                      "value": fixed, "target": target})

    focus = list((mw.lehrstoff().get("focus") or {}).keys())
    if focus:
        names = [e["name"] for e in mw.lehrstoff().get("on", [])][:2]
        marks = ",".join("?" * len(focus))
        n = mw.db.one(f"SELECT COUNT(*) c FROM tasks t JOIN sessions s ON s.id=t.session_id WHERE s.day BETWEEN ? AND ? "
                      f"AND t.first_correct=1 AND t.retry_of IS NULL AND t.subtopic_id IN ({marks})", (a, b, *focus))["c"]
        goals.append({"code": "lehrstoff", "icon": "book",
                      "title": f"{LEHRSTOFF_TARGET} Aufgaben {' und '.join(names) or 'Lehrstoff'} gleich richtig",
                      "value": n, "target": LEHRSTOFF_TARGET})

    rounds = mw.db.one("SELECT COUNT(*) c FROM blitz_rounds WHERE status='done' AND day BETWEEN ? AND ?", (a, b))["c"]
    goals.append({"code": "blitz", "icon": "bolt", "title": f"{BLITZ_TARGET} Blitzrunden spielen",
                  "value": rounds, "target": BLITZ_TARGET})

    for g in goals:
        g["done"] = g["value"] >= g["target"]
        g["value"] = min(g["value"], g["target"])
        g.setdefault("bonus", False)
    main = [g for g in goals if not g["bonus"]]
    bonus = [g for g in goals if g["bonus"]]
    done = sum(g["done"] for g in main)
    return {"week": iso_week(mon), "monday": a, "goals": goals, "done": done, "total": len(main),
            "all_done": bool(main) and done == len(main),
            "bonus_done": sum(g["done"] for g in bonus), "bonus_total": len(bonus)}


def _subject_goals(mw, learning: list[date], a: str, b: str) -> list[dict]:
    """Ein Sterne-Ziel je eingeschaltetem Katalogfach, das diese Woche im Lernplan steht."""
    from .lernwelt import has_tasks, plan_for
    out = []
    for s in mw.db.q("SELECT id, name FROM subjects WHERE enabled=1 AND archived=0 AND id!='mathe' ORDER BY sort, id"):
        if not has_tasks(mw, s["id"]):
            continue
        days = [d for d in learning if plan_for(mw, s["id"], d)[d.weekday()]["count"]]
        if not days:
            continue
        target = len(days) - (1 if len(days) >= 4 else 0)
        stars = mw.db.one("SELECT COUNT(*) c FROM star_ledger WHERE subject_id=? AND reason='daily' AND delta>0 "
                          "AND day BETWEEN ? AND ?", (s["id"], a, b))["c"]
        out.append({"code": f"fach:{s['id']}", "icon": "star", "subject": s["id"], "bonus": True,
                    "title": f"{s['name']}: {target} Stern{'e' if target != 1 else ''} sammeln",
                    "value": stars, "target": target})
    return out


def weeks_all_done(mw) -> int:
    """In wie vielen Wochen waren alle Wochenziele erreicht? (für Abzeichen)"""
    first = mw.db.one("SELECT MIN(day) d FROM sessions WHERE kind IN ('daily','friday')")["d"]
    if not first:
        return 0
    mon = week_monday(date.fromisoformat(first))
    today = mw.clock.today()
    n = 0
    while mon <= today:
        if week_goals(mw, mon)["all_done"]:
            n += 1
        mon += timedelta(days=7)
    return n
