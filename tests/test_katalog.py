"""Lernorbit 0.1.2: Aufgabenkatalog, Aufgabenformate, Fachserien, Elternprüfung, Biologie-Paket."""

import json
import random
from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from mathewelt import app as appmod, auth, katalog, lernwelt
from mathewelt.clock import TZ
from mathewelt.service import MathError

PLAN5 = [{"count": 5, "required": True}] * 5


def bio_ready(mw, topics=("zellen", "insekten"), count=5, success=None):
    for t in topics:
        katalog.set_topic(mw, "biologie", t, True, "Papa")
    lernwelt.update_subject(mw, "biologie", {"enabled": True, **({"success_pct": success} if success else {})}, "Papa")
    lernwelt.set_plan(mw, {"biologie": [{"count": count, "required": True}] * 5}, "sofort", "Papa")


def correct_answer(mw, task):
    """Richtige Antwort aus Sicht des Tablets (gemischte Reihenfolgen beachten)."""
    row = katalog._task_row(mw, task["id"])
    data, pl = json.loads(row["data"]), json.loads(row["payload"])
    f = row["format"]
    if f == "mc":
        return pl["order"].index(data["answer"])
    if f == "multi":
        return [pl["order"].index(i) for i in data["answer"]]
    if f == "tf":
        return data["answer"]
    if f == "short":
        return data["answers"][0]
    if f == "cloze":
        return [g[0] for g in data["gaps"]]
    if f == "match":
        return {str(i): pl["rights"].index(r) for i, (_, r) in enumerate(data["pairs"])}
    if f == "order":
        return [pl["items"].index(x) for x in data["items"]]
    if f == "image":
        return data["answer"]
    return "Meine eigene Antwort in ganzen Sätzen."


def wrong_answer(mw, task):
    row = katalog._task_row(mw, task["id"])
    f = row["format"]
    good = correct_answer(mw, task)
    return {"mc": (good + 1) % len(json.loads(row["payload"])["options"]) if f == "mc" else None,
            "multi": [], "tf": not good if f == "tf" else None, "short": "xyz", "cloze": ["xyz"] * 9,
            "match": {}, "order": list(reversed(good)) if f == "order" else None,
            "image": "gibtsnicht", "free": "Weiß nicht."}[f]


# ------------------------------------------------------------------ Paket


def test_biologie_paket_ist_gueltig():
    pack = katalog.load_pack(katalog.PACK_DIR / "biologie.json")
    assert katalog.validate_pack(pack) == []
    assert len(pack["tasks"]) >= 100
    assert {t["id"] for t in pack["topics"]} >= {"zellen", "insekten", "sinne_nerven", "ernaehrung", "pubertaet"}
    assert [t for t in pack["topics"] if t.get("sensitive")] == [t for t in pack["topics"] if t["id"] == "pubertaet"]
    formats = {t["format"] for t in pack["tasks"]}
    assert formats == katalog.FORMATS - {"gen"}  # Zufallsaufgaben kommen aus katgen


def test_bilder_haben_alle_bereiche():
    pack = katalog.load_pack(katalog.PACK_DIR / "biologie.json")
    bilder = katalog.PACK_DIR.parent.parent.parent / "frontend" / "bilder"
    for t in pack["tasks"]:
        if t["format"] == "image":
            svg = (bilder / f"{t['image']}.svg").read_text()
            for region in t["regions"]:
                assert f'data-region="{region}"' in svg, (t["id"], region)


def test_paket_pruefung_findet_fehler():
    bad = {"subject": "biologie", "topics": [{"id": "a", "name": "A"}], "tasks": [
        {"id": "x", "topic": "a", "format": "mc", "q": "?", "options": ["a"], "answer": 3, "explain": "e"},
        {"id": "x", "topic": "b", "format": "cloze", "q": "___ ___", "gaps": [["a"]], "explain": "e"},
        {"id": "y", "topic": "a", "format": "free", "q": "?"}]}
    probs = " ".join(katalog.validate_pack(bad))
    assert "doppelte Kennung" in probs and "unbekanntes Thema" in probs and "Lücken" in probs and "Musterlösung" in probs


