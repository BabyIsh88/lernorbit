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
    # 0.1.44: weitere Fächer des Gymnasiums (Thüringen); starten ausgeschaltet
    ("englisch", "Englisch", "#2563EB", "mdi:translate", 0, 70),
    ("spanisch", "Spanisch", "#DC2626", "mdi:translate-variant", 0, 80),
    ("geschichte", "Geschichte", "#A16207", "mdi:castle", 0, 90),
    ("ethik", "Ethik", "#7C3AED", "mdi:scale-balance", 0, 100),
    ("musik", "Musik", "#DB2777", "mdi:music", 0, 110),
    ("mbi", "Medienbildung und Informatik", "#0891B2", "mdi:laptop", 0, 120),
    # 0.1.45: weitere Sprachen und Fächer
    ("franzoesisch", "Französisch", "#1D4ED8", "mdi:translate-variant", 0, 82),
    ("latein", "Latein", "#92400E", "mdi:pillar", 0, 84),
    ("russisch", "Russisch", "#B91C1C", "mdi:translate-variant", 0, 86),
    ("italienisch", "Italienisch", "#15803D", "mdi:translate-variant", 0, 88),
    ("sozialkunde", "Sozialkunde", "#0F766E", "mdi:account-group", 0, 130),
    ("wirtschaft_recht", "Wirtschaft und Recht", "#B45309", "mdi:briefcase", 0, 140),
    ("informatik", "Informatik", "#4338CA", "mdi:code-tags", 0, 150),
    ("mnt", "Mensch – Natur – Technik", "#65A30D", "mdi:microscope", 0, 160),
]

# 0.1.44: In welchen Klassenstufen ein Fach am Gymnasium in Thüringen unterrichtet wird. Ist eine Klasse
# eingestellt, erscheinen nur die Fächer dieser Klasse (ein schon eingeschaltetes Fach bleibt sichtbar).
GRADES: dict[str, tuple[int, int]] = {
    MATH: (5, 12), "deutsch": (5, 12), "geografie": (5, 12), "chemie": (7, 12), "physik": (7, 12),
    "biologie": (7, 12), "englisch": (5, 12), "spanisch": (6, 12), "geschichte": (5, 12), "ethik": (5, 12),
    "musik": (5, 10), "mbi": (5, 10),
    "franzoesisch": (6, 12), "latein": (5, 12), "russisch": (6, 12), "italienisch": (6, 12),
    "sozialkunde": (9, 12), "wirtschaft_recht": (9, 12), "informatik": (9, 12), "mnt": (5, 6),
}


def in_grade(subject: str, grade) -> bool:
    """Gehört das Fach zur Klasse? Ohne eingestellte Klasse: ja."""
    try:
        g = int(grade)
    except (TypeError, ValueError):
        return True
    lo, hi = GRADES.get(subject, (5, 12))
    return lo <= g <= hi


def topic_in_grade(topic_grade: str, grade) -> bool:
    """Ein Thema „7/8“ kommt ab Klasse 7; frühere Themen bleiben als Wiederholung."""
    try:
        g = int(grade)
        lo = int(str(topic_grade).replace("–", "/").replace("-", "/").split("/")[0])
    except (TypeError, ValueError):
        return True
    return lo <= g

# Standardregel für neue Fächer: alle Pflichtaufgaben bearbeitet und mindestens
# 80 % richtig, Nachbearbeitung zählt.
DEFAULT_RULES = {"success_pct": 80, "all_required": True, "retry_counts": True}
# Mathematik behält ihre festen Regeln; sie lassen sich nicht über den Wochenplan kürzen.
MATH_RULES = {"fixed": True, "daily_count": 15, "friday_count": 20, "daily_min": 12, "friday_min": 16}
