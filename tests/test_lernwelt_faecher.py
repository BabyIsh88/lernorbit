"""Lernorbit 0.1.0: Fächer, getrennte Sternenkonten, Umstellung alter Datenbanken."""

from mathewelt.subjects import SUBJECTS
import json
import sqlite3
from datetime import date

import pytest

from mathewelt import db as dbmod
from mathewelt.db import Database, MigrationError
from mathewelt.service import MathError, Mathewelt


def v1_database(path, ledger=(), rewards=()):
    """Legt eine Datenbank im alten Schema 1 an (wie Mathewelt bis 0.6.9)."""
    c = sqlite3.connect(path)
    c.executescript(dbmod.SCHEMA)
    c.execute("INSERT INTO meta(key,value) VALUES('schema_version','1')")
    for row in ledger:
        c.execute("INSERT INTO star_ledger(id,key,delta,reason,note,day,created_at,created_by) VALUES(?,?,?,?,?,?,?,?)", row)
    for row in rewards:
        c.execute("INSERT INTO rewards(id,seq,status,earned_at,approved_at,approved_by,reward_day,redeemed_at,"
                  "redeemed_by,note) VALUES(?,?,?,?,?,?,?,?,?,?)", row)
    c.commit()
    c.close()


LEDGER = [
    (3, "day:2026-10-05", 1, "daily", "Lerntag geschafft", "2026-10-05", "2026-10-05T17:00:00+02:00", "system"),
    (4, "day:2026-10-06", 1, "daily", "Lerntag geschafft", "2026-10-06", "2026-10-06T17:00:00+02:00", "system"),
    (5, "corr:aa", 6, "correction", "Nachtrag", None, "2026-10-07T17:00:00+02:00", "Papa"),
    (6, "day:2026-10-09", 1, "friday", "Freitagskontrolle bestanden", "2026-10-09", "2026-10-09T17:00:00+02:00", "system"),
    (7, "reward:1", -5, "redeem", "Roblox-Tag 2026-10-10 eingelöst", "2026-10-10", "2026-10-10T09:00:00+02:00", "Papa"),
    (8, "corr:bb", -1, "correction", "doppelt", None, "2026-10-11T09:00:00+02:00", "Papa"),
]
REWARDS = [
    (1, 1, "redeemed", "2026-10-07T17:00:00+02:00", "2026-10-07T18:00:00+02:00", "Papa", "2026-10-10",
     "2026-10-10T09:00:00+02:00", "Papa", ""),
    (2, 2, "cancelled", "2026-10-09T17:00:00+02:00", None, None, None, None, None, "durch Sternkorrektur zurückgenommen"),
]


# ------------------------------------------------------------------ Umstellung


def test_neue_datenbank_hat_sechs_faecher(tmp_path):
    d = Database(tmp_path / "neu.sqlite")
    assert d.get_meta("schema_version") == 2
    rows = d.q("SELECT id, enabled FROM subjects ORDER BY sort")
    assert [r["id"] for r in rows][:6] == ["mathe", "deutsch", "geografie", "chemie", "physik", "biologie"]
    assert [r["id"] for r in rows] == [s[0] for s in sorted(SUBJECTS, key=lambda s: s[5])]
    assert [r["enabled"] for r in rows] == [1] + [0] * (len(SUBJECTS) - 1)
    # Eine neue Datenbank braucht keine Sicherungskopie
    assert not (tmp_path / "backups").exists()


