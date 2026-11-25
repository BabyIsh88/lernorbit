"""Lernwelt-Rahmen: Fächer, Lernplan je Wochentag und der Tagesplan über alle Fächer.

Mathematik hat einen festen Plan (15 Aufgaben Montag bis Donnerstag, 20 am Freitag)
und lässt sich hier weder kürzen noch ausschalten. Für die übrigen Fächer legen die
Eltern fest, an welchen Wochentagen wie viele Aufgaben kommen und ob sie Pflicht sind.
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
            raise _err("Der Mathe-Plan ist fest (15 Aufgaben Montag bis Donnerstag, 20 am Freitag).")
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
        if s["archived"]:
            continue
        sid = s["id"]
        plan = plan_for(m, sid, today)
        entry = plan[wd] if wd < 5 else {"count": 0, "required": False}
        ready = has_tasks(m, sid)
        item = {"subject": sid, "name": s["name"], "color": s["color"], "icon": s["icon"],
                "enabled": bool(s["enabled"]), "available": ready,
                "count": entry["count"], "required": entry["required"]}
        if not s["enabled"]:
            item["status"] = "aus" if ready else "bald"
        elif info["kind"] is None:
            item["status"] = "frei"
        elif sid == MATH:
            item["status"] = _math_status(t)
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
    subs = []
    for s in m.subjects():
        if s["archived"]:
            continue
        subs.append({"id": s["id"], "name": s["name"], "color": s["color"], "icon": s["icon"],
                     "enabled": bool(s["enabled"]), "fixed": s["id"] == MATH, "rules": s["rules"],
                     "available": 1 if s["id"] == MATH else katalog.available_count(m, s["id"]),
                     "has_catalog": s["id"] != MATH and katalog.has_catalog(m, s["id"]), "plan": plan_for(m, s["id"])})
    return {"subjects": subs, "pending": pending_plans(m), "weekdays": WEEKDAY_NAMES,
            "max_count": MAX_COUNT, "today": today_plan(m), "reviews": len(katalog.pending_reviews(m))}
