"""Lernorbit 0.1.49: Schulferien-Sensor selbst finden, wenn keiner eingetragen ist."""

from datetime import datetime

from mathewelt.clock import TZ

IDS = ["binary_sensor.thuringen_schulferien_heute", "binary_sensor.thuringen_schulferien_morgen",
       "binary_sensor.workday_sensor"]


def _lister(ha, ids, calls):
    def entity_ids(domain):
        calls.append(domain)
        return ids
    ha.entity_ids = entity_ids


def free(mw):
    return mw.db.one("SELECT * FROM free_days WHERE day=?", (mw.clock.today().isoformat(),))


def test_findet_sensor_fuer_heute(mw, ha, clock):
    calls = []
    _lister(ha, IDS, calls)
    assert mw.auto_holiday_entities() == ["binary_sensor.thuringen_schulferien_heute"]
    mw.auto_holiday_entities()
    assert calls == ["binary_sensor"]                       # einmal am Tag


def test_ferien_werden_lernfrei(mw, ha, clock):
    clock.set(datetime(2026, 12, 23, 8, 0, tzinfo=TZ))
    _lister(ha, IDS, [])
    ha.states["binary_sensor.thuringen_schulferien_heute"] = {"state": "on"}
    mw.sync_holidays()
    fd = free(mw)
    assert fd and fd["reason"] == "Schulferien"


def test_eingetragener_sensor_hat_vorrang(mw, ha, clock):
    clock.set(datetime(2026, 12, 23, 8, 0, tzinfo=TZ))
    calls = []
    _lister(ha, IDS, calls)
    mw.update_settings({"holiday_entities": ["calendar.ferien"]}, "papa")
    ha.states["binary_sensor.thuringen_schulferien_heute"] = {"state": "on"}
    ha.states["calendar.ferien"] = {"state": "off"}
    mw.sync_holidays()
    assert not free(mw) and calls == []


def test_ohne_liste_kein_fehler(mw, ha):
    assert mw.auto_holiday_entities() == []                # FakeHA ohne entity_ids
