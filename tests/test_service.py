"""Wochenrhythmus, Serien, Sterne, Belohnungen, Themenverwaltung."""

import json
from datetime import date, datetime, timedelta

import pytest

from conftest import solve, wrong_answer
from mathewelt.clock import TZ
from mathewelt.db import Database
from mathewelt.service import MathError, Mathewelt, grade_for


def at(clock, y, m, d, h=15):
    clock.set(datetime(y, m, d, h, 0, tzinfo=TZ))


# ------------------------------------------------------------------ Rhythmus

def test_weekday_kinds(mw, clock):
    assert mw.day_info(date(2026, 11, 9))["kind"] == "daily"     # Mo
    assert mw.day_info(date(2026, 11, 12))["kind"] == "daily"    # Do
    assert mw.day_info(date(2026, 11, 13))["kind"] == "friday"   # Fr
    assert mw.day_info(date(2026, 11, 14))["kind"] is None       # Sa
    assert mw.day_info(date(2026, 11, 15))["kind"] is None       # So


def test_daily_has_15_default_5_5_5(mw):
    v = mw.start_today("mia")
    assert v["kind"] == "daily" and v["total"] == 15
    assert v["plan"]["topics"] == {"multiplikation": 5, "division": 5, "brueche": 5}


def test_friday_has_20(mw, clock):
    at(clock, 2026, 11, 13)
    v = mw.start_today("mia")
    assert v["kind"] == "friday" and v["total"] == 20


def test_weekend_is_free(mw, clock):
    at(clock, 2026, 11, 14)
    with pytest.raises(MathError):
        mw.start_today("mia")
    assert mw.today_state()["kind"] is None


def test_opening_twice_gives_same_session(mw):
    a = mw.start_today("mia")
    b = mw.start_today("mia")
    assert a["id"] == b["id"]
    assert mw.db.one("SELECT COUNT(*) c FROM sessions")["c"] == 1


def test_resume_after_restart(tmp_path, clock, ha):
    db = Database(tmp_path / "x.sqlite")
    m = Mathewelt(db, clock, ha)
    m.db.set_meta("placement_required", False)
    v = m.start_today("mia")
    t = v["current"]
    sample = json.loads(m.db.one("SELECT data FROM tasks WHERE id=?", (t["id"],))["data"])["sample"]
    m.answer(t["id"], sample, 1)
    db.close()
    m2 = Mathewelt(Database(tmp_path / "x.sqlite"), clock, ha)  # "Neustart"
    v2 = m2.start_today("mia")
    assert v2["id"] == v["id"] and v2["done"] == 1


def test_session_expires_next_day(mw, clock):
    v = mw.start_today("mia")
    at(clock, 2026, 11, 10)
    st = mw.today_state()
    assert mw.db.one("SELECT status FROM sessions WHERE id=?", (v["id"],))["status"] == "expired"
    assert st["sessions"] == []


def test_holiday_from_ha_is_free(mw, ha):
    mw.update_settings({"holiday_entities": ["binary_sensor.schulferien"], "workday_entity": "binary_sensor.workday_sensor"}, "test")
    ha.states["binary_sensor.schulferien"] = {"state": "on"}
    ha.states["binary_sensor.workday_sensor"] = {"state": "on"}
    mw.sync_holidays()
    assert mw.today_state()["kind"] is None
    ha.states["binary_sensor.schulferien"] = {"state": "off"}
    mw.sync_holidays()
    assert mw.today_state()["kind"] == "daily"


def test_holiday_kept_when_ha_unavailable(mw, ha):
    mw.update_settings({"holiday_entities": ["binary_sensor.schulferien"]}, "test")
    ha.states["binary_sensor.schulferien"] = {"state": "on"}
    mw.sync_holidays()
    ha.states.clear()
    mw.sync_holidays()
    assert mw.today_state()["kind"] is None


# ------------------------------------------------------------------ Aufgaben

