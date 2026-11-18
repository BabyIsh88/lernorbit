"""Abzeichen: kleine Auszeichnungen ohne Sterne.

Jedes Abzeichen gibt es genau einmal (Tabelle ``badges``, Schlüssel ``code``). Ob es
verdient ist, wird immer aus den gespeicherten Ergebnissen berechnet. Deshalb kann
``award_new`` beliebig oft laufen (nach jeder Serie, nach der Blitzrunde, beim Start)
und vergibt nie doppelt. Abzeichen ändern nichts an Sternen oder Belohnungen.

Die Grafik zeichnet die Oberfläche anhand von ``icon`` und ``color``.
"""

from __future__ import annotations

import json
from datetime import date, timedelta

# code: (Name, so bekommt man es, Symbol, Farbe)
BADGES: dict[str, tuple[str, str, str, str]] = {
    "erster_stern": ("Erster Stern", "Deinen ersten Stern verdient", "star", "gold"),
    "sterne_10": ("Sternensammler", "10 Sterne gesammelt", "stars", "gold"),
    "sterne_25": ("Sternenhimmel", "25 Sterne gesammelt", "moon", "violet"),
    "serie_3": ("Dranbleiber", "3 erfolgreiche Lerntage hintereinander", "flame", "orange"),
    "serie_5": ("Feuer und Flamme", "5 erfolgreiche Lerntage hintereinander", "flame", "red"),
    "serie_10": ("Unaufhaltsam", "10 erfolgreiche Lerntage hintereinander", "rocket", "red"),
    "woche_voll": ("Volle Woche", "Eine ganze Woche (Mo–Fr) jeden Tag einen Stern", "calendar", "green"),
    "fehlerfrei": ("Fehlerfrei", "Ein Tagestraining komplett beim ersten Versuch richtig", "check", "green"),
    "kontrolle_sehr_gut": ("Kontroll-Ass", "Lernzielkontrolle mit „sehr gut“", "trophy", "gold"),
    "fehlerheft_1": ("Fehler-Detektiv", "Die erste Aufgabe aus dem Fehlerheft ausgebügelt", "magnifier", "blue"),
    "fehlerheft_10": ("Fehler-Profi", "10 Aufgaben aus dem Fehlerheft ausgebügelt", "book", "blue"),
    "aufgaben_100": ("Fleißig", "100 Aufgaben gelöst", "pencil", "teal"),
    "aufgaben_500": ("Super fleißig", "500 Aufgaben gelöst", "mountain", "teal"),
    "blitz_15": ("Blitzschnell", "15 richtige in einer Blitzrunde", "bolt", "orange"),
    "belohnung": ("Belohnung!", "Die ersten 5 Sterne für eine Belohnung", "gift", "pink"),
    # 0.6.8
    "sterne_50": ("Sternenmeer", "50 Sterne gesammelt", "stars", "violet"),
    "sterne_100": ("Galaxie", "100 Sterne gesammelt", "planet", "violet"),
    "serie_20": ("Legende", "20 erfolgreiche Lerntage hintereinander", "crown", "gold"),
    "fehlerfrei_5": ("Perfektionist", "5 Tagestrainings komplett beim ersten Versuch richtig", "check", "teal"),
    "fehlerheft_25": ("Fehler-Meister", "25 Aufgaben aus dem Fehlerheft ausgebügelt", "book", "violet"),
    "aufgaben_1000": ("Mathe-Marathon", "1000 Aufgaben gelöst", "mountain", "gold"),
    "blitz_25": ("Rechenrakete", "25 richtige in einer Blitzrunde", "rocket", "orange"),
    "blitz_runden_10": ("Blitz-Fan", "10 Blitzrunden gespielt", "bolt", "blue"),
    "probe_1": ("Generalprobe", "Die erste Probe-Klassenarbeit geschrieben", "clock", "blue"),
    "probe_gut": ("Gut vorbereitet", "Eine Probe-Klassenarbeit mit „gut“ oder besser", "clock", "green"),
    "probe_sehr_gut": ("Klassenarbeits-Ass", "Eine Probe-Klassenarbeit mit „sehr gut“", "trophy", "violet"),
    "wochenziel_1": ("Ziel erreicht", "Alle Wochenziele einer Woche geschafft", "target", "green"),
    "wochenziel_4": ("Zielstrebig", "In 4 Wochen alle Wochenziele geschafft", "target", "gold"),
    "comeback": ("Nicht aufgegeben", "Mit der Nachbearbeitung doch noch einen Stern geholt", "heart", "pink"),
    "allrounder": ("Allrounder", "In 5 verschiedenen Themen je 20 Aufgaben gelöst", "compass", "teal"),
    "gipfel": ("Gipfelstürmer", "In einem Unterthema die Stufe „schwer“ erreicht", "mountain", "blue"),
}
PROFI_RUN = 10  # so viele Aufgaben eines Themas hintereinander beim ersten Versuch richtig
TOPIC_ICONS = {"brueche": "pie", "multiplikation": "times", "division": "divide", "rationale": "plusminus",
               "zuordnungen": "scale", "terme": "letter", "gleichungen": "scale", "koordinaten": "grid",
               "prozent": "percent", "flaechen": "square", "teilbarkeit": "divide"}