def test_sync_alle_themen_aus_und_freigaben_bleiben(mw):
    katalog.sync(mw)
    assert mw.db.one("SELECT COUNT(*) c FROM subject_topics WHERE enabled=1")["c"] == 0
    assert katalog.available_count(mw, "biologie") == 0
    assert not lernwelt.has_tasks(mw, "biologie")
    katalog.set_topic(mw, "biologie", "zellen", True, "Papa")
    mw._packs_synced = False
    katalog.sync(mw)
    assert mw.db.one("SELECT enabled FROM subject_topics WHERE id='zellen'")["enabled"] == 1
    assert katalog.available_count(mw, "biologie") == mw.db.one("SELECT COUNT(*) c FROM task_bank WHERE topic_id='zellen' AND retired=0")["c"]


# ------------------------------------------------------------------ Prüfregeln


def test_textvergleich():
    assert katalog.text_matches("Zellkern", ["Zellkern"]) == (True, False)
    assert katalog.text_matches("  der zellkern. ", ["Zellkern"]) == (True, False)
    assert katalog.text_matches("Zelkern", ["Zellkern"]) == (True, True)            # ein Tippfehler
    assert katalog.text_matches("Zelkern", ["Zellkern"], tolerant=False) == (False, False)
    assert katalog.text_matches("Haus", ["Hans"]) == (False, False)                # kurze Wörter genau
    assert katalog.text_matches("", ["x"]) == (False, False)


def test_alle_formate_pruefen():
    rng = random.Random(1)
    cases = [
        ("mc", {"q": "?", "options": ["a", "b", "c"], "answer": 2}),
        ("multi", {"q": "?", "options": ["a", "b", "c", "d"], "answer": [0, 3]}),
        ("order", {"q": "?", "items": ["1", "2", "3", "4"]}),
        ("match", {"q": "?", "pairs": [["A", "a"], ["B", "b"], ["C", "c"]]}),
    ]
    for fmt, data in cases:
        pl = katalog.make_payload(fmt, data, rng)
        assert "answer" not in pl and "pairs" not in pl
        if fmt == "mc":
            good, bad = pl["order"].index(2), pl["order"].index(0)
        elif fmt == "multi":
            good, bad = [pl["order"].index(0), pl["order"].index(3)], [pl["order"].index(0)]
        elif fmt == "order":
            assert pl["items"] != data["items"]                  # nie schon richtig sortiert
            good, bad = [pl["items"].index(x) for x in data["items"]], list(range(4))
        else:
            good = {str(i): pl["rights"].index(r) for i, (_, r) in enumerate(data["pairs"])}
            bad = {**good, "0": good["1"]}
        assert katalog.check(fmt, data, pl, good)["correct"], fmt
        assert not katalog.check(fmt, data, pl, bad)["correct"], fmt
        assert not katalog.check(fmt, data, pl, None)["correct"], fmt
    assert katalog.check("tf", {"answer": False}, {}, False)["correct"]
    assert not katalog.check("tf", {"answer": False}, {}, "false")["correct"]
    cl = {"gaps": [["Zwitter"], ["Haut"]]}
    r = katalog.check("cloze", cl, {}, ["Zwitter", "Hand"])
    assert not r["correct"] and r["parts"] == [True, False]
    assert katalog.check("image", {"answer": "zellkern"}, {}, "zellkern")["correct"]
    assert not katalog.check("image", {"answer": "zellkern"}, {}, "vakuole")["correct"]


# ------------------------------------------------------------------ Serien


def test_fach_ohne_freigabe_und_plan(mw):
    with pytest.raises(MathError):
        lernwelt.update_subject(mw, "biologie", {"enabled": True}, "Papa")
    katalog.set_topic(mw, "biologie", "zellen", True, "Papa")
    lernwelt.update_subject(mw, "biologie", {"enabled": True}, "Papa")
    with pytest.raises(MathError) as e:
        katalog.start(mw, "biologie", "Mia")
    assert "nicht auf dem Plan" in str(e.value)
    with pytest.raises(MathError):
        katalog.start(mw, "mathe", "Mia")


