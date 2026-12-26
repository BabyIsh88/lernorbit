"""0.1.36: Wochenstreifen, Etappen im Tagestraining und Wunschtag für die Belohnung."""
import json
from datetime import date, datetime, timedelta

import pytest

from conftest import wrong_answer
from mathewelt import rueckblick
from mathewelt.clock import TZ
from mathewelt.service import MathError
from test_abschluss import HK, HP, client  # noqa: F401


def answer_next(mw, sid, correct=True):
    v = mw.session_view(sid)
    cur = v["current"]
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
    return mw.answer(cur["id"], data["sample"] if correct else wrong_answer(data), cur["attempts"] + 1)


def solve_n(mw, sid, n, clock=None, step=60):
    for _ in range(n):
        if clock:
            clock.advance(seconds=step)
        answer_next(mw, sid)


# ------------------------------------------------------------------ Wochenstreifen


def test_week_strip_on_workdays(mw, clock):
    w = rueckblick.week_strip(mw)                       # Montag 9.11., nichts geübt
    assert [d["label"] for d in w["days"]] == ["Mo", "Di", "Mi", "Do", "Fr"]
    assert [d["today"] for d in w["days"]] == [True, False, False, False, False]
    assert w["days"][0]["status"] == "offen" and w["missing"] == 5 and not w["reward_ready"]
    sid = mw.start_today("Mia")["id"]
    solve_n(mw, sid, 15)
    w = rueckblick.week_strip(mw)
    assert w["days"][0]["status"] == "stern" and w["progress"] == 1 and w["missing"] == 4
    clock.set(datetime(2026, 11, 11, 10, 0, tzinfo=TZ))   # Mittwoch: Dienstag ausgefallen
    w = rueckblick.week_strip(mw)
    assert [d["status"] for d in w["days"][:3]] == ["stern", "ausgefallen", "offen"] and w["days"][2]["today"]


def test_week_strip_hidden_on_weekend_and_after_friday_control(mw, clock):
    clock.set(datetime(2026, 11, 14, 10, 0, tzinfo=TZ))   # Samstag
    assert rueckblick.week_strip(mw) is None
    clock.set(datetime(2026, 11, 13, 15, 0, tzinfo=TZ))   # Freitag vor der Kontrolle: Streifen da
    assert rueckblick.week_strip(mw) is not None
    sid = mw.start_today("Mia")["id"]
    solve_n(mw, sid, 20)
    assert rueckblick.week_strip(mw) is None              # danach übernimmt der Wochenrückblick


def test_week_strip_shows_reward_ready(mw):
    for i in range(5):
        mw._add_star(f"test:{i}", 1, "correction", None, "Papa", "Test")
    w = rueckblick.week_strip(mw)
    assert w["reward_ready"] is True


def test_child_lernwelt_contains_strip(client):  # noqa: F811
    r = client.get("/api/child/lernwelt", headers=HK)
    assert r.status_code == 200 and "woche" in r.json()


# ------------------------------------------------------------------ Etappen


def test_etappen_marks_and_pending(mw, clock):
    sid = mw.start_today("Mia")["id"]
    v = mw.session_view(sid)
    assert v["total"] == 15 and v["etappen"]["marks"] == [5, 10] and v["etappen"]["now"] == 1
    assert v["etappen"]["pending"] is None
    solve_n(mw, sid, 5, clock)
    p = mw.session_view(sid)["etappen"]["pending"]
    assert p == {"n": 1, "of": 3, "done": 5, "total": 15, "pause_seconds": 120, "pause_left": None}
    v = mw.etappe(sid, 1)                                  # Weiter
    assert v["etappen"]["pending"] is None and v["etappen"]["now"] == 2
    assert mw.etappe(sid, 1)["etappen"]["pending"] is None  # doppelt angetippt: nichts passiert
    solve_n(mw, sid, 5, clock)
    assert mw.session_view(sid)["etappen"]["pending"]["n"] == 2
    mw.etappe(sid, 2)
    solve_n(mw, sid, 5, clock)
    assert mw.session_view(sid)["status"] == "completed"


def test_etappe_pause_is_not_practice_time(mw, clock):
    sid = mw.start_today("Mia")["id"]
    solve_n(mw, sid, 5, clock, step=60)
    before = mw.session_view(sid)["clock"]["active_seconds"]
    v = mw.etappe(sid, 1, pause=True)
    assert v["etappen"]["pending"]["pause_left"] == 120
    clock.advance(seconds=90)
    v = mw.session_view(sid)
    assert v["etappen"]["pending"]["pause_left"] == 30
    assert v["clock"]["active_seconds"] == before          # die Pause läuft nicht mit
    clock.advance(seconds=40)
    v = mw.etappe(sid, 1)                                  # Weiter nach 130 s
    assert v["etappen"]["pending"] is None
    clock.advance(seconds=50)
    answer_next(mw, sid)
    v = mw.session_view(sid)
    assert v["timing"]["active_seconds"] == 5 * 60 + 50    # 130 s Pause zählen nicht
    assert v["timing"]["pauses"] == 0


