import copy
from collections import Counter
from datetime import timedelta

import pytest

from mathewelt.blitz import Blitz
from mathewelt.service import MathError


# ------------------------------------------------------------ Gewicht pro Unterthema

def _only_mult(mw, weights=None):
    cfg = copy.deepcopy(mw.latest_config())
    for tid, t in cfg["topics"].items():
        t["status"] = "active" if tid == "multiplikation" else "inactive"
    for sid, w in (weights or {}).items():
        cfg["topics"]["multiplikation"]["subtopics"][sid]["weight"] = w
    return cfg


def test_subtopic_weight_validated(mw):
    with pytest.raises(MathError):
        mw.validate_config(_only_mult(mw, {"mult.schriftlich": 0}))
    with pytest.raises(MathError):
        mw.validate_config(_only_mult(mw, {"mult.schriftlich": 11}))
    v = mw.validate_config(_only_mult(mw, {"mult.schriftlich": 3}))
    assert v["topics"]["multiplikation"]["subtopics"]["mult.schriftlich"]["weight"] == 3


def test_subtopic_weight_old_config_defaults_to_one(mw):
    cfg = _only_mult(mw)
    for s in cfg["topics"]["multiplikation"]["subtopics"].values():
        s.pop("weight", None)
    v = mw.validate_config(cfg)
    assert all(s["weight"] == 1 for s in v["topics"]["multiplikation"]["subtopics"].values())


def test_subtopic_weight_shifts_daily_plan(mw):
    cfg = mw.validate_config(_only_mult(mw, {"mult.schriftlich": 3}))
    p = mw.plan_for(mw.clock.today(), "daily", cfg)
    sub = p["subtopics"]["multiplikation"]
    assert sum(sub.values()) == 15
    # 6 Unterthemen, Gewichte 3+1+1+1+1+1 = 8 -> schriftlich bekommt 15*3/8 ≈ 5–6
    assert sub["mult.schriftlich"] >= 5
    assert sub["mult.schriftlich"] > max(v for k, v in sub.items() if k != "mult.schriftlich")


def test_weighted_pick_when_fewer_tasks_than_subtopics(mw):
    """Bei 5 Aufgaben für 6 Unterthemen ist Schriftlich (Gewicht 5) fast immer dabei, die anderen wechseln."""
    cfg = mw.validate_config(_only_mult(mw, {"mult.schriftlich": 5}))
    cfg["topics"]["multiplikation"]["count"] = None
    picked = Counter()
    others = set()
    day = mw.clock.today()
    for i in range(40):
        d = day + timedelta(days=i)
        mw.db.set_meta("settings", {**mw.settings, "daily_count": 5})
        sub = mw.plan_for(d, "daily", cfg)["subtopics"]["multiplikation"]
        for k, v in sub.items():
            if v:
                picked[k] += 1
                if k != "mult.schriftlich":
                    others.add(k)
    assert picked["mult.schriftlich"] >= 36
    assert len(others) == 5  # alle anderen kommen auch mal dran


# ------------------------------------------------------------ Blitzrunde

def _right(bz, cur):
    import json
    d = json.loads(bz.db.one("SELECT data FROM blitz_items WHERE id=?", (cur["id"],))["data"])
    return d["sample"]["text"]


def test_blitz_round_counts_and_record(mw):
    bz = Blitz(mw)
    v = bz.start()
    assert v["status"] == "open" and v["seconds"] == 60 and v["current"]
    assert bz.start()["id"] == v["id"]  # laufende Runde wird fortgesetzt
    for _ in range(5):
        cur = bz.view(v["id"])["current"]
        r = bz.answer(cur["id"], _right(bz, cur))
        assert r["result"]["status"] == "correct"
        mw.clock.advance(seconds=2)
    cur = bz.view(v["id"])["current"]
    r = bz.answer(cur["id"], "9999")
    assert r["result"]["status"] == "wrong" and r["result"]["solution"]
    # doppelt abgeschickt zählt nicht doppelt
    assert bz.answer(cur["id"], "9999")["result"] is None
    # ungültige Eingabe zählt nicht
    cur = bz.view(v["id"])["current"]
    assert bz.answer(cur["id"], "abc")["result"]["status"] == "invalid"
    mw.clock.advance(seconds=60)
    done = bz.view(v["id"])
    assert done["status"] == "done" and done["correct"] == 5 and done["wrong"] == 1
    assert done["record"] is True and done["best"]["correct"] == 5
    assert len(done["mistakes"]) == 1


def test_blitz_answers_after_time_are_ignored(mw):
    bz = Blitz(mw)
    v = bz.start()
    cur = v["current"]
    mw.clock.advance(seconds=65)
    r = bz.answer(cur["id"], _right(bz, cur))
    assert r["result"] is None and r["round"]["status"] == "done" and r["round"]["correct"] == 0


def test_blitz_second_round_record_only_when_better(mw):
    bz = Blitz(mw)
    v1 = bz.start()
    for _ in range(3):
        cur = bz.view(v1["id"])["current"]
        bz.answer(cur["id"], _right(bz, cur))
    bz.finish(v1["id"])
    mw.clock.advance(minutes=5)
    v2 = bz.start()
    assert v2["id"] != v1["id"]
    cur = v2["current"]
    bz.answer(cur["id"], _right(bz, cur))
    r2 = bz.finish(v2["id"])
    assert r2["record"] is False and r2["best"]["correct"] == 3


def test_blitz_does_not_touch_stars_or_stats(mw):
    bz = Blitz(mw)
    v = bz.start()
    for _ in range(10):
        cur = bz.view(v["id"])["current"]
        bz.answer(cur["id"], _right(bz, cur))
    bz.finish(v["id"])
    assert mw.star_balance() == 0
    assert mw.db.one("SELECT COUNT(*) n FROM tasks")["n"] == 0
    assert mw.db.one("SELECT COUNT(*) n FROM sessions")["n"] == 0


def test_blitz_settings(mw):
    mw.update_settings({"blitz_seconds": 30, "blitz_levels": "gross"}, "eltern")
    v = Blitz(mw).start()
    assert v["seconds"] == 30
    with pytest.raises(MathError):
        mw.update_settings({"blitz_seconds": 45}, "eltern")
