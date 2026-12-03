"""Fehlerheft: Was beim ersten Versuch falsch war, kommt nach 1, 3 und 7 Tagen in neuer Form wieder.

Ablauf (verteiltes Wiederholen, 0.6.7)
    * Eine Aufgabe aus Tagestraining oder Lernzielkontrolle ist beim ersten Versuch falsch
      -> Eintrag im Fehlerheft, fällig nach ``REVIEW_STAGES[0]`` Tag(en).
    * Beim Erzeugen eines Tagestrainings werden bis zu ``review_per_day`` fällige Einträge
      eingebaut. Sie ersetzen eine Aufgabe desselben Unterthemas (sonst desselben Themas),
      damit Aufgabenzahl und Verteilung gleich bleiben. Es entsteht eine neue Aufgabe vom
      selben Typ mit anderen Zahlen.
    * Beim ersten Versuch richtig -> nächste Runde, fällig nach 3 und dann nach 7 Tagen.
      Nach der letzten Runde ist der Eintrag erledigt („ausgebügelt“).
    * Wieder falsch -> zurück auf Runde 1 (morgen wieder). Nach ``REVIEW_MAX_TRIES``
      Fehlversuchen bleibt es beim normalen Üben („aufgegeben“).
    * Ausgeschaltete, archivierte oder pausierte Unterthemen kommen nicht über das Fehlerheft
      zurück.
    * 0.1.31: Fällige Einträge kommen auch dann dran, wenn ihr Thema heute nicht im Plan steht (sie
      ersetzen dann eine Aufgabe des am stärksten vertretenen Unterthemas). Einträge, die nach
      ``REVIEW_MAX_AGE_DAYS`` Tagen noch offen sind, gehen ins normale Üben zurück („aufgegeben“),
      damit das Fehlerheft nicht immer weiter wächst.
    * 0.1.32: Einträge, die schon ein- oder zweimal geklappt haben, kommen zuerst dran (sie sind fast
      ausgebügelt). Vorher warteten sie hinter vielen neuen Einträgen und wurden nach 4 Wochen
      aufgegeben, obwohl sie schon fast geschafft waren. Nach 4 Wochen geht nur noch ein Eintrag
      zurück, der noch nie geklappt hat; spätestens nach ``REVIEW_HARD_MAX_AGE_DAYS`` jeder.
"""

from __future__ import annotations

import json
from datetime import date, timedelta

REVIEW_STAGES = (1, 3, 7)  # Abstand in Tagen vor der 1., 2. und 3. Wiederholung
REVIEW_DELAY_DAYS = REVIEW_STAGES[0]
REVIEW_MAX_TRIES = 3  # so viele Fehlversuche, dann aufgegeben
REVIEW_MAX_AGE_DAYS = 28  # 0.1.31: so lange bleibt ein Eintrag höchstens offen (0.1.32: wenn er noch nie geklappt hat)
REVIEW_HARD_MAX_AGE_DAYS = 56  # 0.1.32: so lange bleibt jeder Eintrag höchstens offen


def retire_old(mw, day: date) -> int:
    """Alte offene Einträge gehen ins normale Üben zurück.

    Nach ``REVIEW_MAX_AGE_DAYS`` Tagen nur Einträge, die noch nie geklappt haben (Stufe 0); was schon auf dem Weg
    zum Ausbügeln ist, darf bis ``REVIEW_HARD_MAX_AGE_DAYS`` Tage weiterlaufen.
    """
    limit = (day - timedelta(days=REVIEW_MAX_AGE_DAYS)).isoformat()
    hard = (day - timedelta(days=REVIEW_HARD_MAX_AGE_DAYS)).isoformat()
    cur = mw.db.x("UPDATE review_items SET status='dropped', done_at=? WHERE status='open' AND "
                  "((stage=0 AND substr(created_at,1,10)<?) OR substr(created_at,1,10)<?)",
                  (mw.clock.iso(), limit, hard))
    return cur.rowcount


