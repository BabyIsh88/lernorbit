"""Schulfächer von Lernorbit.

Jedes Fach hat ein eigenes Sternenkonto und eigene Belohnungen. Mathematik
ist das erste Fach und bringt seine bisherigen Regeln mit (15 Aufgaben
Montag bis Donnerstag, 20 am Freitag). Die übrigen Fächer sind angelegt,
bleiben aber ausgeschaltet, bis es für sie geprüfte Aufgaben gibt.
"""

from __future__ import annotations

MATH = "mathe"

# id, Name, Farbe, Symbol (Material Design Icons), aktiv, Reihenfolge
SUBJECTS: list[tuple[str, str, str, str, int, int]] = [
    (MATH, "Mathematik", "#4F7BF7", "mdi:calculator-variant", 1, 10),
    ("deutsch", "Deutsch", "#E8604C", "mdi:book-open-variant", 0, 20),
    ("geografie", "Geografie", "#2BAE66", "mdi:earth", 0, 30),
    ("chemie", "Chemie", "#9B59B6", "mdi:flask-outline", 0, 40),
    ("physik", "Physik", "#F39C12", "mdi:lightning-bolt", 0, 50),
    ("biologie", "Biologie", "#16A085", "mdi:leaf", 0, 60),
]

# Standardregel für neue Fächer: alle Pflichtaufgaben bearbeitet und mindestens
# 80 % richtig, Nachbearbeitung zählt.
DEFAULT_RULES = {"success_pct": 80, "all_required": True, "retry_counts": True}
# Mathematik behält ihre festen Regeln; sie lassen sich nicht über den Wochenplan kürzen.
MATH_RULES = {"fixed": True, "daily_count": 15, "friday_count": 20, "daily_min": 12, "friday_min": 16}