def test_no_solution_before_first_attempt(mw):
    v = mw.start_today("mia")
    t = v["current"]
    assert t["solution"] is None and t["steps"] == []
    h = mw.help(t["id"])
    assert h["kind"] == "hint" and h["task"]["solution"] is None
    h = mw.help(t["id"])
    h = mw.help(t["id"])
    assert h["kind"] == "no_more" and h["task"]["steps"] == []


def test_hint_then_steps_then_third_try(mw):
    import random as _r
    from mathewelt.mathcore import generate as _gen
    v = mw.start_today("mia")
    t = v["current"]
    # feste Aufgabe mit mehrschrittigem Rechenweg, damit der Test nicht vom Zufall abhängt
    mw.db.x("UPDATE tasks SET data=? WHERE id=?", (json.dumps(_gen("frac.addieren", _r.Random(3), 2).as_dict()), t["id"]))
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (t["id"],))["data"])
    bad = wrong_answer(data)
    r1 = mw.answer(t["id"], bad, 1)
    assert not r1["result"]["correct"] and r1["task"]["hints"] and r1["task"]["steps"] == []
    r2 = mw.answer(t["id"], bad, 2)
    assert r2["task"]["steps"] and r2["task"]["status"] == "open"
    # Vor dem letzten Versuch: kein Ergebnis, letzter Schritt fehlt
    assert r2["task"]["solution"] is None and r2["task"]["result_hidden"]
    st = r2["task"]["steps"]
    assert len(st) < len(data["steps"]) and st == data["steps"][:len(st)]
    r3 = mw.answer(t["id"], data["sample"], 3)
    assert r3["task"]["status"] == "done"
    assert r3["task"]["solution"] and r3["task"]["steps"] == data["steps"] and not r3["task"]["result_hidden"]
    row = mw.db.one("SELECT * FROM tasks WHERE id=?", (t["id"],))
    assert row["first_correct"] == 0 and row["final_correct"] == 1


def test_double_submit_is_ignored(mw):
    v = mw.start_today("mia")
    t = v["current"]
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (t["id"],))["data"])
    bad = wrong_answer(data)
    mw.answer(t["id"], bad, 1)
    r = mw.answer(t["id"], bad, 1)  # gleicher Versuch noch einmal
    assert r["duplicate"]
    assert mw.db.one("SELECT COUNT(*) c FROM attempts WHERE task_id=?", (t["id"],))["c"] == 1


def test_invalid_input_not_counted(mw):
    v = mw.start_today("mia")
    t = v["current"]
    r = mw.answer(t["id"], {"text": "hallo", "q": "x", "choice": "?"}, 1)
    assert r["result"]["status"] == "invalid"
    assert mw.db.one("SELECT attempts FROM tasks WHERE id=?", (t["id"],))["attempts"] == 0


def test_order_enforced(mw):
    v = mw.start_today("mia")
    second = v["tasks"][1]
    with pytest.raises(MathError):
        mw.answer(second["id"], {"text": "1"}, 1)


# ------------------------------------------------------------------ Sterne

def test_successful_day_gives_exactly_one_star(mw, ha):
    v = mw.start_today("mia")
    v = solve(mw, v["id"])
    assert v["status"] == "completed" and v["result"]["success"]
    assert mw.star_balance() == 1
    # nochmal öffnen und "speichern" ändert nichts
    mw.start_today("mia")
    s = mw.db.one("SELECT * FROM sessions WHERE id=?", (v["id"],))
    mw._finish_session(s["id"])
    assert mw.star_balance() == 1
    assert ha.set["sensor.mathewelt_sterne"][0] == 1


def test_day_with_too_many_errors_no_star_then_retry(mw):
    v = mw.start_today("mia")
    # 4 Aufgaben komplett falsch, Rest richtig -> 11 richtig, kein Stern
    for i in range(15):
        cur = mw.session_view(v["id"])["current"]
        data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
        if i < 4:
            for n in (1, 2, 3):
                mw.answer(cur["id"], wrong_answer(data), n)
        else:
            mw.answer(cur["id"], data["sample"], 1)
    v = mw.session_view(v["id"])
    assert v["status"] == "completed" and not v["result"]["success"] and mw.star_balance() == 0
    assert v["can_retry"]
    v = mw.retry_session(v["id"])
    assert v["status"] == "open" and v["current"]["retry_of"] is not None
    v = solve(mw, v["id"])
    assert v["result"]["success"] and v["result"]["first_correct"] == 11
    assert mw.star_balance() == 1
    with pytest.raises(MathError):
        mw.retry_session(v["id"])


