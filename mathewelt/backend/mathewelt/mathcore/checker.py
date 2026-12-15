"""Deterministische Antwortprüfung.

Eine Aufgabe trägt eine ``answer``-Spezifikation, die vor dem Anzeigen
feststeht. Die Prüfung vergleicht ausschließlich exakte Werte; keine KI.

Spezifikationen:
    {"type": "number", "value": "3/4", "form": "any"}
        form: any | reduced | mixed | improper | decimal | integer | den:<n>
    {"type": "remainder", "q": 7, "r": 3}
    {"type": "compare", "value": "<"}          # "<", ">" oder "="
    {"type": "number", ..., "round": 1, "exact": "5.385164807"}
        gerundetes Ergebnis: richtig, wenn höchstens 1 Nachkommastelle und
        höchstens eine halbe Einheit der letzten Stelle vom exakten Wert entfernt
    {"type": "expr", "value": "x^2+5x+6", "form": "any"}
        Term; form: any | simplified (zusammengefasst, ohne Klammern) | factored (als Produkt)
              | upto_const (Stammfunktion: konstanter Summand und "+ C" egal)
    {"type": "set", "values": ["2", "-3"], "ordered": false}
        mehrere Zahlen, getrennt durch ";" (ordered: Reihenfolge zählt, z. B. Punkt x; y)
    {"type": "number", "value": "65", "tol": 2, "near": [{"value": 115, "code": "wrong_scale", "hint": "…"}]}
        gemessener Wert (0.1.37, Winkel messen): richtig, wenn höchstens tol entfernt
    {"type": "numberline", "value": "3/4", "min": "0", "step": "1/4", "ticks": 8}   Antwort {"tick": 3}
        Punkt auf dem Zahlenstrahl setzen (0.1.37): Der Punkt rastet auf Teilstrichen ein (0 = min),
        geprüft wird exakt min + tick · step. Ein mitgeschicktes "x" ist nur Anzeige für die Eltern.
    {"type": "points", "points": {"A": [2, 3]}}           Antwort {"points": {"A": [2, 3]}}
        Punkte ins Koordinatensystem setzen (0.1.37), Gitterpunkte, exakt je Name
    {"type": "angle", "value": 65, "tol": 1}               Antwort {"deg": 65}
        Winkel zeichnen (0.1.37): Schenkel ziehen, richtig bis tol Grad daneben

Ergebnis-Status:
    correct  richtig
    wrong    falsch (zählt als Versuch)
    form     Wert stimmt, aber die verlangte Form fehlt (zählt als Versuch)
    invalid  Eingabe nicht lesbar (zählt NICHT als Versuch)
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from fractions import Fraction
from math import gcd

from .algebra import parse_term
from .numbers import decimal_places, is_finite_decimal, parse_number

F = Fraction


@dataclass
class CheckResult:
    status: str
    code: str = ""
    message: str = ""
    note: str = ""  # freundlicher Zusatz bei richtiger Antwort
    normalized: str = ""
    extra: dict = field(default_factory=dict)

    @property
    def correct(self) -> bool:
        return self.status == "correct"

    @property
    def counts(self) -> bool:
        return self.status != "invalid"

    def as_dict(self) -> dict:
        return {
            "status": self.status,
            "correct": self.correct,
            "code": self.code,
            "message": self.message,
            "note": self.note,
            "normalized": self.normalized,
        }


def _invalid(msg: str = "") -> CheckResult:
    return CheckResult(
        "invalid",
        "unreadable",
        msg
        or "Diese Eingabe kann ich nicht lesen. Schreibe z. B. 12, 0,5, 3/4 oder 1 1/2.",
    )


def check(spec: dict, answer: dict) -> CheckResult:
    kind = spec.get("type")
    if kind == "number":
        return _check_number(spec, answer)
    if kind == "remainder":
        return _check_remainder(spec, answer)
    if kind == "compare":
        return _check_compare(spec, answer)
    if kind == "expr":
        return _check_expr(spec, answer)
    if kind == "set":
        return _check_set(spec, answer)
    if kind == "numberline":
        return _check_numberline(spec, answer)
    if kind == "points":
        return _check_points(spec, answer)
    if kind == "angle":
        return _check_angle(spec, answer)
    raise ValueError(f"Unbekannter Antworttyp: {kind}")


def _diagnose(expected: Fraction, got: Fraction, spec: dict) -> tuple[str, str]:
    for mc in spec.get("misconceptions", []):
        if F(mc["value"]) == got:
            return mc.get("code", "misconception"), mc.get("hint", "")
    if expected != 0 and got == -expected:
        return "sign", "Schau noch einmal auf das Vorzeichen."
    if expected != 0 and got != 0:
        for k in (1, 2, 3):
            if got == expected * 10**k or got * 10**k == expected:
                return "decimal_shift", "Die Ziffern stimmen fast, prüfe die Stelle des Kommas."
    if expected.denominator == 1 and got.denominator == 1 and abs(expected) >= 10:
        a, b = str(abs(expected.numerator)), str(abs(got.numerator))
        if a != b and sorted(a) == sorted(b) and (expected < 0) == (got < 0):
            return "swapped_digits", "Die Ziffern stimmen, aber nicht ihre Reihenfolge. Schau genau hin."
        if abs(expected - got) == 1:
            return "off_by_one", "Ganz knapp daneben. Prüfe den letzten Schritt (Übertrag oder Zählen)."
    return "wrong", ""


def _check_number(spec: dict, answer: dict) -> CheckResult:
    text = _strip_unit(_strip_parens(_strip_var(str(answer.get("text", "")))))
    if not text:
        return _invalid("Bitte gib zuerst eine Antwort ein.")
    expected = F(spec["value"])
    form = spec.get("form", "any")
    if _RE_DOT_GROUPS.match(text) and "round" not in spec:
        # „1.200“: In der Schule ist der Punkt ein Tausendertrenner, im Englischen ein Komma.
        # Stimmt eine der beiden Lesarten, ist die Antwort richtig, sonst einfach falsch
        # (ohne den irreführenden Komma-Hinweis).
        grouped = parse_number(text.replace(".", ""))
        dotted = parse_number(text)
        for cand in (grouped, dotted):
            if cand is not None and cand.value == expected:
                return CheckResult("correct", "ok", normalized=str(cand.value))
        return CheckResult("wrong", "wrong", "", normalized=str(grouped.value if grouped else ""))
    p = parse_number(text)
    if p is None:
        return _invalid()

    if "tol" in spec:
        return _check_tolerance(expected, p.value, spec)

    if "round" in spec:
        places = int(spec["round"])
        exact = F(spec["exact"])
        half = F(1, 2 * 10**places) + F(1, 10**9)
        if abs(p.value - exact) <= half:
            got_places = decimal_places(p.value) if is_finite_decimal(p.value) else 99
            if got_places <= places:
                return CheckResult("correct", "ok", normalized=str(p.value))
            word = "eine Nachkommastelle" if places == 1 else f"{places} Nachkommastellen"
            return CheckResult("form", "not_rounded", f"Fast! Runde bitte auf {word}.", normalized=str(p.value))
        code, hint = _diagnose(expected, p.value, spec)
        return CheckResult("wrong", code, hint, normalized=str(p.value))

    if p.value != expected:
        code, hint = _diagnose(expected, p.value, spec)
        return CheckResult("wrong", code, hint, normalized=str(p.value))

    # Wert stimmt: Form prüfen
    if form == "reduced":
        if p.form in ("fraction", "mixed"):
            n, d = p.numerator, p.denominator
            if gcd(n, d) != 1:
                return CheckResult("form", "not_reduced",
                                   "Der Wert stimmt! Die Aufgabe verlangt aber, dass du vollständig kürzt.")
            if p.form == "mixed" and expected.denominator != 1 and spec.get("allow_mixed", True) is False:
                return CheckResult("form", "want_fraction", "Der Wert stimmt! Schreibe ihn bitte als Bruch.")
        elif p.form == "decimal" and expected.denominator != 1:
            return CheckResult("form", "want_fraction",
                               "Der Wert stimmt! Schreibe ihn bitte als gekürzten Bruch.")
    elif form == "mixed":
        if expected.denominator != 1:
            if p.form != "mixed":
                return CheckResult("form", "want_mixed",
                                   "Der Wert stimmt! Schreibe ihn bitte als gemischte Zahl, z. B. 2 1/4.")
            if p.numerator >= p.denominator:
                return CheckResult("form", "want_mixed",
                                   "Der Wert stimmt! Bei einer gemischten Zahl ist der Bruchteil kleiner als 1.")
    elif form == "improper":
        if expected.denominator != 1 and p.form != "fraction":
            return CheckResult("form", "want_fraction",
                               "Der Wert stimmt! Schreibe ihn bitte als einen Bruch, z. B. 9/4.")
    elif form == "decimal":
        if p.form not in ("decimal", "integer"):
            return CheckResult("form", "want_decimal",
                               "Der Wert stimmt! Schreibe ihn bitte als Dezimalzahl mit Komma.")
    elif form == "integer":
        pass  # Wert ist ganzzahlig und gleich, jede Schreibweise ist ok
    elif form.startswith("den:"):
        want = int(form[4:])
        if p.form != "fraction" or p.denominator != want:
            return CheckResult("form", "wrong_denominator",
                               f"Der Wert stimmt! Der Nenner soll aber {want} sein.")

    note = ""
    if form == "any" and p.form in ("fraction", "mixed") and gcd(p.numerator, p.denominator) != 1:
        note = "Richtig! Tipp: Dein Bruch lässt sich noch kürzen."
    return CheckResult("correct", "ok", note=note, normalized=str(p.value))


def _parse_int(text) -> int | None:
    p = parse_number(str(text))
    if p is None or p.value.denominator != 1:
        return None
    return p.value.numerator


def _check_remainder(spec: dict, answer: dict) -> CheckResult:
    q_text, r_text = str(answer.get("q", "")).strip(), str(answer.get("r", "")).strip()
    if not q_text:
        return _invalid("Bitte trage das Ergebnis ein.")
    if not r_text:
        r_text = "0"
    q, r = _parse_int(q_text), _parse_int(r_text)
    if q is None or r is None:
        return _invalid("Bitte gib Ergebnis und Rest als ganze Zahlen ein.")
    eq, er = int(spec["q"]), int(spec["r"])
    if q == eq and r == er:
        return CheckResult("correct", "ok", normalized=f"{q} R {r}")
    divisor = spec.get("divisor")
    if divisor and r >= int(divisor):
        return CheckResult("wrong", "remainder_too_big",
                           "Der Rest muss kleiner sein als die Zahl, durch die du teilst.",
                           normalized=f"{q} R {r}")
    if q == eq:
        return CheckResult("wrong", "remainder_wrong", "Das Ergebnis stimmt, prüfe noch den Rest.",
                           normalized=f"{q} R {r}")
    return CheckResult("wrong", "wrong", "", normalized=f"{q} R {r}")


def _check_compare(spec: dict, answer: dict) -> CheckResult:
    choice = str(answer.get("choice", answer.get("text", ""))).strip()
    if choice not in ("<", ">", "="):
        return _invalid("Bitte wähle <, > oder =.")
    if choice == spec["value"]:
        return CheckResult("correct", "ok", normalized=choice)
    return CheckResult("wrong", "wrong", "", normalized=choice)


_VAR_PREFIX = re.compile(r"^\s*[a-z](?:_?\d)?\s*=\s*", re.I)


_RE_DOT_GROUPS = re.compile(r"^[+\-−–]?\d{1,3}(\.\d{3})+$")
# Einheit am Ende (ohne führende Leerzeichen im Muster, damit lange Eingaben nicht langsam werden; CodeQL)
_RE_UNIT = re.compile(r"(€|%|°C?|[A-Za-zÄÖÜäöüß]{1,10}[²³]?)\.?$")


def _strip_parens(text: str) -> str:
    """'(−3)' als −3 lesen: Kinder setzen negative Zahlen oft in Klammern."""
    t = text.strip()
    while len(t) > 2 and t[0] == "(" and t[-1] == ")" and "(" not in t[1:-1] and ")" not in t[1:-1]:
        t = t[1:-1].strip()
    return t


def _strip_unit(text: str) -> str:
    """'12,50 €' oder '8 cm' als Zahl lesen (die Einheit steht ohnehin neben dem Feld)."""
    t = text.strip()
    m = _RE_UNIT.search(t)
    if m:
        head = t[:m.start()].rstrip()
        if head and head[-1] in "0123456789/,":
            return head
    return t


def _strip_var(text: str) -> str:
    """'x = 4' oder 'x1=4' als 4 lesen."""
    return _VAR_PREFIX.sub("", text.strip()).strip()


def _diagnose_expr(got: dict, want: dict, spec: dict) -> tuple[str, str]:
    """Typische Fehler bei Termen erkennen (für Hinweis und Elternübersicht)."""
    for mc in spec.get("misconceptions", []):
        mp = parse_term(mc["value"])
        if mp is not None and mp.poly == got:
            return mc.get("code", "misconception"), mc.get("hint", "")
    if got == {m: -c for m, c in want.items()}:
        return "sign", "Schau noch einmal auf die Vorzeichen."
    if set(got) == set(want) and all(abs(got[m]) == abs(want[m]) for m in want):
        return "sign_term", "Fast! Bei einem Glied stimmt das Vorzeichen nicht. Minus mal Minus ergibt Plus."
    if sorted(got.values()) == sorted(want.values()):
        return "power", "Die Zahlen stimmen, aber prüfe die Hochzahlen: x · x = x²."
    if set(got) < set(want) and all(got[m] == want[m] for m in got):
        return "missing_term", "Das stimmt schon teilweise, aber es fehlt noch ein Glied."
    return "wrong", ""


def _check_expr(spec: dict, answer: dict) -> CheckResult:
    text = str(answer.get("text", "")).strip()
    if not text:
        return _invalid("Bitte gib zuerst eine Antwort ein.")
    p = parse_term(text)
    if p is None:
        return _invalid("Diesen Term kann ich nicht lesen. Schreibe z. B. 3x^2 - 2x + 1 oder 2(x+3).")
    want = parse_term(spec["value"])
    if want is None:  # pragma: no cover - Generatorfehler
        raise ValueError(f"Lösungsterm nicht lesbar: {spec['value']}")
    form = spec.get("form", "any")
    if form == "upto_const":
        # Stammfunktion: Konstante egal, "+ C" darf dastehen
        def strip(poly):
            return {m: c for m, c in poly.items() if m != () and not any(v == "c" for v, _ in m)}
        if strip(p.poly) == strip(want.poly):
            return CheckResult("correct", "ok")
        return CheckResult("wrong", "wrong", "")
    if p.poly != want.poly:
        code, hint = _diagnose_expr(p.poly, want.poly, spec)
        return CheckResult("wrong", code, hint)
    form = spec.get("form", "any")
    if form == "simplified" and (p.has_paren or p.summands != max(1, len(p.poly))):
        return CheckResult("form", "not_simplified",
                           "Der Term ist gleichwertig! Fasse ihn aber noch ganz zusammen, ohne Klammern.")
    if form == "factored" and not p.factored:
        return CheckResult("form", "not_factored",
                           "Der Term ist gleichwertig! Schreibe ihn aber als Produkt mit Klammer, z. B. 3(x + 2).")
    return CheckResult("correct", "ok")


_SPLIT = re.compile(r";|\||\bund\b|\boder\b")            # Teile werden danach gestrippt (CodeQL)
_SPLIT_ORDERED = re.compile(r";|\||<|\bund\b|\boder\b")
# Punkt- oder Vektorname vor einer Klammer: P'(2 | 3), S(−1|4), M = (1; 2; 3), AB = (…)
_RE_POINT = re.compile(r"^(?:[A-Za-z]{1,2}['’′]*\s*(?:=\s*)?)?\((.*)\)$")  # auf gestripptem Text


def _check_set(spec: dict, answer: dict) -> CheckResult:
    text = str(answer.get("text", "")).strip()
    if not text:
        return _invalid("Bitte gib zuerst eine Antwort ein.")
    m = _RE_POINT.match(text)
    if m and "(" not in m.group(1) and ")" not in m.group(1):
        text = m.group(1).strip()  # Koordinaten wie in der Lösung abgeschrieben
    splitter = _SPLIT_ORDERED if spec.get("ordered", False) else _SPLIT
    parts = [x.strip() for x in splitter.split(text) if x.strip()]
    vals = []
    for part in parts:
        q = parse_number(_strip_var(part))
        if q is None:
            return _invalid("Trenne mehrere Zahlen mit einem Strichpunkt, z. B. 3; −2.")
        vals.append(q.value)
    want = [F(v) for v in spec["values"]]
    ordered = spec.get("ordered", False)
    if ordered:
        if vals == want:
            return CheckResult("correct", "ok")
        if len(vals) == len(want) and sorted(vals) == sorted(want):
            return CheckResult("wrong", "order", spec.get("order_hint") or "Die Zahlen stimmen, aber die Reihenfolge nicht (erst x, dann y).")
        return CheckResult("wrong", "wrong", "")
    if sorted(set(vals)) == sorted(set(want)) and len(vals) <= len(want):
        return CheckResult("correct", "ok")
    if len(set(vals)) < len(set(want)) and set(vals) <= set(want):
        n = len(set(want))
        return CheckResult("wrong", "missing", f"Das stimmt schon, aber es gibt {n} Lösungen.")
    return CheckResult("wrong", "wrong", "")


# ---------------------------------------------------------------- 0.1.37: Ziehen und Setzen

def _check_tolerance(expected: Fraction, got: Fraction, spec: dict) -> CheckResult:
    """Messen und Zeichnen: Ein, zwei Grad daneben ist kein Fehler, genauer schafft das auch kein Geodreieck.

    ``near`` nennt typische Verwechslungen, z. B. an der falschen Skala abgelesen:
    [{"value": 115, "code": "wrong_scale", "hint": "…"}], ebenfalls mit Toleranz verglichen.
    """
    tol = F(spec["tol"])
    if abs(got - expected) <= tol:
        note = "" if got == expected else f"Richtig! Ganz genau sind es {_fmt(expected)}{spec.get('unit_note', '')}."
        return CheckResult("correct", "ok", note=note, normalized=str(got))
    for alt in spec.get("near", []):
        if abs(got - F(alt["value"])) <= tol:
            return CheckResult("wrong", alt.get("code", "misconception"), alt.get("hint", ""), normalized=str(got))
    code, hint = _diagnose(expected, got, {k: v for k, v in spec.items() if k != "misconceptions"})
    return CheckResult("wrong", code, hint, normalized=str(got))


def _fmt(v: Fraction) -> str:
    if v.denominator == 1:
        return str(v.numerator)
    return str(float(v)).replace(".", ",")


def _check_numberline(spec: dict, answer: dict) -> CheckResult:
    raw = answer.get("tick")
    if isinstance(raw, bool) or not isinstance(raw, (int, str)) or not str(raw).strip().lstrip("-").isdigit():
        return _invalid("Zieh den Punkt an die richtige Stelle auf dem Zahlenstrahl.")
    tick = int(str(raw).strip())
    if not 0 <= tick <= int(spec["ticks"]):
        return _invalid("Zieh den Punkt an die richtige Stelle auf dem Zahlenstrahl.")
    step = F(spec["step"])
    got = F(spec["min"]) + tick * step
    expected = F(spec["value"])
    norm = str(got)
    if got == expected:
        return CheckResult("correct", "ok", normalized=norm)
    if expected != 0 and got == -expected:
        return CheckResult("wrong", "sign", "Schau noch einmal auf das Vorzeichen: Liegt die Zahl links oder rechts von 0?",
                           normalized=norm)
    if abs(got - expected) == step:
        return CheckResult("wrong", "off_by_one", "Ganz knapp, nur einen Teilstrich daneben. Zähle die Abschnitte noch einmal.",
                           normalized=norm)
    if expected.denominator > 1 and expected.numerator > 0 and got == F(expected.denominator, expected.numerator):
        return CheckResult("wrong", "frac_flipped", "Du hast Zähler und Nenner vertauscht. Der Nenner sagt, in wie viele "
                           "Teile ein Ganzes zerlegt ist, der Zähler, wie viele davon.", normalized=norm)
    return CheckResult("wrong", "wrong", "", normalized=norm)


def _as_point(v) -> tuple[int, int] | None:
    try:
        x, y = v
        if isinstance(x, bool) or isinstance(y, bool):
            return None
        fx, fy = F(str(x)), F(str(y))
    except (TypeError, ValueError, ZeroDivisionError):
        return None
    if fx.denominator != 1 or fy.denominator != 1:
        return None
    return int(fx), int(fy)


def _check_points(spec: dict, answer: dict) -> CheckResult:
    want = {k: (int(v[0]), int(v[1])) for k, v in spec["points"].items()}
    got_raw = answer.get("points") if isinstance(answer.get("points"), dict) else {}
    got = {}
    for k in want:
        if k in got_raw:
            p = _as_point(got_raw[k])
            if p is None:
                return _invalid("Tippe auf einen Gitterpunkt, um den Punkt zu setzen.")
            got[k] = p
    missing = [k for k in want if k not in got]
    if len(missing) == len(want):
        return _invalid("Tippe ins Koordinatensystem, um den Punkt zu setzen."
                        if len(want) == 1 else "Tippe ins Koordinatensystem, um die Punkte zu setzen.")
    if missing:
        return _invalid(f"Es fehlt noch: {', '.join(missing)}. Setze alle Punkte, dann prüfe.")
    wrong = [k for k in want if got[k] != want[k]]
    norm = "; ".join(f"{k}({got[k][0]}|{got[k][1]})" for k in want)
    if not wrong:
        return CheckResult("correct", "ok", normalized=norm)
    if all(got[k] == (want[k][1], want[k][0]) for k in wrong):
        return CheckResult("wrong", "xy_swapped", "Du hast x und y vertauscht. Zuerst geht es nach rechts oder links "
                           "(x-Wert), dann nach oben oder unten (y-Wert).", normalized=norm)
    if all(abs(got[k][0]) == abs(want[k][0]) and abs(got[k][1]) == abs(want[k][1]) for k in wrong):
        return CheckResult("wrong", "sign", "Die Abstände stimmen, aber ein Vorzeichen nicht. Minus bei x heißt links, "
                           "minus bei y heißt unten.", normalized=norm)
    if len(want) > 1 and len(wrong) < len(want):
        ok = len(want) - len(wrong)
        return CheckResult("wrong", "partly", f"{ok} von {len(want)} Punkten stimmen schon. Schau dir "
                           f"{', '.join(wrong)} noch einmal an.", normalized=norm)
    return CheckResult("wrong", "wrong", "", normalized=norm)


def _check_angle(spec: dict, answer: dict) -> CheckResult:
    raw = answer.get("deg")
    try:
        got = F(str(raw))
    except (TypeError, ValueError, ZeroDivisionError):
        return _invalid("Zieh den freien Schenkel, bis der Winkel stimmt.")
    if raw is None or got <= 0:
        return _invalid("Zieh den freien Schenkel, bis der Winkel stimmt.")
    return _check_tolerance(F(spec["value"]), got, {**spec, "unit_note": "°"})
