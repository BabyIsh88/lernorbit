"""Lernorbit 0.1.1: Lernplan je Fach, Fach-Einstellungen, Tagesplan und Startseite."""

from mathewelt.subjects import SUBJECTS
import json
from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from conftest import solve
from mathewelt import app as appmod, auth, lernwelt
from mathewelt.clock import TZ
from mathewelt.service import MathError

PLAN_BIO = [{"count": 5, "required": True}, {"count": 0}, {"count": 3, "required": False},
            {"count": 0}, {"count": 4, "required": True}]


def test_mathe_plan_ist_fest(mw):
    plan = lernwelt.plan_for(mw, "mathe")
    assert [d["count"] for d in plan] == [15, 15, 15, 15, 20]
    with pytest.raises(MathError):
        lernwelt.set_plan(mw, {"mathe": [{"count": 5}] * 5}, "sofort", "Papa")
    with pytest.raises(MathError):
        lernwelt.update_subject(mw, "mathe", {"enabled": False}, "Papa")
    with pytest.raises(MathError):
        lernwelt.update_subject(mw, "mathe", {"success_pct": 60}, "Papa")


def test_neue_faecher_haben_leeren_plan(mw):
    assert lernwelt.plan_for(mw, "deutsch") == lernwelt.empty_plan()


def test_plan_sofort_gilt_heute(mw):
    lernwelt.set_plan(mw, {"biologie": PLAN_BIO}, "sofort", "Papa")
    plan = lernwelt.plan_for(mw, "biologie")
    assert [d["count"] for d in plan] == [5, 0, 3, 0, 4]
    assert not any(d["required"] for d in plan)                              # 0.1.24: nur Mathe ist Pflicht
    assert mw.db.one("SELECT COUNT(*) c FROM audit WHERE action='lernplan'")["c"] == 1


def test_plan_ab_naechster_woche(mw, clock):
    lernwelt.set_plan(mw, {"physik": PLAN_BIO}, "naechste_woche", "Papa")
    assert lernwelt.plan_for(mw, "physik") == lernwelt.empty_plan()          # Montag 09.11.: noch alt
    pend = lernwelt.pending_plans(mw)
    assert pend and pend[0]["valid_from"] == "2026-11-16"
    clock.set(datetime(2026, 11, 16, 8, 0, tzinfo=TZ))
    assert lernwelt.plan_for(mw, "physik")[0]["count"] == 5
    assert lernwelt.pending_plans(mw) == []


def test_plan_ab_morgen_und_ersetzt_spaeteren(mw, clock):
    lernwelt.set_plan(mw, {"chemie": PLAN_BIO}, "naechste_woche", "Papa")
    neu = [{"count": 2, "required": True}] * 5
    lernwelt.set_plan(mw, {"chemie": neu}, "morgen", "Papa")
    assert len(lernwelt.pending_plans(mw)) == 1                # der Plan für nächste Woche ist ersetzt
    clock.set(datetime(2026, 11, 16, 8, 0, tzinfo=TZ))
    assert lernwelt.plan_for(mw, "chemie")[0]["count"] == 2


def test_plan_wird_geprueft(mw):
    for bad in ([{"count": 5}] * 4, [{"count": 31}] * 5, [{"count": -1}] * 5, [{"count": "x"}] * 5):
        with pytest.raises(MathError):
            lernwelt.set_plan(mw, {"deutsch": bad}, "sofort", "Papa")
    with pytest.raises(MathError):
        lernwelt.set_plan(mw, {"latein": PLAN_BIO}, "sofort", "Papa")
    with pytest.raises(MathError):
        lernwelt.set_plan(mw, {"deutsch": PLAN_BIO}, "gestern", "Papa")
    # Pflicht ohne Aufgaben gibt es nicht
    lernwelt.set_plan(mw, {"deutsch": [{"count": 0, "required": True}] * 5}, "sofort", "Papa")
    assert not any(d["required"] for d in lernwelt.plan_for(mw, "deutsch"))


def test_gleicher_plan_wird_nicht_doppelt_gespeichert(mw):
    lernwelt.set_plan(mw, {"biologie": PLAN_BIO}, "sofort", "Papa")
    lernwelt.set_plan(mw, {"biologie": PLAN_BIO}, "sofort", "Papa")
    assert mw.db.one("SELECT COUNT(*) c FROM subject_plans")["c"] == 1


def test_fach_ohne_aufgaben_laesst_sich_nicht_einschalten(mw):
    with pytest.raises(MathError) as e:
        lernwelt.update_subject(mw, "geografie", {"enabled": True}, "Papa")
    assert "noch kein Thema freigegeben" in str(e.value)
    assert not mw.db.one("SELECT enabled FROM subjects WHERE id='geografie'")["enabled"]


def test_erfolgsregel_und_farbe(mw):
    lernwelt.update_subject(mw, "deutsch", {"success_pct": 70, "retry_counts": False, "color": "#112233"}, "Papa")
    row = mw.db.one("SELECT * FROM subjects WHERE id='deutsch'")
    assert json.loads(row["rules"])["success_pct"] == 70 and json.loads(row["rules"])["retry_counts"] is False
    assert row["color"] == "#112233"
    for bad in ({"success_pct": 40}, {"success_pct": 101}, {"color": "rot"}):
        with pytest.raises(MathError):
            lernwelt.update_subject(mw, "deutsch", bad, "Papa")
    assert mw.db.one("SELECT COUNT(*) c FROM audit WHERE action='fach'")["c"] == 1


