"""Aufgabenkatalog für die Fächer außer Mathe.

Die Aufgaben stehen als geprüfte Pakete in ``packs/<fach>.json`` und werden beim
Start in die Tabelle ``task_bank`` übernommen. Gestellt wird eine Aufgabe nur, wenn
ihr Thema eingeschaltet ist (das ist die Freigabe durch die Eltern) und sie nicht
gesperrt ist. Die Lösung bleibt immer auf dem Server; das Tablet bekommt nur die
Frage. Ob eine Antwort stimmt, entscheidet diese Datei nach festen Regeln, keine KI.

Formate
  mc      eine richtige Antwort aus mehreren       answer: Index
  multi   mehrere richtige Antworten               answer: Liste von Indizes
  tf      richtig oder falsch                      answer: true/false
  short   kurze Textantwort                        answers: erlaubte Schreibweisen
          (exact: true = Groß- und Kleinschreibung zählt, keine Tippfehler-Toleranz, z. B. Rechtschreibung)
  cloze   Lückentext mit ___                       gaps: je Lücke erlaubte Schreibweisen
  match   Zuordnung links → rechts                 pairs: [[links, rechts], …]
  order   Reihenfolge                              items: in richtiger Reihenfolge
  image   Bereich in einer Zeichnung antippen      image, regions, answer
  free    freie Antwort, prüfen die Eltern         model: Musterlösung für die Eltern
  gen     Aufgabe mit Zufallswerten (0.1.43)       gen: Kennung in katgen.GENS; beim Stellen entsteht eine der
          obigen Aufgaben mit neuen Werten, gespeichert in lw_tasks.gen

Jede Aufgabe kann zusätzlich ein Bild (image) oder einen Lesetext (text) über der Frage zeigen.

Fehlerheft (0.1.8): Was beim ersten Versuch falsch war, kommt nach 1, 3 und 7 Tagen wieder (dieselbe Frage,
Antworten neu gemischt). Wieder falsch: zurück auf Runde 1; nach drei Fehlversuchen bleibt es beim normalen Üben.
Höchstens ``review_per_day`` Fehlerheft-Aufgaben je Serie, sie ersetzen normale Aufgaben.

„Hatten wir noch nicht“ (0.1.8): Das Kind bekommt eine andere Aufgabe, das Thema pausiert, bis die Eltern
es wieder freigeben. Höchstens ``NOT_TAUGHT_MAX``-mal je Serie.
"""

from __future__ import annotations

import json
import re
import unicodedata
from datetime import date, timedelta
from pathlib import Path

from .subjects import MATH

PACK_DIR = Path(__file__).parent / "packs"
FORMATS = {"mc", "multi", "tf", "short", "cloze", "match", "order", "image", "free", "gen"}
# Wirksames Format und Daten einer gestellten Aufgabe: bei Zufallsaufgaben die erzeugte Aufgabe, sonst die aus task_bank
EFF = ("COALESCE(json_extract(t.gen,'$.format'), b.format) AS format, "
       "COALESCE(json_extract(t.gen,'$.data'), b.data) AS data")
MAX_ATTEMPTS = 2
RECENT_DAYS = 21  # so lange kommt eine Aufgabe möglichst nicht wieder
FH_STAGES = (1, 3, 7)  # Fehlerheft: Abstand in Tagen vor der 1., 2. und 3. Wiederholung
FH_MAX_TRIES = 3
NOT_TAUGHT_MAX = 3


def _err(msg: str, status: int = 400):
    from .service import MathError
    return MathError(msg, status)


# ====================================================================== Pakete


def load_pack(path: Path) -> dict:
    pack = json.loads(path.read_text(encoding="utf-8"))
    problems = validate_pack(pack)
    if problems:
        raise ValueError(f"{path.name}: " + "; ".join(problems[:5]))
    return pack


def validate_pack(pack: dict) -> list[str]:
    """Prüft ein Paket auf Vollständigkeit. Leere Liste = alles in Ordnung."""
    out = []
    topics = {t["id"] for t in pack.get("topics", [])}
    seen = set()
    for t in pack.get("tasks", []):
        tid = t.get("id", "?")
        if tid in seen:
            out.append(f"{tid}: doppelte Kennung")
        seen.add(tid)
        f = t.get("format")
        if f not in FORMATS:
            out.append(f"{tid}: unbekanntes Format {f}")
            continue
        if t.get("topic") not in topics:
            out.append(f"{tid}: unbekanntes Thema")
        if not str(t.get("q", "")).strip():
            out.append(f"{tid}: keine Frage")
        if f == "gen":
            from . import katgen
            if t.get("gen") not in katgen.GENS:
                out.append(f"{tid}: unbekannter Generator")
            continue
        if f != "free" and not str(t.get("explain", "")).strip():
            out.append(f"{tid}: keine Erklärung")
        opts = t.get("options", [])
        if f == "mc" and not (isinstance(t.get("answer"), int) and 0 <= t["answer"] < len(opts) and len(opts) >= 2):
            out.append(f"{tid}: mc braucht Optionen und gültigen Index")
        if f == "multi" and not (t.get("answer") and all(0 <= i < len(opts) for i in t["answer"])):
            out.append(f"{tid}: multi braucht gültige Indizes")
        if f == "tf" and not isinstance(t.get("answer"), bool):
            out.append(f"{tid}: tf braucht true/false")
        if f == "short" and not t.get("answers"):
            out.append(f"{tid}: short braucht erlaubte Antworten")
        if f == "cloze" and (t["q"].count("___") != len(t.get("gaps", [])) or not t.get("gaps")):
            out.append(f"{tid}: Lücken und ___ passen nicht zusammen")
        if f == "match" and len(t.get("pairs", [])) < 2:
            out.append(f"{tid}: match braucht mindestens zwei Paare")
        if f == "match" and len({p[1] for p in t.get("pairs", [])}) != len(t.get("pairs", [])):
            out.append(f"{tid}: match braucht verschiedene rechte Seiten")
        if f == "order" and len(t.get("items", [])) < 3:
            out.append(f"{tid}: order braucht mindestens drei Schritte")
        if f == "image" and (t.get("answer") not in (t.get("regions") or {}) or not t.get("image")):
            out.append(f"{tid}: image braucht Bild, Bereiche und Lösung")
        if f == "free" and not t.get("model"):
            out.append(f"{tid}: free braucht eine Musterlösung")
    return out


