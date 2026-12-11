"""Lernorbit 0.1.25: Aufgabenzahl der freiwilligen Fächer nach Lernstand."""

from datetime import date, timedelta

from mathewelt import katalog, lernwelt

PLAN = [{"count": 5, "required": False}] * 5


def setup(mw, auto=True):
    mw.update_settings({"fach_anzahl_auto": auto}, "Papa")
    mw.db.x("UPDATE subjects SET enabled=1 WHERE id='biologie'")
    katalog.sync(mw)
    mw.db.x("UPDATE subject_topics SET enabled=1 WHERE subject_id='biologie'")
    lernwelt.set_plan(mw, {"biologie": PLAN}, "sofort", "Papa")


def results(mw, day, right, wrong):
    bank = mw.db.one("SELECT id FROM task_bank WHERE subject_id='biologie' LIMIT 1")["id"]
    cur = mw.db.x("INSERT INTO lw_sessions(subject_id,day,kind,status,total,created_at) VALUES('biologie',?,'daily','done',?,'x')",
                  (day.isoformat(), right + wrong))
    for i in range(right + wrong):
        mw.db.x("INSERT INTO lw_tasks(session_id,idx,bank_id,payload,done,first_correct) VALUES(?,?,?,'{}',1,?)",
                (cur.lastrowid, i, bank, int(i < right)))


def test_standard_ist_automatisch(mw):
    mw.db.set_meta("settings", {})
    assert lernwelt.auto_on(mw)


def test_wenig_daten_sechs(mw):
    setup(mw)
    a = lernwelt.auto_count(mw, "biologie")
    assert a["count"] == 6 and a["tasks"] == 0


def test_sicher_und_stabil_wenige(mw):
    setup(mw)
    today = mw.clock.today()
    results(mw, today - timedelta(days=3), 10, 0)
    results(mw, today - timedelta(days=20), 9, 1)
    assert lernwelt.auto_count(mw, "biologie")["count"] == 4


def test_viele_fehler_mehr_uebung(mw):
    setup(mw)
    today = mw.clock.today()
    results(mw, today - timedelta(days=2), 4, 8)
    a = lernwelt.auto_count(mw, "biologie")
    assert a["count"] == 10 and a["rate"] == 33


def test_zuletzt_schwaecher_mehr(mw):
    setup(mw)
    today = mw.clock.today()
    results(mw, today - timedelta(days=2), 3, 7)       # zuletzt 30 %
    results(mw, today - timedelta(days=20), 10, 0)     # davor 100 %
    a = lernwelt.auto_count(mw, "biologie")
    assert "zuletzt schwächer" in a["reason"] and a["count"] == 10   # 65 % → 8, +2


def test_heute_zaehlt_nicht_zahl_bleibt_ueber_den_tag(mw):
    setup(mw)
    before = lernwelt.auto_count(mw, "biologie")["count"]
    results(mw, mw.clock.today(), 0, 12)
    assert lernwelt.auto_count(mw, "biologie")["count"] == before


def test_serie_nutzt_automatische_zahl_und_plan_tage(mw):
    setup(mw)
    if mw.clock.today().weekday() > 4:
        return
    s = katalog.start(mw, "biologie", "Mia")
    assert len(s["tasks"]) == 6
    item = next(i for i in lernwelt.today_plan(mw)["items"] if i["subject"] == "biologie")
    assert item["count"] == 6


def test_aus_dann_feste_zahl_und_mathe_fest(mw):
    setup(mw, auto=False)
    assert lernwelt.day_count(mw, "biologie") == (5 if mw.clock.today().weekday() < 5 else 0)
    setup(mw, auto=True)
    day = mw.clock.today()
    assert lernwelt.day_count(mw, "mathe", day) == lernwelt.plan_for(mw, "mathe", day)[min(day.weekday(), 4)]["count"] \
        or day.weekday() > 4


def test_nicht_dran_bleibt_null(mw):
    setup(mw)
    lernwelt.set_plan(mw, {"biologie": [{"count": 0}] * 5}, "sofort", "Papa")
    assert lernwelt.day_count(mw, "biologie") == 0
