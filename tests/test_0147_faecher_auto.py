"""Lernorbit 0.1.47: Fächer aus dem EduPage-Stundenplan selbst einschalten."""

import json
from datetime import datetime

import pytest

from mathewelt import klassenbuch, lernwelt
from mathewelt.clock import TZ

ROWS = [
    {"day": "2026-11-10", "period": "1", "subject": "Spanisch", "curriculum": "Presente: verbos regulares"},
    {"day": "2026-11-10", "period": "2", "subject": "Biologie", "curriculum": "Der Regenwurm"},
    {"day": "2026-11-11", "period": "3", "subject": "Sozialkunde", "curriculum": "Wahlen"},   # erst ab Klasse 9
    {"day": "2026-11-12", "period": "4", "subject": "Musik", "curriculum": "Organisatorisches xyz"},
]


@pytest.fixture
def kb(mw, tmp_path, monkeypatch, clock):
    opts = tmp_path / "options.json"
    opts.write_text(json.dumps({"edupage_username": "mia", "edupage_password": "x", "edupage_subdomain": "schule"}))
    monkeypatch.setattr(klassenbuch, "OPTIONS_FILE", opts)
    monkeypatch.setattr(klassenbuch, "FETCHER", lambda o, d: ROWS)
    clock.set(datetime(2026, 11, 12, 16, 0, tzinfo=TZ))   # Donnerstag
    mw.update_settings({"child_grade": 7}, "papa")
    return mw


def enabled(mw):
    return {r["id"] for r in mw.db.q("SELECT id FROM subjects WHERE enabled=1")}


def test_standard_an(mw):
    assert mw.settings["klassenbuch_faecher_auto"] is True


def test_faecher_aus_dem_stundenplan_gehen_an(kb):
    ov = klassenbuch.fetch(kb)
    on = enabled(kb)
    assert {"biologie", "spanisch"} <= on
    assert "sozialkunde" not in on                      # passt nicht zur Klasse 7
    assert "musik" not in on                             # kein passendes Thema: wartet
    assert "geschichte" not in on                        # nicht im Stundenplan
    assert any("Spanisch" in a for a in ov["applied"])
    # Lernplan: Stunde am Dienstag -> üben am Mittwoch, gilt ab morgen
    plan = lernwelt.plan_for(kb, "biologie", datetime(2026, 11, 13).date())
    assert plan[2]["count"] > 0 and plan[0]["count"] == 0
    assert kb.ha.events and any(e[0].endswith("klassenbuch") for e in kb.ha.events)


def test_ausgeschaltet_bleibt_aus(kb):
    klassenbuch.fetch(kb)
    lernwelt.update_subject(kb, "spanisch", {"enabled": False}, "papa")
    klassenbuch.fetch(kb)
    assert "spanisch" not in enabled(kb)
    assert "biologie" in enabled(kb)


def test_schalter_aus(kb):
    kb.update_settings({"klassenbuch_faecher_auto": False}, "papa")
    klassenbuch.fetch(kb)
    assert enabled(kb) == {"mathe"}


def test_schon_an_wird_gemerkt(kb):
    klassenbuch.fetch(kb)
    assert "spanisch" in kb.db.get_meta("kb_faecher_auto")


def test_frueher_von_hand_ausgeschaltet_bleibt_aus(kb):
    kb.audit("papa", "fach", {"subject": "biologie", "enabled": False})
    klassenbuch.fetch(kb)
    assert "biologie" not in enabled(kb)
    assert "spanisch" in enabled(kb)