def test_friday_grade_and_star(mw, clock):
    at(clock, 2026, 11, 13)
    v = mw.start_today("mia")
    for i in range(20):
        cur = mw.session_view(v["id"])["current"]
        data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
        if i < 5:
            mw.answer(cur["id"], wrong_answer(data), 1)
            mw.answer(cur["id"], data["sample"], 2)  # nach Hinweis richtig
        else:
            mw.answer(cur["id"], data["sample"], 1)
    v = mw.session_view(v["id"])
    assert v["result"]["first_correct"] == 15 and v["result"]["grade"] == "befriedigend"
    assert v["result"]["final_correct"] == 20 and mw.star_balance() == 1
    assert mw.weekly_report("2026-W46") is not None


@pytest.mark.parametrize("n,grade", [(20, "sehr gut"), (19, "sehr gut"), (18, "gut"), (16, "gut"), (15, "befriedigend"),
                                     (13, "befriedigend"), (12, "ausreichend"), (10, "ausreichend"), (9, "mangelhaft"),
                                     (6, "mangelhaft"), (5, "ungenügend"), (0, "ungenügend")])
def test_grades(n, grade):
    assert grade_for(n, 20) == grade


def test_five_stars_create_reward_and_redeem(mw, clock, ha):
    for day in (9, 10, 11, 12, 13):
        at(clock, 2026, 11, day)
        solve(mw, mw.start_today("mia")["id"])
    s = mw.stars_summary()
    assert s["balance"] == 5 and len(s["open_rewards"]) == 1 and s["progress"] == 0
    assert any(e[0] == "mathewelt_belohnung_verdient" for e in ha.events)
    rid = s["open_rewards"][0]["id"]
    with pytest.raises(MathError):
        mw.redeem_reward(rid, "eltern")  # erst genehmigen
    with pytest.raises(MathError):
        mw.approve_reward(rid, date(2026, 11, 16), "eltern")  # Montag
    mw.approve_reward(rid, date(2026, 11, 14), "eltern")
    mw.redeem_reward(rid, "eltern")
    assert mw.star_balance() == 0
    with pytest.raises(MathError):
        mw.redeem_reward(rid, "eltern")
    assert mw.star_balance() == 0


def test_stars_not_reset_on_monday(mw, clock):
    for day in (9, 10):
        at(clock, 2026, 11, day)
        solve(mw, mw.start_today("mia")["id"])
    at(clock, 2026, 11, 16)
    assert mw.star_balance() == 2


def test_extra_stars_remain_after_redeem(mw, clock):
    mw.correct_stars(7, "Nachtrag aus Papierübungen", "eltern")
    s = mw.stars_summary()
    assert len(s["open_rewards"]) == 1 and s["progress"] == 2 and "noch 3" in s["text"]
    rid = s["open_rewards"][0]["id"]
    mw.approve_reward(rid, date(2026, 11, 15), "eltern")
    mw.redeem_reward(rid, "eltern")
    assert mw.star_balance() == 2


def test_star_correction_needs_reason(mw):
    with pytest.raises(MathError):
        mw.correct_stars(1, "", "eltern")
    with pytest.raises(MathError):
        mw.correct_stars(-1, "Fehlbuchung", "eltern")  # würde negativ


def test_no_star_for_extra(mw):
    r = mw.release_extra(5, None, "eltern")
    solve(mw, r["session_id"])
    assert mw.star_balance() == 0


# ------------------------------------------------------------------ Themen

def _cfg_with(mw, weights=None, status=None):
    cfg = mw.latest_config()
    for tid, t in cfg["topics"].items():
        if weights and tid in weights:
            t["weight"] = weights[tid]
        if status and tid in status:
            t["status"] = status[tid]
    return cfg