def test_serie_ohne_loesung_auf_dem_tablet(mw):
    bio_ready(mw)
    s = katalog.start(mw, "biologie", "Mia")
    assert s["total"] == 5 and s["status"] == "open"
    assert katalog.start(mw, "biologie", "Mia")["id"] == s["id"]          # idempotent
    blob = json.dumps(s["tasks"])
    for t in s["tasks"]:
        assert "solution" not in t and "explain" not in t
        assert "order" not in t["payload"]
    assert '"answer": 0' not in blob and '"answers"' not in blob and '"gaps": [' not in blob


def test_zwei_versuche_mit_tipp(mw):
    bio_ready(mw, topics=("mikroskop",), count=3)
    s = katalog.start(mw, "biologie", "Mia")
    t = next(x for x in s["tasks"] if x["format"] != "free")
    r = katalog.answer(mw, t["id"], wrong_answer(mw, t))
    assert r["result"]["correct"] is False and not r["task"]["done"] and r["task"]["hint"]
    r = katalog.answer(mw, t["id"], correct_answer(mw, t))
    assert r["task"]["done"] and r["task"]["final_correct"] == 1 and r["task"]["first_correct"] == 0
    assert r["task"]["solution"] and r["task"]["explain"]


def test_stern_bei_erfolg_und_nur_einmal(mw):
    bio_ready(mw, topics=("zellen", "insekten", "mikroskop"), count=5)
    s = katalog.start(mw, "biologie", "Mia")
    for t in s["tasks"]:
        r = katalog.answer(mw, t["id"], correct_answer(mw, t))
        if r["result"].get("review"):
            katalog.review(mw, t["id"], True, "", "Papa")
    v = katalog.session_view(mw, s["id"])
    assert v["status"] == "completed" and v["result"]["success"] and v["result"]["star"]
    assert mw.star_balance("biologie") == 1 and mw.star_balance("mathe") == 0
    assert katalog.status_for_today(mw, "biologie") == "geschafft"
    # gleiche Serie nochmal beantworten bucht nichts
    with pytest.raises(MathError):
        katalog.answer(mw, s["tasks"][0]["id"], "x")
    assert mw.star_balance("biologie") == 1


def test_kein_stern_unter_erfolgsregel(mw):
    bio_ready(mw, topics=("mikroskop", "zellen"), count=5, success=80)
    s = katalog.start(mw, "biologie", "Mia")
    for i, t in enumerate(s["tasks"]):
        if t["format"] == "free":
            katalog.answer(mw, t["id"], "Antwort")
            katalog.review(mw, t["id"], i >= 2, "", "Papa")
            continue
        ans = correct_answer(mw, t) if i >= 2 else wrong_answer(mw, t)
        katalog.answer(mw, t["id"], ans)
        if i < 2:
            katalog.answer(mw, t["id"], wrong_answer(mw, t))
    v = katalog.session_view(mw, s["id"])
    assert v["result"]["final_correct"] == 3 and v["result"]["pct"] == 60 and not v["result"]["success"]
    assert mw.star_balance("biologie") == 0


def test_nachbearbeitung_zaehlt_nicht(mw):
    bio_ready(mw, topics=("mikroskop",), count=5)
    lernwelt.update_subject(mw, "biologie", {"retry_counts": False, "success_pct": 100}, "Papa")
    s = katalog.start(mw, "biologie", "Mia")
    first = s["tasks"][0]
    katalog.answer(mw, first["id"], wrong_answer(mw, first))
    katalog.answer(mw, first["id"], correct_answer(mw, first))
    for t in s["tasks"][1:]:
        katalog.answer(mw, t["id"], correct_answer(mw, t))
    v = katalog.session_view(mw, s["id"])
    assert v["result"]["final_correct"] == 5 and v["result"]["first_correct"] == 4 and not v["result"]["success"]


