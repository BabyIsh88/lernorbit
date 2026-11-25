"""Lernwelt 0.1.26: Mathe Mo–Do nach Lernstand (höchstens etwa 30 Minuten), Reihenfolge nach Thema und Stärke."""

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


def test_ohne_daten_15_aufgaben(mw):
    auto(mw)
    d = mw.math_daily_count()
    assert d["count"] == 15 and d["auto"] and d["seconds"] == 100 and d["minutes"] == 25


def test_aus_feste_15(mw):
    auto(mw, False)
    assert mw.math_daily_count()["count"] == 15


def test_sicher_und_stabil_weniger(mw):
    auto(mw)
    today = mw.clock.today()
    history(mw, today - timedelta(days=3), 20, 0)
    history(mw, today - timedelta(days=20), 19, 1)
    d = mw.math_daily_count()
    assert d["count"] == 12 and d["seconds"] == 60


def test_viele_fehler_mehr_aber_hoechstens_30_minuten(mw):
    auto(mw)
    today = mw.clock.today()
    history(mw, today - timedelta(days=2), 8, 16, seconds=60)
    assert mw.math_daily_count()["count"] == 20                     # 60 s je Aufgabe: 20 passen in 30 Min.


def test_langsam_wird_gekuerzt(mw):
    auto(mw)
    today = mw.clock.today()
    history(mw, today - timedelta(days=2), 8, 16, seconds=150)
    d = mw.math_daily_count()
    assert d["count"] == 12 and "30 Minuten" in d["reason"] and d["minutes"] <= 30


def test_mindestens_acht(mw):
    auto(mw)
    history(mw, mw.clock.today() - timedelta(days=2), 20, 5, seconds=290)
    assert mw.math_daily_count()["count"] == 8


def test_pausen_zaehlen_hoechstens_fuenf_minuten(mw):
    auto(mw)
    history(mw, mw.clock.today() - timedelta(days=2), 20, 5, seconds=3600)
    assert mw.math_daily_count()["seconds"] == 300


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
    assert v["total"] == 12
    assert mw.today_state()["daily_plan"]["count"] == 12
    res = solve(mw, v["id"])
    assert res["result"]["needed"] == 10 and res["result"]["success"]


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
