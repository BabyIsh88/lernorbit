"""0.1.51: Einstimmen auf die Schule: die letzten Ferientage sind wieder normale Lerntage.

Gezählt werden nur Tage von Montag bis Freitag ohne gesetzliche Feiertage (Thüringen), Heiligabend und Silvester. Wann die Ferien enden,
steht in den Attributen des Ferien-Sensors. Ohne Enddatum bleibt jeder Ferientag lernfrei.
"""

from __future__ import annotations

from datetime import date, datetime, time, timedelta

MIN_FERIENTAGE = 5   # kürzere Ferien (z. B. ein Brückentag) bleiben ganz lernfrei
FESTTAGE = {(12, 24), (12, 31)}   # keine gesetzlichen Feiertage, trotzdem frei
MAX_LAENGE = 100     # Tage; längere Zeiträume sind ein falsches Datum


def ostersonntag(year: int) -> date:
    a, b, c = year % 19, year // 100, year % 100
    d, e = b // 4, b % 4
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    m = (32 + 2 * e + 2 * i - h - k) % 7
    n = (a + 11 * h + 22 * m) // 451
    month, day = divmod(h + m - 7 * n + 114, 31)
    return date(year, month, day + 1)


def feiertage(year: int) -> set[date]:
    """Gesetzliche Feiertage in Thüringen."""
    fixed = {date(year, m, d) for m, d in ((1, 1), (5, 1), (9, 20), (10, 3), (10, 31), (12, 25), (12, 26))}
    ostern = ostersonntag(year)
    return fixed | {ostern + timedelta(days=x) for x in (-2, 1, 39, 50)}


def _day(value, end: bool = False) -> date | None:
    """Datum aus einem Sensor-Attribut. Kalender geben das Ende als Mitternacht des Folgetags an."""
    text = str(value or "").strip()
    try:
        if len(text) == 10:
            return date.fromisoformat(text)
        dt = datetime.fromisoformat(text)
    except ValueError:
        return None
    return dt.date() - timedelta(days=1) if end and dt.time() == time(0, 0) else dt.date()


def zeitraum(state: dict | None) -> tuple[date, date] | None:
    """(erster, letzter Ferientag) aus start_date/end_date (Sensor) oder start_time/end_time (Kalender)."""
    a = (state or {}).get("attributes") or {}
    start = _day(a.get("start_date") or a.get("start_time"))
    end = _day(a.get("end_date") or a.get("end_time"), end=True)
    if not start or not end or not 0 <= (end - start).days <= MAX_LAENGE:
        return None
    return start, end


def einstimm_tage(start: date, end: date, count: int, frei: set[date] = frozenset()) -> list[date]:
    """Die letzten `count` Werktage der Ferien ohne Feiertage, Heiligabend, Silvester und ohne selbst eingetragene freie Tage (`frei`)."""
    if count <= 0:
        return []
    days = [start + timedelta(days=i) for i in range((end - start).days + 1)]
    fest = {f for y in {start.year, end.year} for f in feiertage(y)}
    werktage = [d for d in days if d.weekday() < 5 and d not in fest]
    if len(werktage) < MIN_FERIENTAGE:
        return []
    return [d for d in werktage if d not in frei and (d.month, d.day) not in FESTTAGE][-count:]
