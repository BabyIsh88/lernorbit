"""Arbeitsblatt zum Ausdrucken mit Lösungsseite (0.1.54).

Die Aufgaben kommen aus denselben geprüften Quellen wie das Üben am Tablet: in Mathe aus den Generatoren, in den
anderen Fächern aus dem Aufgabenkatalog. Ein Arbeitsblatt wird nicht gespeichert und zählt nicht für Sterne,
Lernstand oder Fehlerheft. Es enthält die Lösungen und ist deshalb nur für Eltern abrufbar.
"""

from __future__ import annotations

import json
import random

from .mathcore import LEVEL_NAMES, REGISTRY
from .subjects import MATH

MIN_COUNT, MAX_COUNT = 1, 30


def _err(msg: str, status: int = 400):
    from .service import MathError
    return MathError(msg, status)


def _printable(gid: str) -> bool:
    """Ziehen und Setzen geht nur am Tablet: Lösung und Raster hängen dort an der Zeichnung."""
    info = REGISTRY.get(gid)
    return bool(info and info.supported and not _uses_board(gid))


_BOARD: dict[str, bool] = {}


def _uses_board(gid: str) -> bool:
    if gid not in _BOARD:
        _BOARD[gid] = any(REGISTRY[gid].func(random.Random(1), lv).board for lv in (1, 2, 3))
    return _BOARD[gid]


def options(m) -> dict:
    """Fächer und Themen, aus denen sich ein Blatt machen lässt; eingeschaltete zuerst."""
    from . import katalog
    from .subjects import topic_in_grade
    katalog.sync(m)
    grade = m.settings.get("child_grade")
    out = []
    math_topics = []
    for t in m.topic_catalog():
        subs = [{"id": s["id"], "name": s["name"]} for s in t["subtopics"]
                if not s["archived"] and s["generator"] and _printable(s["generator"])]
        if subs and not t["archived"]:
            math_topics.append({"id": t["id"], "name": t["name"], "grade": t["grades"], "active": t["status"] == "active",
                                "subtopics": subs})
    out.append({"id": MATH, "name": m._subject(MATH)["name"], "enabled": True, "topics": math_topics})
    for s in m.subjects():
        if s["id"] == MATH or not katalog.has_catalog(m, s["id"]):
            continue
        counts = {r["topic_id"]: r["c"] for r in m.db.q(
            "SELECT topic_id, COUNT(*) c FROM task_bank WHERE subject_id=? AND locked=0 AND retired=0 GROUP BY topic_id",
            (s["id"],))}
        topics = [{"id": t["id"], "name": t["name"], "grade": str(t["grade"]), "active": bool(t["enabled"])}
                  for t in m.db.q("SELECT * FROM subject_topics WHERE subject_id=? ORDER BY sort", (s["id"],))
                  if counts.get(t["id"]) and (t["enabled"] or topic_in_grade(t["grade"], grade))]
        if topics:
            out.append({"id": s["id"], "name": s["name"], "enabled": bool(s["enabled"]), "topics": topics})
    return {"subjects": out, "max": MAX_COUNT}


def build(m, subject: str, topic: str, subtopic: str | None, level, count, rng: random.Random | None = None) -> dict:
    try:
        count = int(count)
        level = int(level or 2)
    except (TypeError, ValueError):
        raise _err("Bitte eine Anzahl eintragen.") from None
    if not MIN_COUNT <= count <= MAX_COUNT:
        raise _err(f"Ein Arbeitsblatt hat {MIN_COUNT} bis {MAX_COUNT} Aufgaben.")
    if level not in LEVEL_NAMES:
        raise _err("Diese Schwierigkeit gibt es nicht.")
    rng = rng or random.Random()
    sub = m._subject(subject)
    if subject == MATH:
        title, tasks = _math(m, topic, subtopic, level, count, rng)
    else:
        title, tasks = _fach(m, subject, topic, count, rng)
    return {"subject": subject, "subject_name": sub["name"], "title": title,
            "level_name": LEVEL_NAMES[level] if subject == MATH else "", "asked": count, "tasks": tasks}


def _math(m, topic: str, subtopic: str | None, level: int, count: int, rng) -> tuple[str, list[dict]]:
    t = m.db.one("SELECT * FROM topics WHERE id=?", (topic,))
    if not t:
        raise _err("Thema nicht gefunden", 404)
    subs = [s for s in m.db.q("SELECT * FROM subtopics WHERE topic_id=? AND archived=0 ORDER BY sort, name", (topic,))
            if s["generator"] and _printable(s["generator"]) and (not subtopic or s["id"] == subtopic)]
    if not subs:
        raise _err("Für dieses Thema gibt es keine Aufgaben zum Ausdrucken.", 404)
    # Unterthemen reihum, damit jedes drankommt; bei mehr Unterthemen als Aufgaben entscheidet der Zufall
    order = list(subs)
    rng.shuffle(order)
    picks = sorted((order[i % len(order)] for i in range(count)), key=lambda s: (s["sort"], s["id"]))
    used: set[str] = set()
    out = []
    for s in picks:
        task = m._fresh_task(s["generator"], rng, level, used)
        if task.signature in used:   # kleiner Aufgabenraum: lieber eine Aufgabe weniger als eine doppelte
            continue
        used.add(task.signature)
        out.append({"kind": "mathe", "input": task.input, "prompt": task.prompt, "unit": task.unit,
                    "written": bool(task.written), "topic": s["name"], "solution": task.solution, "steps": task.steps})
    return (f"{t['name']}: {subs[0]['name']}" if subtopic else t["name"]), out


def _fach(m, subject: str, topic: str, count: int, rng) -> tuple[str, list[dict]]:
    from . import katalog
    katalog.sync(m)
    t = m.db.one("SELECT * FROM subject_topics WHERE subject_id=? AND id=?", (subject, topic))
    if not t:
        raise _err("Thema nicht gefunden", 404)
    rows = m.db.q("SELECT * FROM task_bank WHERE subject_id=? AND topic_id=? AND locked=0 AND retired=0 ORDER BY id",
                  (subject, topic))
    if not rows:
        raise _err("Für dieses Thema gibt es keine Aufgaben zum Ausdrucken.", 404)
    rows = list(rows)
    rng.shuffle(rows)
    out = []
    for b in rows[:count]:
        fmt, data, _ = katalog._instance(b, rng)
        payload = katalog.public_payload(katalog.make_payload(fmt, data, rng))
        out.append({"kind": "fach", **payload, "solution": _solution(fmt, data, payload), "explain": data.get("explain", "")})
    return t["name"], out


def _solution(fmt: str, data: dict, payload: dict) -> str:
    """Lösung passend zum gedruckten Blatt: Auswahl und Zuordnung mit den Buchstaben, die dort stehen."""
    from . import katalog
    if fmt == "mc":
        right = data["options"][data["answer"]]
        return f"{letter(payload['options'].index(right))}) {right}"
    if fmt == "multi":
        right = {data["options"][i] for i in data["answer"]}
        return ", ".join(f"{letter(i)}) {o}" for i, o in enumerate(payload["options"]) if o in right)
    if fmt == "match":
        return ", ".join(f"{i + 1} → {letter(payload['rights'].index(r))}" for i, (_, r) in enumerate(data["pairs"]))
    if fmt == "order":
        return "Nummern von oben nach unten: " + ", ".join(str(data["items"].index(x) + 1) for x in payload["items"])
    return katalog.solution_text(fmt, data)


def letter(i: int) -> str:
    return "abcdefghijklmnopqrstuvwxyz"[i]
