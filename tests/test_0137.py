"""0.1.37: Ziehen und Setzen (Zahlenstrahl, Koordinatensystem, Geodreieck) und Ferien-Fitness."""
import json
import random
from datetime import date, datetime
from fractions import Fraction as F

import pytest

from conftest import solve, wrong_answer
from mathewelt import badges
from mathewelt.clock import TZ
from mathewelt.mathcore import REGISTRY, check, generate
from mathewelt.service import MathError
from test_abschluss import HK, client  # noqa: F401

BOARD = sorted(g for g, i in REGISTRY.items() if i.func.__module__.endswith("gen_board"))


# ------------------------------------------------------------------ Antwortprüfung


def test_numberline_check_exact_and_typical_mistakes():
    spec = {"type": "numberline", "value": "3/4", "min": "0", "step": "1/4", "ticks": 8}
    assert check(spec, {"tick": 3}).correct
    assert check(spec, {"tick": "3", "x": "egal"}).correct          # x ist nur Anzeige
    assert check(spec, {"tick": 4}).code == "off_by_one"
    assert check(spec, {"tick": 5}).code == "wrong"
    r = check({**spec, "value": "3/4", "step": "1/12", "ticks": 24}, {"tick": 16})  # 4/3 statt 3/4
    assert r.code == "frac_flipped"
    neg = {"type": "numberline", "value": "-3/2", "min": "-5", "step": "1/2", "ticks": 20}
    assert check(neg, {"tick": 7}).correct                          # −5 + 7 · 1/2 = −3/2
    assert check(neg, {"tick": 13}).code == "sign"                  # +3/2
    for bad in ({}, {"tick": None}, {"tick": "x"}, {"tick": -1}, {"tick": 99}, {"tick": True}):
        assert check(spec, bad).status == "invalid", bad


def test_points_check():
    spec = {"type": "points", "points": {"A'": [2, -3], "B'": [-1, 4]}}
    assert check(spec, {"points": {"A'": [2, -3], "B'": [-1, 4]}}).correct
    assert check(spec, {"points": {"A'": [-3, 2], "B'": [4, -1]}}).code == "xy_swapped"
    assert check(spec, {"points": {"A'": [-2, 3], "B'": [-1, 4]}}).code == "sign"
    r = check(spec, {"points": {"A'": [2, -3], "B'": [5, 5]}})
    assert r.code == "partly" and "B'" in r.message
    assert check(spec, {"points": {"A'": [2, -3]}}).status == "invalid"          # B' fehlt noch
    assert check(spec, {"points": {}}).status == "invalid"
    assert check(spec, {}).status == "invalid"
    assert check(spec, {"points": {"A'": [0.5, 1], "B'": [-1, 4]}}).status == "invalid"
    assert check(spec, {"points": {"A'": "2|3", "B'": [-1, 4]}}).status == "invalid"
    assert "A'(2|-3)" in check(spec, {"points": {"A'": [2, -3], "B'": [-1, 4]}}).normalized.replace(" ", "")


def test_angle_draw_and_measure_tolerance():
    draw = {"type": "angle", "value": "65", "tol": 1,
            "near": [{"value": 115, "code": "wrong_scale", "hint": "Skala"}]}
    assert check(draw, {"deg": 65}).correct and check(draw, {"deg": 66}).correct
    assert check(draw, {"deg": 64}).note                              # richtig, aber mit dem genauen Wert
    assert not check(draw, {"deg": 67}).correct
    assert check(draw, {"deg": 115}).code == "wrong_scale"
    assert check(draw, {"deg": 0}).status == "invalid" and check(draw, {}).status == "invalid"
    measure = {"type": "number", "value": "235", "form": "integer", "tol": 2,
               "near": [{"value": 125, "code": "reflex_inner", "hint": "andere Seite"}]}
    assert check(measure, {"text": "237"}).correct and check(measure, {"text": "233°"}).correct
    assert not check(measure, {"text": "238"}).correct
    assert check(measure, {"text": "126"}).code == "reflex_inner"


# ------------------------------------------------------------------ Generatoren


def test_board_generators_are_registered_and_supported():
    assert set(BOARD) == {"frac.zahlenstrahl", "rat.zahlenstrahl_setzen", "koord.setzen", "koord.spiegeln_setzen",
                          "koord.verschieben_setzen", "koord.eckpunkt_setzen", "winkel.messen", "winkel.zeichnen"}
    for gid in BOARD:
        assert REGISTRY[gid].supported, (gid, REGISTRY[gid].selftest_error)


