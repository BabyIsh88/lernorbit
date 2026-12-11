"""Lernorbit 0.1.15: noch mehr Abzeichen."""

from mathewelt import badges

from test_abzeichen_faecher import _stars


def _star_day(mw, subject, day, key):
    mw.db.x("INSERT INTO star_ledger(subject_id,key,delta,reason,day,created_at,created_by) VALUES(?,?,1,'daily',?,?,?)",
            (subject, key, day, f"{day}T10:00:00", "test"))


def test_74_abzeichen_und_10_je_fach(mw):
    assert len(badges.BADGES) == 77 and len(badges.SUBJECT_BADGES) == 10   # 0.1.37: +3 Ferien-Fitness
    assert all(len(v) == 4 and v[0] and v[1] for v in badges.BADGES.values())


def test_volltreffer_alle_sechs_faecher(mw):
    for i, s in enumerate(["mathe", "biologie", "physik", "chemie", "deutsch"]):
        _star_day(mw, s, "2026-11-05", f"v{i}")
    assert "faecher_5" in badges.earned_codes(mw) and "faecher_6" not in badges.earned_codes(mw)
    _star_day(mw, "geografie", "2026-11-05", "v9")
    assert "faecher_6" in badges.earned_codes(mw)


def test_fach_legende_100_sterne(mw):
    _stars(mw, "physik", 99)
    assert "fach:physik:100" not in badges.earned_codes(mw)
    _stars(mw, "physik", 1, start=100)
    codes = badges.earned_codes(mw)
    assert "fach:physik:100" in codes
    assert badges.describe(mw, "fach:physik:100")["name"] == "Physik-Legende"


def test_wochenend_profi(mw):
    for i, d in enumerate(["2026-11-07", "2026-11-08", "2026-11-14", "2026-11-15"]):
        mw.db.x("INSERT INTO blitz_rounds(day,started_at,ends_at,seconds,status) VALUES(?,'x','y',60,'done')", (d,))
    assert "wochenende" in badges.earned_codes(mw) and "wochenende_5" not in badges.earned_codes(mw)
    mw.db.x("INSERT INTO blitz_rounds(day,started_at,ends_at,seconds,status) VALUES('2026-11-21','x','y',60,'done')")
    assert "wochenende_5" in badges.earned_codes(mw)


def test_fehler_champion(mw):
    for i in range(100):
        mw.db.x("INSERT INTO lw_review(subject_id,bank_id,status,due_day,created_at) VALUES('chemie',?,'done','2026-11-01','x')",
                (f"b{i}",))
    assert {"fehlerheft_50", "fehlerheft_100"} <= badges.earned_codes(mw)


def test_abzeichen_sammler_zaehlt_andere(mw, monkeypatch):
    real = badges._subject_codes
    fake = {f"fach:x:{i}" for i in range(24)}
    monkeypatch.setattr(badges, "_subject_codes", lambda m: real(m) | fake)
    assert "abzeichen_25" not in badges.earned_codes(mw)
    monkeypatch.setattr(badges, "_subject_codes", lambda m: real(m) | fake | {"fach:x:99"})
    assert "abzeichen_25" in badges.earned_codes(mw) and "abzeichen_50" not in badges.earned_codes(mw)


def test_themen_sammler_aus_profi_abzeichen(mw, monkeypatch):
    monkeypatch.setattr(badges, "_profi_topics", lambda m: {f"t{i}" for i in range(5)})
    codes = badges.earned_codes(mw)
    assert "themen_profi_5" in codes and "themen_profi_15" not in codes


def test_ein_jahr_dabei(mw, clock):
    from datetime import datetime
    from mathewelt.clock import TZ
    mw.db.x("INSERT INTO blitz_rounds(day,started_at,ends_at,seconds,status) VALUES('2025-11-03','x','y',60,'done')")
    clock.set(datetime(2026, 11, 2, 15, 0, tzinfo=TZ))
    assert "ein_jahr" not in badges.earned_codes(mw)
    clock.set(datetime(2026, 11, 4, 15, 0, tzinfo=TZ))
    assert "ein_jahr" in badges.earned_codes(mw)


def test_neue_abzeichen_im_katalog_mit_text(mw):
    items = {b["code"]: b for b in badges.catalog(mw)}
    for c in ("gesamt_500", "faecher_6", "abzeichen_50", "ein_jahr", "probe_sehr_gut_3"):
        assert c in items and items[c]["name"] and items[c]["how"]
