"""0.1.35: Wochenrückblick für das Kind ab Freitag nach der Kontrolle."""
import json
from datetime import datetime

from mathewelt import rueckblick
from mathewelt.clock import TZ
from test_abschluss import HK, client  # noqa: F401

SEQ = [0]


def session(mw, day, kind, sid, right, wrong, success=True, status="completed"):
    SEQ[0] += 1
    tid = mw.db.one("SELECT topic_id FROM subtopics WHERE id=?", (sid,))["topic_id"]
    cur = mw.db.x("INSERT INTO sessions(day,kind,seq,status,config,created_at,result) VALUES(?,?,?,?,'{}','x',?)",
                  (day, kind, SEQ[0], status, json.dumps({"success": success})))
    for i in range(right + wrong):
        ok = int(i < right)
        mw.db.x("INSERT INTO tasks(session_id,pos,topic_id,subtopic_id,generator,level,data,signature,status,attempts,"
                "first_correct,final_correct) VALUES(?,?,?,?,'g',1,'{}',?,'done',1,?,?)",
                (cur.lastrowid, i, tid, sid, f"r{SEQ[0]}-{i}", ok, ok))
    return cur.lastrowid


def week(mw, friday=True):
    session(mw, "2026-11-02", "daily", "frac.kuerzen", 2, 8)                       # Vorwoche: Kürzen schwach
    session(mw, "2026-11-09", "daily", "frac.kuerzen", 9, 1)                       # jetzt gut -> besser geworden
    session(mw, "2026-11-10", "daily", "mult.einmaleins", 10, 0)                   # sicher
    session(mw, "2026-11-11", "daily", "div.ohne_rest", 3, 7, success=False)       # weiter üben
    if friday:
        session(mw, "2026-11-13", "friday", "mult.einmaleins", 18, 2)


def test_not_shown_before_friday_control(mw, clock):
    week(mw, friday=False)
    clock.set(datetime(2026, 11, 12, 18, 0, tzinfo=TZ))   # Donnerstag
    assert rueckblick.week_review(mw) is None
    clock.set(datetime(2026, 11, 13, 16, 0, tzinfo=TZ))   # Freitag, Kontrolle noch nicht fertig
    assert rueckblick.week_review(mw) is None


def test_friday_after_control(mw, clock):
    week(mw)
    clock.set(datetime(2026, 11, 13, 17, 0, tzinfo=TZ))
    r = rueckblick.week_review(mw)
    assert [d["status"] for d in r["days"]] == ["stern", "stern", "geschafft", "ausgefallen", "stern"]
    assert r["friday"] == {"total": 20, "first": 18, "final": 18, "star": True}
    assert [b["name"] for b in r["better"]] == ["Bruchrechnung: Kürzen"] and r["better"][0]["from"] == 20
    assert any("Einmaleins" in s for s in r["strong"])
    assert r["next"] == ["Division: Ohne Rest"]
    assert r["tasks"] == 50
    assert "4 von 5" in r["headline"]


def test_weekend_shown_and_empty_week_hidden(mw, clock):
    clock.set(datetime(2026, 11, 14, 10, 0, tzinfo=TZ))   # Samstag, nichts geübt (Ferien)
    assert rueckblick.week_review(mw) is None
    week(mw)
    r = rueckblick.week_review(mw)
    assert r and r["week_from"] == "2026-11-09"
    clock.set(datetime(2026, 11, 16, 15, 0, tzinfo=TZ))   # Montag: weg
    assert rueckblick.week_review(mw) is None


def test_child_home_contains_review(client):  # noqa: F811
    r = client.get("/api/child/home", headers=HK)
    assert r.status_code == 200 and "rueckblick" in r.json()