def test_tagesplan_montag(mw):
    lernwelt.set_plan(mw, {"biologie": PLAN_BIO}, "sofort", "Papa")
    t = lernwelt.today_plan(mw)
    assert t["weekday"] == "Montag" and not t["free"]
    by = {i["subject"]: i for i in t["items"]}
    assert by["mathe"]["count"] == 15 and by["mathe"]["status"] in ("offen", "einstufung")
    assert by["biologie"]["status"] == "bald" and by["biologie"]["count"] == 5
    assert [i["subject"] for i in t["planned"]] == ["mathe"]   # ausgeschaltete Fächer zählen nicht


def test_tagesplan_freitag_und_wochenende(mw, clock):
    clock.set(datetime(2026, 11, 13, 15, 0, tzinfo=TZ))
    by = {i["subject"]: i for i in lernwelt.today_plan(mw)["items"]}
    assert by["mathe"]["count"] == 20
    clock.set(datetime(2026, 11, 14, 15, 0, tzinfo=TZ))
    t = lernwelt.today_plan(mw)
    assert t["free"] and t["free_reason"] == "weekend" and t["planned"] == []
    assert {i["subject"]: i["status"] for i in t["items"]}["mathe"] == "frei"


def test_tagesplan_mathe_geschafft(mw):
    mw.db.set_meta("placement_required", False)
    s = mw.start_today("Mia")
    solve(mw, s["id"])
    t = lernwelt.today_plan(mw)
    assert {i["subject"]: i["status"] for i in t["items"]}["mathe"] == "geschafft"
    assert t["done"] is True


def test_sterne_mit_historie(mw):
    mw.correct_stars(2, "Test", "Papa", subject="physik")
    d = {s["subject"]: s for s in lernwelt.stars_detail(mw)}
    assert len(d) == len(SUBJECTS) and d["physik"]["balance"] == 2
    assert d["physik"]["history"][0]["delta"] == 2 and d["mathe"]["history"] == []
    assert d["mathe"]["available"] and not d["physik"]["available"]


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


def test_api_lernwelt(client):
    home = client.get("/api/child/lernwelt", headers=HK)
    assert home.status_code == 200 and len(home.json()["plan"]["items"]) == len(SUBJECTS)
    stars = client.get("/api/child/stars/all", headers=HK).json()
    assert len(stars["subjects"]) == len(SUBJECTS) and "history" in stars["subjects"][0]
    # Kind darf nichts verwalten
    assert client.get("/api/parent/lernwelt", headers=HK).status_code == 403
    assert client.put("/api/parent/lernplan", headers=HK, json={"plans": {"biologie": PLAN_BIO}}).status_code == 403
    assert client.put("/api/parent/subjects/deutsch", headers=HK, json={"success_pct": 60}).status_code == 403
    # Eltern
    v = client.get("/api/parent/lernwelt", headers=HP).json()
    assert [s["id"] for s in v["subjects"]][0] == "mathe" and v["subjects"][0]["fixed"]
    r = client.put("/api/parent/lernplan", headers=HP, json={"plans": {"biologie": PLAN_BIO}, "ab": "sofort"})
    assert r.status_code == 200
    assert {s["id"]: s for s in r.json()["subjects"]}["biologie"]["plan"][0]["count"] == 5
    bad = client.put("/api/parent/lernplan", headers=HP, json={"plans": {"mathe": PLAN_BIO}, "ab": "sofort"})
    assert bad.status_code == 400
    assert client.put("/api/parent/subjects/deutsch", headers=HP, json={"enabled": True}).status_code == 400
    assert client.put("/api/parent/subjects/deutsch", headers=HP, json={"success_pct": 75}).status_code == 200
    ov = client.get("/api/parent/overview", headers=HP).json()
    assert len(ov["lernwelt"]["items"]) == len(SUBJECTS)


# ---- 0.1.24: nur Mathe ist Pflicht, andere Fächer freiwillig (Extra-Sterne)

def test_nur_mathe_pflicht_auch_bei_alten_plaenen(mw):
    import json
    mw.db.x("INSERT INTO subject_plans(subject_id, valid_from, plan, created_at, created_by) VALUES(?,?,?,?,?)",
            ("deutsch", "2000-01-01", json.dumps([{"count": 4, "required": True}] * 5), "x", "alt"))
    assert [d["count"] for d in lernwelt.plan_for(mw, "deutsch")] == [4] * 5
    assert not any(d["required"] for d in lernwelt.plan_for(mw, "deutsch"))
    assert all(d["required"] for d in lernwelt.plan_for(mw, "mathe"))


def test_pflicht_geschafft_wenn_mathe_fertig(mw, monkeypatch):
    lernwelt.set_plan(mw, {"biologie": [{"count": 5, "required": True}] * 5}, "sofort", "Papa")
    mw.db.x("UPDATE subjects SET enabled=1 WHERE id='biologie'")
    monkeypatch.setattr(lernwelt, "has_tasks", lambda m, s: True)
    p = lernwelt.today_plan(mw)
    bio = next(i for i in p["planned"] if i["subject"] == "biologie")
    assert bio["required"] is False and not p["required_done"]
    monkeypatch.setattr(lernwelt, "_math_status", lambda t: "geschafft")
    p = lernwelt.today_plan(mw)
    assert p["required_done"] and not p["done"] and p["extra_open"] == [bio["name"]]
