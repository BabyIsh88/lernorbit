"""Lernorbit 0.1.12: Lehrstoff aus dem EduPage-Klassenbuch."""

import json
from datetime import datetime

import pytest

from mathewelt import katalog, klassenbuch
from mathewelt.clock import TZ
from mathewelt.service import MathError

from test_abschluss import HP, client  # noqa: F401

LESSONS = [
    {"day": "2026-11-09", "period": "1", "subject": "Englisch", "curriculum": "mdl. Lk Dialogues"},
    {"day": "2026-11-09", "period": "5", "subject": "Mathematik", "curriculum": "Terme ausklammern"},
    {"day": "2026-11-06", "period": "2", "subject": "Biologie", "curriculum": "Der Regenwurm"},
    {"day": "2026-11-06", "period": "3", "subject": "Physik", "curriculum": ""},
    {"day": "2026-11-05", "period": "4", "subject": "Matheförderung", "curriculum": "Brüche"},
]


@pytest.fixture(autouse=True)
def _ohne_faecher_auto(monkeypatch):
    """Diese Tests prüfen Vorschläge und Freigaben; das Einschalten ganzer Fächer (0.1.47) prüft test_0147."""
    from mathewelt import service
    monkeypatch.setitem(service.DEFAULT_SETTINGS, "klassenbuch_faecher_auto", False)


@pytest.fixture
def edupage(tmp_path, monkeypatch):
    opts = tmp_path / "options.json"
    opts.write_text(json.dumps({"edupage_username": "mia", "edupage_password": "geheim", "edupage_subdomain": "schule"}))
    monkeypatch.setattr(klassenbuch, "OPTIONS_FILE", opts)
    calls = []

    def fake(o, days):
        calls.append((o, days))
        return LESSONS
    monkeypatch.setattr(klassenbuch, "FETCHER", fake)
    return calls


def by_text(ov):
    return {x: g for g in ov["topics"] for x in g["examples"]}


def test_zuordnung_fach_und_thema(mw):
    assert klassenbuch.map_subject("Mathematik") == "mathe"
    assert klassenbuch.map_subject("Geografie") == "geografie"
    assert klassenbuch.map_subject("Englisch") == "englisch"                # seit 0.1.44 ein eigenes Fach
    assert klassenbuch.map_subject("Sport") is None
    m = klassenbuch.match(mw, "mathe", "Terme ausklammern")
    assert (m["topic"], m["sub"]) == ("terme", "term.ausklammern")
    m = klassenbuch.match(mw, "mathe", "Kürzen und Erweitern von Brüchen")
    assert (m["topic"], m["sub"]) == ("brueche", None)                     # zwei Unterthemen: ganzes Thema
    assert klassenbuch.match(mw, "mathe", "Gleichungen mit Klammern lösen")["sub"] == "gl.klammern"
    assert klassenbuch.match(mw, "biologie", "Der Regenwurm")["topic"] == "ringelwuermer"
    assert klassenbuch.match(mw, "chemie", "Säuren und Laugen")["topic"] == "saeuren"
    assert klassenbuch.match(mw, "mathe", "Wiederholung") is None


def test_ohne_konfiguration(mw, tmp_path, monkeypatch):
    monkeypatch.setattr(klassenbuch, "OPTIONS_FILE", tmp_path / "fehlt.json")
    assert not klassenbuch.configured()
    with pytest.raises(MathError):
        klassenbuch.fetch(mw)
    assert klassenbuch.overview(mw)["configured"] is False


def test_abruf_und_vorschlaege(mw, edupage):
    ov = klassenbuch.fetch(mw, "Papa")
    o, days = edupage[0]
    assert o["username"] == "mia" and days[0].isoformat() == "2026-08-03" and len(days) == 71  # ganzes Schuljahr, Werktage
    st = ov["status"]
    assert st["lessons"] == 5 and st["with_curriculum"] == 4 and st["error"] is None
    assert "geheim" not in json.dumps(ov)
    e = by_text(ov)
    assert e["Terme ausklammern"]["status"] == "neu"
    assert e["Terme ausklammern"]["match"]["label"] == "Terme → Ausklammern"
    assert e["Der Regenwurm"]["status"] == "neu" and e["Der Regenwurm"]["match"]["target"] == "ringelwuermer"
    assert e["mdl. Lk Dialogues"]["subject_id"] == "englisch" and "Brüche" not in e  # Förderunterricht: nicht zugeordnet
    assert ov["applied"] == []                                            # Standard: nur Vorschlag
    klassenbuch.fetch(mw)                                                 # zweiter Abruf: kürzer, keine Doppelten
    assert len(edupage[1][1]) == 7
    assert mw.db.one("SELECT COUNT(*) c FROM kb_lessons")["c"] == 4