@pytest.mark.parametrize("gid", BOARD)
def test_board_tasks_are_consistent(gid):
    rng = random.Random(37)
    for level in (1, 2, 3):
        for _ in range(150):
            t = generate(gid, rng, level)
            b, a = t.board, t.answer
            assert b and b["kind"] in ("numberline", "coord", "angle", "angle_draw")
            assert check(a, t.sample).correct
            assert not check(a, wrong_answer(t.as_dict())).correct
            if b["kind"] == "numberline":
                lo, hi, step = (F(b["min"]), F(b["max"]), F(b["step"]))
                assert lo <= F(a["value"]) <= hi and ((hi - lo) / step).denominator == 1
                assert int((hi - lo) / step) <= 40                     # auf dem Tablet noch treffbar
            if b["kind"] == "coord":
                for x, y in a["points"].values():                     # Lösung liegt im sichtbaren Gitter
                    assert b["min"] <= x <= b["max"] and b["min"] <= y <= b["max"], t.prompt
                for p in b["points"]:
                    assert b["min"] <= p["x"] <= b["max"] and b["min"] <= p["y"] <= b["max"]
                assert sorted(b["place"]) == sorted(a["points"])
            if b["kind"] == "angle":
                assert a["type"] == "number" and 0 < int(a["value"]) < 360 and t.unit == "°"
                assert (int(a["value"]) > 180) == ("überstumpf" in t.prompt)
            if b["kind"] == "angle_draw":
                assert 0 < int(a["value"]) < 180


def test_spiegeln_and_verschieben_compute_images():
    rng = random.Random(5)
    for _ in range(100):
        t = generate("koord.spiegeln_setzen", rng, 3)
        given = {p["label"]: (p["x"], p["y"]) for p in t.board["points"]}
        for k, (x, y) in t.answer["points"].items():
            gx, gy = given[k[0]]
            if "x-Achse" in t.prompt:
                assert (x, y) == (gx, -gy)
            elif "y-Achse" in t.prompt:
                assert (x, y) == (-gx, gy)
            else:
                assert (x, y) == (-gx, -gy)


def test_fraction_numberline_level3_needs_extending():
    rng = random.Random(8)
    seen = False
    for _ in range(100):
        t = generate("frac.zahlenstrahl", rng, 3)
        if any("Erweitern" in s for s in t.steps):
            seen = True
            assert F(t.board["step"]).denominator > F(t.answer["value"]).denominator
    assert seen


# ------------------------------------------------------------------ In der App


def _board_cfg(mw):
    cfg = mw.latest_config()
    for tid, t in cfg["topics"].items():
        t["status"] = "inactive"
        for sid in t["subtopics"]:
            t["subtopics"][sid]["status"] = "inactive"
    for gid in BOARD:
        tid = REGISTRY[gid].topic
        cfg["topics"][tid]["status"] = "active"
        cfg["topics"][tid]["subtopics"][gid]["status"] = "active"
    mw.save_config(cfg, "immediate", "eltern")


def test_board_task_in_daily_training_hides_solution_until_done(mw):
    _board_cfg(mw)
    v = mw.start_today("kind")
    cur = v["current"]
    assert cur["board"] and cur["board_solution"] is None
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
    r = mw.answer(cur["id"], wrong_answer(data), 1)
    assert r["task"]["board_solution"] is None and r["task"]["status"] == "open"
    r = mw.answer(cur["id"], data["sample"], 2)
    assert r["task"]["status"] == "done" and r["task"]["board_solution"]
    assert r["task"]["history"][0]["answer"] == wrong_answer(data)   # Antwort bleibt für die Eltern gespeichert
    v = solve(mw, v["id"])
    assert v["status"] == "completed"


def test_error_overview_reads_board_answers(mw):
    _board_cfg(mw)
    v = mw.start_today("kind")
    for _ in range(6):
        cur = mw.session_view(v["id"])["current"]
        data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (cur["id"],))["data"])
        mw.answer(cur["id"], wrong_answer(data), cur["attempts"] + 1)
        mw.answer(cur["id"], data["sample"], cur["attempts"] + 2)
    givens = [e["given"] for g in mw.error_overview(date(2026, 11, 1), date(2026, 11, 30)) for e in g["examples"]]
    assert givens and all(givens)
    assert any("Punkt bei" in x or "|" in x or x.endswith("°") or x.isdigit() for x in givens)


def test_new_board_types_stay_off_after_update(mw, clock, ha):
    from mathewelt.service import Mathewelt
    mw.update_settings({"child_grade": 7}, "eltern")
    for gid in BOARD:   # Stand vor dem Update: die Typen gab es noch nicht
        mw.db.x("DELETE FROM subtopics WHERE id=?", (gid,))
    for r in mw.db.q("SELECT id, data FROM config_versions"):
        d = json.loads(r["data"])
        for t in d["topics"].values():
            for gid in BOARD:
                t.get("subtopics", {}).pop(gid, None)
        mw.db.x("UPDATE config_versions SET data=? WHERE id=?", (json.dumps(d), r["id"]))
    m2 = Mathewelt(mw.db, clock, ha)
    cfg = m2.latest_config()
    for gid in BOARD:
        assert cfg["topics"][REGISTRY[gid].topic]["subtopics"][gid]["status"] == "inactive", gid


def test_class7_switches_board_types_on_for_new_installs(mw):
    mw.update_settings({"child_grade": 7}, "eltern")
    cfg = mw.latest_config()
    on = {sid for t in cfg["topics"].values() for sid, s in t["subtopics"].items() if s["status"] == "active"}
    assert {"koord.setzen", "winkel.messen", "winkel.zeichnen", "rat.zahlenstrahl_setzen", "frac.zahlenstrahl"} <= on


