"""Lernorbit 0.1.8 (Abschluss): Fehlerheft und „Hatten wir noch nicht“ für alle Fächer, dazu Tests für Rechte,
Neustart, Wochenwechsel, Update und Wiederherstellung."""

import json
import shutil
import sqlite3
from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from conftest import solve
from mathewelt import app as appmod
from mathewelt import auth, katalog, lernwelt
from mathewelt.clock import TZ
from mathewelt.db import Database
from mathewelt.service import MathError, Mathewelt

from test_katalog import correct_answer, wrong_answer

TOPICS = ("bakterien_viren", "weichtiere")


def bio_ready(mw, topics=TOPICS, count=5):
    for t in topics:
        katalog.set_topic(mw, "biologie", t, True, "Papa")
    lernwelt.update_subject(mw, "biologie", {"enabled": True}, "Papa")
    lernwelt.set_plan(mw, {"biologie": [{"count": count, "required": True}] * 5}, "sofort", "Papa")


def play(mw, wrong_ids=(), wrong_first=0):
    """Heutige Biologie-Serie bearbeiten. Aufgaben aus wrong_ids (Bank-Kennung) bzw. die ersten wrong_first
    Aufgaben werden zweimal falsch beantwortet."""
    s = katalog.start(mw, "biologie", "Mia")
    for i, t in enumerate(s["tasks"]):
        bank = katalog._task_row(mw, t["id"])["bank_id"]
        if bank in wrong_ids or i < wrong_first:
            for _ in range(2):
                katalog.answer(mw, t["id"], wrong_answer(mw, t))
        else:
            katalog.answer(mw, t["id"], correct_answer(mw, t))
    return katalog.session_view(mw, s["id"])


def bank_of(mw, task):
    return katalog._task_row(mw, task["id"])["bank_id"]


def next_day(clock, days=1):
    clock.advance(days=days)


# ------------------------------------------------------------------ Fehlerheft


def test_falsche_aufgabe_kommt_nach_1_3_7_tagen_wieder(mw, clock):
    bio_ready(mw)
    s = play(mw, wrong_first=1)
    first = s["tasks"][0]
    bank = bank_of(mw, first)
    item = mw.db.one("SELECT * FROM lw_review WHERE bank_id=?", (bank,))
    assert item["status"] == "open" and item["due_day"] == "2026-11-10" and item["stage"] == 0
    for days, stage, due in ((1, 1, "2026-11-13"), (3, 2, "2026-11-20")):
        next_day(clock, days)
        s = katalog.start(mw, "biologie", "Mia")
        fh = [t for t in s["tasks"] if t["fehlerheft"]]
        assert [bank_of(mw, t) for t in fh] == [bank]
        play(mw)
        item = mw.db.one("SELECT * FROM lw_review WHERE id=?", (item["id"],))
        assert item["stage"] == stage and item["due_day"] == due, days
    next_day(clock, 7)
    play(mw)
    assert mw.db.one("SELECT status FROM lw_review WHERE id=?", (item["id"],))["status"] == "done"
    assert katalog.fh_summary(mw)["biologie"] == {"open": 0, "due": 0, "done": 1, "dropped": 0, "name": "Biologie"}


def test_wieder_falsch_beginnt_von_vorn_und_wird_aufgegeben(mw, clock):
    bio_ready(mw)
    s = play(mw, wrong_first=1)
    bank = bank_of(mw, s["tasks"][0])
    for n in (1, 2, 3):
        next_day(clock)
        if clock.today().weekday() >= 5:
            next_day(clock, 7 - clock.today().weekday())
        play(mw, wrong_ids={bank})
        item = mw.db.one("SELECT * FROM lw_review WHERE bank_id=? ORDER BY id DESC", (bank,))
        if n < 3:
            assert item["status"] == "open" and item["tries"] == n and item["stage"] == 0
    assert item["status"] == "dropped"


def test_fehlerheft_hoechstens_vier_je_serie_und_nicht_aus_gesperrten(mw, clock):
    bio_ready(mw, count=8)
    s = play(mw, wrong_first=5)
    banks = [bank_of(mw, t) for t in s["tasks"][:5]]
    katalog.set_task_locked(mw, banks[0], True, "Papa")
    next_day(clock)
    s = katalog.start(mw, "biologie", "Mia")
    fh = [bank_of(mw, t) for t in s["tasks"] if t["fehlerheft"]]
    assert len(fh) == 4 and banks[0] not in fh   # 0.1.31: 4 statt 3
    mw.update_settings({"review_per_day": 0}, "Papa")
    assert mw.db.one("SELECT COUNT(*) c FROM lw_review WHERE status='open'")["c"] == 5