def test_freischalten_und_passt_nicht(mw, edupage):
    klassenbuch.fetch(mw)
    ov = klassenbuch.apply(mw, "biologie", "ringelwuermer", "Papa")
    assert by_text(ov)["Der Regenwurm"]["status"] == "frei"
    assert mw.db.one("SELECT enabled FROM subject_topics WHERE subject_id='biologie' AND id='ringelwuermer'")["enabled"] == 1
    ov = klassenbuch.apply(mw, "mathe", "term.ausklammern", "Papa")
    assert by_text(ov)["Terme ausklammern"]["status"] == "frei"
    assert "term.ausklammern" in mw.lehrstoff()["focus"]
    ov = klassenbuch.dismiss(mw, "mathe", "term.ausklammern", "Papa")
    assert by_text(ov)["Terme ausklammern"]["status"] == "frei"           # schon frei bleibt frei


def test_passt_nicht_merkt_sich(mw, edupage):
    klassenbuch.fetch(mw)
    ov = klassenbuch.dismiss(mw, "biologie", "ringelwuermer", "Papa")
    assert by_text(ov)["Der Regenwurm"]["status"] == "abgelehnt"
    mw.update_settings({"klassenbuch_auto": True}, "Papa")
    assert klassenbuch.auto_apply(mw) == []                               # Mathe nie automatisch, Biologie abgelehnt
    assert klassenbuch.auto_apply(mw, include_math=True) == ["Mathematik: Terme → Ausklammern"]
    assert mw.db.one("SELECT enabled FROM subject_topics WHERE subject_id='biologie' AND id='ringelwuermer'")["enabled"] == 0


def test_automatisch_freischalten_mit_meldung(mw, edupage, ha):
    mw.update_settings({"klassenbuch_auto": True}, "Papa")
    ov = klassenbuch.fetch(mw)
    assert ov["applied"] == ["Biologie: Ringelwürmer (Regenwurm)"]          # Mathe nie automatisch (0.1.18)
    assert ("mathewelt_klassenbuch", {"freigeschaltet": ov["applied"]}) in ha.events
    assert {g["subject_id"]: g["status"] for g in ov["topics"]} == {"mathe": "neu", "biologie": "frei", "englisch": "unbekannt"}
    katalog.set_topic(mw, "biologie", "ringelwuermer", False, "Papa")     # später wieder aus: kein erneutes Einschalten ohne neuen Abruf
    assert klassenbuch.fetch(mw)["applied"] == ["Biologie: Ringelwürmer (Regenwurm)"]


def test_fehler_wird_angezeigt(mw, edupage, monkeypatch):
    def broken(o, days):
        raise MathError("Anmeldung bei EduPage fehlgeschlagen (LoginError).")
    monkeypatch.setattr(klassenbuch, "FETCHER", broken)
    with pytest.raises(MathError):
        klassenbuch.fetch(mw)
    assert klassenbuch.status(mw)["error"].startswith("Anmeldung")

    def crash(o, days):
        raise ConnectionError("geheim")
    monkeypatch.setattr(klassenbuch, "FETCHER", crash)
    with pytest.raises(MathError) as ex:
        klassenbuch.fetch(mw)
    assert "geheim" not in ex.value.message and "ConnectionError" in ex.value.message


def test_taeglicher_abruf(mw, edupage, clock):
    clock.set(datetime(2026, 11, 9, 14, 0, tzinfo=TZ))
    assert klassenbuch.tick(mw) is False                                  # vor 15 Uhr nicht
    clock.set(datetime(2026, 11, 9, 15, 5, tzinfo=TZ))
    assert klassenbuch.tick(mw) is True
    assert klassenbuch.tick(mw) is False                                  # heute schon abgerufen
    clock.set(datetime(2026, 11, 14, 16, 0, tzinfo=TZ))
    assert klassenbuch.tick(mw) is False                                  # Samstag
    clock.set(datetime(2026, 11, 10, 15, 30, tzinfo=TZ))
    assert klassenbuch.tick(mw) is True
    assert len(edupage) == 2


