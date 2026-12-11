"""Lernorbit 0.1.26: Mathe Mo–Do nach Lernstand (höchstens etwa 30 Minuten), Reihenfolge nach Thema und Stärke."""

from datetime import datetime, timedelta

from conftest import solve


def auto(mw, on=True):
    mw.update_settings({"mathe_anzahl_auto": on}, "Papa")


def history(mw, day, right, wrong, seconds=60, kind="daily", sub="mult.einmaleins"):
    """Eine abgeschlossene Serie mit Ergebnissen und Antwortzeiten."""
    seq = mw.db.one("SELECT COUNT(*) c FROM sessions WHERE day=? AND kind=?", (day.isoformat(), kind))["c"] + 10
    start = datetime(day.year, day.month, day.day, 15, 0)
    cur = mw.db.x("INSERT INTO sessions(day,kind,seq,status,config,created_at) VALUES(?,?,?,'completed','{}',?)",
                  (day.isoformat(), kind, seq, start.isoformat()))
    tid = mw.db.one("SELECT topic_id FROM subtopics WHERE id=?", (sub,))["topic_id"]
    for i in range(right + wrong):
        t = mw.db.x("INSERT INTO tasks(session_id,pos,topic_id,subtopic_id,generator,level,data,signature,status,attempts,first_correct) "
                    "VALUES(?,?,?,?,?,2,'{}',?,'done',1,?)", (cur.lastrowid, i, tid, sub, sub, f"h{cur.lastrowid}-{i}", int(i < right)))
        at = start + timedelta(seconds=seconds * (i + 1))
        mw.db.x("INSERT INTO attempts(task_id,n,answer,status,created_at) VALUES(?,1,'x','ok',?)", (t.lastrowid, at.isoformat()))


def test_ohne_daten_35_minuten(mw):
    auto(mw)
    d = mw.math_daily_count()
    assert d["auto"] and d["seconds"] == 100 and d["count"] == 21 and d["minutes"] == 35


def test_aus_feste_15(mw):
    auto(mw, False)
    assert mw.math_daily_count()["count"] == 15


def test_sicher_und_stabil_mindestens_30_minuten(mw):
    auto(mw)
    today = mw.clock.today()
    history(mw, today - timedelta(days=3), 20, 0)
    history(mw, today - timedelta(days=20), 19, 1)
    d = mw.math_daily_count()
    assert d["seconds"] == 60 and d["count"] == 15 and d["minutes"] == 15   # sicher und schnell: unter 30 Min. erlaubt
    assert "kürzer als 30 Minuten" in d["reason"]


def test_gut_und_schnell_hoechstens_20(mw):
    auto(mw)
    history(mw, mw.clock.today() - timedelta(days=2), 22, 3, seconds=45)
    d = mw.math_daily_count()
    assert d["count"] == 20 and d["minutes"] == 15


def test_sicher_aber_langsam_bleibt_im_zeitrahmen(mw):
    auto(mw)
    today = mw.clock.today()
    history(mw, today - timedelta(days=3), 20, 0, seconds=150)
    history(mw, today - timedelta(days=20), 20, 0, seconds=150)
    d = mw.math_daily_count()
    assert d["count"] == 12 and d["minutes"] == 30                   # nicht schnell: 30 Min. bleiben


def test_viele_fehler_bis_45_minuten(mw):
    auto(mw)
    history(mw, mw.clock.today() - timedelta(days=2), 8, 16, seconds=120)
    d = mw.math_daily_count()
    assert d["target"] == 45 and d["count"] == 22 and 30 <= d["minutes"] <= 45


def test_langsam_nie_ueber_45_minuten(mw):
    auto(mw)
    history(mw, mw.clock.today() - timedelta(days=2), 8, 16, seconds=180)
    d = mw.math_daily_count()
    assert d["count"] == 15 and d["minutes"] == 45


def test_zeitfenster_immer_30_bis_45(mw):
    auto(mw)
    for sec in (40, 70, 100, 150, 200):
        mw.db.x("DELETE FROM attempts"); mw.db.x("DELETE FROM tasks"); mw.db.x("DELETE FROM sessions")
        history(mw, mw.clock.today() - timedelta(days=2), 15, 10, seconds=sec)
        d = mw.math_daily_count()
        assert 30 <= d["count"] * sec / 60 <= 45 or d["count"] in (8, 40), (sec, d)


def test_mindestens_acht_hoechstens_vierzig(mw):
    auto(mw)
    history(mw, mw.clock.today() - timedelta(days=2), 20, 5, seconds=299)
    assert mw.math_daily_count()["count"] == 8
    mw.db.x("DELETE FROM attempts"); mw.db.x("DELETE FROM tasks"); mw.db.x("DELETE FROM sessions")
    history(mw, mw.clock.today() - timedelta(days=2), 5, 20, seconds=30)
    assert mw.math_daily_count()["count"] == 40
    history(mw, mw.clock.today() - timedelta(days=3), 20, 5, seconds=3600)
    assert mw.math_daily_count()["seconds"] <= 300                  # Pausen zählen höchstens 5 Min.


def test_heute_zaehlt_nicht(mw):
    auto(mw)
    before = mw.math_daily_count()["count"]
    history(mw, mw.clock.today(), 0, 30, seconds=60)
    assert mw.math_daily_count()["count"] == before


def test_tagestraining_nutzt_zahl_und_stern_ab_80_prozent(mw):
    auto(mw)
    history(mw, mw.clock.today() - timedelta(days=2), 20, 0, seconds=60)
    history(mw, mw.clock.today() - timedelta(days=20), 20, 0, seconds=60)
    v = mw.start_today("Mia")
    assert v["total"] == 15
    assert mw.today_state()["daily_plan"]["count"] == 15
    res = solve(mw, v["id"])
    assert res["result"]["needed"] == 12 and res["result"]["success"]


def test_freitag_bleibt_20(mw, clock):
    auto(mw)
    clock.set(datetime(2026, 11, 13, 15, 0, tzinfo=clock.now().tzinfo))
    history(mw, mw.clock.today() - timedelta(days=2), 20, 0, seconds=60)
    v = mw.start_today("Mia")
    assert v["total"] == 20


def test_reihenfolge_warm_schwach_dann_sicher(mw):
    items = [("t", "schwach")] * 6 + [("t", "sicher")] * 3 + [("t", "mittel")] * 3
    need = {"schwach": 2.5, "sicher": 0.5, "mittel": 1.0}
    mw.need = lambda sid, day=None: (need[sid], "")
    out = mw._order_items(items, "daily", mw.clock.today())
    assert [s for _, s in out[:2]] == ["sicher", "sicher"]
    assert out[-1][1] == "sicher"
    assert [s for _, s in out[2:8]] == ["schwach"] * 6               # Übungsbedarf zuerst, am Stück
    assert sorted(out) == sorted(items)


def test_freitag_nach_themen(mw):
    items = [("a", "x"), ("b", "y"), ("a", "z"), ("b", "y"), ("a", "x")]
    mw.need = lambda sid, day=None: ({"x": 1.0, "y": 1.0, "z": 0.5}[sid], "")
    out = mw._order_items(items, "friday", mw.clock.today())
    assert [t for t, _ in out] == ["a", "a", "a", "b", "b"] and out[0][1] == "z"


def test_echte_dauer_der_letzten_serien(mw):
    auto(mw)
    history(mw, mw.clock.today() - timedelta(days=1), 10, 0, seconds=120)
    rec = mw.math_daily_count()["recent"]
    assert rec[0]["minutes"] == 20 and rec[0]["tasks"] == 10