def test_richtig_beim_ersten_versuch_kommt_nicht_ins_fehlerheft(mw):
    bio_ready(mw)
    play(mw)
    assert mw.db.one("SELECT COUNT(*) c FROM lw_review")["c"] == 0


# ------------------------------------------------------------------ Hatten wir noch nicht


def test_hatten_wir_noch_nicht_tauscht_aus_und_pausiert(mw, ha):
    bio_ready(mw)
    s = katalog.start(mw, "biologie", "Mia")
    t = s["tasks"][0]
    old = katalog._task_row(mw, t["id"])
    v = katalog.not_taught(mw, t["id"], "Mia")
    new = katalog._task_row(mw, t["id"])
    assert new["bank_id"] != old["bank_id"] and new["topic_id"] != old["topic_id"]
    assert v["tasks"][0]["attempts"] == 0 and len(v["tasks"]) == 5
    assert mw.db.one("SELECT paused FROM subject_topics WHERE subject_id='biologie' AND id=?", (old["topic_id"],))["paused"] == 1
    ev = [e for e in ha.events if e[0].endswith("nicht_im_unterricht")][-1][1]
    assert ev["fach"] == "biologie" and ev["unterthema"]
    lst = katalog.not_taught_list(mw)
    assert lst[0]["topic"] == old["topic_id"] and lst[0]["count"] == 1 and lst[0]["examples"]
    # Pausiertes Thema kommt am nächsten Tag nicht dran, bis es freigegeben ist
    assert all(r["topic_id"] != old["topic_id"] for r in katalog._available(mw, "biologie"))
    r = katalog.reactivate_topic(mw, "biologie", old["topic_id"], "Papa")
    assert r["open"] == [] and any(x["topic_id"] == old["topic_id"] for x in katalog._available(mw, "biologie"))


def test_hatten_wir_noch_nicht_hoechstens_dreimal(mw):
    bio_ready(mw, topics=("bakterien_viren", "weichtiere", "wirbellose", "spinnen_krebse", "insekten", "zellen"))
    s = katalog.start(mw, "biologie", "Mia")

    def unpaused_task():
        for t in katalog.session_view(mw, s["id"])["tasks"]:
            topic = katalog._task_row(mw, t["id"])["topic_id"]
            if not mw.db.one("SELECT paused FROM subject_topics WHERE subject_id='biologie' AND id=?", (topic,))["paused"]:
                return t
        raise AssertionError("keine Aufgabe aus einem freien Thema")

    for _ in range(3):
        katalog.not_taught(mw, unpaused_task()["id"], "Mia")
    with pytest.raises(MathError, match="höchstens 3-mal"):
        katalog.not_taught(mw, unpaused_task()["id"], "Mia")


def test_ohne_anderes_thema_bleibt_alles_wie_es_war(mw):
    bio_ready(mw, topics=("bakterien_viren",))
    s = katalog.start(mw, "biologie", "Mia")
    with pytest.raises(MathError, match="keine andere Aufgabe"):
        katalog.not_taught(mw, s["tasks"][0]["id"], "Mia")
    assert mw.db.one("SELECT paused FROM subject_topics WHERE id='bakterien_viren'")["paused"] == 0
    assert mw.db.one("SELECT COUNT(*) c FROM lw_not_taught")["c"] == 0


def test_hatten_wir_noch_nicht_nicht_bei_fertiger_aufgabe(mw):
    bio_ready(mw)
    s = katalog.start(mw, "biologie", "Mia")
    t = s["tasks"][0]
    katalog.answer(mw, t["id"], correct_answer(mw, t))
    with pytest.raises(MathError, match="schon fertig"):
        katalog.not_taught(mw, t["id"], "Mia")


# ------------------------------------------------------------------ Rechte über die echte API

ID_P, ID_K = "a1" * 16, "c3" * 16
HP = {"X-Remote-User-Id": ID_P, "X-Remote-User-Name": "tom", "X-Remote-User-Display-Name": "Tom"}
HK = {"X-Remote-User-Id": ID_K, "X-Remote-User-Name": "mia", "X-Remote-User-Display-Name": "Mia"}
HX = {"X-Remote-User-Id": "f9" * 16, "X-Remote-User-Name": "gast", "X-Remote-User-Display-Name": "Gast"}


