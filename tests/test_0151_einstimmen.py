"""Lernorbit 0.1.51: Die letzten Ferientage sind wieder Lerntage."""

from datetime import date, datetime

import pytest

from mathewelt import ferien
from mathewelt.clock import TZ
from mathewelt.service import MathError

SENSOR = "binary_sensor.schulferien_heute"
WEIHNACHTEN = {"start_date": "2026-12-23", "end_date": "2027-01-02"}


def kind(mw, ha, clock, day, attrs=WEIHNACHTEN, state="on"):
    clock.set(datetime(day.year, day.month, day.day, 8, 0, tzinfo=TZ))
    ha.states[SENSOR] = {"state": state, "attributes": attrs}
    mw.sync_holidays()
    return mw.day_info(day)["kind"]


@pytest.fixture(autouse=True)
def sensor(mw):
    mw.update_settings({"holiday_entities": [SENSOR]}, "papa")


def test_weihnachtsferien(mw, ha, clock):
    erwartet = {date(2026, 12, 23): None, date(2026, 12, 24): None, date(2026, 12, 28): None,
                date(2026, 12, 29): "daily", date(2026, 12, 30): "daily", date(2026, 12, 31): None, date(2027, 1, 1): None, date(2027, 1, 2): None}
    for d, k in erwartet.items():
        assert kind(mw, ha, clock, d) == k, d
    assert kind(mw, ha, clock, date(2027, 1, 4), {}, "off") == "daily"


def test_training_startet_und_keine_ferienfitness(mw, ha, clock):
    kind(mw, ha, clock, date(2026, 12, 30))
    assert mw.ferien_state() is None
    assert mw.start_today("kind")["kind"] == "daily"


def test_abschaltbar_auch_am_selben_tag(mw, ha, clock):
    d = date(2026, 12, 30)
    assert kind(mw, ha, clock, d) == "daily"
    mw.update_settings({"ferien_einstimmen": 0}, "papa")
    assert kind(mw, ha, clock, d) is None
    mw.update_settings({"ferien_einstimmen": 2}, "papa")
    assert kind(mw, ha, clock, d) == "daily"
    with pytest.raises(MathError):
        mw.update_settings({"ferien_einstimmen": 9}, "papa")


def test_ohne_enddatum_bleibt_frei(mw, ha, clock):
    for attrs in ({}, {"start_date": None, "end_date": None}, {"start_date": "x", "end_date": "2027-01-02"}):
        assert kind(mw, ha, clock, date(2026, 12, 30), attrs) is None


def test_eigener_freier_tag_bleibt_frei_und_ruecktag_rueckt_vor(mw, ha, clock):
    mw.set_free_day(date(2026, 12, 30), True, "Ausflug", "papa")
    assert kind(mw, ha, clock, date(2026, 12, 28)) == "daily"
    for _ in range(3):                                      # auch nach mehreren Abgleichen
        assert kind(mw, ha, clock, date(2026, 12, 30)) is None


def test_kalender_mit_exklusivem_ende_und_kurze_ferien():
    st = {"attributes": {"start_time": "2026-12-23 00:00:00", "end_time": "2027-01-03 00:00:00"}}
    assert ferien.zeitraum(st) == (date(2026, 12, 23), date(2027, 1, 2))
    assert ferien.einstimm_tage(date(2027, 5, 7), date(2027, 5, 7), 2) == []


def test_ostern():
    assert ferien.ostersonntag(2027) == date(2027, 3, 28)
    assert ferien.ostersonntag(2026) == date(2026, 4, 5)
    # Ferienende Ostermontag: der Feiertag zählt nicht
    assert ferien.einstimm_tage(date(2027, 3, 15), date(2027, 3, 29), 2) == [date(2027, 3, 24), date(2027, 3, 25)]
