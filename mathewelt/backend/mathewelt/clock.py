"""Zeitquelle (Europe/Berlin). In Tests austauschbar."""

from __future__ import annotations

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Berlin")


class Clock:
    def now(self) -> datetime:
        return datetime.now(TZ)

    def today(self) -> date:
        return self.now().date()

    def iso(self) -> str:
        return self.now().isoformat(timespec="seconds")


class FixedClock(Clock):
    """Für Tests: feste, verstellbare Zeit."""

    def __init__(self, dt: datetime):
        self._dt = dt if dt.tzinfo else dt.replace(tzinfo=TZ)

    def now(self) -> datetime:
        return self._dt

    def set(self, dt: datetime) -> None:
        self._dt = dt if dt.tzinfo else dt.replace(tzinfo=TZ)

    def advance(self, **kw) -> None:
        self._dt = self._dt + timedelta(**kw)


def iso_week(d: date) -> str:
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def week_monday(d: date) -> date:
    return d - timedelta(days=d.weekday())


def parse_week(week: str) -> date:
    y, w = week.split("-W")
    return date.fromisocalendar(int(y), int(w), 1)