@pytest.fixture
def client(tmp_path, monkeypatch):
    (tmp_path / "options.json").write_text(json.dumps({"parent_users": [ID_P], "child_user": ID_K}))
    monkeypatch.delenv("MATHEWELT_DEV", raising=False)
    monkeypatch.delenv("SUPERVISOR_TOKEN", raising=False)
    monkeypatch.setattr(appmod, "DATA_DIR", tmp_path)
    monkeypatch.setattr(auth, "INGRESS_PROXY", "testclient")
    with TestClient(appmod.app) as c:
        yield c


def test_rechte_aller_lernwelt_endpunkte(client):
    parent_get = ["parent/overview", "parent/lernwelt", "parent/katalog/deutsch", "parent/reviews", "parent/reports"]
    for p in parent_get:
        assert client.get("/api/" + p, headers=HK).status_code == 403, p
        assert client.get("/api/" + p, headers=HX).status_code == 403, p
        assert client.get("/api/" + p, headers=HP).status_code == 200, p
    for method, p in [("put", "parent/katalog/biologie/topics/zellen"), ("post", "parent/katalog/biologie/topics/zellen/reactivate"),
                      ("put", "parent/katalog/task/bio-zellen-01"), ("put", "parent/subjects/biologie"),
                      ("put", "parent/lernplan"), ("post", "parent/reports/2026-W46/build")]:
        r = getattr(client, method)("/api/" + p, headers=HK, json={})
        assert r.status_code == 403, p
    # Kind darf nur Kinderendpunkte, Gast gar nichts
    assert client.get("/api/child/lernwelt", headers=HK).status_code == 200
    assert client.get("/api/child/lernwelt", headers=HX).status_code == 403
    assert client.post("/api/child/fach/task/1/not_taught", headers=HX).status_code == 403
    assert client.get("/api/child/badges", headers=HK).json()["fach_fehlerheft"] == {}
    o = client.get("/api/parent/overview", headers=HP).json()
    assert o["fach_not_taught"] == [] and o["fach_fehlerheft"] == {}


# ------------------------------------------------------------------ Neustart


def test_neustart_behaelt_serie_sterne_und_fehlerheft(tmp_path, clock, ha):
    db = Database(tmp_path / "m.sqlite")
    m = Mathewelt(db, clock, ha)
    m.db.set_meta("placement_required", False)
    bio_ready(m)
    s = katalog.start(m, "biologie", "Mia")
    t0, t1 = s["tasks"][0], s["tasks"][1]
    for _ in range(2):
        katalog.answer(m, t0["id"], wrong_answer(m, t0))
    katalog.answer(m, t1["id"], correct_answer(m, t1))
    db.close()
    m2 = Mathewelt(Database(tmp_path / "m.sqlite"), clock, ha)
    s2 = katalog.start(m2, "biologie", "Mia")
    assert s2["id"] == s["id"] and s2["done"] == 2
    for t in s2["tasks"][2:]:
        katalog.answer(m2, t["id"], correct_answer(m2, t))
    assert m2.star_balance("biologie") == 1
    assert m2.db.one("SELECT COUNT(*) c FROM lw_review WHERE status='open'")["c"] == 1


# ------------------------------------------------------------------ Wochenwechsel


def test_wochenwechsel(mw, clock):
    bio_ready(mw)
    clock.set(datetime(2026, 11, 13, 16, 0, tzinfo=TZ))   # Freitag
    s = play(mw, wrong_first=1)
    lernwelt.set_plan(mw, {"biologie": [{"count": 6, "required": True}] * 5}, "naechste_woche", "Papa")
    assert lernwelt.plan_for(mw, "biologie")[0]["count"] == 5
    with pytest.raises(MathError, match="lernfrei"):
        clock.set(datetime(2026, 11, 14, 10, 0, tzinfo=TZ))
        katalog.start(mw, "biologie", "Mia")
    clock.set(datetime(2026, 11, 16, 15, 0, tzinfo=TZ))   # Montag der neuen Woche
    with pytest.raises(MathError, match="abgeschlossen"):
        katalog.answer(mw, s["tasks"][0]["id"], 0)
    s2 = katalog.start(mw, "biologie", "Mia")
    assert s2["id"] != s["id"] and s2["total"] == 6
    assert sum(t["fehlerheft"] for t in s2["tasks"]) == 1    # fällig seit Samstag, kommt am Montag
    assert mw.star_balance("biologie") == 1                  # 4 von 5 = 80 %, Standard braucht 80 %: Stern
    r = mw.build_weekly_report("2026-W46")
    bio = next(w for w in r["faecher"]["subjects"] if w["subject"] == "biologie")
    assert bio["tasks"] == 5 and bio["completed"] == 1


# ------------------------------------------------------------------ Update


