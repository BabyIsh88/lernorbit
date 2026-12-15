"""0.1.43: Aufgaben mit Zufallswerten in Physik, Chemie, Geografie, Biologie und Deutsch."""
import json
import random

import pytest

from mathewelt import katalog, katgen, lernwelt


def _answer_for(fmt, data, payload):
    if fmt == "mc":
        return payload["order"].index(data["answer"])
    if fmt == "short":
        return data["answers"][0]
    if fmt == "cloze":
        return [g[0] for g in data["gaps"]]
    if fmt == "tf":
        return data["answer"]
    raise AssertionError(fmt)


@pytest.mark.parametrize("gid", sorted(katgen.GENS))
def test_generator_gueltig_und_loesbar(gid):
    seen = set()
    for i in range(200):
        t = katgen.generate(gid, random.Random(i))
        pack = {"topics": [{"id": "x"}], "tasks": [dict(t, id="a", topic="x")]}
        assert katalog.validate_pack(pack) == [], (gid, t)
        fmt = t["format"]
        data = {k: v for k, v in t.items() if k != "format"}
        pl = katalog.make_payload(fmt, data, random.Random(1))
        assert katalog.check(fmt, data, pl, _answer_for(fmt, data, pl), not data.get("strict"))["correct"], (gid, t)
        if fmt == "mc":
            assert len(set(data["options"])) == len(data["options"]), (gid, t)
        seen.add(json.dumps(t, sort_keys=True, ensure_ascii=False))
    assert len(seen) >= 4, gid  # es gibt wirklich verschiedene Aufgaben


def test_jeder_generator_hat_ein_thema_im_paket():
    for subject in {g["subject"] for g in katgen.GENS.values()}:
        pack = katalog.load_pack(katalog.PACK_DIR / f"{subject}.json")
        topics = {t["id"] for t in pack["topics"]}
        for t in katgen.pack_tasks(subject):
            assert t["topic"] in topics, t


def test_rechnen_genau():
    assert katgen.de(2.5) == "2,5" and katgen.de(12500) == "12.500" and katgen.num(12500) == "12500"
    assert katgen.de(0.125, 2) == "0,13"  # kaufmännisch gerundet
    ok, _ = katalog.text_matches("−10", ["-10 °C"])
    assert ok


def _enable(mw, subject, topic):
    katalog.sync(mw)
    katalog.set_topic(mw, subject, topic, True, "Papa")
    lernwelt.update_subject(mw, subject, {"enabled": True}, "Papa")
    lernwelt.set_plan(mw, {subject: [{"count": 8, "required": False}] * 5}, "sofort", "Papa")


def test_serie_mit_zufallsaufgabe(mw):
    _enable(mw, "physik", "masse_dichte")
    # nur die Zufallsaufgaben übrig lassen, damit sicher eine drankommt
    mw.db.x("UPDATE task_bank SET locked=1 WHERE subject_id='physik' AND format!='gen'")
    s = katalog.start(mw, "physik", "Mia")
    gens = [t for t in s["tasks"] if mw.db.one("SELECT gen FROM lw_tasks WHERE id=?", (t["id"],))["gen"]]
    assert gens, "keine Zufallsaufgabe in der Serie"
    t = gens[0]
    assert t["format"] != "gen" and "solution" not in t
    row = katalog._task_row(mw, t["id"])
    data, pl = json.loads(row["data"]), json.loads(row["payload"])
    # Neuladen zeigt dieselben Werte
    again = katalog.session_view(mw, s["id"])
    assert next(x for x in again["tasks"] if x["id"] == t["id"])["payload"]["q"] == t["payload"]["q"]
    r = katalog.answer(mw, t["id"], _answer_for(row["format"], data, pl))
    assert r["result"]["correct"] and r["task"]["solution"]


def test_elternansicht_zeigt_beispiel(mw):
    katalog.sync(mw)
    cat = katalog.catalog(mw, "chemie")
    gens = [x for t in cat["topics"] for x in t["tasks"] if x["gen"]]
    assert len(gens) == sum(1 for g in katgen.GENS.values() if g["subject"] == "chemie")
    assert all(x["format"] != "gen" and x["solution"] for x in gens)


def test_zufallsaufgabe_sperren(mw):
    _enable(mw, "physik", "masse_dichte")
    for gid in ("phy.dichte", "phy.dichte_masse", "phy.dichte_volumen"):
        katalog.set_task_locked(mw, "gen." + gid, True, "Papa")
    s = katalog.start(mw, "physik", "Mia")
    assert not any(mw.db.one("SELECT gen FROM lw_tasks WHERE id=?", (t["id"],))["gen"] for t in s["tasks"])