def sync(m) -> None:
    """Übernimmt die Pakete in die Datenbank. Freigaben und Sperren bleiben erhalten."""
    if getattr(m, "_packs_synced", False):
        return
    now = m.clock.iso()
    with m.db.tx():
        for path in sorted(PACK_DIR.glob("*.json")):
            pack = load_pack(path)
            sid = pack["subject"]
            from . import katgen
            pack["tasks"] = pack["tasks"] + katgen.pack_tasks(sid)
            problems = validate_pack(pack)
            if problems:
                raise ValueError(f"{path.name} (Zufallsaufgaben): " + "; ".join(problems[:5]))
            if sid == MATH or not m.db.one("SELECT 1 FROM subjects WHERE id=?", (sid,)):
                continue
            for i, t in enumerate(pack["topics"]):
                m.db.x("INSERT INTO subject_topics(subject_id,id,name,grade,sort,sensitive,note) VALUES(?,?,?,?,?,?,?) "
                       "ON CONFLICT(subject_id,id) DO UPDATE SET name=excluded.name, grade=excluded.grade, "
                       "sort=excluded.sort, sensitive=excluded.sensitive, note=excluded.note",
                       (sid, t["id"], t["name"], t.get("grade", ""), (i + 1) * 10, int(bool(t.get("sensitive"))),
                        t.get("note", "")))
            ids = []
            for t in pack["tasks"]:
                ids.append(t["id"])
                data = {k: v for k, v in t.items() if k not in ("id", "topic", "format")}
                m.db.x("INSERT INTO task_bank(id,subject_id,topic_id,format,data,pack_version,updated_at) "
                       "VALUES(?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET topic_id=excluded.topic_id, "
                       "format=excluded.format, data=excluded.data, pack_version=excluded.pack_version, retired=0, "
                       "updated_at=CASE WHEN task_bank.data=excluded.data THEN task_bank.updated_at ELSE excluded.updated_at END",
                       (t["id"], sid, t["topic"], t["format"], json.dumps(data, ensure_ascii=False),
                        pack.get("version", 1), now))
            # Aus dem Paket entfernte Aufgaben werden nicht mehr gestellt, bleiben aber für alte Serien erhalten
            m.db.x(f"UPDATE task_bank SET retired=1 WHERE subject_id=? AND id NOT IN ({','.join('?' * len(ids))})",
                   (sid, *ids))
    m._packs_synced = True


def has_catalog(m, subject: str) -> bool:
    sync(m)
    return bool(m.db.one("SELECT 1 FROM subject_topics WHERE subject_id=? LIMIT 1", (subject,)))


def available_count(m, subject: str) -> int:
    sync(m)
    row = m.db.one("SELECT COUNT(*) c FROM task_bank b JOIN subject_topics t ON t.subject_id=b.subject_id AND t.id=b.topic_id "
                   "WHERE b.subject_id=? AND t.enabled=1 AND b.locked=0 AND b.retired=0", (subject,))
    return row["c"] if row else 0


# ====================================================================== Prüfen


