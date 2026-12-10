"""0.1.38: neue Katalogthemen Physik „Versuchsprotokoll“ und Geografie „Nachhaltigkeit“ (Fabi, 10.12.2026)."""
from mathewelt import katalog
from mathewelt import klassenbuch as kb


def test_new_topics_have_48_tasks():
    for subject, topic in (("physik", "protokoll"), ("geografie", "nachhaltigkeit")):
        pack = katalog.load_pack(katalog.PACK_DIR / f"{subject}.json")
        assert any(t["id"] == topic for t in pack["topics"])
        assert sum(t["topic"] == topic for t in pack["tasks"]) >= 48


def test_klassenbuch_finds_new_topics(mw):
    assert kb.match(mw, "geografie", "(Vertretung) Schwanengel: Nachhaltigkeit und Weihnachtsbäume")["topic"] == "nachhaltigkeit"
    assert kb.match(mw, "physik", "(Vertretung) Sabri: Protokoll Aufbau Übung")["topic"] == "protokoll"
    # bestehende Zuordnungen bleiben
    assert kb.match(mw, "physik", "Wärmeleitung Versuch")["topic"] == "waermeuebertragung"
    assert kb.match(mw, "geografie", "Tropischer Regenwald")["topic"] == "vegetation"


def test_new_topics_start_switched_off(mw):
    katalog.sync(mw)
    for subject, topic in (("physik", "protokoll"), ("geografie", "nachhaltigkeit")):
        row = mw.db.one("SELECT enabled FROM subject_topics WHERE subject_id=? AND id=?", (subject, topic))
        assert row is not None and not row["enabled"]
