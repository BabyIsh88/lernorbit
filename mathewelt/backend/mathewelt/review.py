"""Fehlerheft: Was beim ersten Versuch falsch war, kommt ein paar Tage später in neuer Form wieder.

Ablauf
    * Eine Aufgabe aus Tagestraining oder Lernzielkontrolle ist beim ersten Versuch falsch
      -> Eintrag im Fehlerheft, fällig nach ``REVIEW_DELAY_DAYS`` Tagen.
    * Beim Erzeugen eines Tagestrainings werden bis zu ``review_per_day`` fällige Einträge
      eingebaut. Sie ersetzen eine Aufgabe desselben Unterthemas (sonst desselben Themas),
      damit Aufgabenzahl und Verteilung gleich bleiben. Es entsteht eine neue Aufgabe vom
      selben Typ mit anderen Zahlen.
    * Diesmal beim ersten Versuch richtig -> erledigt („ausgebügelt“). Wieder falsch -> erneut
      fällig nach ``REVIEW_DELAY_DAYS`` Tagen, nach ``REVIEW_MAX_TRIES`` Versuchen bleibt es
      beim normalen Üben.
    * Ausgeschaltete, archivierte oder pausierte Unterthemen kommen nicht über das Fehlerheft
      zurück.
"""

from __future__ import annotations

import json
from datetime import date, timedelta

REVIEW_DELAY_DAYS = 3
REVIEW_MAX_TRIES = 3


def enqueue(mw, task_row, session_row) -> None:
    """Nach einer fertigen Aufgabe: falsch beim ersten Versuch -> ins Fehlerheft."""
    if session_row["kind"] not in ("daily", "friday") or task_row["retry_of"] is not None:
        return
    data = json.loads(task_row["data"])
    rid = data.get("review_id")
    day = date.fromisoformat(session_row["day"])
    due = (day + timedelta(days=REVIEW_DELAY_DAYS)).isoformat()
    if rid:  # Aufgabe kam aus dem Fehlerheft
        item = mw.db.one("SELECT * FROM review_items WHERE id=?", (rid,))
        if not item or item["status"] != "open":
            return
        tries = item["tries"] + 1
        if task_row["first_correct"]:
            mw.db.x("UPDATE review_items SET status='done', tries=?, done_at=? WHERE id=?", (tries, mw.clock.iso(), rid))
        elif tries >= REVIEW_MAX_TRIES:
            mw.db.x("UPDATE review_items SET status='dropped', tries=?, done_at=? WHERE id=?", (tries, mw.clock.iso(), rid))
        else:
            mw.db.x("UPDATE review_items SET tries=?, due_day=? WHERE id=?", (tries, due, rid))
        return
    if task_row["first_correct"]:
        return
    mw.db.x("INSERT OR IGNORE INTO review_items(source_task_id,topic_id,subtopic_id,generator,level,prompt,due_day,created_at) "
            "VALUES(?,?,?,?,?,?,?,?)", (task_row["id"], task_row["topic_id"], task_row["subtopic_id"], task_row["generator"],
                                        task_row["level"], data["prompt"], due, mw.clock.iso()))


def pick(mw, day: date, items: list[tuple[str, str]], usable: dict[str, list[str]], limit: int) -> dict[int, dict]:
    """Welche Plätze der Serie werden zu Fehlerheft-Aufgaben? -> {Position: Eintrag}"""
    if limit <= 0 or not items:
        return {}
    ok_subs = {sid for subs in usable.values() for sid in subs}
    due = mw.db.q("SELECT * FROM review_items WHERE status='open' AND due_day<=? ORDER BY due_day, id",
                  (day.isoformat(),))
    out: dict[int, dict] = {}
    taken_subs: set[str] = set()
    for item in due:
        if len(out) >= limit:
            break
        if item["subtopic_id"] not in ok_subs or item["subtopic_id"] in taken_subs:
            continue  # ausgeschaltet/pausiert oder schon ein Fehlerheft-Platz für dieses Unterthema
        pos = next((i for i, (tid, sid) in enumerate(items) if i not in out and sid == item["subtopic_id"]), None)
        if pos is None:
            pos = next((i for i, (tid, sid) in enumerate(items) if i not in out and tid == item["topic_id"]), None)
        if pos is None:
            continue
        out[pos] = dict(item)
        taken_subs.add(item["subtopic_id"])
    return out


def summary(mw) -> dict:
    row = mw.db.one("SELECT SUM(status='open') open, SUM(status='done') done, SUM(status='dropped') dropped, "
                    "COUNT(*) total FROM review_items")
    due = mw.db.one("SELECT COUNT(*) c FROM review_items WHERE status='open' AND due_day<=?",
                    (mw.clock.today().isoformat(),))["c"]
    return {"open": row["open"] or 0, "done": row["done"] or 0, "dropped": row["dropped"] or 0,
            "total": row["total"] or 0, "due": due}


def recent(mw, limit: int = 30) -> list[dict]:
    names = {r["id"]: r["name"] for r in mw.db.q("SELECT id, name FROM subtopics")}
    return [{**dict(r), "subtopic": names.get(r["subtopic_id"], r["subtopic_id"])}
            for r in mw.db.q("SELECT * FROM review_items ORDER BY id DESC LIMIT ?", (limit,))]