def test_update_mit_neuem_paket_behaelt_freigaben(mw, tmp_path, monkeypatch, clock, ha):
    bio_ready(mw)
    katalog.set_task_locked(mw, "bio-bakterien_viren-02", True, "Papa") if mw.db.one(
        "SELECT 1 FROM task_bank WHERE id='bio-bakterien_viren-02'") else None
    play(mw)
    packs = tmp_path / "packs"
    shutil.copytree(katalog.PACK_DIR, packs)
    p = json.loads((packs / "biologie.json").read_text())
    gone = next(t for t in p["tasks"] if t["topic"] == "bakterien_viren")
    p["tasks"].remove(gone)
    p["tasks"].append({"id": "bio-neu-01", "topic": "bakterien_viren", "format": "tf", "q": "Viren sind keine Lebewesen im engeren Sinn.",
                       "answer": True, "explain": "Sie haben keinen eigenen Stoffwechsel."})
    p["version"] = p.get("version", 1) + 1
    (packs / "biologie.json").write_text(json.dumps(p, ensure_ascii=False))
    monkeypatch.setattr(katalog, "PACK_DIR", packs)
    m2 = Mathewelt(mw.db, clock, ha)                       # wie nach einem App-Update
    katalog.sync(m2)
    assert m2.db.one("SELECT enabled FROM subjects WHERE id='biologie'")["enabled"] == 1
    assert m2.db.one("SELECT enabled FROM subject_topics WHERE subject_id='biologie' AND id='bakterien_viren'")["enabled"] == 1
    assert m2.db.one("SELECT retired FROM task_bank WHERE id=?", (gone["id"],))["retired"] == 1
    assert m2.db.one("SELECT pack_version FROM task_bank WHERE id='bio-neu-01'")["pack_version"] == p["version"]
    assert all(r["id"] != gone["id"] for r in katalog._available(m2, "biologie"))
    assert m2.star_balance("biologie") == 1


def test_update_einer_017_datenbank_ergaenzt_neue_spalten(tmp_path, clock, ha):
    path = tmp_path / "alt.sqlite"
    Database(path).close()
    con = sqlite3.connect(path)
    con.execute("DROP INDEX idx_lw_review_open")
    con.execute("DROP TABLE lw_review")
    con.execute("DROP TABLE lw_not_taught")
    con.execute("ALTER TABLE lw_tasks DROP COLUMN fh_id")
    con.execute("ALTER TABLE subject_topics DROP COLUMN paused")
    con.commit()
    con.close()
    m = Mathewelt(Database(path), clock, ha)
    m.db.set_meta("placement_required", False)
    cols = {r[1] for r in m.db.q("PRAGMA table_info(subject_topics)")}
    assert "paused" in cols and "fh_id" in {r[1] for r in m.db.q("PRAGMA table_info(lw_tasks)")}
    bio_ready(m)
    play(m, wrong_first=1)
    assert m.db.one("SELECT COUNT(*) c FROM lw_review")["c"] == 1


# ------------------------------------------------------------------ Wiederherstellung


def test_wiederherstellung_ueber_die_api(schultag, client):
    # Daten anlegen: Fach einschalten, Serie mit einem Fehler, ein Thema pausieren
    m = appmod.state.mw
    m.db.set_meta("placement_required", False)
    bio_ready(m, topics=("bakterien_viren", "weichtiere", "wirbellose"))
    s = katalog.start(m, "biologie", "Mia")
    katalog.not_taught(m, s["tasks"][4]["id"], "Mia")
    s = katalog.session_view(m, s["id"])
    for i, t in enumerate(s["tasks"]):
        for _ in range(2 if i == 0 else 1):
            katalog.answer(m, t["id"], wrong_answer(m, t) if i == 0 else correct_answer(m, t))
    before = {"stars": m.star_balance("biologie"), "fh": katalog.fh_summary(m), "nt": katalog.not_taught_list(m)}
    backup = client.get("/api/parent/export", headers=HP).content
    # danach weiterarbeiten und alles wieder freigeben
    katalog.reactivate_topic(m, "biologie", before["nt"][0]["topic"], "Papa")
    assert client.post("/api/parent/import", headers=HP, files={"file": ("b.sqlite", backup)}).status_code == 200
    m2 = appmod.state.mw
    assert m2 is not m
    assert m2.star_balance("biologie") == before["stars"] == 1
    assert katalog.fh_summary(m2) == before["fh"] and katalog.not_taught_list(m2) == before["nt"]
    o = client.get("/api/parent/overview", headers=HP).json()
    assert o["fach_not_taught"][0]["topic"] == before["nt"][0]["topic"]
