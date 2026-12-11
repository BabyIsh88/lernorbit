"""Lernorbit 0.1.29: Wochenbericht nur aus der eigenen Woche, laufende Woche immer frisch, Fehler je Aufgabe einmal."""

import json
from datetime import datetime

from conftest import solve, wrong_answer

from mathewelt.clock import TZ
from mathewelt.service import iso_week


def _wrong_first_task(mw, sid, tries=3):
    cur = mw.session_view(sid)["current"]
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
    for n in range(1, tries + 1):
        r = mw.answer(cur["id"], wrong_answer(data), n)
        if r["task"]["status"] == "done":
            break
    return cur


def test_laufende_woche_steht_oben_und_ist_frisch(mw, clock, ha):
    week = iso_week(clock.today())
    assert mw.weekly_reports()[0]["week"] == week          # auch ohne gespeicherten Bericht
    r1 = mw.weekly_report(week)
    assert r1["running"] is True and sum(t["n"] for t in r1["topics"]) == 0
    v = mw.start_today("Mia")
    solve(mw, v["id"])
    r2 = mw.weekly_report(week)                             # ohne Knopf: neue Aufgaben sind sofort drin
    assert sum(t["n"] for t in r2["topics"]) == v["total"]
    assert not [e for e in ha.events if e[0].endswith("wochenbericht")]   # Ansehen meldet nichts an HA


def test_vorwoche_zaehlt_nicht_mit(mw, clock):
    v = mw.start_today("Mia")
    solve(mw, v["id"])
    clock.set(datetime(2026, 11, 16, 16, 0, tzinfo=TZ))   # Montag der Folgewoche
    r = mw.weekly_report(iso_week(clock.today()))
    assert sum(t["n"] for t in r["topics"]) == 0 and r["errors"] == [] and r["strengths"] == []


def test_fehler_zaehlen_je_aufgabe_einmal(mw):
    v = mw.start_today("Mia")
    cur = _wrong_first_task(mw, v["id"], tries=3)
    solve(mw, v["id"])
    week = iso_week(mw.clock.today())
    errs = mw.weekly_report(week)["errors"]
    wrong = mw.db.q("SELECT code FROM attempts WHERE task_id=? AND status IN ('wrong','form')", (cur["id"],))
    assert len(wrong) >= 2                                    # mehrere falsche Versuche …
    assert sum(e["n"] for e in errs) == len({a["code"] for a in wrong})   # … zählen je Fehlerart nur einmal