def test_weights_50_30_20(mw):
    mw.save_config(_cfg_with(mw, {"brueche": 50, "division": 30, "multiplikation": 20}), "immediate", "eltern")
    v = mw.start_today("mia")
    assert v["plan"]["topics"] == {"brueche": 8, "division": 4, "multiplikation": 3}


def test_change_next_week_does_not_affect_today(mw, clock):
    r = mw.save_config(_cfg_with(mw, status={"multiplikation": "inactive"}), "next_week", "eltern")
    assert r["effective_from"] == "2026-11-16"
    v = mw.start_today("mia")
    assert "multiplikation" in v["plan"]["topics"]
    at(clock, 2026, 11, 16)
    v = mw.start_today("mia")
    assert "multiplikation" not in v["plan"]["topics"] and v["total"] == 15


def test_change_next_learning_day_skips_weekend(mw, clock):
    at(clock, 2026, 11, 13)  # Freitag
    r = mw.save_config(_cfg_with(mw), "next_day", "eltern")
    assert r["effective_from"] == "2026-11-16"


def test_immediate_change_regenerates_only_unstarted(mw):
    v = mw.start_today("mia")
    first = v["current"]
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (first["id"],))["data"])
    mw.answer(first["id"], data["sample"], 1)
    r = mw.save_config(_cfg_with(mw, status={"multiplikation": "inactive", "division": "inactive"}), "immediate", "eltern")
    assert r["regenerated"] == 14
    rows = mw.db.q("SELECT topic_id, attempts FROM tasks WHERE session_id=? ORDER BY pos", (v["id"],))
    assert all(r["topic_id"] == "brueche" for r in rows if r["attempts"] == 0)
    assert mw.db.one("SELECT data FROM tasks WHERE id=?", (first["id"],))["data"] == json.dumps(data, ensure_ascii=False)


def test_started_friday_test_unaffected(mw, clock):
    at(clock, 2026, 11, 13)
    v = mw.start_today("mia")
    before = [r["data"] for r in mw.db.q("SELECT data FROM tasks WHERE session_id=?", (v["id"],))]
    mw.save_config(_cfg_with(mw, status={"brueche": "inactive"}), "immediate", "eltern")
    after = [r["data"] for r in mw.db.q("SELECT data FROM tasks WHERE session_id=?", (v["id"],))]
    assert before == after


def test_disabled_topic_never_reappears(mw, clock):
    mw.save_config(_cfg_with(mw, status={"division": "inactive"}), "immediate", "eltern")
    m2 = Mathewelt(mw.db, clock, None)  # Neustart / Update
    assert m2.latest_config()["topics"]["division"]["status"] == "inactive"
    v = m2.start_today("mia")
    assert "division" not in v["plan"]["topics"]


def test_custom_topic_without_generator_not_supported(mw):
    tid = mw.create_topic("Prozentrechnung", "Prozente", 7, "eltern")["id"]
    cat = {t["id"]: t for t in mw.topic_catalog()}
    assert cat[tid]["supported"] is False and cat[tid]["status"] == "inactive"
    sid = mw.create_subtopic(tid, "Grundwert", None, "", "eltern")["id"]
    cfg = mw.latest_config()
    cfg["topics"][tid]["status"] = "active"
    cfg["topics"][tid]["subtopics"][sid]["status"] = "active"
    mw.save_config(cfg, "immediate", "eltern")
    v = mw.start_today("mia")
    assert tid not in v["plan"]["topics"]  # ohne geprüften Generator nie in automatischen Übungen


def test_custom_topic_with_existing_generator(mw):
    tid = mw.create_topic("Wiederholung Brüche", "", 7, "eltern")["id"]
    sid = mw.create_subtopic(tid, "Kürzen üben", "frac.kuerzen", "", "eltern")["id"]
    cfg = mw.latest_config()
    for t in cfg["topics"]:
        cfg["topics"][t]["status"] = "inactive"
    cfg["topics"][tid]["status"] = "active"
    cfg["topics"][tid]["subtopics"][sid]["status"] = "active"
    mw.save_config(cfg, "immediate", "eltern")
    v = mw.start_today("mia")
    assert v["plan"]["topics"] == {tid: 15}


