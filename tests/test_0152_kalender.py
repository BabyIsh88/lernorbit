"""0.1.52: Umfang je Tag im Kalender (Planen)."""
from datetime import date

import pytest

from mathewelt.service import MathError
from test_lernwelt_rahmen import HK, HP, client  # noqa: F401

TUE, WED = date(2026, 11, 10), date(2026, 11, 11)


def test_total_only_keeps_topics_automatic(mw):
    mw.set_day_plan(TUE, {"total": 12}, "papa")
    assert mw.math_daily_count(TUE)["count"] == 12
    p = mw.plan_for(TUE, "daily")
    assert p["total"] == 12 and sum(p["topics"].values()) == 12 and len(p["topics"]) > 1
    assert any("12 Aufgaben" in x for x in p["explain"])
    assert mw.plan_for(WED, "daily")["total"] != 12  # andere Tage bleiben, wie sie sind


def test_total_with_topic(mw):
    mw.set_day_plan(TUE, {"total": 10, "weights": {"division": 50}}, "papa")
    assert mw.plan_for(TUE, "daily")["topics"] == {"division": 10}


def test_training_uses_total(mw, clock):
    mw.set_day_plan(clock.today(), {"total": 9}, "papa")
    v = mw.start_today("mia")
    assert v["total"] == 9 if "total" in v else len(v["tasks"]) == 9


@pytest.mark.parametrize("total", [7, 41, -3, "viele"])
def test_total_limits(mw, total):
    with pytest.raises(MathError):
        mw.set_day_plan(TUE, {"total": total}, "papa")


def test_empty_plan_still_rejected(mw):
    with pytest.raises(MathError):
        mw.set_day_plan(TUE, {"weights": {}, "counts": {}, "total": None}, "papa")


def test_old_plans_without_total(mw):
    mw.set_day_plan(TUE, {"counts": {"division": 5}, "weights": {"brueche": 1}}, "papa")
    assert "total" not in mw.day_plans(TUE, TUE)[TUE.isoformat()]
    assert mw.plan_for(TUE, "daily")["topics"]["division"] == 5


def test_api(client):  # noqa: F811
    url = f"/api/parent/plans/{TUE.isoformat()}"
    assert client.put(url, headers=HK, json={"plan": {"total": 12}}).status_code == 403
    assert client.put(url, headers=HP, json={"plan": {"total": 12}}).status_code == 200
    days = client.get("/api/parent/plans/preview?start=2026-11-09", headers=HP).json()["days"]
    assert next(d for d in days if d["day"] == TUE.isoformat())["total"] == 12
    assert client.put(url, headers=HP, json={"plan": {"total": 3}}).status_code == 400