def enqueue(mw, task_row, session_row) -> None:
    """Nach einer fertigen Aufgabe: falsch beim ersten Versuch -> ins Fehlerheft."""
    if session_row["kind"] not in ("daily", "friday") or task_row["retry_of"] is not None:
        return
    data = json.loads(task_row["data"])
    rid = data.get("review_id")
    day = date.fromisoformat(session_row["day"])

    def due(stage: int) -> str:
        return (day + timedelta(days=REVIEW_STAGES[stage])).isoformat()

    if rid:  # Aufgabe kam aus dem Fehlerheft
        item = mw.db.one("SELECT * FROM review_items WHERE id=?", (rid,))
        if not item or item["status"] != "open":
            return
        if task_row["first_correct"]:
            stage = item["stage"] + 1
            if stage >= len(REVIEW_STAGES):
                mw.db.x("UPDATE review_items SET status='done', stage=?, done_at=? WHERE id=?",
                        (stage, mw.clock.iso(), rid))
            else:
                mw.db.x("UPDATE review_items SET stage=?, due_day=? WHERE id=?", (stage, due(stage), rid))
            return
        tries = item["tries"] + 1
        if tries >= REVIEW_MAX_TRIES:
            mw.db.x("UPDATE review_items SET status='dropped', tries=?, done_at=? WHERE id=?", (tries, mw.clock.iso(), rid))
        else:
            mw.db.x("UPDATE review_items SET tries=?, stage=0, due_day=? WHERE id=?", (tries, due(0), rid))
        return
    if task_row["first_correct"]:
        return
    mw.db.x("INSERT OR IGNORE INTO review_items(source_task_id,topic_id,subtopic_id,generator,level,prompt,due_day,created_at) "
            "VALUES(?,?,?,?,?,?,?,?)", (task_row["id"], task_row["topic_id"], task_row["subtopic_id"], task_row["generator"],
                                        task_row["level"], data["prompt"], due(0), mw.clock.iso()))


def pick(mw, day: date, items: list[tuple[str, str]], usable: dict[str, list[str]], limit: int) -> dict[int, dict]:
    """Welche Plätze der Serie werden zu Fehlerheft-Aufgaben? -> {Position: Eintrag}"""
    if limit <= 0 or not items:
        return {}
    ok_subs = {sid for subs in usable.values() for sid in subs}
    # 0.1.32: fast ausgebügelte Einträge (höhere Stufe) zuerst, dann die ältesten
    due = mw.db.q("SELECT * FROM review_items WHERE status='open' AND due_day<=? ORDER BY stage DESC, due_day, id",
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
            # 0.1.31: Thema heute nicht im Plan -> Platz des am stärksten vertretenen Unterthemas nehmen
            left: dict[str, list[int]] = {}
            for i, (_tid, sid) in enumerate(items):
                if i not in out:
                    left.setdefault(sid, []).append(i)
            if not left:
                break
            biggest = max(left.values(), key=len)
            pos = biggest[-1]
        out[pos] = dict(item)
        taken_subs.add(item["subtopic_id"])
    return out


def summary(mw) -> dict:
    row = mw.db.one("SELECT SUM(status='open') open, SUM(status='done') done, SUM(status='dropped') dropped, "
                    "COUNT(*) total FROM review_items")
    due = mw.db.one("SELECT COUNT(*) c FROM review_items WHERE status='open' AND due_day<=?",
                    (mw.clock.today().isoformat(),))["c"]
    return {"open": row["open"] or 0, "done": row["done"] or 0, "dropped": row["dropped"] or 0,
            "total": row["total"] or 0, "due": due, "stages": list(REVIEW_STAGES), "rounds": len(REVIEW_STAGES)}


def recent(mw, limit: int = 30) -> list[dict]:
    names = {r["id"]: r["name"] for r in mw.db.q("SELECT id, name FROM subtopics")}
    return [{**dict(r), "subtopic": names.get(r["subtopic_id"], r["subtopic_id"])}
            for r in mw.db.q("SELECT * FROM review_items ORDER BY id DESC LIMIT ?", (limit,))]