def test_day_plan_overrides(mw):
    mw.set_day_plan(date(2026, 11, 9), {"counts": {"brueche": 15}}, "eltern")
    v = mw.start_today("mia")
    assert v["plan"]["topics"] == {"brueche": 15}


def test_friday_uses_practiced_topics(mw, clock):
    mw.save_config(_cfg_with(mw, status={"multiplikation": "inactive"}), "immediate", "eltern")
    solve(mw, mw.start_today("mia")["id"])
    mw.save_config(_cfg_with(mw, status={"multiplikation": "active"}), "immediate", "eltern")
    at(clock, 2026, 11, 13)
    v = mw.start_today("mia")
    assert set(v["plan"]["topics"]) == {"division", "brueche"} and v["total"] == 20


def test_difficulty_manual_overrides_auto(mw):
    cfg = mw.latest_config()
    cfg["topics"]["brueche"]["difficulty"] = "3"
    mw.save_config(cfg, "immediate", "eltern")
    v = mw.start_today("mia")
    assert all(t["level"] == 3 for t in v["tasks"] if t["topic_id"] == "brueche")


def test_placement_first_then_daily(mw):
    mw.db.set_meta("placement_required", True)
    v = mw.start_today("mia")
    assert v["kind"] == "placement" and v["total"] == 12
    v = solve(mw, v["id"])
    assert v["status"] == "completed" and mw.star_balance() == 0
    assert mw.skill_level("frac.addieren") == 3
    v2 = mw.start_today("mia")
    assert v2["kind"] == "daily"


def test_adaptive_level_up(mw, clock):
    for day in (9, 10, 11, 12, 16, 17, 18, 19):
        at(clock, 2026, 11, day)
        solve(mw, mw.start_today("mia")["id"])
    assert any(mw.skill_level(s["id"]) == 3 for s in mw.db.q("SELECT id FROM subtopics"))


def test_adaptive_level_down(mw, clock):
    for day in (9, 10, 11, 12, 16, 17, 18, 19):
        at(clock, 2026, 11, day)
        solve(mw, mw.start_today("mia")["id"], correct=False)
    assert any(mw.skill_level(s["id"]) == 1 for s in mw.db.q("SELECT id FROM subtopics"))


def test_no_identical_tasks_in_week(mw, clock):
    sigs = []
    for day in (9, 10, 11, 12):
        at(clock, 2026, 11, day)
        solve(mw, mw.start_today("mia")["id"])
    sigs = [r["signature"] for r in mw.db.q("SELECT signature FROM tasks")]
    assert len(sigs) == len(set(sigs))


def test_weekly_report_contents(mw, clock):
    for day in (9, 10, 11, 12, 13):
        at(clock, 2026, 11, day)
        solve(mw, mw.start_today("mia")["id"], wrong_first=(day == 10))
    rep = mw.weekly_report("2026-W46")
    assert rep["friday"]["result"]["grade"] == "sehr gut"
    assert rep["topics"] and sum(rep["suggestion"].values()) == 100
    assert rep["errors"]


def test_backup_roundtrip(mw, tmp_path, clock):
    from mathewelt.db import validate_backup_file
    solve(mw, mw.start_today("mia")["id"])
    p = mw.db.nightly_backup(tmp_path / "bk", clock.today())
    assert validate_backup_file(p)
    m2 = Mathewelt(Database(p), clock, None)
    assert m2.star_balance() == 1


def test_no_holiday_sensors_by_default(mw, ha):
    assert mw.settings["holiday_entities"] == [] and mw.settings["workday_entity"] == ""
    mw.sync_holidays()
    assert mw.today_state()["kind"] == "daily"


