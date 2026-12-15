"""Lernorbit-Rahmen: Fächer, Lernplan je Wochentag und der Tagesplan über alle Fächer.

Mathematik hat einen festen Plan (15 Aufgaben Montag bis Donnerstag, 20 am Freitag)
und lässt sich hier weder kürzen noch ausschalten. Für die übrigen Fächer legen die
Eltern fest, an welchen Wochentagen sie drankommen; seit 0.1.24 sind sie freiwillig, seit 0.1.25
bestimmt die App die Aufgabenzahl selbst nach dem Lernstand (``auto_count``), solange die Eltern das nicht abschalten.
Ein Fach lässt sich erst einschalten, wenn es dafür geprüfte Aufgaben gibt.
"""

from __future__ import annotations

import json
import re
from datetime import date, timedelta

from .subjects import MATH, MATH_RULES

WEEKDAY_NAMES = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag"]
MAX_COUNT = 30
VALID_FROM = {"sofort", "morgen", "naechste_woche"}


def _err(msg: str, status: int = 400):
    from .service import MathError
    return MathError(msg, status)


def math_plan() -> list[dict]:
    """Fester Mathe-Plan; nicht änderbar."""
    return [{"count": MATH_RULES["daily_count"], "required": True} for _ in range(4)] + \
        [{"count": MATH_RULES["friday_count"], "required": True, "check": True}]


# ---- 0.1.25: Aufgabenzahl nach Lernstand (nur freiwillige Fächer; Mathe bleibt fest)
AUTO_MIN, AUTO_MAX = 4, 12
AUTO_WINDOW = 28          # Tage Rückblick
AUTO_SPLIT = 14           # „zuletzt“ = letzte 14 Tage, „davor“ = Tag 15 bis 28


def auto_on(m) -> bool:
    return bool(m.settings.get("fach_anzahl_auto", True))


def _rate(rows) -> tuple[int, int]:
    n = len(rows)
    ok = 0
    for r in rows:
        ok += int(r["review"] == "ok") if r["review"] in ("ok", "wrong") else int(bool(r["first_correct"]))
    return n, ok


def auto_count(m, subject: str, day: date | None = None) -> dict:
    """Aufgabenzahl für einen Lerntag aus dem Lernstand der letzten 4 Wochen (ohne den Tag selbst).

    Wer sicher und stabil ist, bekommt wenige Aufgaben zum Wachhalten, wer noch viele Fehler macht, mehr Übung.
    Nur Daten vor dem Tag zählen, damit die Zahl über den Tag gleich bleibt.
    """
    day = day or m.clock.today()
    since = (day - timedelta(days=AUTO_WINDOW)).isoformat()
    split = (day - timedelta(days=AUTO_SPLIT)).isoformat()
    rows = m.db.q("SELECT s.day, t.first_correct, t.review FROM lw_tasks t JOIN lw_sessions s ON s.id=t.session_id "
                  "WHERE s.subject_id=? AND s.day>=? AND s.day<? AND t.done=1", (subject, since, day.isoformat()))
    n, ok = _rate(rows)
    n1, ok1 = _rate([r for r in rows if r["day"] >= split])
    n2, ok2 = _rate([r for r in rows if r["day"] < split])
    from . import katalog
    due = katalog.fh_summary(m, subject).get(subject, {}).get("due", 0)
    rate = ok / n if n else None
    if n < 10:
        count, why = 6, "noch wenig Ergebnisse"
    elif n1 >= 5 and n2 >= 5 and ok1 / n1 >= .85 and ok2 / n2 >= .85:
        count, why = 4, "sitzt sicher und stabil"
    elif rate >= .85:
        count, why = 5, "klappt gut"
    elif rate >= .7:
        count, why = 6, "klappt meistens"
    elif rate >= .55:
        count, why = 8, "noch unsicher"
    else:
        count, why = 10, "viele Fehler, mehr Übung"
    if n1 >= 5 and n2 >= 5 and ok1 / n1 < ok2 / n2 - .15:
        count, why = count + 2, why + ", zuletzt schwächer"
    if due >= 3:
        count, why = count + 1, why + f", {due} Fehlerheft-Aufgaben fällig"
    count = max(AUTO_MIN, min(AUTO_MAX, count))
    return {"count": count, "reason": why, "rate": round(100 * rate) if rate is not None else None, "tasks": n}