def test_etappen_not_after_started_task_and_not_friday(mw, clock):
    sid = mw.start_today("Mia")["id"]
    solve_n(mw, sid, 4)
    answer_next(mw, sid, correct=False)                    # 5. Aufgabe falsch, noch offen
    assert mw.session_view(sid)["etappen"]["pending"] is None
    clock.set(datetime(2026, 11, 13, 15, 0, tzinfo=TZ))
    fid = mw.start_today("Mia")["id"]
    assert "etappen" not in mw.session_view(fid)


def test_etappen_setting(mw):
    mw.update_settings({"etappen": 0}, "Papa")
    sid = mw.start_today("Mia")["id"]
    assert "etappen" not in mw.session_view(sid)
    mw.update_settings({"etappen": 4}, "Papa")
    assert mw.session_view(sid)["etappen"]["marks"] == [4, 8, 11]
    with pytest.raises(MathError):
        mw.update_settings({"etappen": 7}, "Papa")


def test_etappe_endpoint(schultag, client):  # noqa: F811
    sid = client.post("/api/child/start", headers=HK).json()["id"]
    r = client.post(f"/api/child/session/{sid}/etappe", headers=HK, json={"n": 1})
    assert r.status_code == 200 and (r.json().get("etappen") or {}).get("pending") is None   # nichts offen: keine Änderung
    assert client.post(f"/api/child/session/{sid}/etappe", headers=HK, json={}).status_code == 400


# ------------------------------------------------------------------ Wunschtag


def earn_reward(mw):
    for i in range(5):
        mw._add_star(f"test:{i}", 1, "correction", None, "Papa", "Test")
    return mw.stars_summary()["open_rewards"][0]


def test_wish_options_are_next_weekend_days(mw):
    assert mw.wish_options() == ["2026-11-14", "2026-11-15", "2026-11-21", "2026-11-22"]


def test_wish_and_approve(mw, ha, clock):
    r = earn_reward(mw)
    assert r["wish_day"] is None and r["wish_options"][0] == "2026-11-14"
    with pytest.raises(MathError):
        mw.wish_reward(r["id"], date(2026, 11, 16), "Mia")   # Montag
    with pytest.raises(MathError):
        mw.wish_reward(r["id"], date(2026, 12, 19), "Mia")   # zu weit weg
    s = mw.wish_reward(r["id"], date(2026, 11, 15), "Mia")
    assert s["open_rewards"][0]["wish_day"] == "2026-11-15"
    assert [e for e in ha.events if e[0].endswith("belohnung_wunsch")][-1][1]["day"] == "2026-11-15"
    n = len(ha.events)
    mw.wish_reward(r["id"], date(2026, 11, 15), "Mia")    # gleicher Wunsch: kein zweites Ereignis
    assert len(ha.events) == n
    mw.approve_reward(r["id"], date(2026, 11, 15), "Papa")
    with pytest.raises(MathError):
        mw.wish_reward(r["id"], date(2026, 11, 14), "Mia")   # steht schon fest
    assert mw.stars_summary()["open_rewards"][0]["status"] == "approved"


def test_past_wish_is_ignored(mw, clock):
    r = earn_reward(mw)
    mw.wish_reward(r["id"], date(2026, 11, 14), "Mia")
    clock.set(datetime(2026, 11, 16, 15, 0, tzinfo=TZ))
    assert mw.stars_summary()["open_rewards"][0]["wish_day"] is None


def test_wish_endpoint_only_for_child(client):  # noqa: F811
    from mathewelt import app as appmod
    m = appmod.state.mw
    earn_reward(m)
    rid = m.stars_summary()["open_rewards"][0]["id"]
    day = m.wish_options()[0]
    assert client.post(f"/api/child/rewards/{rid}/wish", headers=HP, json={"day": day}).status_code == 403
    r = client.post(f"/api/child/rewards/{rid}/wish", headers=HK, json={"day": day})
    assert r.status_code == 200 and r.json()["open_rewards"][0]["wish_day"] == day
    o = client.get("/api/parent/stars", headers=HP).json()
    assert [x for x in o["rewards"] if x["id"] == rid][0]["wish_day"] == day
