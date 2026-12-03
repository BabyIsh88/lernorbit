"""0.1.33: Mathe-Lehrstoff automatisch aus dem Klassenbuch, Textfeld überschreibt nichts mehr, Seite immer frisch."""
from datetime import datetime

from conftest import FakeHA  # noqa: F401
from mathewelt import klassenbuch
from mathewelt.clock import TZ
from test_abschluss import HP, client  # noqa: F401
from test_klassenbuch import edupage  # noqa: F401


def _auto(mw):
    mw.update_settings({"klassenbuch_mathe_auto": True}, "papa")


def _focus(mw):
    return sorted((mw.lehrstoff().get("focus") or {}).keys())


def test_math_lehrstoff_comes_from_klassenbuch_without_approval(mw, edupage, ha):  # noqa: F811
    _auto(mw)
    klassenbuch.fetch(mw)
    assert _focus(mw) == ["term.ausklammern"]
    assert mw.lehrstoff()["by"].startswith("Klassenbuch")
    names = [e[0] for e in ha.events]
    assert "mathewelt_klassenbuch_mathe" in names
    assert "mathewelt_klassenbuch_vorschlag" not in names   # nichts wartet auf eine Freigabe
    assert klassenbuch.math_proposal(mw)["status"] == "uebernommen"
    cfg = mw.latest_config()
    sub = cfg["topics"]["terme"]["subtopics"]["term.ausklammern"]
    assert sub["status"] == "active"


def test_auto_math_only_changes_when_something_changed(mw, edupage, ha):  # noqa: F811
    _auto(mw)
    klassenbuch.fetch(mw)
    n = len(ha.events)
    assert klassenbuch.auto_math(mw) is None          # gleicher Stoff: nichts Neues
    assert len(ha.events) == n
    mw.apply_lehrstoff("Kürzen", "papa")              # jemand setzt etwas anderes -> Klassenbuch gilt wieder
    assert klassenbuch.auto_math(mw) is not None
    assert _focus(mw) == ["term.ausklammern"]


def test_without_math_lessons_lehrstoff_stays(mw, edupage, monkeypatch):  # noqa: F811
    _auto(mw)
    mw.apply_lehrstoff("Kürzen", "papa")
    monkeypatch.setattr(klassenbuch, "FETCHER", lambda o, d: [
        {"day": "2026-11-09", "period": "1", "subject": "Biologie", "curriculum": "Der Regenwurm"}])
    klassenbuch.fetch(mw)
    assert _focus(mw) == ["frac.kuerzen"]


def test_auto_off_keeps_weekly_proposal(mw, edupage, ha):  # noqa: F811
    mw.update_settings({"klassenbuch_mathe_auto": False}, "papa")
    mw.apply_lehrstoff("Kürzen", "papa")
    mw.clock.set(datetime(2026, 11, 13, 16, 0, tzinfo=TZ))   # Freitag
    klassenbuch.fetch(mw)
    assert _focus(mw) == ["frac.kuerzen"]
    assert klassenbuch.math_proposal(mw)["status"] == "offen"


def test_ha_text_field_ignored_in_auto_mode(mw, edupage, ha):  # noqa: F811
    _auto(mw)
    mw.update_settings({"lehrstoff_entity": "input_text.lehrstoff"}, "papa")
    ha.states["input_text.lehrstoff"] = {"state": "Kürzen"}
    klassenbuch.fetch(mw)
    assert mw.sync_lehrstoff() is False
    assert _focus(mw) == ["term.ausklammern"]


def test_ha_text_field_does_not_overwrite_other_changes(mw, ha):
    mw.update_settings({"lehrstoff_entity": "input_text.lehrstoff"}, "papa")
    ha.states["input_text.lehrstoff"] = {"state": "Kürzen"}
    assert mw.sync_lehrstoff() is True
    assert _focus(mw) == ["frac.kuerzen"]
    mw.apply_lehrstoff("Ausklammern", "papa")          # von Hand oder per Wochenvorschlag
    assert mw.sync_lehrstoff() is False                 # Feld unverändert -> bleibt
    assert _focus(mw) == ["term.ausklammern"]
    ha.states["input_text.lehrstoff"] = {"state": "Erweitern"}
    assert mw.sync_lehrstoff() is True                  # Feld geändert -> gilt
    assert _focus(mw) == ["frac.erweitern"]


def test_ha_text_field_first_run_after_update_keeps_current(mw, ha):
    # Stand vor 0.1.33: Feldtext schon übernommen, danach etwas anderes gesetzt
    mw.update_settings({"lehrstoff_entity": "input_text.lehrstoff"}, "papa")
    mw.apply_lehrstoff("Kürzen", "Home Assistant")
    ha.states["input_text.lehrstoff"] = {"state": "Kürzen"}
    assert mw.sync_lehrstoff() is False
    assert _focus(mw) == ["frac.kuerzen"]


def test_static_files_are_not_cached(client):  # noqa: F811
    r = client.get("/static/app.js")
    assert r.status_code == 200
    assert r.headers["cache-control"] == "no-cache"


def test_manual_lehrstoff_refused_in_auto_mode(client, tmp_path, monkeypatch):  # noqa: F811
    import json
    opts = tmp_path / "options.json"
    data = json.loads(opts.read_text())
    data.update({"edupage_username": "mia", "edupage_password": "x", "edupage_subdomain": "schule"})
    opts.write_text(json.dumps(data))
    monkeypatch.setattr(klassenbuch, "OPTIONS_FILE", opts)
    client.put("/api/parent/settings", headers=HP, json={"klassenbuch_mathe_auto": True})
    r = client.post("/api/parent/lehrstoff", headers=HP, json={"text": "Kürzen"})
    assert r.status_code == 409
    assert client.get("/api/parent/overview", headers=HP).json()["lehrstoff"]["auto"] is True
    client.put("/api/parent/settings", headers=HP, json={"klassenbuch_mathe_auto": False})
    assert client.post("/api/parent/lehrstoff", headers=HP, json={"text": "Kürzen"}).status_code == 200