def day_count(m, subject: str, day: date | None = None) -> int:
    """Aufgabenzahl, die an dem Tag wirklich kommt (0 = nicht dran)."""
    day = day or m.clock.today()
    if day.weekday() > 4:
        return 0
    planned = plan_for(m, subject, day)[day.weekday()]["count"]
    if subject == MATH:
        # 0.1.26: Mo–Do nach Lernstand (höchstens etwa 30 Minuten), Freitag fest 20
        return m.math_daily_count(day)["count"] if day.weekday() < 4 else planned
    if not planned or not auto_on(m):
        return planned
    return auto_count(m, subject, day)["count"]


def empty_plan() -> list[dict]:
    return [{"count": 0, "required": False} for _ in range(5)]


def has_tasks(m, subject: str) -> bool:
    """Gibt es für das Fach freigegebene Aufgaben (eingeschaltete Themen)?"""
    if subject == MATH:
        return True
    from . import katalog
    return katalog.available_count(m, subject) > 0


def plan_for(m, subject: str, day: date | None = None) -> list[dict]:
    """Lernplan eines Fachs, der am Tag gilt (Montag bis Freitag)."""
    if subject == MATH:
        return math_plan()
    day = day or m.clock.today()
    row = m.db.one("SELECT plan FROM subject_plans WHERE subject_id=? AND valid_from<=? ORDER BY valid_from DESC, id DESC",
                   (subject, day.isoformat()))
    plan = json.loads(row["plan"]) if row else empty_plan()
    # 0.1.24: Nur Mathe ist Pflicht, alle anderen Fächer sind freiwillig (Extra-Sterne); gilt auch für ältere Pläne
    return [{**d, "required": False} for d in plan]


def pending_plans(m) -> list[dict]:
    """Pläne, die erst später gelten (für den Hinweis im Elternbereich)."""
    today = m.clock.today().isoformat()
    return [{"subject": r["subject_id"], "valid_from": r["valid_from"], "plan": json.loads(r["plan"])}
            for r in m.db.q("SELECT * FROM subject_plans WHERE valid_from>? ORDER BY valid_from, id", (today,))]


def _valid_from(m, mode: str) -> date:
    today = m.clock.today()
    if mode == "sofort":
        return today
    if mode == "naechste_woche":
        return today + timedelta(days=7 - today.weekday())
    return today + timedelta(days=1)


def set_plan(m, plans: dict, mode: str, user: str) -> dict:
    """Speichert den Lernplan für Fächer außer Mathe. mode: sofort, morgen, naechste_woche."""
    if mode not in VALID_FROM:
        raise _err("Unbekannter Zeitpunkt.")
    if not isinstance(plans, dict) or not plans:
        raise _err("Kein Plan übergeben.")
    clean: dict[str, list[dict]] = {}
    for sid, days in plans.items():
        if sid == MATH:
            raise _err("Mathe plant Lernorbit selbst (Montag bis Donnerstag nach Lernstand, höchstens etwa 30 Minuten; freitags 20 Aufgaben).")
        m._subject(sid)
        if not isinstance(days, list) or len(days) != 5:
            raise _err("Der Plan braucht genau fünf Wochentage (Montag bis Freitag).")
        out = []
        for d in days:
            try:
                n = int((d or {}).get("count", 0))
            except (TypeError, ValueError):
                raise _err("Aufgabenzahl muss eine ganze Zahl sein.")
            if not 0 <= n <= MAX_COUNT:
                raise _err(f"Aufgabenzahl zwischen 0 und {MAX_COUNT}.")
            out.append({"count": n, "required": False})  # nur Mathe ist Pflicht
        clean[sid] = out
    vf = _valid_from(m, mode).isoformat()
    with m.db.tx():
        for sid, days in clean.items():
            if days == plan_for(m, sid, date.fromisoformat(vf)):
                continue
            # Ein späterer, noch nicht gültiger Plan wird durch den neuen ersetzt
            m.db.x("DELETE FROM subject_plans WHERE subject_id=? AND valid_from>=?", (sid, vf))
            m.db.x("INSERT INTO subject_plans(subject_id,valid_from,plan,created_at,created_by) VALUES(?,?,?,?,?)",
                   (sid, vf, json.dumps(days), m.clock.iso(), user))
            m.audit(user, "lernplan", {"subject": sid, "valid_from": vf, "plan": days})
    return parent_view(m)


