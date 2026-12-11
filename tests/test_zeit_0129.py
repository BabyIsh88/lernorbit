"""Lernorbit 0.1.29: Übungszeit im Tagestraining (clock) und vorzeitiges Beenden nach 45 Minuten (finish_early)."""

import json
from datetime import datetime

import pytest
from conftest import solve, wrong_answer

from mathewelt.clock import TZ, FixedClock
from mathewelt.service import PAUSE_SECONDS, MathError


def _data(mw, tid):
    return json.loads(mw.db.one("SELECT data FROM tasks WHERE id=?", (tid,))["data"])


def step(mw, sid, seconds=300, correct=True):
    """Uhr vorstellen und die aktuelle Aufgabe beantworten (richtig im 1. Versuch oder 3x falsch)."""
    mw.clock.advance(seconds=seconds)
    cur = mw.session_view(sid)["current"]
    data = _data(mw, cur["id"])
    if correct:
        mw.answer(cur["id"], data["sample"], cur["attempts"] + 1)
    else:
        for _ in range(3):
            r = mw.answer(cur["id"], wrong_answer(data), cur["attempts"] + 1)
            cur = r["task"]
            if cur["status"] == "done":
                break
        assert cur["status"] == "done"


def start_daily(mw):
    v = mw.start_today("Mia")
    assert v["kind"] == "daily" and v["total"] == 15   # feste Zahl (mathe_anzahl_auto aus, siehe conftest)
    return v["id"]


# ------------------------------------------------------------------ clock: wann vorhanden


def test_clock_bei_daily_vorhanden(mw):
    sid = start_daily(mw)
    v = mw.session_view(sid)
    c = v["clock"]
    assert c["active_seconds"] == 0 and c["limit_minutes"] == 45
    assert c["over"] is False and c["can_end"] is False
    assert c["left_minutes"] >= 1


def test_clock_fehlt_freitag(mw, clock):
    clock.set(datetime(2026, 11, 13, 15, 0, tzinfo=TZ))
    v = mw.start_today("Mia")
    assert v["kind"] == "friday"
    assert "clock" not in mw.session_view(v["id"])


def test_clock_fehlt_einstufung(mw):
    mw.db.set_meta("placement_required", True)
    v = mw.start_today("Mia")
    assert v["kind"] == "placement"
    assert "clock" not in mw.session_view(v["id"])


def test_clock_fehlt_nachbearbeitung_und_nach_abschluss(mw):
    sid = start_daily(mw)
    cur = mw.session_view(sid)["current"]
    data = _data(mw, cur["id"])
    for n in (1, 2, 3):
        mw.answer(cur["id"], wrong_answer(data), n)
    v = solve(mw, sid)
    assert v["status"] == "completed" and "clock" not in v
    v = mw.retry_session(sid)
    assert v["status"] == "open" and v["retry_used"]
    assert "clock" not in v
    with pytest.raises(MathError) as e:
        mw.finish_early(sid)
    assert e.value.status == 409


# ------------------------------------------------------------------ clock: Zeit zählen


def test_unter_45_minuten_nicht_over(mw):
    sid = start_daily(mw)
    for _ in range(8):
        step(mw, sid, 300)                       # 8 x 5 Min. = 40 Min.
    c = mw.session_view(sid)["clock"]
    assert c["active_seconds"] == 2400
    assert c["over"] is False and c["can_end"] is False
    with pytest.raises(MathError):
        mw.finish_early(sid)


def test_offene_luecke_zaehlt_mit(mw):
    sid = start_daily(mw)
    for _ in range(8):
        step(mw, sid, 300)
    mw.clock.advance(seconds=300)                # aktuelle Aufgabe läuft seit 5 Min.: 45 Min. erreicht
    c = mw.session_view(sid)["clock"]
    assert c["active_seconds"] == 2700
    assert c["over"] is True and c["can_end"] is True