def test_reward_name_setting(mw):
    assert mw.settings["reward_name"] == "Belohnungstag"
    assert mw.update_settings({"reward_name": "  Kinotag "}, "test")["reward_name"] == "Kinotag"
    assert mw.update_settings({"reward_name": ""}, "test")["reward_name"] == "Belohnungstag"


def test_placement_summary_for_parents(mw):
    mw.db.set_meta("placement_required", True)
    v = mw.start_today("kind")
    assert v["kind"] == "placement"
    solve(mw, v["id"])
    s = mw.session_view(v["id"], reveal=True)
    rows = s["result"]["placement"]
    assert sum(r["total"] for r in rows) == 12
    assert all(r["correct"] == r["total"] and r["level"] == 3 and r["level_name"] == "schwer" for r in rows)
    assert all(t["history"] for t in s["tasks"])


def test_task_and_session_durations(mw, clock):
    import json
    from datetime import timedelta
    v = mw.start_today("mia")
    for i in range(v["total"]):
        cur = mw.session_view(v["id"])["current"]
        clock.set(clock.now() + timedelta(seconds=(25 * 60 if i == 3 else 40)))  # vor Aufgabe 4 eine Pause
        sample = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])["sample"]
        mw.answer(cur["id"], sample, cur["attempts"] + 1)
    s = mw.session_view(v["id"], reveal=True)
    times = [t["time"] for t in s["tasks"]]
    assert times[0] == {"seconds": 40, "pause": False}
    assert times[3] == {"seconds": 0, "pause": True}
    assert s["timing"]["active_seconds"] == 40 * (v["total"] - 1)
    assert s["timing"]["pauses"] == 1
    assert s["timing"]["elapsed_seconds"] == 40 * (v["total"] - 1) + 25 * 60
    assert s["tasks"][0]["history"][0]["created_at"]


def test_second_placement_same_day_is_new(mw):
    mw.db.set_meta("placement_required", True)
    first = mw.start_today("mia")
    solve(mw, first["id"])
    assert mw.session_view(first["id"])["status"] == "completed"
    mw.require_placement("eltern")
    second = mw.start_today("mia")
    assert second["id"] != first["id"]
    assert second["kind"] == "placement" and second["status"] == "open" and second["done"] == 0
    assert mw.today_state()["placement_open"]["id"] == second["id"]
    solve(mw, second["id"])
    assert mw.session_view(second["id"])["status"] == "completed"
    assert mw.start_today("mia")["kind"] != "placement"


def _answer_n(mw, sid, n):
    import json as _json
    for _ in range(n):
        cur = mw.session_view(sid)["current"]
        row = _json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
        mw.answer(cur["id"], row["sample"], cur["attempts"] + 1)


def test_started_series_can_be_finished_shortly_after_midnight(mw, clock):
    clock.set(datetime(2026, 11, 12, 23, 50, tzinfo=TZ))  # Donnerstag
    sid = mw.start_today("mia")["id"]
    _answer_n(mw, sid, 14)
    clock.set(datetime(2026, 11, 13, 0, 20, tzinfo=TZ))  # Freitag kurz nach Mitternacht
    st = mw.today_state()
    assert st["carry"]["id"] == sid
    assert mw.start_today("mia")["id"] == sid
    _answer_n(mw, sid, 1)
    v = mw.session_view(sid)
    assert v["status"] == "completed" and mw.star_balance() == 1
    assert mw.db.one("SELECT day FROM sessions WHERE id=?", (sid,))["day"] == "2026-11-12"
    # danach gibt es die Freitagskontrolle ganz normal
    assert mw.start_today("mia")["kind"] == "friday"


def test_unstarted_or_late_series_still_expires(mw, clock):
    clock.set(datetime(2026, 11, 12, 23, 50, tzinfo=TZ))
    sid = mw.start_today("mia")["id"]
    _answer_n(mw, sid, 3)
    clock.set(datetime(2026, 11, 13, 1, 5, tzinfo=TZ))  # nach der Kulanzzeit
    assert mw.today_state()["carry"] is None
    assert mw.db.one("SELECT status FROM sessions WHERE id=?", (sid,))["status"] == "expired"