def norm(text: str) -> str:
    t = unicodedata.normalize("NFC", str(text or "")).strip().lower()
    t = re.sub(r"[.,;:!?\"'„“”()]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return re.sub(r"^(der|die|das|ein|eine|den|dem) ", "", t)


def _lev(a: str, b: str, limit: int) -> int:
    if abs(len(a) - len(b)) > limit:
        return limit + 1
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


_THOUSANDS = re.compile(r"(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))")
_NUM = re.compile(r"(-?\d+(?:[.,]\d+)?)(.*)", re.S)  # Text vorher strippen; ohne verschachtelte \s* (CodeQL)


def _num_unit(text: str):
    """Zahl mit optionaler Einheit: „2,5 m/s“ → (2.5, "m/s"). Sonst None."""
    t = str(text or "").replace("−", "-").strip()
    t = _THOUSANDS.sub("", t)   # 0.1.50: „3 200“ = 3200 (Leerzeichen als Tausendertrenner)
    m = _NUM.fullmatch(t)
    if not m:
        return None
    unit = m.group(2).strip().lower().replace(" ", "").replace("³", "3").replace("²", "2").rstrip(".")
    return float(m.group(1).replace(",", ".")), unit


def _exact(text: str) -> str:
    t = unicodedata.normalize("NFC", str(text or "")).strip()
    return re.sub(r"\s+", " ", t).rstrip(".")


def text_matches(given: str, allowed: list[str], tolerant: bool = True, exact: bool = False) -> tuple[bool, bool]:
    """(richtig, mit Tippfehler). Tippfehler nur in Sachfächern und erst ab 5 Buchstaben.
    Zahlen werden genau verglichen (2,5 = 2.5), die Einheit darf fehlen, aber nicht falsch sein.
    Bei Zahlen gibt es nie eine Tippfehler-Toleranz (sonst wäre 13 m/s „fast“ 12 m/s).
    exact: Groß- und Kleinschreibung zählt, keine Toleranz (Rechtschreibaufgaben in Deutsch)."""
    if exact:
        g = _exact(given)
        return bool(g) and any(g == _exact(a) for a in allowed), False
    g = norm(given)
    if not g:
        return False, False
    gn = _num_unit(given)
    for a in allowed:
        an = _num_unit(a)
        if an is not None:
            if gn is not None and abs(gn[0] - an[0]) < 1e-9 and gn[1] in ("", an[1]):
                return True, False
            continue
        if g == norm(a):
            return True, False
    if tolerant:
        for a in allowed:
            if _num_unit(a) is not None or any(ch.isdigit() for ch in a):
                continue
            n = norm(a)
            limit = 2 if len(n) >= 10 else 1 if len(n) >= 5 else 0
            if limit and _lev(g, n, limit) <= limit:
                return True, True
    return False, False


def check(fmt: str, data: dict, payload: dict, answer, tolerant: bool = True) -> dict:
    """Prüft eine Antwort. Rückgabe: {"correct": bool, "typo": bool, "parts": [...]?}."""
    if fmt == "mc":
        try:
            shown = int(answer)
            return {"correct": payload["order"][shown] == data["answer"]}
        except (TypeError, ValueError, IndexError, KeyError):
            return {"correct": False}
    if fmt == "multi":
        try:
            chosen = {payload["order"][int(i)] for i in (answer or [])}
        except (TypeError, ValueError, IndexError):
            return {"correct": False}
        return {"correct": chosen == set(data["answer"])}
    if fmt == "tf":
        return {"correct": answer is not None and bool(answer) == bool(data["answer"]) and isinstance(answer, bool)}
    if fmt == "short":
        ok, typo = text_matches(answer if isinstance(answer, str) else "", data["answers"], tolerant,
                                data.get("exact", False))
        return {"correct": ok, "typo": typo}
    if fmt == "cloze":
        given = answer if isinstance(answer, list) else []
        parts, typo = [], False
        for i, allowed in enumerate(data["gaps"]):
            ok, t = text_matches(given[i] if i < len(given) else "", allowed, tolerant, data.get("exact", False))
            parts.append(ok)
            typo = typo or t
        return {"correct": all(parts), "typo": typo, "parts": parts}
    if fmt == "match":
        given = answer if isinstance(answer, dict) else {}
        parts = []
        for i, (_, right) in enumerate(data["pairs"]):
            try:
                parts.append(payload["rights"][int(given.get(str(i)))] == right)
            except (TypeError, ValueError, IndexError):
                parts.append(False)
        return {"correct": all(parts), "parts": parts}
    if fmt == "order":
        try:
            seq = [payload["items"][int(i)] for i in (answer or [])]
        except (TypeError, ValueError, IndexError):
            return {"correct": False}
        return {"correct": seq == data["items"]}
    if fmt == "image":
        return {"correct": str(answer) == data["answer"]}
    raise ValueError(fmt)


def solution_text(fmt: str, data: dict) -> str:
    if fmt in ("mc",):
        return data["options"][data["answer"]]
    if fmt == "multi":
        return ", ".join(data["options"][i] for i in sorted(data["answer"]))
    if fmt == "tf":
        return "richtig" if data["answer"] else "falsch"
    if fmt == "short":
        return data["answers"][0]
    if fmt == "cloze":
        return " · ".join(g[0] for g in data["gaps"])
    if fmt == "match":
        return "; ".join(f"{a} → {b}" for a, b in data["pairs"])
    if fmt == "order":
        return " → ".join(data["items"])
    if fmt == "image":
        return data["regions"][data["answer"]]
    if fmt == "free":
        return data.get("model", "")
    return ""


def make_payload(fmt: str, data: dict, rng) -> dict:
    """Was das Tablet sieht (ohne Lösung). Reihenfolgen werden gemischt und gemerkt."""
    p: dict = {"format": fmt, "q": data["q"]}
    if data.get("image") and fmt != "image":
        p["image"] = data["image"]
    if data.get("text"):
        p["text"] = data["text"]
    if fmt in ("mc", "multi"):
        order = list(range(len(data["options"])))
        if not data.get("keep_order"):
            rng.shuffle(order)
        p["order"] = order
        p["options"] = [data["options"][i] for i in order]
        if fmt == "multi":
            p["hint_count"] = len(data["answer"])
    elif fmt == "cloze":
        p["gaps"] = len(data["gaps"])
        if data.get("bank"):
            p["bank"] = sorted(data["bank"], key=lambda _: rng.random())
    elif fmt == "match":
        p["lefts"] = [a for a, _ in data["pairs"]]
        rights = [b for _, b in data["pairs"]] + list(data.get("distractors", []))
        rng.shuffle(rights)
        p["rights"] = rights
    elif fmt == "order":
        items = list(data["items"])
        while items == data["items"]:
            rng.shuffle(items)
        p["items"] = items
    elif fmt == "image":
        p["image"] = data["image"]
        p["regions"] = sorted(data["regions"].keys())
    return p


def public_payload(p: dict) -> dict:
    """Ohne interne Zuordnungen (Reihenfolge der Optionen)."""
    return {k: v for k, v in p.items() if k != "order"}


# ====================================================================== Serien


def _subject_row(m, subject: str):
    if subject == MATH:
        raise _err("Mathe läuft über die Mathe-Seite.")
    return m._subject(subject)


def _rules(row) -> dict:
    r = json.loads(row["rules"] or "{}")
    return {"success_pct": int(r.get("success_pct", 80)), "retry_counts": r.get("retry_counts", True) is not False}


def today_session(m, subject: str):
    return m.db.one("SELECT * FROM lw_sessions WHERE subject_id=? AND day=? AND kind='daily'",
                    (subject, m.clock.today().isoformat()))


def start(m, subject: str, user: str) -> dict:
    """Startet bzw. setzt die heutige Serie eines Fachs fort. Idempotent."""
    from . import lernwelt
    row = _subject_row(m, subject)
    sync(m)
    today = m.clock.today()
    existing = today_session(m, subject)
    if existing:
        return session_view(m, existing["id"])
    if not row["enabled"]:
        raise _err(f"{row['name']} ist noch nicht eingeschaltet.", 409)
    if m.day_info(today)["kind"] is None:
        raise _err("Heute ist lernfrei.", 409)
    count = lernwelt.day_count(m, subject, today)
    if not count:
        raise _err(f"{row['name']} steht heute nicht auf dem Plan.", 409)
    picks = _pick(m, subject, count, today)
    if not picks:
        raise _err(f"Für {row['name']} sind noch keine Themen freigegeben.", 409)
    rng = m._rng("lw", subject, today.isoformat())
    with m.db.tx():
        again = today_session(m, subject)
        if again:
            return session_view(m, again["id"])
        cur = m.db.x("INSERT INTO lw_sessions(subject_id,day,kind,status,total,created_at) VALUES(?,?,'daily','open',?,?)",
                     (subject, today.isoformat(), len(picks), m.clock.iso()))
        sid = cur.lastrowid
        for i, (b, fh_id) in enumerate(picks):
            fmt, data, made = _instance(b, rng)
            payload = make_payload(fmt, data, rng)
            m.db.x("INSERT INTO lw_tasks(session_id,idx,bank_id,payload,fh_id,gen) VALUES(?,?,?,?,?,?)",
                   (sid, i, b["id"], json.dumps(payload, ensure_ascii=False), fh_id, made))
        m.audit(user, "fach_serie_start", {"subject": subject, "id": sid, "total": len(picks)})
    return session_view(m, sid)


def _instance(b, rng) -> tuple[str, dict, str | None]:
    """(Format, Daten, gespeicherte Zufallsaufgabe als JSON oder None) für eine Aufgabe aus task_bank."""
    data = json.loads(b["data"])
    if b["format"] != "gen":
        return b["format"], data, None
    from . import katgen
    t = katgen.generate(data["gen"], rng)
    fmt = t.pop("format")
    return fmt, t, json.dumps({"format": fmt, "data": t}, ensure_ascii=False)


def _available(m, subject: str) -> list:
    """Aufgaben aus eingeschalteten, nicht pausierten Themen, die nicht gesperrt sind."""
    from .subjects import topic_in_grade
    g = m.settings.get("child_grade")
    # 0.1.44: Themen höherer Klassen kommen nicht dran, auch wenn sie eingeschaltet sind
    return [r for r in m.db.q("SELECT b.*, t.grade AS topic_grade FROM task_bank b JOIN subject_topics t "
                              "ON t.subject_id=b.subject_id AND t.id=b.topic_id WHERE b.subject_id=? AND t.enabled=1 "
                              "AND t.paused=0 AND b.locked=0 AND b.retired=0 ORDER BY b.id", (subject,))
            if topic_in_grade(r["topic_grade"], g)]


def _pick(m, subject: str, count: int, day: date, exclude: set | None = None) -> list[tuple]:
    """-> [(Aufgabe, Fehlerheft-Eintrag oder None)]: fällige Fehlerheft-Aufgaben, dann Neues, dann Bekanntes."""
    rows = [r for r in _available(m, subject) if not exclude or r["id"] not in exclude]
    if not rows:
        return []
    by_id = {r["id"]: r for r in rows}
    limit = max(0, int(m.settings.get("review_per_day", 4))) if not exclude else 0
    due = [r for r in m.db.q("SELECT * FROM lw_review WHERE subject_id=? AND status='open' AND due_day<=? "
                             "ORDER BY stage DESC, due_day, id", (subject, day.isoformat())) if r["bank_id"] in by_id]
    fh = [(by_id[r["bank_id"]], r["id"]) for r in due[:min(limit, max(0, count - 1))]]
    taken = {b["id"] for b, _ in fh}
    since = (day - timedelta(days=RECENT_DAYS)).isoformat()
    last_seen = {r["bank_id"]: r["last"] for r in m.db.q(
        "SELECT t.bank_id, MAX(s.day) last FROM lw_tasks t JOIN lw_sessions s ON s.id=t.session_id "
        "WHERE s.subject_id=? GROUP BY t.bank_id", (subject,))}
    # Zufallsaufgaben haben jedes Mal neue Werte: sie gelten nur am selben und am Vortag als „schon gesehen“
    gen_since = (day - timedelta(days=1)).isoformat()
    gen_ids = {r["id"] for r in rows if r["format"] == "gen"}
    recent = {b for b, d in last_seen.items() if d >= (gen_since if b in gen_ids else since)}
    open_fh = {r["bank_id"] for r in m.db.q("SELECT bank_id FROM lw_review WHERE subject_id=? AND status='open'",
                                            (subject,))}
    rng = m._rng("lw-pick", subject, day.isoformat(), len(exclude or ()))
    fresh = [r for r in rows if r["id"] not in recent and r["id"] not in taken]
    seen = [r for r in rows if r["id"] in recent and r["id"] not in taken and r["id"] not in open_fh]
    later = [r for r in rows if r["id"] in open_fh and r["id"] not in taken]  # Fehlerheft, aber noch nicht fällig
    for group in (fresh, seen, later):
        rng.shuffle(group)
    # Ist alles Neue verbraucht, zuerst das, was am längsten nicht dran war (gleich alte in zufälliger Reihenfolge)
    seen.sort(key=lambda r: last_seen.get(r["id"], ""))
    fresh.sort(key=lambda r: last_seen.get(r["id"], ""))
    order = fresh + seen + later
    from . import klassenbuch
    weights = klassenbuch.class_weights(m, subject)
    if weights:
        order = _by_class_weight(order, weights, count - len(fh), rng)
    out = fh + [(r, None) for r in order[:count - len(fh)]]
    # Themen mischen, damit nicht fünf Fragen zum selben Thema hintereinander kommen
    rng.shuffle(out)
    return out[:count]


def _by_class_weight(order: list, weights: dict, n: int, rng) -> list:
    """Plätze nach Klassenbuch-Gewicht auf die Themen verteilen (Sainte-Laguë); je Thema bleibt die
    Reihenfolge (Neues, dann am längsten nicht Gesehenes) erhalten. Reicht ein Thema nicht, rücken andere nach."""
    queues: dict[str, list] = {}
    for r in order:
        queues.setdefault(r["topic_id"], []).append(r)
    tie = {t: rng.random() for t in queues}
    got = {t: 0 for t in queues}
    out = []
    while len(out) < n and any(queues.values()):
        t = max((t for t in queues if queues[t]), key=lambda t: (weights.get(t, 1.0) / (2 * got[t] + 1), tie[t]))
        out.append(queues[t].pop(0))
        got[t] += 1
    return out


def _fh_after(m, row) -> None:
    """Nach einer fertigen Aufgabe (nicht freie Antwort): Fehlerheft fortschreiben."""
    day = date.fromisoformat(row["day"])

    def due(stage: int) -> str:
        return (day + timedelta(days=FH_STAGES[stage])).isoformat()

    if row["fh_id"]:
        item = m.db.one("SELECT * FROM lw_review WHERE id=?", (row["fh_id"],))
        if not item or item["status"] != "open":
            return
        if row["first_correct"]:
            stage = item["stage"] + 1
            if stage >= len(FH_STAGES):
                m.db.x("UPDATE lw_review SET status='done', stage=?, done_at=? WHERE id=?", (stage, m.clock.iso(), item["id"]))
            else:
                m.db.x("UPDATE lw_review SET stage=?, due_day=? WHERE id=?", (stage, due(stage), item["id"]))
            return
        tries = item["tries"] + 1
        if tries >= FH_MAX_TRIES:
            m.db.x("UPDATE lw_review SET status='dropped', tries=?, done_at=? WHERE id=?", (tries, m.clock.iso(), item["id"]))
        else:
            m.db.x("UPDATE lw_review SET tries=?, stage=0, due_day=? WHERE id=?", (tries, due(0), item["id"]))
        return
    if row["first_correct"]:
        return
    m.db.x("INSERT OR IGNORE INTO lw_review(subject_id,bank_id,due_day,created_at) VALUES(?,?,?,?)",
           (row["subject_id"], row["bank_id"], due(0), m.clock.iso()))


def fh_summary(m, subject: str | None = None) -> dict:
    """Fehlerheft je Fach: {fach: {open, due, done, dropped}}."""
    today = m.clock.today().isoformat()
    w, p = ("WHERE subject_id=?", (today, subject)) if subject else ("", (today,))
    out = {}
    for r in m.db.q("SELECT subject_id, SUM(status='open') open, SUM(status='open' AND due_day<=?) due, "
                    f"SUM(status='done') done, SUM(status='dropped') dropped FROM lw_review {w} GROUP BY subject_id", p):
        out[r["subject_id"]] = {"open": r["open"] or 0, "due": r["due"] or 0, "done": r["done"] or 0,
                                "dropped": r["dropped"] or 0, "name": m._subject(r["subject_id"])["name"]}
    return out


def not_taught(m, tid: int, user: str) -> dict:
    """Kind meldet „Hatten wir noch nicht“: andere Aufgabe, Thema pausiert bis zur Freigabe."""
    row = _task_row(m, tid)
    if row["session_status"] != "open":
        raise _err("Diese Serie ist schon abgeschlossen.", 409)
    if row["day"] != m.clock.today().isoformat() and not _carry_ok(m, row["day"]):
        raise _err("Diese Serie ist von einem anderen Tag.", 409)
    if row["done"]:
        raise _err("Diese Aufgabe ist schon fertig.", 409)
    sid = row["session_id"]
    used = m.db.one("SELECT COUNT(*) c FROM lw_not_taught WHERE session_id=?", (sid,))["c"]
    if used >= NOT_TAUGHT_MAX:
        raise _err(f"Das geht höchstens {NOT_TAUGHT_MAX}-mal pro Serie. Versuch es einfach, der Tipp hilft dir.", 409)
    topic = row["topic_id"]
    in_session = {r["bank_id"] for r in m.db.q("SELECT bank_id FROM lw_tasks WHERE session_id=?", (sid,))}
    with m.db.tx():
        m.db.x("UPDATE subject_topics SET paused=1 WHERE subject_id=? AND id=?", (row["subject_id"], topic))
        cand = _pick(m, row["subject_id"], 1, date.fromisoformat(row["day"]), exclude=in_session)
        if not cand:
            m.db.x("UPDATE subject_topics SET paused=0 WHERE subject_id=? AND id=?", (row["subject_id"], topic))
            raise _err(f"Es gibt gerade keine andere Aufgabe. Sag {m.eltern('dat')} Bescheid.", 409)
        new = cand[0][0]
        rng = m._rng("lw-nt", sid, row["idx"], used)
        fmt, data, made = _instance(new, rng)
        payload = make_payload(fmt, data, rng)
        m.db.x("INSERT INTO lw_not_taught(subject_id,topic_id,bank_id,session_id,task_idx,created_at) VALUES(?,?,?,?,?,?)",
               (row["subject_id"], topic, row["bank_id"], sid, row["idx"], m.clock.iso()))
        m.db.x("UPDATE lw_tasks SET bank_id=?, payload=?, answer=NULL, attempts=0, first_correct=NULL, final_correct=NULL, "
               "fh_id=NULL, gen=? WHERE id=?", (new["id"], json.dumps(payload, ensure_ascii=False), made, tid))
        m.audit(user, "fach_nicht_im_unterricht", {"subject": row["subject_id"], "topic": topic, "task": row["bank_id"]})
    tname = m.db.one("SELECT name FROM subject_topics WHERE subject_id=? AND id=?", (row["subject_id"], topic))["name"]
    m._event("nicht_im_unterricht", {"fach": row["subject_id"], "fach_name": m._subject(row["subject_id"])["name"],
                                     "unterthema": tname, "aufgabe": json.loads(row["data"]).get("q", "")})
    m.publish()
    return session_view(m, sid)


def not_taught_list(m) -> list[dict]:
    """Pausierte Themen der Katalogfächer mit Beispielen (für die Eltern)."""
    out: dict[tuple, dict] = {}
    for r in m.db.q("SELECT n.*, t.name topic_name, b.data FROM lw_not_taught n "
                    "JOIN subject_topics t ON t.subject_id=n.subject_id AND t.id=n.topic_id "
                    "JOIN task_bank b ON b.id=n.bank_id WHERE n.status='open' ORDER BY n.id"):
        e = out.setdefault((r["subject_id"], r["topic_id"]), {
            "subject": r["subject_id"], "subject_name": m._subject(r["subject_id"])["name"], "topic": r["topic_id"],
            "topic_name": r["topic_name"], "count": 0, "first": r["created_at"], "examples": []})
        e["count"] += 1
        e["last"] = r["created_at"]
        if len(e["examples"]) < 3:
            e["examples"].append(json.loads(r["data"]).get("q", ""))
    return list(out.values())


def reactivate_topic(m, subject: str, topic: str, user: str) -> dict:
    with m.db.tx():
        cur = m.db.x("UPDATE subject_topics SET paused=0 WHERE subject_id=? AND id=? AND paused=1", (subject, topic))
        m.db.x("UPDATE lw_not_taught SET status='reactivated', resolved_at=?, resolved_by=? "
               "WHERE subject_id=? AND topic_id=? AND status='open'", (m.clock.iso(), user, subject, topic))
        if cur.rowcount:
            m.audit(user, "fach_thema_freigegeben", {"subject": subject, "topic": topic})
    return {"ok": True, "open": not_taught_list(m)}


def _task_row(m, tid: int):
    row = m.db.one(f"SELECT t.*, s.subject_id, s.day, s.status AS session_status, {EFF}, b.topic_id "
                   "FROM lw_tasks t JOIN lw_sessions s ON s.id=t.session_id JOIN task_bank b ON b.id=t.bank_id WHERE t.id=?",
                   (tid,))
    if not row:
        raise _err("Aufgabe nicht gefunden", 404)
    return row


def _task_view(row, with_solution: bool = False) -> dict:
    payload = json.loads(row["payload"])
    data = json.loads(row["data"])
    v = {"id": row["id"], "idx": row["idx"], "format": row["format"], "payload": public_payload(payload),
         "attempts": row["attempts"], "done": bool(row["done"]), "answer": json.loads(row["answer"]) if row["answer"] else None,
         "first_correct": row["first_correct"], "final_correct": row["final_correct"], "review": row["review"],
         "review_note": row["review_note"], "max_attempts": 1 if row["format"] == "free" else MAX_ATTEMPTS,
         "fehlerheft": bool(row["fh_id"])}
    if row["attempts"] and not row["done"]:
        v["hint"] = data.get("hint") or "Lies die Frage noch einmal genau."
    if row["done"] or with_solution:
        if row["format"] != "free" or row["review"] in ("ok", "wrong") or with_solution:
            v["solution"] = solution_text(row["format"], data)
            if row["format"] == "image":
                v["solution_region"] = data["answer"]      # richtige Stelle im Bild markieren
        v["explain"] = data.get("explain", "")
    return v


def session_view(m, sid: int) -> dict:
    s = m.db.one("SELECT * FROM lw_sessions WHERE id=?", (sid,))
    if not s:
        raise _err("Serie nicht gefunden", 404)
    sub = m._subject(s["subject_id"])
    rows = m.db.q(f"SELECT t.*, {EFF}, b.topic_id FROM lw_tasks t JOIN task_bank b ON b.id=t.bank_id "
                  "WHERE t.session_id=? ORDER BY t.idx", (sid,))
    tasks = [_task_view(r) for r in rows]
    return {"id": sid, "subject": s["subject_id"], "subject_name": sub["name"], "color": sub["color"], "day": s["day"],
            "status": s["status"], "total": s["total"], "done": sum(1 for t in tasks if t["done"]),
            "result": json.loads(s["result"]) if s["result"] else None, "tasks": tasks, "rules": _rules(sub)}


def answer(m, tid: int, given) -> dict:
    row = _task_row(m, tid)
    if row["session_status"] != "open":
        raise _err("Diese Serie ist schon abgeschlossen.", 409)
    if row["day"] != m.clock.today().isoformat() and not _carry_ok(m, row["day"]):
        raise _err("Diese Serie ist von einem anderen Tag.", 409)
    if row["done"]:
        return {"task": _task_view(row), "session": session_view(m, row["session_id"])}
    fmt, data = row["format"], json.loads(row["data"])
    now = m.clock.iso()
    with m.db.tx():
        if fmt == "free":
            text = str(given or "").strip()
            if len(text) < 3:
                raise _err("Bitte schreib eine Antwort.")
            m.db.x("UPDATE lw_tasks SET answer=?, attempts=1, done=1, review='pending', answered_at=? WHERE id=?",
                   (json.dumps(text[:2000], ensure_ascii=False), now, tid))
            res = {"correct": None, "review": True}
        else:
            tolerant = not data.get("strict", False)
            res = check(fmt, data, json.loads(row["payload"]), given, tolerant)
            attempts = row["attempts"] + 1
            first = row["first_correct"] if row["attempts"] else int(res["correct"])
            done = res["correct"] or attempts >= MAX_ATTEMPTS
            m.db.x("UPDATE lw_tasks SET answer=?, attempts=?, first_correct=?, final_correct=?, done=?, answered_at=? WHERE id=?",
                   (json.dumps(given, ensure_ascii=False), attempts, first, int(res["correct"]), int(done), now, tid))
            if done:
                _fh_after(m, _task_row(m, tid))
        _maybe_finish(m, row["session_id"])
    m.publish()
    task = _task_view(_task_row(m, tid))
    return {"result": res, "task": task, "session": session_view(m, row["session_id"])}


def _carry_ok(m, day: str) -> bool:
    """Wie in Mathe: eine vor Mitternacht begonnene Serie darf bis 1 Uhr fertig werden."""
    now = m.clock.now()
    return now.hour < 1 and day == (now.date() - timedelta(days=1)).isoformat()


def _maybe_finish(m, sid: int) -> None:
    s = m.db.one("SELECT * FROM lw_sessions WHERE id=?", (sid,))
    if s["status"] not in ("open", "review"):
        return
    rows = m.db.q("SELECT * FROM lw_tasks WHERE session_id=?", (sid,))
    if not all(r["done"] for r in rows):
        return
    if any(r["review"] == "pending" for r in rows):
        if s["status"] != "review":
            m.db.x("UPDATE lw_sessions SET status='review' WHERE id=?", (sid,))
        return
    sub = m._subject(s["subject_id"])
    rules = _rules(sub)
    total = len(rows)

    def ok(r, final):
        if r["review"]:
            return r["review"] == "ok"
        return bool(r["final_correct"] if final else r["first_correct"])

    first = sum(1 for r in rows if ok(r, False))
    final = sum(1 for r in rows if ok(r, True))
    counted = final if rules["retry_counts"] else first
    pct = round(100 * counted / total) if total else 0
    success = pct >= rules["success_pct"]
    result = {"first_correct": first, "final_correct": final, "total": total, "pct": pct,
              "needed_pct": rules["success_pct"], "success": success, "star": False}
    if success:
        result["star"] = m._add_star(f"day:{s['day']}", 1, "daily", s["day"], "system",
                                     f"{sub['name']}: Lerntag geschafft", subject=s["subject_id"])
    m.db.x("UPDATE lw_sessions SET status='completed', completed_at=?, result=? WHERE id=?",
           (m.clock.iso(), json.dumps(result), sid))
    from . import badges
    new = badges.award_new(m)
    if new:
        result["badges_new"] = new
        m.db.x("UPDATE lw_sessions SET result=? WHERE id=?", (json.dumps(result), sid))
    m._event("fach_serie_abgeschlossen", {"fach": s["subject_id"], "fach_name": sub["name"], "richtig": counted,
                                          "gesamt": total, "stern": result["star"]})


def status_for_today(m, subject: str) -> str | None:
    s = today_session(m, subject)
    if not s:
        return None
    if s["status"] == "open":
        return "in_arbeit"
    if s["status"] == "review":
        return "pruefung"
    res = json.loads(s["result"] or "{}")
    return "geschafft" if res.get("success") else "bearbeitet"


# ====================================================================== Eltern


def catalog(m, subject: str) -> dict:
    from .subjects import topic_in_grade
    row = _subject_row(m, subject)
    sync(m)
    topics = []
    for t in m.db.q("SELECT * FROM subject_topics WHERE subject_id=? ORDER BY sort", (subject,)):
        tasks = []
        for b in m.db.q("SELECT * FROM task_bank WHERE subject_id=? AND topic_id=? AND retired=0 ORDER BY id",
                        (subject, t["id"])):
            data, fmt, gen = json.loads(b["data"]), b["format"], None
            if fmt == "gen":
                from . import katgen
                gen = {"id": data["gen"], "title": data["q"]}
                data = katgen.example(data["gen"])
                fmt = data.pop("format")
            tasks.append({"id": b["id"], "format": fmt, "q": data["q"], "options": data.get("options"),
                          "solution": solution_text(fmt, data), "hint": data.get("hint", ""),
                          "explain": data.get("explain", ""), "locked": bool(b["locked"]), "image": data.get("image"),
                          "text": data.get("text"), "gen": gen,
                          "region": data.get("answer") if fmt == "image" else None})
        stats = m.db.one("SELECT COUNT(*) n, SUM(COALESCE(t.first_correct,0)) ok FROM lw_tasks t JOIN task_bank b ON b.id=t.bank_id "
                         "WHERE b.subject_id=? AND b.topic_id=? AND t.done=1 AND t.review IS NULL", (subject, t["id"]))
        topics.append({"id": t["id"], "name": t["name"], "grade": t["grade"], "sensitive": bool(t["sensitive"]),
                       "later": not topic_in_grade(t["grade"], m.settings.get("child_grade")),
                       "note": t["note"], "enabled": bool(t["enabled"]), "paused": bool(t["paused"]), "tasks": tasks,
                       "answered": stats["n"] or 0, "first_correct": stats["ok"] or 0})
    return {"subject": subject, "name": row["name"], "color": row["color"], "enabled": bool(row["enabled"]),
            "topics": topics, "available": available_count(m, subject)}


def set_topic(m, subject: str, topic: str, enabled: bool, user: str) -> dict:
    _subject_row(m, subject)
    sync(m)
    t = m.db.one("SELECT * FROM subject_topics WHERE subject_id=? AND id=?", (subject, topic))
    if not t:
        raise _err("Thema nicht gefunden", 404)
    if bool(t["enabled"]) != bool(enabled):
        with m.db.tx():
            m.db.x("UPDATE subject_topics SET enabled=? WHERE subject_id=? AND id=?", (int(bool(enabled)), subject, topic))
            m.audit(user, "fach_thema", {"subject": subject, "topic": topic, "enabled": bool(enabled)})
            # Ohne freigegebene Aufgaben kann das Fach nicht eingeschaltet bleiben
            if not enabled and not available_count(m, subject):
                m.db.x("UPDATE subjects SET enabled=0 WHERE id=?", (subject,))
    return catalog(m, subject)


def set_task_locked(m, task_id: str, locked: bool, user: str) -> dict:
    b = m.db.one("SELECT * FROM task_bank WHERE id=?", (task_id,))
    if not b or b["subject_id"] == MATH:
        raise _err("Aufgabe nicht gefunden", 404)
    with m.db.tx():
        m.db.x("UPDATE task_bank SET locked=? WHERE id=?", (int(bool(locked)), task_id))
        m.audit(user, "fach_aufgabe_sperren", {"task": task_id, "locked": bool(locked)})
    return catalog(m, b["subject_id"])


def pending_reviews(m) -> list[dict]:
    out = []
    for r in m.db.q(f"SELECT t.*, s.subject_id, s.day, {EFF}, b.topic_id FROM lw_tasks t "
                    "JOIN lw_sessions s ON s.id=t.session_id JOIN task_bank b ON b.id=t.bank_id "
                    "WHERE t.review='pending' ORDER BY t.answered_at"):
        data = json.loads(r["data"])
        out.append({"id": r["id"], "subject": r["subject_id"], "subject_name": m._subject(r["subject_id"])["name"],
                    "day": r["day"], "q": data["q"], "model": data.get("model", ""), "criteria": data.get("criteria", []),
                    "answer": json.loads(r["answer"]) if r["answer"] else ""})
    return out


def review(m, tid: int, ok: bool, note: str, user: str) -> dict:
    row = _task_row(m, tid)
    if row["review"] != "pending":
        raise _err("Diese Antwort ist schon bewertet.", 409)
    with m.db.tx():
        m.db.x("UPDATE lw_tasks SET review=?, review_by=?, review_at=?, review_note=?, first_correct=?, final_correct=? "
               "WHERE id=?", ("ok" if ok else "wrong", user, m.clock.iso(), (note or "").strip()[:500],
                              int(ok), int(ok), tid))
        m.audit(user, "elternpruefung", {"task": tid, "ok": bool(ok)})
        _maybe_finish(m, row["session_id"])
    m.publish()
    return {"pending": pending_reviews(m)}