def _stats(mw) -> dict:
    db = mw.db
    stars = db.one("SELECT COUNT(*) c FROM star_ledger WHERE subject_id='mathe' AND reason IN ('daily','friday') AND delta>0")["c"]
    solved = db.one("SELECT COUNT(*) c FROM tasks t JOIN sessions s ON s.id=t.session_id "
                    "WHERE t.status='done' AND t.final_correct=1 AND s.kind!='placement'")["c"]
    fixed = db.one("SELECT COUNT(*) c FROM review_items WHERE status='done'")["c"]
    rewards = db.one("SELECT COUNT(*) c FROM rewards WHERE subject_id='mathe' AND status!='cancelled'")["c"]
    blitz = db.one("SELECT MAX(correct) m FROM blitz_rounds WHERE status='done'")["m"] or 0
    flawless = db.one(
        "SELECT COUNT(*) c FROM sessions s WHERE s.kind='daily' AND s.status='completed' AND NOT EXISTS ("
        "SELECT 1 FROM tasks t WHERE t.session_id=s.id AND t.retry_of IS NULL AND COALESCE(t.first_correct,0)=0)")["c"]
    very_good = any((json.loads(r["result"]) if r["result"] else {}).get("grade") == "sehr gut"
                    for r in db.q("SELECT result FROM sessions WHERE kind='friday' AND status='completed'"))
    rounds = db.one("SELECT COUNT(*) c FROM blitz_rounds WHERE status='done'")["c"]
    probes = [(json.loads(r["result"]) or {}).get("probe") for r in db.q(
        "SELECT result FROM sessions WHERE kind='extra' AND status='completed' AND result LIKE '%\"probe\"%'")]
    probes = [p for p in probes if p]
    comeback = any((json.loads(r["result"]) if r["result"] else {}).get("success") for r in db.q(
        "SELECT result FROM sessions WHERE kind IN ('daily','friday') AND retry_used=1 AND status='completed'")
        if (json.loads(r["result"]) if r["result"] else {}).get("first_correct", 0)
        < (json.loads(r["result"]) if r["result"] else {}).get("needed", 0))
    topics20 = db.one("SELECT COUNT(*) c FROM (SELECT t.topic_id FROM tasks t JOIN sessions s ON s.id=t.session_id "
                      "WHERE t.final_correct=1 AND s.kind!='placement' GROUP BY t.topic_id HAVING COUNT(*)>=20)")["c"]
    top = db.one("SELECT COUNT(*) c FROM skills WHERE level=3 AND source='adaptiv'")["c"]
    from .goals import weeks_all_done
    return {"stars": stars, "solved": solved, "fixed": fixed, "rewards": rewards, "blitz": blitz,
            "flawless": flawless, "very_good": very_good, "rounds": rounds,
            "probes": len(probes), "probe_grades": {p.get("grade") for p in probes},
            "comeback": comeback, "topics20": topics20, "top_level": top,
            "goal_weeks": weeks_all_done(mw), **_streaks(mw)}


def _streaks(mw) -> dict:
    """Längste Folge erfolgreicher Lerntage; Wochenende, Ferien, Feiertage unterbrechen nicht."""
    star_days = {r["day"] for r in mw.db.q("SELECT day FROM star_ledger WHERE subject_id='mathe' AND reason IN ('daily','friday') AND delta>0")}
    first = mw.db.one("SELECT MIN(day) d FROM sessions WHERE kind IN ('daily','friday')")["d"]
    best = cur = 0
    full_week = False
    if first:
        today = mw.clock.today()
        d = date.fromisoformat(first)
        week_stars: dict[date, int] = {}
        while d <= today:
            if d.isoformat() in star_days:
                cur += 1
                best = max(best, cur)
                monday = d - timedelta(days=d.weekday())
                week_stars[monday] = week_stars.get(monday, 0) + 1
            elif mw.day_info(d)["kind"] is not None and d < today:
                cur = 0  # Lerntag ohne Stern (heute zählt erst, wenn er vorbei ist)
            d += timedelta(days=1)
        full_week = any(n >= 5 for n in week_stars.values())
    return {"best_streak": best, "streak": cur, "full_week": full_week}