def test_api(client, tmp_path, monkeypatch):  # noqa: F811
    monkeypatch.setattr(klassenbuch, "FETCHER", lambda o, d: LESSONS)
    r = client.get("api/parent/klassenbuch", headers=HP)
    assert r.status_code == 200 and r.json()["configured"] is False
    opts = json.loads((tmp_path / "options.json").read_text())
    opts.update(edupage_username="mia", edupage_password="geheim", edupage_subdomain="schule")
    (tmp_path / "options.json").write_text(json.dumps(opts))
    r = client.post("api/parent/klassenbuch/abrufen", headers=HP)
    assert r.status_code == 200, r.text
    assert "geheim" not in r.text
    klassenbuch._thread.join(5)
    r = client.get("api/parent/klassenbuch", headers=HP)
    assert r.json()["running"] is False and len(r.json()["topics"]) == 3
    r = client.post("api/parent/klassenbuch/freischalten", headers=HP, json={"subject": "biologie", "target": "ringelwuermer"})
    assert r.status_code == 200
    r = client.put("api/parent/settings", headers=HP, json={"klassenbuch_auto": True})
    assert r.status_code == 200


def test_ganzes_schuljahr_je_thema(mw, edupage, monkeypatch):
    more = LESSONS + [
        {"day": "2026-09-14", "period": "5", "subject": "Mathematik", "curriculum": "Terme zusammenfassen"},
        {"day": "2026-09-15", "period": "5", "subject": "Mathematik", "curriculum": "Terme ausklammern - Übungen"},
        {"day": "2026-09-16", "period": "2", "subject": "Biologie", "curriculum": "Regenwurm: Körperbau"},
        {"day": "2026-09-17", "period": "2", "subject": "Biologie", "curriculum": "Wiederholung"},
    ]
    monkeypatch.setattr(klassenbuch, "FETCHER", lambda o, d: more)
    ov = klassenbuch.fetch(mw)
    g = {(x["subject_id"], x["match"]["target"] if x["match"] else None): x for x in ov["topics"]}
    aus = g[("mathe", "term.ausklammern")]
    assert aus["count"] == 2 and aus["first"] == "2026-09-15" and aus["last"] == "2026-11-09"
    assert g[("biologie", "ringelwuermer")]["count"] == 2
    assert g[("biologie", None)]["status"] == "unbekannt"
    assert ov["topics"][0]["status"] == "neu"                               # Neues steht oben
    res = klassenbuch.apply_all(mw, "Papa")
    assert len(res["applied"]) == 3
    cfg = mw.latest_config()["topics"]["terme"]
    assert cfg["status"] == "active"
    assert cfg["subtopics"]["term.zusammenfassen"]["status"] == "active"   # im September dran: frei
    assert mw.lehrstoff()["focus"].keys() == {"term.ausklammern"}           # letzte Woche: Lehrstoff der Woche
    assert {x["status"] for x in res["topics"]} == {"frei", "unbekannt"}


def test_edupage_anbindung_mit_attrappe(monkeypatch):
    """Prüft den echten Abrufweg (Anmeldung, Kind wählen, Stunden lesen) mit einer nachgebauten Bibliothek."""
    import sys
    import types
    from datetime import date, time
    from types import SimpleNamespace as NS

    log = []

    class Edupage:
        def __init__(self, request_timeout=5):
            self.uid = "Student123"

        def login(self, user, pw, sub):
            log.append(("login", user, sub))
            if user == "eltern":
                self.uid = "Rodic456"
            return None

        def get_user_id(self):
            return self.uid

        def get_students(self):
            return [NS(name="Mia Muster", person_id=1), NS(name="Max Muster", person_id=2)]

        def switch_to_child(self, child):
            log.append(("child", child.name))

        def get_my_timetable(self, d):
            if d.weekday() == 2:
                raise RuntimeError("kein Plan")
            return NS(lessons=[
                NS(period=5, start_time=time(11, 40), subject=NS(name="Mathematik"), curriculum="Terme ausklammern",
                   is_cancelled=False),
                NS(period=6, start_time=time(12, 25), subject=NS(name="Sport"), curriculum=None, is_cancelled=False),
                NS(period=7, start_time=time(13, 0), subject=NS(name="Physik"), curriculum="Linsen", is_cancelled=True),
                NS(period=None, start_time=time(8, 0), subject=None, curriculum="Wandertag", is_cancelled=False)])

    monkeypatch.setitem(sys.modules, "edupage_api", types.SimpleNamespace(Edupage=Edupage))
    days = [date(2026, 11, 16), date(2026, 11, 18)]
    rows = klassenbuch.edupage_fetch({"username": "mia", "password": "x", "subdomain": "https://schule.edupage.org/",
                                      "child": ""}, days)
    assert log[0] == ("login", "mia", "schule")
    assert rows == [{"day": "2026-11-16", "period": "5", "subject": "Mathematik", "curriculum": "Terme ausklammern"},
                    {"day": "2026-11-16", "period": "6", "subject": "Sport", "curriculum": ""}]
    klassenbuch.edupage_fetch({"username": "eltern", "password": "x", "subdomain": "schule", "child": "mia"}, days)
    assert ("child", "Mia Muster") in log
    with pytest.raises(MathError, match="edupage_child"):
        klassenbuch.edupage_fetch({"username": "eltern", "password": "x", "subdomain": "schule", "child": ""}, days)

    class TwoFactor(Edupage):
        def login(self, *a):
            return object()
    monkeypatch.setitem(sys.modules, "edupage_api", types.SimpleNamespace(Edupage=TwoFactor))
    with pytest.raises(MathError, match="Zwei-Faktor"):
        klassenbuch.edupage_fetch({"username": "mia", "password": "x", "subdomain": "schule", "child": ""}, days)