def test_elternpruefung_haelt_den_stern_zurueck(mw):
    bio_ready(mw, topics=("insekten",), count=25)                  # 25 = alle Aufgaben des Themas (24 + 1 Zufallsaufgabe)
    s = katalog.start(mw, "biologie", "Mia")
    free = [t for t in s["tasks"] if t["format"] == "free"]
    assert free, "Das Thema hat eine freie Antwort"
    for t in s["tasks"]:
        katalog.answer(mw, t["id"], correct_answer(mw, t))
    assert katalog.session_view(mw, s["id"])["status"] == "review"
    assert katalog.status_for_today(mw, "biologie") == "pruefung"
    assert mw.star_balance("biologie") == 0
    pend = katalog.pending_reviews(mw)
    assert len(pend) == len(free) and pend[0]["model"]
    for t in free:
        katalog.review(mw, t["id"], True, "Gut erklärt", "Papa")
    v = katalog.session_view(mw, s["id"])
    assert v["status"] == "completed" and mw.star_balance("biologie") == 1
    with pytest.raises(MathError):
        katalog.review(mw, free[0]["id"], False, "", "Papa")
    assert any(t["review_note"] == "Gut erklärt" for t in v["tasks"])


def test_gesperrte_aufgaben_und_themen(mw):
    katalog.set_topic(mw, "biologie", "mikroskop", True, "Papa")
    ids = [r["id"] for r in mw.db.q("SELECT id FROM task_bank WHERE topic_id='mikroskop' ORDER BY id")]
    for tid in ids[:-2]:                                    # alle bis auf zwei sperren
        katalog.set_task_locked(mw, tid, True, "Papa")
    assert katalog.available_count(mw, "biologie") == 2
    lernwelt.update_subject(mw, "biologie", {"enabled": True}, "Papa")
    lernwelt.set_plan(mw, {"biologie": PLAN5}, "sofort", "Papa")
    s = katalog.start(mw, "biologie", "Mia")
    assert s["total"] == 2                                   # nur freigegebene, nicht gesperrte Aufgaben
    assert {katalog._task_row(mw, t["id"])["bank_id"] for t in s["tasks"]} == set(ids[-2:])
    # letztes Thema aus: Fach schaltet sich mit aus
    katalog.set_topic(mw, "biologie", "mikroskop", False, "Papa")
    assert not mw.db.one("SELECT enabled FROM subjects WHERE id='biologie'")["enabled"]


def test_wiederholung_falscher_aufgaben(mw, clock):
    bio_ready(mw, topics=("zellen", "insekten", "wirbellose", "weichtiere"), count=5)
    s = katalog.start(mw, "biologie", "Mia")
    wrong = next(t for t in s["tasks"] if t["format"] != "free")     # freie Antworten bewerten die Eltern
    katalog.answer(mw, wrong["id"], wrong_answer(mw, wrong))
    katalog.answer(mw, wrong["id"], wrong_answer(mw, wrong))
    bank_wrong = katalog._task_row(mw, wrong["id"])["bank_id"]
    first_ids = {katalog._task_row(mw, t["id"])["bank_id"] for t in s["tasks"]}
    clock.set(datetime(2026, 11, 10, 15, 0, tzinfo=TZ))
    s2 = katalog.start(mw, "biologie", "Mia")
    ids2 = {katalog._task_row(mw, t["id"])["bank_id"] for t in s2["tasks"]}
    assert bank_wrong in ids2                                 # falsch Gelöstes kommt wieder
    assert len(ids2 & first_ids) == 1                         # sonst neue Aufgaben


def test_alte_serie_nicht_mehr_bearbeitbar(mw, clock):
    bio_ready(mw)
    s = katalog.start(mw, "biologie", "Mia")
    clock.set(datetime(2026, 11, 10, 0, 30, tzinfo=TZ))       # bis 1 Uhr geht es noch
    katalog.answer(mw, s["tasks"][0]["id"], correct_answer(mw, s["tasks"][0]))
    clock.set(datetime(2026, 11, 10, 15, 0, tzinfo=TZ))
    with pytest.raises(MathError):
        katalog.answer(mw, s["tasks"][1]["id"], correct_answer(mw, s["tasks"][1]))