def _profi_topics(mw) -> set[str]:
    rows = mw.db.q("SELECT t.topic_id, t.first_correct FROM tasks t JOIN sessions s ON s.id=t.session_id "
                   "WHERE s.kind IN ('daily','friday','extra') AND t.retry_of IS NULL AND t.status='done' "
                   "ORDER BY s.day, s.id, t.pos")
    run: dict[str, int] = {}
    out = set()
    for r in rows:
        run[r["topic_id"]] = run.get(r["topic_id"], 0) + 1 if r["first_correct"] else 0
        if run[r["topic_id"]] >= PROFI_RUN:
            out.add(r["topic_id"])
    return out


def earned_codes(mw) -> set[str]:
    st = _stats(mw)
    rules = {
        "erster_stern": st["stars"] >= 1, "sterne_10": st["stars"] >= 10, "sterne_25": st["stars"] >= 25,
        "serie_3": st["best_streak"] >= 3, "serie_5": st["best_streak"] >= 5, "serie_10": st["best_streak"] >= 10,
        "woche_voll": st["full_week"], "fehlerfrei": st["flawless"] >= 1, "kontrolle_sehr_gut": st["very_good"],
        "fehlerheft_1": st["fixed"] >= 1, "fehlerheft_10": st["fixed"] >= 10,
        "aufgaben_100": st["solved"] >= 100, "aufgaben_500": st["solved"] >= 500,
        "blitz_15": st["blitz"] >= 15, "belohnung": st["rewards"] >= 1,
        "sterne_50": st["stars"] >= 50, "sterne_100": st["stars"] >= 100, "serie_20": st["best_streak"] >= 20,
        "fehlerfrei_5": st["flawless"] >= 5, "fehlerheft_25": st["fixed"] >= 25, "aufgaben_1000": st["solved"] >= 1000,
        "blitz_25": st["blitz"] >= 25, "blitz_runden_10": st["rounds"] >= 10,
        "probe_1": st["probes"] >= 1, "probe_gut": bool(st["probe_grades"] & {"gut", "sehr gut"}),
        "probe_sehr_gut": "sehr gut" in st["probe_grades"],
        "wochenziel_1": st["goal_weeks"] >= 1, "wochenziel_4": st["goal_weeks"] >= 4,
        "comeback": st["comeback"], "allrounder": st["topics20"] >= 5, "gipfel": st["top_level"] >= 1,
    }
    codes = {c for c, ok in rules.items() if ok}
    codes |= {f"profi:{t}" for t in _profi_topics(mw)}
    return codes


def award_new(mw, notify: bool = True) -> list[dict]:
    """Neu verdiente Abzeichen eintragen und zurückgeben (idempotent).

    ``notify=False`` beim Start: rückwirkend vergebene Abzeichen lösen kein HA-Ereignis aus,
    sonst käme nach einem Update eine Flut von Benachrichtigungen.
    """
    have = {r["code"] for r in mw.db.q("SELECT code FROM badges")}
    new = sorted(earned_codes(mw) - have)
    out = []
    for code in new:
        cur = mw.db.x("INSERT OR IGNORE INTO badges(code, earned_at, day) VALUES(?,?,?)",
                      (code, mw.clock.iso(), mw.clock.today().isoformat()))
        if cur.rowcount:
            out.append(describe(mw, code))
    for b in out if notify else []:
        mw._event("abzeichen", {"code": b["code"], "name": b["name"]})
    return out


def describe(mw, code: str, row=None) -> dict:
    if code.startswith("profi:"):
        tid = code[6:]
        t = mw.db.one("SELECT name FROM topics WHERE id=?", (tid,))
        name = t["name"] if t else tid
        info = (f"Profi: {name}", f"{PROFI_RUN} Aufgaben aus {name} hintereinander beim ersten Versuch richtig",
                TOPIC_ICONS.get(tid, "medal"), "violet")
    else:
        info = BADGES.get(code, (code, "", "medal", "gray"))
    return {"code": code, "name": info[0], "how": info[1], "icon": info[2], "color": info[3],
            "earned": row is not None, "earned_at": row["earned_at"] if row else None,
            "seen": bool(row["seen"]) if row else False}


def catalog(mw) -> list[dict]:
    """Alle Abzeichen: verdiente zuerst, dann die noch offenen (auch Profi für aktive Themen)."""
    rows = {r["code"]: r for r in mw.db.q("SELECT * FROM badges ORDER BY earned_at")}
    codes = list(BADGES)
    active = mw._usable(mw.config_for(mw.clock.today()))
    codes += [f"profi:{t}" for t in sorted(active)]
    codes += [c for c in rows if c not in codes]
    items = [describe(mw, c, rows.get(c)) for c in codes]
    return sorted(items, key=lambda b: (not b["earned"], b["earned_at"] or ""))


def unseen(mw) -> list[dict]:
    return [describe(mw, r["code"], r) for r in mw.db.q("SELECT * FROM badges WHERE seen=0 ORDER BY earned_at")]


def mark_seen(mw) -> None:
    mw.db.x("UPDATE badges SET seen=1 WHERE seen=0")