def test_pause_ueber_600_sekunden_zaehlt_nicht(mw):
    sid = start_daily(mw)
    for _ in range(8):
        step(mw, sid, 300)                       # 40 Min.
    step(mw, sid, PAUSE_SECONDS + 100)           # Antwort nach langer Pause: zählt nicht
    c = mw.session_view(sid)["clock"]
    assert c["active_seconds"] == 2400 and not c["over"]
    mw.clock.advance(seconds=PAUSE_SECONDS + 1)  # offene Lücke ist auch Pause
    c = mw.session_view(sid)["clock"]
    assert c["active_seconds"] == 2400 and not c["over"] and not c["can_end"]
    with pytest.raises(MathError):
        mw.finish_early(sid)


def test_luecke_genau_600_zaehlt(mw):
    sid = start_daily(mw)
    for _ in range(4):
        step(mw, sid, PAUSE_SECONDS)
    c = mw.session_view(sid)["clock"]
    assert c["active_seconds"] == 4 * PAUSE_SECONDS


# ------------------------------------------------------------------ can_end: Bedingungen


def test_can_end_falsch_bei_weniger_als_8(mw):
    sid = start_daily(mw)
    for _ in range(7):
        step(mw, sid, 420)                       # 7 x 7 Min. = 49 Min.
    c = mw.session_view(sid)["clock"]
    assert c["over"] is True and c["can_end"] is False
    with pytest.raises(MathError):
        mw.finish_early(sid)
    step(mw, sid, 60)                            # 8. Aufgabe fertig
    assert mw.session_view(sid)["clock"]["can_end"] is True


def test_can_end_falsch_bei_angefangener_aufgabe(mw):
    sid = start_daily(mw)
    for _ in range(9):
        step(mw, sid, 330)                       # 49,5 Min.
    v = mw.session_view(sid)
    assert v["clock"]["can_end"] is True
    cur = v["current"]
    mw.clock.advance(seconds=30)
    r = mw.answer(cur["id"], wrong_answer(_data(mw, cur["id"])), 1)
    assert r["task"]["status"] == "open" and r["task"]["attempts"] == 1
    c = mw.session_view(sid)["clock"]
    assert c["over"] is True and c["can_end"] is False
    with pytest.raises(MathError):
        mw.finish_early(sid)
    # Aufgabe fertig machen: danach geht es wieder
    mw.answer(cur["id"], _data(mw, cur["id"])["sample"], 2)
    assert mw.session_view(sid)["clock"]["can_end"] is True


def test_finish_early_vorher_409(mw):
    sid = start_daily(mw)
    step(mw, sid, 60)
    with pytest.raises(MathError) as e:
        mw.finish_early(sid)
    assert e.value.status == 409
    assert mw.session_view(sid)["status"] == "open"
    assert mw.session_view(sid)["total"] == 15


def test_finish_early_unbekannte_serie_404(mw):
    with pytest.raises(MathError) as e:
        mw.finish_early(99999)
    assert e.value.status == 404


# ------------------------------------------------------------------ finish_early: Ergebnis


def test_finish_early_alle_richtig_stern(mw):
    sid = start_daily(mw)
    for _ in range(10):
        step(mw, sid, 300)                       # 50 Min.
    assert mw.star_balance() == 0
    v = mw.finish_early(sid)
    assert v["status"] == "completed"
    assert v["total"] == 10 and v["done"] == 10
    res = v["result"]
    assert res["total"] == 10 and res["final_correct"] == 10
    assert res["needed"] == 8                    # ceil(12 * 10 / 15)
    assert res["success"] is True
    assert res["ended_early"] == {"dropped": 5, "minutes": 50}
    assert mw.star_balance() == 1
    assert "clock" not in v
    assert mw.db.one("SELECT COUNT(*) c FROM tasks WHERE session_id=?", (sid,))["c"] == 10
    # gespeichert, nicht nur im Rückgabewert
    stored = json.loads(mw.db.one("SELECT result FROM sessions WHERE id=?", (sid,))["result"])
    assert stored["ended_early"] == {"dropped": 5, "minutes": 50}