def test_alte_datenbank_wird_verlustfrei_umgestellt(tmp_path):
    p = tmp_path / "mathewelt.sqlite"
    v1_database(p, LEDGER, REWARDS)
    d = Database(p)
    assert d.get_meta("schema_version") == 2
    led = d.q("SELECT id, subject_id, key, delta, reason, day, created_by FROM star_ledger ORDER BY id")
    assert [tuple(r) for r in led] == [(r[0], "mathe", r[1], r[2], r[3], r[5], r[7]) for r in LEDGER]
    rew = d.q("SELECT id, subject_id, seq, status, reward_day FROM rewards ORDER BY id")
    assert [tuple(r) for r in rew] == [(1, "mathe", 1, "redeemed", "2026-10-10"), (2, "mathe", 2, "cancelled", None)]
    # Einlösung ist mit ihrer Belohnung verknüpft
    assert d.one("SELECT reward_id FROM star_ledger WHERE key='reward:1'")["reward_id"] == 1
    # Sicherung vorher, Bericht und Protokoll
    assert len(list((tmp_path / "backups").glob("vor-lernwelt-*.sqlite"))) == 1
    report = d.get_meta("migration_lernwelt")
    assert report["stars"] == 3 and report["entries"] == 6 and report["open_rewards"] == 0
    assert d.one("SELECT COUNT(*) c FROM audit WHERE action='migration_lernwelt'")["c"] == 1


def test_umstellung_haelt_sternestand_und_anzeige(tmp_path, clock, ha):
    p = tmp_path / "mathewelt.sqlite"
    v1_database(p, LEDGER, REWARDS)
    m = Mathewelt(Database(p), clock, ha)
    s = m.stars_summary()
    assert s["balance"] == 3 and s["progress"] == 3 and s["open_rewards"] == []
    assert len(s["redeemed"]) == 1
    assert all(x["balance"] == 0 for x in m.stars_all() if x["subject"] != "mathe")


def test_neue_buchungen_bekommen_neue_nummern(tmp_path, clock, ha):
    p = tmp_path / "mathewelt.sqlite"
    v1_database(p, LEDGER, REWARDS)
    m = Mathewelt(Database(p), clock, ha)
    m.correct_stars(1, "Test", "Papa", subject="deutsch")
    assert m.db.one("SELECT MAX(id) m FROM star_ledger")["m"] == 9


def test_zweiter_start_aendert_nichts(tmp_path):
    p = tmp_path / "mathewelt.sqlite"
    v1_database(p, LEDGER, REWARDS)
    Database(p).close()
    d = Database(p)
    assert d.one("SELECT COUNT(*) c FROM star_ledger")["c"] == 6
    assert len(list((tmp_path / "backups").glob("vor-lernwelt-*.sqlite"))) == 1


def test_umstellung_wird_bei_abweichung_zurueckgerollt(tmp_path, monkeypatch):
    p = tmp_path / "mathewelt.sqlite"
    v1_database(p, LEDGER, REWARDS)
    orig = dbmod._star_snapshot

    def kaputt(conn, subject=None):
        s = orig(conn, subject)
        if subject:
            s["balance"] += 1
        return s

    monkeypatch.setattr(dbmod, "_star_snapshot", kaputt)
    with pytest.raises(MigrationError):
        Database(p)
    c = sqlite3.connect(p)
    assert c.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()[0] == "1"
    cols = {r[1] for r in c.execute("PRAGMA table_info(star_ledger)")}
    assert "subject_id" not in cols
    assert c.execute("SELECT SUM(delta) FROM star_ledger").fetchone()[0] == 3


# ------------------------------------------------------------------ Sternregeln je Fach


def test_ein_stern_je_fach_und_tag(mw):
    assert mw._add_star("day:2026-11-09", 1, "daily", "2026-11-09", "system", "x", subject="mathe")
    assert mw._add_star("day:2026-11-09", 1, "daily", "2026-11-09", "system", "x", subject="deutsch")
    assert mw._add_star("day:2026-11-09", 1, "daily", "2026-11-09", "system", "x", subject="biologie")
    # zweiter Stern im selben Fach am selben Tag: wird nicht gebucht
    assert not mw._add_star("day:2026-11-09", 1, "daily", "2026-11-09", "system", "x", subject="deutsch")
    assert {s["subject"]: s["balance"] for s in mw.stars_all()} == {
        "mathe": 1, "deutsch": 1, "geografie": 0, "chemie": 0, "physik": 0, "biologie": 1,
        **{s[0]: 0 for s in SUBJECTS[6:]}}