# ------------------------------------------------------------------ Ferien-Fitness


def _ferien(mw, clock, day=date(2026, 12, 28), reason="Schulferien", source="ha"):
    clock.set(datetime(day.year, day.month, day.day, 10, 0, tzinfo=TZ))
    mw.set_free_day(day, True, reason, "system", source)


def test_ferien_day_detection(mw, clock):
    assert not mw.is_ferien_day(date(2026, 11, 9))                    # normaler Montag
    _ferien(mw, clock)
    assert mw.is_ferien_day(date(2026, 12, 28))
    mw.set_free_day(date(2027, 1, 2), True, "Schulferien", "system", "ha")
    assert not mw.is_ferien_day(date(2027, 1, 2))                     # Samstag: Wochenende bleibt frei
    mw.set_free_day(date(2026, 12, 29), True, "Weihnachtsferien", "Papa", "manual")
    assert mw.is_ferien_day(date(2026, 12, 29))
    mw.set_free_day(date(2026, 12, 30), True, "krank", "Papa", "manual")
    assert not mw.is_ferien_day(date(2026, 12, 30))                   # kranker Tag: keine Übung anbieten
    mw.set_free_day(date(2026, 12, 31), True, "Feiertag", "system", "ha")
    assert not mw.is_ferien_day(date(2026, 12, 31))


def test_ferien_state_only_on_ferien_days_and_when_on(mw, clock):
    assert mw.ferien_state() is None                                  # Schultag
    _ferien(mw, clock)
    f = mw.ferien_state()
    assert f and f["session"] is None and 4 <= f["count"] <= 12 and f["minutes"] == 10
    mw.update_settings({"ferien_fitness": False}, "eltern")
    assert mw.ferien_state() is None
    with pytest.raises(MathError):
        mw.start_ferien("kind")


def test_ferien_start_is_idempotent_and_gives_no_star(mw, clock):
    _ferien(mw, clock)
    a = mw.start_ferien("kind")["session_id"]
    assert mw.start_ferien("kind")["session_id"] == a                 # zweimal öffnen = dieselbe Serie
    v = mw.session_view(a)
    assert v["kind"] == "extra" and v["mode"] == "ferien"
    before = mw.stars_summary()["balance"]
    solve(mw, a)
    assert mw.stars_summary()["balance"] == before
    f = mw.ferien_state()
    assert f["session"]["status"] == "completed" and f["days"] == 1
    assert "ferien_1" in badges.earned_codes(mw)
    assert mw.ha_state()["heute"]["attributes"]["ferien_fitness"] == "geschafft"
    ev = [e for e in mw.ha.events if e[0].endswith("serie_abgeschlossen")]
    assert ev and ev[-1][1]["art"] == "ferien"


def test_ferien_not_on_school_days(mw, clock):
    with pytest.raises(MathError) as e:
        mw.start_ferien("kind")
    assert e.value.status == 409


def test_ferien_length_follows_setting_and_measured_time(mw, clock):
    _ferien(mw, clock)
    n10, _ = mw.ferien_count(clock.today())
    mw.update_settings({"ferien_minuten": 5}, "eltern")
    n5, m5 = mw.ferien_count(clock.today())
    mw.update_settings({"ferien_minuten": 15}, "eltern")
    n15, _ = mw.ferien_count(clock.today())
    assert m5 == 5 and n5 <= n10 <= n15 and n5 >= 4 and n15 <= 12
    with pytest.raises(MathError):
        mw.update_settings({"ferien_minuten": 60}, "eltern")


def test_ferien_takes_due_fehlerheft_items(mw, clock):
    v = mw.start_today("kind")                                        # Montag: alles beim ersten Mal falsch
    solve(mw, v["id"], correct=False)
    assert mw.db.one("SELECT COUNT(*) c FROM review_items WHERE status='open'")["c"] > 0
    _ferien(mw, clock)                                                # Wochen später: alles fällig
    sid = mw.start_ferien("kind")["session_id"]
    rows = mw.db.q("SELECT data FROM tasks WHERE session_id=?", (sid,))
    reviews = sum(1 for r in rows if json.loads(r["data"]).get("review_id"))
    assert 1 <= reviews <= len(rows) // 2


def test_ferien_hidden_from_normal_extras_and_api(client):  # noqa: F811
    r = client.get("/api/child/home", headers=HK)
    assert r.status_code == 200 and "ferien" in r.json()
    assert client.post("/api/child/ferien", headers=HK).status_code == 409   # heute kein Ferientag
    r = client.get("/api/child/lernwelt", headers=HK)
    assert r.status_code == 200 and "ferien" in r.json()


def test_ferien_badges_exist():
    for code in ("ferien_1", "ferien_5", "ferien_10"):
        name, how, icon, color = badges.BADGES[code]
        assert name.startswith("Ferien") and "Ferien" in how