def test_finish_early_anteilige_schwelle_kein_stern(mw):
    sid = start_daily(mw)
    for i in range(10):
        step(mw, sid, 300, correct=i >= 3)       # 3 falsch, 7 richtig
    v = mw.finish_early(sid)
    res = v["result"]
    assert v["status"] == "completed" and res["total"] == 10
    assert res["final_correct"] == 7 and res["needed"] == 8
    assert res["success"] is False
    assert mw.star_balance() == 0
    assert res["ended_early"]["dropped"] == 5


def test_finish_early_schwelle_bei_8_erledigten(mw):
    sid = start_daily(mw)
    for _ in range(8):
        step(mw, sid, 360)                       # 48 Min.
    v = mw.finish_early(sid)
    res = v["result"]
    assert res["total"] == 8 and res["needed"] == 7   # ceil(12 * 8 / 15) = ceil(6,4)
    assert res["success"] and res["ended_early"] == {"dropped": 7, "minutes": 48}


def test_finish_early_zweiter_aufruf_fehler(mw):
    sid = start_daily(mw)
    for _ in range(10):
        step(mw, sid, 300)
    mw.finish_early(sid)
    with pytest.raises(MathError):
        mw.finish_early(sid)
    assert mw.star_balance() == 1
    assert mw.db.one("SELECT COUNT(*) c FROM tasks WHERE session_id=?", (sid,))["c"] == 10


def test_finish_early_anderer_tag_fehler(mw):
    sid = start_daily(mw)
    for _ in range(10):
        step(mw, sid, 300)
    mw.clock.set(datetime(2026, 11, 10, 15, 0, tzinfo=TZ))
    with pytest.raises(MathError):
        mw.finish_early(sid)


def test_nachbearbeitung_nach_vorzeitigem_ende(mw):
    sid = start_daily(mw)
    for i in range(10):
        step(mw, sid, 300, correct=i >= 3)
    v = mw.finish_early(sid)
    assert v["can_retry"]
    v = mw.retry_session(sid)
    assert v["status"] == "open" and "clock" not in v
    assert len([t for t in v["tasks"] if t["retry_of"] is not None]) == 3   # nur die bearbeiteten falschen
    v = solve(mw, sid)
    assert v["status"] == "completed" and v["result"]["total"] == 10
    assert v["result"]["final_correct"] == 10 and v["result"]["success"]
    assert mw.star_balance() == 1


# ------------------------------------------------------------------ API


def test_api_finish_early(tmp_path, monkeypatch):
    from fastapi.testclient import TestClient

    from mathewelt import app as appmod
    from mathewelt import auth
    from test_auth_api import H_CHILD, H_OTHER, ID_CHILD, ID_PARENT

    (tmp_path / "options.json").write_text(json.dumps({"parent_users": [ID_PARENT], "child_user": ID_CHILD}))
    monkeypatch.delenv("MATHEWELT_DEV", raising=False)
    monkeypatch.delenv("SUPERVISOR_TOKEN", raising=False)
    monkeypatch.setattr(appmod, "DATA_DIR", tmp_path)
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    with TestClient(appmod.app) as c:
        m = appmod.state.mw
        m.clock = FixedClock(datetime(2026, 11, 9, 15, 0, tzinfo=TZ))
        m.db.set_meta("placement_required", False)
        m.db.set_meta("settings", {"fach_anzahl_auto": False, "mathe_anzahl_auto": False})
        sid = start_daily(m)
        url = f"/api/child/session/{sid}/finish_early"
        g = c.get(f"/api/child/session/{sid}", headers=H_CHILD)
        assert g.status_code == 200 and g.json()["clock"]["can_end"] is False
        assert c.post(url, headers=H_CHILD).status_code == 409
        for _ in range(10):
            step(m, sid, 300)
        assert c.post(url, headers=H_OTHER).status_code == 403
        r = c.post(url, headers=H_CHILD)
        assert r.status_code == 200, r.text
        body = r.json()
        assert body["status"] == "completed" and body["total"] == 10
        assert body["result"]["ended_early"] == {"dropped": 5, "minutes": 50}
        assert body["result"]["success"] is True
        assert c.post(url, headers=H_CHILD).status_code == 409
        assert c.post("/api/child/session/99999/finish_early", headers=H_CHILD).status_code == 404
