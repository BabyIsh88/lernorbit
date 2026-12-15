"""Lernorbit-Berichte und Home-Assistant-Sensoren für alle Fächer (Etappe 8).

* ``week_subjects``: Wochenbericht je Fach (Serien, Quote im ersten Versuch, Themen, Fehler, Sterne) und eine
  Zeile je Fach für den Gesamtbericht. Mathe kommt aus dem bisherigen Wochenbericht, die anderen Fächer aus
  ``lw_sessions``/``lw_tasks``.
* ``ha_states``: je Fach ein Sensor ``sensor.<Präfix_><HA_PREFIX>_<fach>`` (Zustand = Sternenstand) und ein Gesamtsensor
  ``sensor.<Präfix_><HA_PREFIX>_heute`` (Zustand = Zahl der heute geschafften Fächer).

Die bisherigen Mathe-Sensoren bleiben unverändert, damit bestehende Automationen weiterlaufen.
"""

from __future__ import annotations

import json
from datetime import date

from . import lernwelt
from .subjects import MATH

HA_PREFIX = "lernwelt"

STATUS_TEXT = {
    "offen": "wartet", "in_arbeit": "angefangen", "geschafft": "geschafft", "bearbeitet": "erledigt, ohne Stern",
    "pruefung": "wartet auf deine Eltern", "nicht_dran": "heute nicht dran", "frei": "lernfrei", "aus": "aus",
    "bald": "noch keine Aufgaben", "einstufung": "Einstufung",
}
DONE = ("geschafft", "bearbeitet")


def status_text(m, status: str) -> str:
    if status == "pruefung":
        return f"wartet auf {m.eltern('akk')}"
    return STATUS_TEXT.get(status, status)


def _pct(a: int, n: int) -> int | None:
    return round(100 * a / n) if n else None


def catalog_week(m, subject: str, start: date, end: date) -> dict:
    """Wochenbericht eines Katalogfachs."""
    sessions = [dict(r) for r in m.db.q(
        "SELECT * FROM lw_sessions WHERE subject_id=? AND day BETWEEN ? AND ? ORDER BY day",
        (subject, start.isoformat(), end.isoformat()))]
    ids = [s["id"] for s in sessions]
    rows = []
    if ids:
        rows = m.db.q(
            "SELECT t.*, b.topic_id, COALESCE(json_extract(t.gen,'$.data'), b.data) bank FROM lw_tasks t JOIN task_bank b ON b.id=t.bank_id "
            f"WHERE t.session_id IN ({','.join('?' * len(ids))}) AND t.done=1", ids)
    names = {r["id"]: r["name"] for r in m.db.q("SELECT id, name FROM subject_topics WHERE subject_id=?", (subject,))}
    topics: dict[str, dict] = {}
    wrong = []
    first_total = 0
    for r in rows:
        ok_first = r["review"] == "ok" if r["review"] in ("ok", "wrong") else bool(r["first_correct"])
        ok_final = r["review"] == "ok" if r["review"] in ("ok", "wrong") else bool(r["final_correct"])
        t = topics.setdefault(r["topic_id"], {"id": r["topic_id"], "name": names.get(r["topic_id"], r["topic_id"]),
                                              "n": 0, "first_correct": 0})
        t["n"] += 1
        t["first_correct"] += ok_first
        first_total += ok_first
        if not ok_final:
            q = json.loads(r["bank"]).get("q", "")
            wrong.append({"topic": t["name"], "q": q if len(q) <= 120 else q[:117] + "…"})
    for t in topics.values():
        t["rate"] = _pct(t["first_correct"], t["n"])
    tlist = sorted(topics.values(), key=lambda t: (t["rate"], t["name"]))
    done = [s for s in sessions if s["status"] == "completed"]
    stars = m.db.one("SELECT COALESCE(SUM(delta),0) s FROM star_ledger WHERE subject_id=? AND delta>0 AND day BETWEEN ? AND ?",
                     (subject, start.isoformat(), end.isoformat()))["s"]
    return {
        "sessions": len(sessions), "completed": len(done),
        "success": sum(1 for s in done if json.loads(s["result"] or "{}").get("success")),
        "tasks": len(rows), "first_correct": first_total, "rate": _pct(first_total, len(rows)), "stars": stars,
        "topics": tlist,
        "strengths": [f"{t['name']} ({t['rate']} %)" for t in reversed(tlist) if t["n"] >= 3 and t["rate"] >= 85],
        "needs": [f"{t['name']} ({t['rate']} %)" for t in tlist if t["n"] >= 2 and t["rate"] < 60],
        "wrong": wrong[:8],
        "review_open": sum(1 for s in sessions if s["status"] == "review"),
    }


def math_week(m, start: date, end: date) -> dict:
    stats = m.topic_stats(start, end)
    n = sum(t["n"] for t in stats)
    fc = sum(t["first_correct"] for t in stats)
    sess = [r for r in m.db.q("SELECT status, result FROM sessions WHERE kind IN ('daily','friday') AND day BETWEEN ? AND ?",
                              (start.isoformat(), end.isoformat()))]
    done = [r for r in sess if r["status"] == "completed"]
    stars = m.db.one("SELECT COALESCE(SUM(delta),0) s FROM star_ledger WHERE subject_id=? AND delta>0 AND day BETWEEN ? AND ?",
                     (MATH, start.isoformat(), end.isoformat()))["s"]
    return {"sessions": len(sess), "completed": len(done),
            "success": sum(1 for r in done if json.loads(r["result"] or "{}").get("success")),
            "tasks": n, "first_correct": fc, "rate": _pct(fc, n), "stars": stars}