def update_subject(m, subject: str, data: dict, user: str) -> dict:
    """Fach ein- oder ausschalten, Erfolgsregel und Farbe ändern."""
    row = m._subject(subject)
    rules = json.loads(row["rules"] or "{}")
    changes: dict = {}
    enabled = bool(row["enabled"])
    if "enabled" in data:
        want = bool(data["enabled"])
        if subject == MATH and not want:
            raise _err("Mathematik bleibt immer eingeschaltet.")
        if want and not enabled and not has_tasks(m, subject):
            raise _err(f"Für {row['name']} ist noch kein Thema freigegeben. Schalte zuerst im Aufgabenkatalog die Themen ein, die schon im Unterricht dran waren.")
        if want != enabled:
            changes["enabled"] = want
            enabled = want
    if subject != MATH:
        if "success_pct" in data:
            try:
                pct = int(data["success_pct"])
            except (TypeError, ValueError):
                raise _err("Erfolgsregel: ganze Prozentzahl.")
            if not 50 <= pct <= 100:
                raise _err("Erfolgsregel zwischen 50 und 100 Prozent.")
            if pct != rules.get("success_pct"):
                rules["success_pct"] = changes["success_pct"] = pct
        if "retry_counts" in data and bool(data["retry_counts"]) != rules.get("retry_counts"):
            rules["retry_counts"] = changes["retry_counts"] = bool(data["retry_counts"])
    elif any(k in data for k in ("success_pct", "retry_counts")):
        raise _err("Die Mathe-Regeln sind fest (Stern ab 12 von 15, freitags ab 16 von 20).")
    color = row["color"]
    if "color" in data and data["color"] != color:
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(data["color"])):
            raise _err("Farbe als #RRGGBB angeben.")
        color = changes["color"] = str(data["color"]).upper()
    if changes:
        with m.db.tx():
            m.db.x("UPDATE subjects SET enabled=?, rules=?, color=? WHERE id=?",
                   (int(enabled), json.dumps(rules), color, subject))
            m.audit(user, "fach", {"subject": subject, **changes})
        m.publish()
    return parent_view(m)


