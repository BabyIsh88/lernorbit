"""Lernorbit 0.1.6: Deutsch-Paket mit Lesetexten und genauer Rechtschreibprüfung."""

from mathewelt import katalog, lernwelt

from test_katalog import correct_answer


def pack():
    return katalog.load_pack(katalog.PACK_DIR / "deutsch.json")


def deutsch_ready(mw, topics, count=5):
    for t in topics:
        katalog.set_topic(mw, "deutsch", t, True, "Papa")
    lernwelt.update_subject(mw, "deutsch", {"enabled": True}, "Papa")
    lernwelt.set_plan(mw, {"deutsch": [{"count": count, "required": True}] * 5}, "sofort", "Papa")


def test_deutsch_paket_ist_gueltig():
    p = pack()
    assert katalog.validate_pack(p) == []
    assert len(p["tasks"]) >= 200
    ids = {t["id"] for t in p["topics"]}
    assert {"aktiv_passiv", "konjunktiv", "saetze", "komma", "rechtschreibung", "epik", "lyrik", "stilmittel", "sachtexte",
            "schreiben", "textverstehen"} <= ids
    for topic in ids:
        assert sum(t["topic"] == topic for t in p["tasks"]) >= 10, topic
    w56 = {t["id"] for t in p["topics"] if t.get("grade") == "5/6"}
    assert w56 == {"wortarten", "zeitformen", "satzglieder"}
    assert sum(1 for t in p["tasks"] if t.get("text")) >= 25
    assert sum(1 for t in p["tasks"] if t["format"] == "free") >= 3


def test_rechtschreibung_ist_genau():
    tm = katalog.text_matches
    assert tm("dass", ["dass"], exact=True)[0]
    assert not tm("das", ["dass"], exact=True)[0]
    assert not tm("Dass", ["dass"], exact=True)[0]
    assert not tm("Strase", ["Straße"], exact=True)[0]
    assert tm(" Lesen ", ["Lesen"], exact=True)[0]
    # ohne exact bleibt die Toleranz wie bisher
    assert tm("Dass", ["dass"])[0]
    t = next(t for t in pack()["tasks"] if t["q"].startswith("Setze „das“ oder „dass“ ein: Ich glaube"))
    assert t["exact"] is True
    ok = katalog.check("cloze", t, {}, ["dass", "das"])
    bad = katalog.check("cloze", t, {}, ["das", "das"])
    assert ok["correct"] and not bad["correct"]


def test_lesetext_kommt_mit(mw):
    deutsch_ready(mw, ("textverstehen",), count=5)
    s = katalog.start(mw, "deutsch", "Nele")
    assert all("Ben" in t["payload"]["text"] or "Lukas" in t["payload"]["text"] for t in s["tasks"] if t["payload"].get("text"))
    assert any(t["payload"].get("text") for t in s["tasks"])


def test_serie_laeuft_durch(mw):
    deutsch_ready(mw, ("rechtschreibung", "komma"), count=10)
    s = katalog.start(mw, "deutsch", "Nele")
    for t in s["tasks"]:
        r = katalog.answer(mw, t["id"], correct_answer(mw, t))
        assert r["result"]["correct"], t["id"]
    assert mw.db.one("SELECT status FROM lw_sessions WHERE subject_id='deutsch'")["status"] == "completed"


def test_alle_themen_starten_aus(mw):
    katalog.sync(mw)
    assert mw.db.one("SELECT COUNT(*) c FROM subject_topics WHERE subject_id='deutsch' AND enabled=1")["c"] == 0
    assert not lernwelt.has_tasks(mw, "deutsch")
    katalog.set_topic(mw, "deutsch", "lyrik", True, "Papa")
    assert lernwelt.has_tasks(mw, "deutsch")