def _line(name: str, w: dict) -> str:
    if not w["tasks"]:
        return f"{name}: diese Woche nicht geübt."
    out = f"{name}: {w['completed']} Serien, {w['tasks']} Aufgaben, {w['rate']} % im ersten Versuch, {w['stars']} Sterne"
    if w.get("needs"):
        out += f". Mehr Übung: {', '.join(x.rsplit(' (', 1)[0] for x in w['needs'][:2])}"
    return out + "."


def week_subjects(m, start: date, end: date) -> dict:
    """Alle aktiven Fächer einer Woche: Details je Katalogfach und eine Gesamtzeile je Fach."""
    out = []
    for s in m.subjects():
        if s["archived"] or not (s["enabled"] or s["id"] == MATH):
            continue
        w = math_week(m, start, end) if s["id"] == MATH else catalog_week(m, s["id"], start, end)
        w.update(subject=s["id"], name=s["name"], color=s["color"], icon=s["icon"], text=_line(s["name"], w))
        out.append(w)
    practiced = [w for w in out if w["tasks"]]
    n = sum(w["tasks"] for w in practiced)
    fc = sum(w["first_correct"] for w in practiced)
    total = {"subjects": len(practiced), "tasks": n, "rate": _pct(fc, n), "stars": sum(w["stars"] for w in out)}
    total["text"] = (f"{total['subjects']} Fächer geübt, {n} Aufgaben, {total['rate']} % im ersten Versuch, "
                     f"{total['stars']} Sterne." if practiced else "Diese Woche wurde nicht geübt.")
    return {"subjects": out, "total": total}


# ====================================================================== Home Assistant


def ha_states(m) -> dict[str, tuple]:
    """entity_id -> (Zustand, Attribute) für alle Fächer und den Tagesüberblick."""
    from . import katalog
    plan = lernwelt.today_plan(m)
    from . import review
    fh = katalog.fh_summary(m)
    fh[MATH] = review.summary(m)
    out = {}
    for item in plan["items"]:
        sid = item["subject"]
        st = m.stars_summary(sid)
        status = item["status"]
        attrs = {
            "friendly_name": f"Lernorbit {item['name']}", "icon": item["icon"], "unit_of_measurement": "Sterne",
            "fach": sid, "fach_name": item["name"], "eingeschaltet": item["enabled"],
            "heute": status, "heute_text": status_text(m, status),
            "aufgaben_heute": item["count"] if item["enabled"] and status != "frei" else 0,
            "pflicht": bool(item["required"]) and status not in ("frei", "nicht_dran"),
            "fortschritt": st["progress"], "ziel": st["goal"], "text": st["text"],
            "offene_belohnungen": len(st["open_rewards"]),
            "fehlerheft_offen": fh.get(sid, {}).get("open", 0), "fehlerheft_faellig": fh.get(sid, {}).get("due", 0),
            "genehmigt": [r["reward_day"] for r in st["open_rewards"] if r["status"] == "approved"],
        }
        out[f"sensor.{m.ha_prefix}{HA_PREFIX}_{sid}"] = (st["balance"], attrs)
    planned = plan["planned"]
    done = [i for i in planned if i["status"] in DONE]
    missing = [i["name"] for i in planned if i["status"] not in DONE and i["required"]]
    if plan["free"]:
        text = f"Heute lernfrei ({plan['free_label']})" if plan.get("free_label") else "Heute lernfrei"
    elif not planned:
        text = "Heute steht nichts an"
    elif plan["done"]:
        text = "Alles geschafft"
    else:
        text = f"{len(done)} von {len(planned)} Fächern geschafft"
    out[f"sensor.{m.ha_prefix}{HA_PREFIX}_heute"] = (len(done), {
        "friendly_name": "Lernorbit heute", "icon": "mdi:school", "unit_of_measurement": "Fächer",
        "geplant": len(planned), "alles_geschafft": plan["done"], "lernfrei": plan["free"],
        "offen": [i["name"] for i in planned if i["status"] not in DONE], "pflicht_offen": missing,
        "faecher": {i["subject"]: i["status"] for i in plan["items"] if i["enabled"]},
        "sterne": {i["subject"]: m.star_balance(i["subject"]) for i in plan["items"] if i["enabled"]},
        "text": text,
    })
    return out


def publish(m) -> None:
    if not m.ha:
        return
    states = ha_states(m)
    for ent, (state, attrs) in states.items():
        m.ha.set_state(ent, state, attrs)
    heute = states[f"sensor.{m.ha_prefix}{HA_PREFIX}_heute"][1]
    today = m.clock.today().isoformat()
    if heute["alles_geschafft"] and m.db.get_meta("alles_geschafft_tag") != today:
        m.db.set_meta("alles_geschafft_tag", today)  # einmal am Tag melden
        m._event("alles_geschafft", {"tag": today, "faecher": [n for n in heute["faecher"]],
                                     "sterne": heute["sterne"]})
