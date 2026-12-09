"""0.1.35: Wochenrückblick für das Kind (Fabi, 03.12.2026).

Nach der Freitagskontrolle (und am Wochenende) sieht das Kind auf der Startseite kindgerecht, was es in der Woche
geschafft hat: Lerntage, Sterne, Freitagskontrolle, was besser geworden ist, was schon richtig gut klappt, was
nächste Woche weiter geübt wird und neue Abzeichen. Keine Noten und keine Stufen, nur Ermutigung.
"""
from __future__ import annotations

from datetime import date, timedelta

from . import badges, berichte

DAY_SHORT = ["Mo", "Di", "Mi", "Do", "Fr"]
BETTER_MIN, BETTER_STEP = 3, 15      # mind. 3 Aufgaben in beiden Wochen, mind. 15 Prozentpunkte besser
STRONG_RATE, NEED_RATE = 85, 60


def visible(m, today: date | None = None) -> bool:
    """Freitag nach der Kontrolle (oder wenn freitags frei ist) sowie Samstag und Sonntag."""
    today = today or m.clock.today()
    wd = today.weekday()
    if wd >= 5:
        return True
    if wd != 4:
        return False
    if m.day_info(today)["kind"] is None:
        return True
    return m.db.one("SELECT 1 FROM sessions WHERE day=? AND kind='friday' AND status='completed'",
                    (today.isoformat(),)) is not None


def _days(m, mon: date, today: date) -> list[dict]:
    rows = {}
    for r in m.db.q("SELECT * FROM sessions WHERE kind IN ('daily','friday') AND day BETWEEN ? AND ? ORDER BY id",
                    (mon.isoformat(), (mon + timedelta(days=4)).isoformat())):
        rows[r["day"]] = r
    out = []
    for i in range(5):
        d = mon + timedelta(days=i)
        r = rows.get(d.isoformat())
        if m.day_info(d)["kind"] is None:
            status = "frei"
        elif r is None:
            status = "offen" if d >= today else "ausgefallen"
        else:
            s = m._session_summary(r)
            status = ("stern" if (s["result"] or {}).get("success") else "geschafft") if s["status"] == "completed" \
                else "offen"
        out.append({"day": d.isoformat(), "label": DAY_SHORT[i], "status": status})
    return out


def week_review(m, today: date | None = None) -> dict | None:
    """Rückblick der laufenden Woche (Montag bis Sonntag) oder None, wenn er (noch) nicht dran ist."""
    today = today or m.clock.today()
    if not visible(m, today):
        return None
    mon = today - timedelta(days=today.weekday())
    sun = mon + timedelta(days=6)
    days = _days(m, mon, today)
    subjects = berichte.week_subjects(m, mon, sun)
    if not subjects["total"]["tasks"]:
        return None   # Ferienwoche: nichts geübt, nichts zu zeigen

    stats = m.topic_stats(mon, sun)
    prev = {s["id"]: s for t in m.topic_stats(mon - timedelta(days=7), mon - timedelta(days=1)) for s in t["subtopics"]}
    subs = [{**s, "name": f"{t['name']}: {s['name']}"} for t in stats for s in t["subtopics"]]
    better = []
    for s in subs:
        p = prev.get(s["id"])
        if p and s["n"] >= BETTER_MIN and p["n"] >= BETTER_MIN and s["rate"] - p["rate"] >= BETTER_STEP:
            better.append({"name": s["name"], "from": p["rate"], "to": s["rate"]})
    better.sort(key=lambda x: x["to"] - x["from"], reverse=True)
    better_ids = {b["name"] for b in better}
    strong = sorted((s for s in subs if s["n"] >= 3 and s["rate"] >= STRONG_RATE and s["name"] not in better_ids),
                    key=lambda s: (-s["rate"], -s["n"]))
    need = sorted((s for s in subs if s["n"] >= 2 and s["rate"] < NEED_RATE), key=lambda s: s["rate"])
    for w in subjects["subjects"]:   # andere Fächer: was richtig gut klappt
        if w["subject"] != "mathe":
            for x in w.get("strengths", [])[:1]:
                strong.append({"name": f"{w['name']}: {x.rsplit(' (', 1)[0]}", "rate": None})

    friday = None
    fr = m.db.one("SELECT * FROM sessions WHERE kind='friday' AND day=? AND status='completed'",
                  ((mon + timedelta(days=4)).isoformat(),))
    if fr:
        s = m._session_summary(fr)
        friday = {"total": s["total"], "first": s["first_correct"], "final": s["final_correct"],
                  "star": bool((s["result"] or {}).get("success"))}

    new_badges = [badges.describe(m, r["code"], r) for r in m.db.q(
        "SELECT * FROM badges WHERE substr(earned_at,1,10) BETWEEN ? AND ? ORDER BY earned_at",
        (mon.isoformat(), sun.isoformat()))]
    stars = [{"name": w["name"], "icon": w["icon"], "color": w["color"], "stars": w["stars"]}
             for w in subjects["subjects"] if w["stars"]]
    learn = [d for d in days if d["status"] != "frei"]
    done = sum(1 for d in learn if d["status"] in ("stern", "geschafft"))
    star_days = sum(1 for d in learn if d["status"] == "stern")
    n = f", {m.child_name}" if m.child_name else ""
    if learn and done == len(learn) and star_days == len(learn):
        headline = f"Super Woche{n}! Jeden Lerntag einen Stern."
    elif learn and done == len(learn):
        headline = f"Klasse{n}! Du hast jeden Lerntag geschafft."
    elif done:
        headline = f"Gut gemacht{n}! Du hast {done} von {len(learn)} Lerntagen geschafft."
    else:
        headline = f"Schön, dass du geübt hast{n}!"
    total = subjects["total"]
    return {
        "week_from": mon.isoformat(), "week_to": sun.isoformat(), "headline": headline,
        "days": days, "tasks": total["tasks"], "rate": total["rate"], "stars_total": total["stars"],
        "stars": stars, "friday": friday,
        "better": better[:3], "strong": [s["name"] for s in strong[:3]],
        "next": [s["name"] for s in need[:2]], "badges": new_badges,
    }


def week_strip(m, today: date | None = None) -> dict | None:
    """0.1.36: Wochenstreifen auf der Startseite (Mo bis Fr): Stern, Haken oder heute, dazu die Mathesterne.

    Nur an Lerntagen der Woche; sobald freitags der Wochenrückblick erscheint und am Wochenende übernimmt dieser.
    In einer Woche ganz ohne Lerntage (Ferien) gibt es keinen Streifen.
    """
    today = today or m.clock.today()
    if today.weekday() >= 5 or visible(m, today):
        return None
    mon = today - timedelta(days=today.weekday())
    days = _days(m, mon, today)
    if all(d["status"] == "frei" for d in days):
        return None
    for d in days:
        d["today"] = d["day"] == today.isoformat()
    s = m.stars_summary()
    return {"days": days, "progress": s["progress"], "goal": s["goal"], "missing": s["missing"],
            "reward_ready": bool(s["open_rewards"])}