def test_tagesplan_zeigt_fachstatus(mw):
    bio_ready(mw)
    t = {i["subject"]: i for i in lernwelt.today_plan(mw)["items"]}
    assert t["biologie"]["status"] == "offen" and t["biologie"]["enabled"]
    katalog.start(mw, "biologie", "Mia")
    t = {i["subject"]: i for i in lernwelt.today_plan(mw)["items"]}
    assert t["biologie"]["status"] == "in_arbeit"


def test_neu_anfangen_laesst_fachserien_in_ruhe(mw):
    bio_ready(mw)
    katalog.start(mw, "biologie", "Mia")
    mw.reset_progress("Papa", keep_stars=False)
    assert mw.db.one("SELECT COUNT(*) c FROM lw_sessions")["c"] == 1


# ------------------------------------------------------------------ API

ID_P, ID_K = "a1" * 16, "c3" * 16
HP = {"X-Remote-User-Id": ID_P, "X-Remote-User-Name": "papa", "X-Remote-User-Display-Name": "Papa"}
HK = {"X-Remote-User-Id": ID_K, "X-Remote-User-Name": "mia", "X-Remote-User-Display-Name": "Mia"}


@pytest.fixture
def client(tmp_path, monkeypatch):
    (tmp_path / "options.json").write_text(json.dumps({"parent_users": [ID_P], "child_user": ID_K}))
    monkeypatch.delenv("MATHEWELT_DEV", raising=False)
    monkeypatch.delenv("SUPERVISOR_TOKEN", raising=False)
    monkeypatch.setattr(appmod, "DATA_DIR", tmp_path)
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    with TestClient(appmod.app) as c:
        yield c


def test_api_katalog_und_rechte(client):
    assert client.get("/api/parent/katalog/biologie", headers=HK).status_code == 403
    assert client.put("/api/parent/katalog/biologie/topics/zellen", headers=HK, json={"enabled": True}).status_code == 403
    assert client.get("/api/parent/reviews", headers=HK).status_code == 403
    kat = client.get("/api/parent/katalog/biologie", headers=HP).json()
    assert kat["available"] == 0 and len([t for t in kat["topics"] if t["grade"] == "7/8"]) == 13 and kat["topics"][0]["tasks"][0]["solution"]
    r = client.put("/api/parent/katalog/biologie/topics/zellen", headers=HP, json={"enabled": True})
    assert r.status_code == 200 and r.json()["available"] == next(len(t["tasks"]) for t in kat["topics"] if t["id"] == "zellen")
    assert client.put("/api/parent/subjects/biologie", headers=HP, json={"enabled": True}).status_code == 200
    assert client.put("/api/parent/settings", headers=HP, json={"fach_anzahl_auto": False}).status_code == 200
    assert client.put("/api/parent/lernplan", headers=HP, json={"plans": {"biologie": PLAN5}, "ab": "sofort"}).status_code == 200
    page = client.get("/api/child/fach/biologie", headers=HK).json()
    if page["plan"]["status"] == "frei":
        return                                                # Testlauf am Wochenende
    s = client.post("/api/child/fach/biologie/start", headers=HK).json()
    assert s["total"] == 5 and "solution" not in json.dumps(s)
    t = s["tasks"][0]
    r = client.post(f"/api/child/fach/task/{t['id']}/answer", headers=HK, json={"answer": None})
    assert r.status_code in (200, 400)
    assert client.get("/api/child/fach/mathe", headers=HK).status_code == 404


def test_tausendertrenner_leerzeichen():
    from mathewelt.katalog import text_matches
    assert text_matches("3 200 Mrd. €", ["3200 Mrd. €"])[0]
    assert text_matches("1 000 000", ["1000000"])[0]
    assert not text_matches("1 2", ["12"])[0]
