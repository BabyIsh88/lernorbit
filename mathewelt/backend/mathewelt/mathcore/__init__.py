"""Mathe-Kern: Zahlen, Antwortprüfung und Aufgabengeneratoren."""

from . import gen_div, gen_frac, gen_mult  # noqa: F401  (registriert Generatoren)
from . import gen_algebra, gen_func, gen_geo, gen_percent, gen_powers  # noqa: F401  (Klasse 7–10)
from . import gen_oberstufe  # noqa: F401  (Klasse 11–12)
from . import gen_klasse67  # noqa: F401  (Klasse 5–7 Ergänzung)
from . import gen_klasse7  # noqa: F401  (Klasse 7: rationale Zahlen, Koordinatensystem, Terme aufstellen)
from . import gen_klasse7_mehr  # noqa: F401  (Klasse 7: viele weitere Aufgabentypen, Winkel, Daten)
from . import gen_board  # noqa: F401  (0.1.37: Ziehen und Setzen: Zahlenstrahl, Koordinaten, Geodreieck)
from . import gen_waage  # noqa: F401  (0.1.55: Gleichungswaage)
from .checker import CheckResult, check
from .registry import DEFAULT_ACTIVE, generator_fits_grade, SCHOOL_GRADES, topics_for_grade, LEVEL_NAMES, LEVELS, REGISTRY, TOPICS, Task, by_topic, generate, run_selftests, selftest

__all__ = ["CheckResult", "check", "DEFAULT_ACTIVE", "generator_fits_grade", "SCHOOL_GRADES", "topics_for_grade", "LEVEL_NAMES", "LEVELS", "REGISTRY", "TOPICS", "Task", "by_topic",
           "generate", "run_selftests", "selftest"]
