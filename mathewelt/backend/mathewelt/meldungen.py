"""„Aufgabe stimmt nicht“ (0.1.54): Das Kind meldet eine Aufgabe, die Eltern schauen sie an.

Eine Meldung ändert nichts an der Bewertung. Gespeichert wird die Aufgabe so, wie sie gestellt war, mit Lösung und
letzter Antwort, damit sich der Fehler später nachvollziehen lässt. Je gestellter Aufgabe gibt es eine Meldung.
"""

from __future__ import annotations

import json

from .subjects import MATH

REASONS = {
    "richtig": "Meine Antwort müsste richtig sein",
    "unklar": "Ich verstehe nicht, was gemeint ist",
    "bild": "Am Bild oder Text stimmt etwas nicht",
    "anders": "Etwas anderes",
}
NOTE_MAX = 300
MAX_PER_DAY = 20


def _err(msg: str, status: int = 400):
    from .service import MathError
    return MathError(msg, status)


def _math_task(m, tid: int) -> dict:
    t = m.db.one("SELECT t.*, u.name sub FROM tasks t LEFT JOIN subtopics u ON u.id=t.subtopic_id WHERE t.id=?", (tid,))
    if not t:
        raise _err("Aufgabe nicht gefunden", 404)
    data = json.loads(t["data"])
    last = m.db.one("SELECT answer FROM attempts WHERE task_id=? ORDER BY n DESC LIMIT 1", (tid,))
    from .service import _answer_text
    return {"source": t["generator"], "topic": t["sub"] or t["subtopic_id"], "prompt": data["prompt"],
            "solution": data["solution"], "given": _answer_text(json.loads(last["answer"])) if last else ""}


def _given_text(fmt: str, payload: dict, answer) -> str:
    """Antwort in einem Katalogfach als lesbarer Text."""
    try:
        if answer is None:
            return ""
        if fmt == "mc":
            return payload["options"][int(answer)]
        if fmt == "multi":
            return ", ".join(payload["options"][int(i)] for i in answer)
        if fmt == "tf":
            return "richtig" if answer else "falsch"
        if fmt == "match":
            return "; ".join(f"{left} → {payload['rights'][int(answer[str(i)])]}" for i, left in enumerate(payload["lefts"]))
        if fmt == "order":
            return " → ".join(payload["items"][int(i)] for i in answer)
        if fmt == "cloze":
            return " · ".join(map(str, answer))
        return str(answer)
    except (KeyError, IndexError, TypeError, ValueError):
        return str(answer)


def _fach_task(m, tid: int) -> tuple[str, dict]:
    from . import katalog
    row = katalog._task_row(m, tid)
    data = json.loads(row["data"])
    topic = m.db.one("SELECT name FROM subject_topics WHERE subject_id=? AND id=?", (row["subject_id"], row["topic_id"]))
    prompt = f"{data['text']}\n\n{data['q']}" if data.get("text") else data["q"]
    return row["subject_id"], {
        "source": row["bank_id"], "topic": topic["name"] if topic else row["topic_id"], "prompt": prompt,
        "solution": katalog.solution_text(row["format"], data),
        "given": _given_text(row["format"], json.loads(row["payload"]), json.loads(row["answer"]) if row["answer"] else None)}


def report(m, area: str, tid: int, reason: str, note) -> dict:
    """Meldung speichern. area: „mathe“ oder „fach“. Noch einmal melden ergänzt die offene Meldung."""
    if reason not in REASONS:
        raise _err("Bitte wähle aus, was nicht stimmt.")
    note = " ".join(str(note or "").split())[:NOTE_MAX]
    if area == "mathe":
        subject, info = MATH, _math_task(m, tid)
    else:
        subject, info = _fach_task(m, tid)
    now = m.clock.iso()
    with m.db.tx():
        old = m.db.one("SELECT * FROM task_reports WHERE subject_id=? AND task_id=?", (subject, tid))
        # Nach „Hatten wir noch nicht“ steht unter derselben Nummer eine andere Aufgabe
        if old and old["status"] != "open" and old["prompt"] == info["prompt"]:
            raise _err("Diese Aufgabe wurde schon angeschaut.", 409)
        if not old and m.db.one("SELECT COUNT(*) c FROM task_reports WHERE created_at>=?",
                                (m.clock.today().isoformat(),))["c"] >= MAX_PER_DAY:
            raise _err(f"Für heute sind es genug Meldungen. Sag {m.eltern('dat')} direkt Bescheid.", 409)
        m.db.x("INSERT INTO task_reports(subject_id,task_id,source,topic,prompt,solution,given,reason,note,created_at) "
               "VALUES(?,?,?,?,?,?,?,?,?,?) ON CONFLICT(subject_id,task_id) DO UPDATE SET source=excluded.source, "
               "topic=excluded.topic, prompt=excluded.prompt, solution=excluded.solution, given=excluded.given, "
               "reason=excluded.reason, note=excluded.note, status='open', created_at=excluded.created_at, "
               "resolved_at=NULL, resolved_by=NULL",
               (subject, tid, info["source"], info["topic"], info["prompt"], info["solution"], info["given"], reason,
                note, now))
    if not old:   # keine zweite Nachricht aufs Handy, wenn das Kind nur etwas ergänzt
        m._event("aufgabe_gemeldet", {"fach": subject, "fach_name": m._subject(subject)["name"], "thema": info["topic"],
                                      "aufgabe": info["prompt"][:300], "grund": REASONS[reason], "notiz": note})
    return {"ok": True}


def open_count(m) -> int:
    return m.db.one("SELECT COUNT(*) c FROM task_reports WHERE status='open'")["c"]


def listing(m) -> dict:
    """Offene Meldungen und die letzten erledigten."""
    rows = [dict(r) for r in m.db.q("SELECT * FROM task_reports WHERE status='open' ORDER BY id DESC")]
    done = [dict(r) for r in m.db.q("SELECT * FROM task_reports WHERE status<>'open' ORDER BY resolved_at DESC, id DESC LIMIT 20")]
    for r in rows + done:
        r["subject_name"] = m._subject(r["subject_id"])["name"]
        r["reason_text"] = REASONS.get(r["reason"], r["reason"])
        bank = None if r["subject_id"] == MATH else m.db.one("SELECT locked FROM task_bank WHERE id=?", (r["source"],))
        r["can_lock"] = bool(bank)
        r["locked"] = bool(bank and bank["locked"])
    return {"open": rows, "done": done}


def resolve(m, rid: int, faulty: bool, lock: bool, user: str) -> dict:
    """Meldung erledigen. lock: Aufgabe zusätzlich sperren (nur Katalogfächer)."""
    r = m.db.one("SELECT * FROM task_reports WHERE id=?", (rid,))
    if not r:
        raise _err("Meldung nicht gefunden", 404)
    if r["status"] != "open":
        raise _err("Diese Meldung ist schon erledigt.", 409)
    if lock and r["subject_id"] == MATH:
        raise _err("In Mathe entsteht jede Aufgabe neu. Schalte dort das Unterthema aus.")
    with m.db.tx():
        m.db.x("UPDATE task_reports SET status=?, resolved_at=?, resolved_by=? WHERE id=?",
               ("bad" if faulty else "ok", m.clock.iso(), user, rid))
        if lock:
            m.db.x("UPDATE task_bank SET locked=1 WHERE id=?", (r["source"],))
        m.audit(user, "meldung_erledigt", {"id": rid, "source": r["source"], "faulty": bool(faulty), "locked": bool(lock)})
    return listing(m)
