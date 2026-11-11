"""0.6.8: Probe-Klassenarbeit, Wochenziele, neue Abzeichen, Wochen-Sensor für das Dashboard."""

import json
from datetime import datetime, timedelta

import pytest

from conftest import solve
from mathewelt import badges, goals
from mathewelt.clock import TZ
from mathewelt.service import PROBE_COUNT, MathError


def _answer(mw, task_id, correct):
    data = json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (task_id,))["data"])
    payload = data["sample"] if correct else ({"q": "0", "r": "0"} if data["answer"]["type"] == "remainder"
                                              else {"choice": next(c for c in "<=>" if c != data["sample"].get("choice"))}
                                              if data["answer"]["type"] == "compare"
                                              else {"text": "987654"})
    r = mw.answer(task_id, payload, 1)
    assert r["result"]["status"] != "invalid", (data["prompt"], payload)
    return r


def _topic(mw):
    return mw.probe_topics()[0]["id"]


# ------------------------------------------------------------------ Probe-Klassenarbeit

def test_probe_aufbau(mw):
    sid = mw.start_probe(_topic(mw), "mia")["session_id"]
    v = mw.session_view(sid)
    assert v["mode"] == "probe" and v["total"] == PROBE_COUNT and v["kind"] == "extra"
    levels = [r["level"] for r in mw.db.q("SELECT level FROM tasks WHERE session_id=? ORDER BY pos", (sid,))]
    assert levels == sorted(levels) and set(levels) == {1, 2, 3}       # von leicht nach schwer
    assert {r["topic_id"] for r in mw.db.q("SELECT topic_id FROM tasks WHERE session_id=?", (sid,))} == {_topic(mw)}
    assert mw.start_probe(_topic(mw), "mia")["session_id"] == sid      # nur eine offene Probearbeit


def test_probe_ein_versuch_keine_hilfe_keine_rueckmeldung(mw):
    sid = mw.start_probe(_topic(mw), "mia")["session_id"]
    cur = mw.session_view(sid)["current"]
    with pytest.raises(MathError):
        mw.help(cur["id"])
    with pytest.raises(MathError):
        mw.not_taught(cur["id"])
    _answer(mw, cur["id"], correct=False)
    v = mw.session_view(sid)
    done = [t for t in v["tasks"] if t["status"] == "done"]
    assert len(done) == 1                                               # falsch, aber fertig: nur ein Versuch
    assert done[0]["first_correct"] is None and done[0]["solution"] is None and not done[0]["steps"]


def test_probe_note_und_auswertung(mw):
    sid = mw.start_probe(_topic(mw), "mia")["session_id"]
    for i in range(PROBE_COUNT):
        cur = mw.session_view(sid)["current"]
        _answer(mw, cur["id"], correct=i < 8)
    v = mw.session_view(sid)
    p = v["result"]["probe"]
    assert v["status"] == "completed" and p["correct"] == 8 and p["grade"] == "gut" and not p["timeout"]
    assert sum(b["n"] for b in p["by_subtopic"]) == PROBE_COUNT
    assert mw.stars_summary()["balance"] == 0                           # keine Sterne
    assert mw.db.one("SELECT COUNT(*) c FROM review_items")["c"] == 0   # kein Fehlerheft
    assert {"probe_1", "probe_gut"} <= badges.earned_codes(mw)


def test_probe_zeit_um(mw, clock):
    sid = mw.start_probe(_topic(mw), "mia")["session_id"]
    _answer(mw, mw.session_view(sid)["current"]["id"], correct=True)
    clock.set(clock.now() + timedelta(minutes=21))
    nxt = mw.db.one("SELECT id FROM tasks WHERE session_id=? AND status='open' ORDER BY pos", (sid,))["id"]
    with pytest.raises(MathError):
        mw.answer(nxt, {"text": "1"}, 1)
    v = mw.session_view(sid)
    p = v["result"]["probe"]
    assert v["status"] == "completed" and p["timeout"] and p["answered"] == 1 and p["correct"] == 1


def test_probe_nur_aktive_themen(mw):
    with pytest.raises(MathError):
        mw.start_probe("gibtsnicht", "mia")


# ------------------------------------------------------------------ Wochenziele

def test_wochenziele_grundausstattung(mw):
    g = goals.week_goals(mw)
    codes = [x["code"] for x in g["goals"]]
    assert codes == ["sterne", "blitz"] and g["done"] == 0
    assert g["goals"][0]["target"] == 4                                 # 5 Lerntage, einer darf fehlen


def test_wochenziele_mit_lehrstoff_und_fehlerheft(mw, clock):
    mw.apply_lehrstoff("term.zusammenfassen", "eltern")
    v = mw.start_today("mia")
    solve(mw, v["id"], wrong_first=True)
    clock.set(datetime(2026, 11, 10, 15, tzinfo=TZ))
    solve(mw, mw.start_today("mia")["id"])
    g = {x["code"]: x for x in goals.week_goals(mw)["goals"]}
    assert set(g) == {"sterne", "fehlerheft", "lehrstoff", "blitz"}
    assert g["fehlerheft"]["value"] == 3 and g["fehlerheft"]["done"]    # 3 richtig wiederholt
    assert g["sterne"]["value"] >= 1


# ------------------------------------------------------------------ Abzeichen

def test_neue_abzeichen_haben_texte():
    assert len(badges.BADGES) >= 31
    for code, (name, how, icon, color) in badges.BADGES.items():
        assert name and how and icon and color, code


def test_abzeichen_comeback_und_wochenziel(mw):
    codes = badges.earned_codes(mw)
    assert "comeback" not in codes and "wochenziel_1" not in codes


# ------------------------------------------------------------------ Dashboard-Sensor

def test_wochen_sensor(mw, ha):
    mw.publish()
    state, attrs = ha.set["sensor.mathewelt_woche"]
    assert state == "0" or state == 0
    assert attrs["ziele_gesamt"] == 2 and attrs["ziele"][0].startswith("○")
    assert attrs["probearbeit"] is None
    sid = mw.start_probe(_topic(mw), "mia")["session_id"]
    for _ in range(PROBE_COUNT):
        _answer(mw, mw.session_view(sid)["current"]["id"], correct=True)
    mw.publish()
    assert "sehr gut" in ha.set["sensor.mathewelt_woche"][1]["probearbeit"]
