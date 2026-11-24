"""Exaktes Einlesen und Formatieren von Zahlen.

Alle Werte werden als ``fractions.Fraction`` geführt. Es gibt keine
Gleitkommazahlen in der Prüflogik, damit 0,1 + 0,2 wirklich 0,3 ist.

Unterstützte Eingaben (deutsche Schreibweise hat Vorrang):
    12        -3        −3 (typografisches Minus)
    0,75      1.5       ,5        12 345 (Leerzeichen als Tausendertrenner)
    1.234,5   (Punkt als Tausendertrenner nur, wenn zusätzlich ein Komma folgt)
    3/4       -3/4      1 1/2     -1 1/2 (gemischte Zahl, gesamtes Vorzeichen)
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from fractions import Fraction

F = Fraction

_MINUS_CHARS = "−–—‒"
_SPACES = "    "

_RE_MIXED = re.compile(r"^([+-]?)\s*(\d+)\s+(\d+)\s*/\s*(\d+)$")
_RE_FRAC = re.compile(r"^([+-]?)\s*(\d+)\s*/\s*(\d+)$")
_RE_GROUPED = re.compile(r"^[+-]?\d{1,3}( \d{3})+([.,]\d+)?$")
_RE_DEC = re.compile(r"^([+-]?)(\d*)(?:[.,](\d+))?$")


@dataclass(frozen=True)
class Parsed:
    value: Fraction
    form: str  # "integer" | "decimal" | "fraction" | "mixed"
    numerator: int | None = None  # bei fraction/mixed: Zähler wie eingegeben
    denominator: int | None = None  # bei fraction/mixed: Nenner wie eingegeben
    whole: int | None = None  # bei mixed: ganzer Teil


def normalize_text(text: str) -> str:
    s = str(text).strip()
    for ch in _MINUS_CHARS:
        s = s.replace(ch, "-")
    for ch in _SPACES:
        s = s.replace(ch, " ")
    s = s.replace("⁄", "/").replace("∕", "/")  # Bruchstriche
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"^([+-])\s+", r"\1", s)
    return s


def parse_number(text: str) -> Parsed | None:
    """Liest eine Zahl exakt ein oder gibt ``None`` zurück."""
    s = normalize_text(text)
    if not s:
        return None

    m = _RE_MIXED.match(s)
    if m:
        sign, w, n, d = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))
        if d == 0:
            return None
        val = F(w) + F(n, d)
        if sign == "-":
            val = -val
        return Parsed(val, "mixed", n, d, w)

    m = _RE_FRAC.match(s)
    if m:
        sign, n, d = m.group(1), int(m.group(2)), int(m.group(3))
        if d == 0:
            return None
        val = F(n, d)
        if sign == "-":
            val = -val
        return Parsed(val, "fraction", n, d)

    if _RE_GROUPED.match(s):
        s = s.replace(" ", "")
    if " " in s:
        return None

    if "," in s and "." in s:
        # 1.234,5 -> Punkt ist Tausendertrenner
        if s.rfind(".") > s.rfind(","):
            return None
        if not re.match(r"^[+-]?\d{1,3}(\.\d{3})+,\d+$", s):
            return None
        s = s.replace(".", "")

    m = _RE_DEC.match(s)
    if not m or (not m.group(2) and not m.group(3)):
        return None
    sign, ip, fp = m.group(1), m.group(2) or "0", m.group(3)
    try:
        dec = Decimal(f"{ip}.{fp}" if fp else ip)
    except InvalidOperation:  # pragma: no cover - Regex verhindert das
        return None
    val = F(dec)
    if sign == "-":
        val = -val
    return Parsed(val, "decimal" if fp else "integer")


# ---------------------------------------------------------------- Formatieren

def is_finite_decimal(x: Fraction) -> bool:
    d = x.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def fmt_int(n: int) -> str:
    """Ganze Zahl mit schmalem Leerzeichen als Tausendertrenner ab 10 000."""
    sign = "−" if n < 0 else ""
    s = str(abs(n))
    if len(s) > 4:
        groups = []
        while s:
            groups.insert(0, s[-3:])
            s = s[:-3]
        s = " ".join(groups)
    return sign + s


def fmt_decimal(x: Fraction, places: int | None = None) -> str:
    """Endliche Dezimalzahl in deutscher Schreibweise (Komma)."""
    if not is_finite_decimal(x):
        raise ValueError(f"{x} ist keine endliche Dezimalzahl")
    sign = "−" if x < 0 else ""
    x = abs(x)
    whole = x.numerator // x.denominator
    rest = x - whole
    digits = ""
    while rest and (places is None or len(digits) < places):
        rest *= 10
        dgt = rest.numerator // rest.denominator
        digits += str(dgt)
        rest -= dgt
    if places is not None:
        digits = digits.ljust(places, "0")
    out = fmt_int(whole)
    if digits:
        out += "," + digits
    return sign + out


def plain(x: Fraction) -> str:
    """Kurze Textform für Lösungen: ganze Zahl, Dezimalzahl oder Bruch."""
    if x.denominator == 1:
        return fmt_int(x.numerator)
    if is_finite_decimal(x) and x.denominator <= 1000:
        return fmt_decimal(x)
    return frac_text(x)


def frac_text(x: Fraction) -> str:
    sign = "−" if x < 0 else ""
    x = abs(x)
    return f"{sign}{x.numerator}/{x.denominator}"


def frac_markup(n: int, d: int, sign: bool = False) -> str:
    """Markup für einen (nicht automatisch gekürzten) Bruch."""
    return f"{'−' if sign else ''}{{{{f:{n}/{d}}}}}"


def pw(base, exp) -> str:
    """Markup für eine Potenz mit hochgestellter Hochzahl: pw(2, -3) -> 2{{^:−3}}."""
    e = num(exp) if isinstance(exp, (int, Fraction)) else str(exp).replace("-", "−")
    return f"{base}{{{{^:{e}}}}}"


def fm(x: Fraction) -> str:
    """Markup für einen gekürzten Bruch bzw. eine ganze Zahl."""
    if x.denominator == 1:
        return fmt_int(x.numerator)
    return frac_markup(abs(x.numerator), x.denominator, x < 0)


def mixed_parts(x: Fraction) -> tuple[int, int, int, bool]:
    """(ganz, zähler, nenner, negativ) einer gemischten Zahl."""
    neg = x < 0
    x = abs(x)
    w = x.numerator // x.denominator
    r = x - w
    return w, r.numerator, r.denominator, neg


def mixed_markup(x: Fraction) -> str:
    w, n, d, neg = mixed_parts(x)
    if n == 0:
        return ("−" if neg else "") + fmt_int(w)
    if w == 0:
        return frac_markup(n, d, neg)
    return f"{'−' if neg else ''}{{{{m:{w} {n}/{d}}}}}"


def mixed_text(x: Fraction) -> str:
    w, n, d, neg = mixed_parts(x)
    sign = "−" if neg else ""
    if n == 0:
        return f"{sign}{w}"
    if w == 0:
        return f"{sign}{n}/{d}"
    return f"{sign}{w} {n}/{d}"


def num(x: Fraction | int, places: int | None = None) -> str:
    """Zahl als Text für Aufgaben (ganze oder endliche Dezimalzahl)."""
    x = F(x)
    if x.denominator == 1 and places is None:
        return fmt_int(x.numerator)
    return fmt_decimal(x, places)


def approx_text(x, places: int) -> str:
    """Näherungswert für Lösungswege (deutsches Komma). Endet die Anzeige auf 5 oder 50,
    kommt eine Stelle dazu, damit Kinder beim Runden nicht falsch aufrunden
    (18,8496 statt 18,850, wenn 18,8 die richtige Lösung ist)."""
    import re as _re
    x = float(x)
    for k in range(places + 1):
        # Gleitkomma-Rauschen wie sin(30°) = 0,49999999999999994 oder √225 = 15,000:
        # Liegt der Wert praktisch auf einer kurzen Dezimalzahl, wird genau diese gezeigt.
        if abs(x - round(x, k)) < 1e-9:
            return f"{round(x, k):.{k}f}".replace(".", ",")
    s = f"{x:.{places}f}"
    while _re.search(r"\.\d*50*$", s) and places < 8:
        places += 1
        s = f"{float(x):.{places}f}"
    return s.replace(".", ",")


def eur(x: Fraction | int) -> str:
    """Geldbetrag: ganze Euro ohne Komma (12), sonst immer mit Cent (3,60)."""
    x = F(x)
    if x.denominator == 1:
        return fmt_int(x.numerator)
    if (x * 100).denominator == 1:
        return fmt_decimal(x, 2)
    return fmt_decimal(x) if is_finite_decimal(x) else frac_text(x)


def pfm(x: Fraction | int) -> str:
    """Wie ``fm``, negative Werte aber in Klammern: (−3), ({{f:…}} mit Minus)."""
    s = fm(F(x))
    return f"({s})" if F(x) < 0 else s


def paren(x: Fraction | int, places: int | None = None) -> str:
    """Negative Zahlen in Klammern, wie im Schulbuch: (−7)."""
    s = num(x, places)
    return f"({s})" if F(x) < 0 else s


def decimal_places(x: Fraction) -> int:
    if not is_finite_decimal(x):
        raise ValueError("keine endliche Dezimalzahl")
    k = 0
    while (x * 10**k).denominator != 1:
        k += 1
    return k


# Namen für Textaufgaben: bunt gemischt, jedes Mal zufällig. (Name, Pronomen)
PEOPLE = [
    ("Lina", "sie"), ("Emma", "sie"), ("Mia", "sie"), ("Sofia", "sie"), ("Hanna", "sie"), ("Leonie", "sie"),
    ("Aylin", "sie"), ("Clara", "sie"), ("Zoe", "sie"), ("Mila", "sie"), ("Amira", "sie"), ("Paula", "sie"),
    ("Ben", "er"), ("Noah", "er"), ("Paul", "er"), ("Leon", "er"), ("Finn", "er"), ("Elias", "er"),
    ("Emil", "er"), ("Jonas", "er"), ("Can", "er"), ("Luca", "er"), ("Milan", "er"), ("Theo", "er"),
]


def person(rng) -> tuple[str, str]:
    """Zufällige Person für eine Textaufgabe: (Name, Pronomen klein)."""
    return rng.choice(PEOPLE)


def genitive(name: str) -> str:
    return name + ("’" if name[-1].lower() in "sßxz" else "s")