def today_plan(m) -> dict:
    """Was heute in jedem Fach ansteht. Erzeugt nichts."""
    today = m.clock.today()
    info = m.day_info(today)
    wd = today.weekday()
    t = m.today_state()
    items = []
    for s in m.subjects():
        if s["archived"] or not s["in_grade"]:
            continue
        sid = s["id"]
        plan = plan_for(m, sid, today)
        entry = plan[wd] if wd < 5 else {"count": 0, "required": False}
        ready = has_tasks(m, sid)
        item = {"subject": sid, "name": s["name"], "color": s["color"], "icon": s["icon"],
                "enabled": bool(s["enabled"]), "available": ready,
                "count": day_count(m, sid, today) if s["enabled"] and wd < 5 else entry["count"],
                "required": entry["required"]}
        if not s["enabled"]:
            item["status"] = "aus" if ready else "bald"
        elif info["kind"] is None:
            item["status"] = "frei"
        elif sid == MATH:
            item["status"] = _math_status(t)
            item.update(_math_extra(t))
        elif not entry["count"]:
            item["status"] = "nicht_dran"
        else:
            from . import katalog
            item["status"] = katalog.status_for_today(m, sid) or "offen"
        items.append(item)
    planned = [i for i in items if i["enabled"] and i["count"] and i["status"] != "frei"]
    return {"date": today.isoformat(), "weekday": t["weekday"], "free": info["kind"] is None,
            "free_reason": info["reason"], "free_label": info["label"], "kind": info["kind"],
            "items": items, "planned": planned,
            "done": all(i["status"] in ("geschafft", "bearbeitet") for i in planned) if planned else False,
            # Pflicht (nur Mathe) erledigt; die freiwilligen Fächer bringen Extra-Sterne
            "required_done": all(i["status"] in ("geschafft", "bearbeitet") for i in planned if i["required"]) if planned else False,
            "extra_open": [i["name"] for i in planned if not i["required"] and i["status"] not in ("geschafft", "bearbeitet")]}


def _math_extra(t: dict) -> dict:
    """0.1.29: Angaben für die große Mathe-Karte der Startseite (Dauer, Stand, direkter Sprung in die Serie)."""
    if t.get("placement_open") or t.get("placement_required"):
        return {"label": "Einstufung", "minutes": None, "session_id": (t.get("placement_open") or {}).get("id"),
                "done": (t.get("placement_open") or {}).get("done", 0), "total": (t.get("placement_open") or {}).get("total")}
    main = next((x for x in t["sessions"] if x["kind"] == t["kind"]), None)
    dp = t.get("daily_plan") or {}
    return {"label": "Lernzielkontrolle" if t["kind"] == "friday" else "Tagestraining",
            "minutes": dp.get("minutes") if t["kind"] == "daily" else None,
            "session_id": main["id"] if main else None,
            "done": main["done"] if main else 0, "total": main["total"] if main else None}


def _math_status(t: dict) -> str:
    if t.get("placement_open") or t.get("placement_required"):
        return "einstufung"
    main = next((x for x in t["sessions"] if x["kind"] == t["kind"]), None)
    if not main:
        return "offen"
    if main["status"] == "open":
        return "in_arbeit"
    return "geschafft" if (main.get("result") or {}).get("success") else "bearbeitet"


def stars_detail(m, history: int = 30) -> list[dict]:
    """Alle Sternenkonten mit kurzer Historie (für „Meine Sterne“)."""
    out = []
    for s in m.stars_all():
        s["available"] = has_tasks(m, s["subject"])
        s["history"] = [{"day": r["day"] or r["created_at"][:10], "delta": r["delta"], "reason": r["reason"],
                         "note": r["note"]} for r in m.ledger(history, s["subject"])]
        out.append(s)
    return out


def parent_view(m) -> dict:
    from . import katalog
    subs, hidden = [], []
    for s in m.subjects():
        if s["archived"]:
            continue
        if not s["in_grade"]:
            hidden.append(s["name"])
            continue
        subs.append({"id": s["id"], "name": s["name"], "color": s["color"], "icon": s["icon"],
                     "enabled": bool(s["enabled"]), "fixed": s["id"] == MATH, "rules": s["rules"],
                     "available": 1 if s["id"] == MATH else katalog.available_count(m, s["id"]),
                     "has_catalog": s["id"] != MATH and katalog.has_catalog(m, s["id"]), "plan": plan_for(m, s["id"]),
                     "auto": m.math_daily_count() if s["id"] == MATH else auto_count(m, s["id"])})
    return {"subjects": subs, "hidden_by_grade": hidden, "pending": pending_plans(m), "weekdays": WEEKDAY_NAMES,
            "max_count": MAX_COUNT, "auto_count": auto_on(m), "today": today_plan(m), "reviews": len(katalog.pending_reviews(m))}