def test_unbekanntes_fach_wird_abgelehnt(mw):
    with pytest.raises(sqlite3.IntegrityError):
        mw._add_star("day:2026-11-09", 1, "daily", "2026-11-09", "system", "x", subject="sport")
    with pytest.raises(MathError):
        mw.correct_stars(1, "Test", "Papa", subject="sport")


def test_sterne_verschiedener_faecher_ergeben_keine_belohnung(mw):
    mw.correct_stars(3, "Test", "Papa", subject="mathe")
    mw.correct_stars(2, "Test", "Papa", subject="deutsch")
    assert mw.db.one("SELECT COUNT(*) c FROM rewards")["c"] == 0
    assert mw.stars_summary("mathe")["text"] == "3 von 5; noch 2 bis zur Belohnung"


def test_belohnung_und_einloesung_nur_im_eigenen_fach(mw, clock):
    mw.correct_stars(3, "Test", "Papa", subject="mathe")
    mw.correct_stars(7, "Test", "Papa", subject="biologie")
    bio = mw.stars_summary("biologie")
    assert len(bio["open_rewards"]) == 1 and bio["balance"] == 7 and bio["progress"] == 2
    rid = bio["open_rewards"][0]["id"]
    assert mw.db.one("SELECT subject_id FROM rewards WHERE id=?", (rid,))["subject_id"] == "biologie"
    mw.approve_reward(rid, date(2026, 11, 14), "Papa")
    mw.redeem_reward(rid, "Papa")
    assert mw.star_balance("biologie") == 2      # übrige Sterne bleiben
    assert mw.star_balance("mathe") == 3         # anderes Fach unverändert
    with pytest.raises(MathError):
        mw.redeem_reward(rid, "Papa")            # keine doppelte Einlösung
    assert mw.star_balance("biologie") == 2
    assert mw.stars_summary("biologie")["earned_total"] == 1


def test_belohnungsnummern_zaehlen_je_fach(mw):
    mw.correct_stars(5, "Test", "Papa", subject="mathe")
    mw.correct_stars(5, "Test", "Papa", subject="physik")
    seqs = {r["subject_id"]: r["seq"] for r in mw.db.q("SELECT subject_id, seq FROM rewards")}
    assert seqs == {"mathe": 1, "physik": 1}


def test_belohnungsereignis_nennt_das_fach(mw, ha):
    mw.correct_stars(5, "Test", "Papa", subject="geografie")
    ev = [d for n, d in ha.events if n.endswith("belohnung_verdient")]
    assert ev and ev[-1]["fach"] == "geografie" and ev[-1]["fach_name"] == "Geografie"


def test_korrektur_darf_nur_das_eigene_konto_nicht_negativ_machen(mw):
    mw.correct_stars(4, "Test", "Papa", subject="mathe")
    with pytest.raises(MathError):
        mw.correct_stars(-1, "Test", "Papa", subject="chemie")
    assert mw.star_balance("mathe") == 4


def test_neu_anfangen_loescht_nur_mathesterne(mw):
    mw.correct_stars(2, "Test", "Papa", subject="mathe")
    mw.correct_stars(3, "Test", "Papa", subject="deutsch")
    mw.reset_progress("Papa", keep_stars=False)
    assert mw.star_balance("mathe") == 0
    assert mw.star_balance("deutsch") == 3


def test_tagesstern_mathe_wird_mit_serie_verknuepft(mw):
    from conftest import solve
    s = mw.start_today("Mia")
    solve(mw, s["session"]["id"] if "session" in s else s["id"])
    row = mw.db.one("SELECT subject_id, session_id FROM star_ledger WHERE reason='daily'")
    assert row["subject_id"] == "mathe" and row["session_id"] is not None
    assert json.loads(mw.db.one("SELECT rules FROM subjects WHERE id='mathe'")["rules"])["daily_count"] == 15