def test_echte_eintraege_lektuere_und_vertretung(mw, edupage, monkeypatch):
    """Einträge, wie sie in einem echten Klassenbuch stehen (0.1.13)."""
    real = [
        ("2026-10-07", "Deutsch", "Krabat Einführung"), ("2026-10-26", "Deutsch", "Krabat - eine Name mit Bedeutung"),
        ("2026-10-27", "Deutsch", "Krabat Kapitel 1-2"), ("2026-10-28", "Deutsch", "Krabat Kapitel 3-4"),
        ("2026-11-04", "Deutsch", "Kapitel 4 „Wege im Traum“ / Kapitel 5"),
        ("2026-11-13", "Deutsch", "(Vertretung) Diegel: Figurencharakterisierung Merkstoff"),
        ("2026-11-12", "Deutsch", "Test Kommasetzung"),
        ("2026-09-28", "Physik", "(Vertretung) Sabri: Verlängerung des Metalls"), ("2026-09-18", "Physik", "Ausdehnung"),
        ("2026-09-11", "Physik", "Thermometer"), ("2026-09-04", "Physik", "Wärmeübertragung"),
        ("2026-10-09", "Physik", "Leidenfrost Effekt Experiment"), ("2026-11-06", "Physik", "LK Thermo"),
        ("2026-08-28", "Chemie", "Einführung AP, Belehrung"), ("2026-10-09", "Chemie", "LZK Laborführerschein"),
        ("2026-08-21", "Chemie", "Einführung Arbeitsplan"),
        ("2026-08-24", "Biologie", "Einführung Biologie/ Merkmale des Lebens"),
        ("2026-09-29", "Geografie", "Plattenbewegungen"),
    ]
    monkeypatch.setattr(klassenbuch, "FETCHER", lambda o, d: [
        {"day": a, "period": str(i), "subject": b, "curriculum": c} for i, (a, b, c) in enumerate(real)])
    ov = klassenbuch.fetch(mw)
    got = {(g["subject_id"], g["match"]["target"] if g["match"] else g["status"]): g for g in ov["topics"]}
    assert got[("deutsch", "lektuere")]["count"] == 5                     # Krabat: Lektüre, keine Aufgaben
    assert got[("deutsch", "figuren")]["status"] == "neu"
    assert got[("deutsch", "komma")]["status"] == "neu"
    assert got[("physik", "ausdehnung")]["count"] == 2
    assert got[("physik", "temperatur")]["count"] == 2                    # Thermometer, LK Thermo
    assert got[("physik", "waermeuebertragung")]["count"] == 2            # Wärmeübertragung, Leidenfrost
    assert got[("chemie", "labor")]["count"] == 2
    assert got[("chemie", "orga")]["count"] == 1                          # Arbeitsplan
    assert got[("biologie", "kennzeichen")]["status"] == "neu"
    assert got[("geografie", "erdaufbau")]["status"] == "neu"
    assert not [g for g in ov["topics"] if g["status"] == "unbekannt"]
    applied = klassenbuch.apply_all(mw, "Papa")["applied"]
    assert len(applied) == 8 and not any("Lektüre" in a for a in applied)
