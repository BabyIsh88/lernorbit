"""Lernwelt 0.1.10: Abzeichen und Wochenziele für alle Fächer."""

from datetime import datetime

from conftest import solve
from mathewelt import badges, goals, katalog, lernwelt
from mathewelt.clock import TZ

from test_abschluss import HK, client  # noqa: F401
from test_katalog import correct_answer, wrong_answer

PLAN5 = [{"count": 5, "required": True}] * 5


def ready(mw, subject, topics, days=PLAN5):
    for t in topics:
        katalog.set_topic(mw, subject, t, True, "Papa")
    lernwelt.update_subject(mw, subject, {"enabled": True}, "Papa")
    lernwelt.set_plan(mw, {subject: days}, "sofort", "Papa")


def play(mw, subject, wrong=0):
    s = katalog.start(mw, subject, "Mia")
    for i, t in enumerate(s["tasks"]):
        if i < wrong:
            katalog.answer(mw, t["id"], wrong_answer(mw, t))
            katalog.answer(mw, t["id"], wrong_answer(mw, t))
        else:
            katalog.answer(mw, t["id"], correct_answer(mw, t))
    return katalog.session_view(mw, s["id"])


def test_wochenziel_je_fach_nach_lernplan(mw):
    ready(mw, "biologie", ["mikroskop"], [{"count": 5, "required": True}, {"count": 0, "required": False}] * 2
          + [{"count": 5, "required": True}])
    g = {x["code"]: x for x in goals.week_goals(mw)["goals"]}
    assert g["fach:biologie"]["target"] == 3 and g["fach:biologie"]["value"] == 0      # Mo, Mi, Fr
    assert g["fach:biologie"]["title"] == "Biologie: 3 Sterne sammeln"
    assert g["sterne"]["title"].startswith("Mathe: ")
    play(mw, "biologie")
    g = {x["code"]: x for x in goals.week_goals(mw)["goals"]}
    assert g["fach:biologie"]["value"] == 1


def test_kein_fachziel_ohne_plan_oder_ausgeschaltet(mw):
    katalog.set_topic(mw, "biologie", "zellen", True, "Papa")
    codes = [x["code"] for x in goals.week_goals(mw)["goals"]]
    assert codes == ["sterne", "blitz"]                                  # Fach aus: Mathe-Ziel ohne Vorsilbe
    assert goals.week_goals(mw)["goals"][0]["title"] == "4 Sterne sammeln"
    lernwelt.update_subject(mw, "biologie", {"enabled": True}, "Papa")   # an, aber kein Plan
    assert "fach:biologie" not in [x["code"] for x in goals.week_goals(mw)["goals"]]


def test_fach_abzeichen_erster_stern_und_fehlerfrei(mw):
    ready(mw, "biologie", ["mikroskop"])
    v = play(mw, "biologie")
    new = {b["code"]: b for b in v["result"]["badges_new"]}
    assert "fach:biologie:1" in new and "fach:biologie:fehlerfrei" in new
    assert new["fach:biologie:1"]["name"] == "Biologie-Start"
    assert new["fach:biologie:1"]["icon"] == "leaf" and new["fach:biologie:1"]["color"] == "teal"
    assert "faecher_3" not in new


def test_fehlerfrei_nicht_bei_fehlern_und_fehlerheft_ziel(mw, clock):
    ready(mw, "biologie", ["mikroskop"])
    play(mw, "biologie", wrong=1)
    assert "fach:biologie:fehlerfrei" not in badges.earned_codes(mw)
    clock.set(datetime(2026, 11, 10, 15, 0, tzinfo=TZ))                  # Fehler ist nach 1 Tag fällig
    g = {x["code"]: x for x in goals.week_goals(mw)["goals"]}
    assert g["fehlerheft"]["target"] == 1 and g["fehlerheft"]["value"] == 0
    play(mw, "biologie")
    g = {x["code"]: x for x in goals.week_goals(mw)["goals"]}
    assert g["fehlerheft"]["value"] == 1                                 # nächste Runde ist noch diese Woche fällig


def test_profi_je_thema(mw, clock):
    ready(mw, "biologie", ["mikroskop"])
    for day in (9, 10):
        clock.set(datetime(2026, 11, day, 15, 0, tzinfo=TZ))
        play(mw, "biologie")
    assert "profi:biologie:mikroskop" in badges.earned_codes(mw)            # 10 hintereinander richtig
    b = badges.describe(mw, "profi:biologie:mikroskop")
    assert b["name"].startswith("Profi: Mikroskop") and b["icon"] == "leaf"


def test_vielseitig_und_alles_erledigt(mw):
    ready(mw, "biologie", ["mikroskop"])
    ready(mw, "physik", ["kraft"])
    play(mw, "biologie")
    play(mw, "physik")
    codes = badges.earned_codes(mw)
    assert "faecher_3" not in codes and "alles_geschafft" not in codes   # Mathe fehlt noch
    v = mw.start_today("mia")
    solve(mw, v["id"])
    codes = badges.earned_codes(mw)
    assert {"faecher_3", "alles_geschafft"} <= codes
    assert "faecher_alle" in codes                                       # alle eingeschalteten Fächer mit Stern


def test_katalog_zeigt_offene_fach_abzeichen(mw):
    ready(mw, "chemie", ["atombau"])
    items = {b["code"]: b for b in badges.catalog(mw)}
    assert "fach:chemie:10" in items and not items["fach:chemie:10"]["earned"]
    assert items["fach:chemie:10"]["name"] == "Chemie-Fan" and items["fach:chemie:10"]["icon"] == "stars"
    assert "profi:chemie:atombau" not in items                           # erst sichtbar, wenn verdient
    assert not any(c.startswith("fach:deutsch") for c in items)          # ausgeschaltete Fächer nicht


def test_startseite_liefert_wochenziele(client):
    from mathewelt import app as appmod
    ready(appmod.state.mw, "biologie", ["mikroskop"])
    r = client.get("/api/child/lernwelt", headers=HK)
    assert r.status_code == 200
    g = r.json()["goals"]                                                # echtes Datum: am Wochenende ohne Fachziel
    assert g["total"] == len(g["goals"]) and any(x["code"] == "blitz" for x in g["goals"])
