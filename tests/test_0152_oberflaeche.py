"""0.1.52: ruhigere Oberfläche – nächste Abzeichen, Startseite ohne Mathe-Zwischenseite."""
import pytest

from mathewelt import badges
from test_lernwelt_rahmen import HK, client  # noqa: F401


@pytest.mark.parametrize("code", sorted(badges.COUNTED))
def test_counted_limits_match_award_rules(mw, monkeypatch, code):
    """COUNTED und earned_codes müssen dieselbe Grenze benutzen, sonst verspricht die Seite das Falsche."""
    key, goal = badges.COUNTED[code]
    base = badges._stats(mw)
    monkeypatch.setattr(badges, "_stats", lambda _: {**base, key: goal - 1})
    assert code not in badges.earned_codes(mw)
    monkeypatch.setattr(badges, "_stats", lambda _: {**base, key: goal})
    assert code in badges.earned_codes(mw)


def test_next_up_most_advanced_first_and_one_per_kind(mw, monkeypatch):
    base = badges._stats(mw)
    st = {**base, "stars": 9, "solved": 50, "solved_math": 50, "rounds": 1, "best_streak": 9, "streak": 2}
    monkeypatch.setattr(badges, "_stats", lambda _: dict(st))
    for code in ("erster_stern", "serie_3", "serie_5"):
        mw.db.x("INSERT INTO badges(code, earned_at, day) VALUES(?,?,?)", (code, mw.clock.iso(), "2026-11-09"))
    out = badges.next_up(mw)
    assert [b["code"] for b in out] == ["sterne_10", "aufgaben_100", "serie_10"]
    assert (out[0]["have"], out[0]["goal"]) == (9, 10)
    assert out[2]["have"] == 2  # laufende Serie, nicht die beste
    assert not any(b["earned"] for b in out)


def test_next_up_empty_when_all_earned(mw):
    for code in badges.COUNTED:
        mw.db.x("INSERT INTO badges(code, earned_at, day) VALUES(?,?,?)", (code, mw.clock.iso(), "2026-11-09"))
    assert badges.next_up(mw) == []


def test_start_has_open_math_work(client):  # noqa: F811
    d = client.get("/api/child/lernwelt", headers=HK).json()
    assert set(d["mathe"]) == {"carry", "extras"} and d["mathe"]["extras"] == []
    b = client.get("/api/child/badges", headers=HK).json()
    assert len(b["next"]) == 3 and all(0 <= x["have"] < x["goal"] for x in b["next"])

