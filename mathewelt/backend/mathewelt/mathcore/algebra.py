"""Exakte Terme (Polynome) für Klasse 8–10.

Ein Term wird in ein Polynom mit Bruch-Koeffizienten übersetzt. Zwei Terme
sind gleich, wenn ihre Polynome gleich sind. Das ist ein exakter Vergleich,
keine Stichprobe und keine KI.

Erlaubt: Zahlen (mit Komma), Variablen a–z, + − · * × : /, ^ und ² ³,
Klammern und weggelassene Malpunkte (2x, 3(x+1), (x+1)(x−1)).
Teilen ist nur durch Zahlen erlaubt.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction

F = Fraction

Mono = tuple  # ((var, exp), ...) sortiert
Poly = dict  # Mono -> Fraction (ohne Nullen)


class TermError(ValueError):
    pass


def p_const(c) -> Poly:
    c = F(c)
    return {(): c} if c else {}


def p_var(v: str) -> Poly:
    return {((v, 1),): F(1)}


def p_add(a: Poly, b: Poly) -> Poly:
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, F(0)) + c
        if not out[m]:
            del out[m]
    return out


def p_neg(a: Poly) -> Poly:
    return {m: -c for m, c in a.items()}


def _mono_mul(m1: Mono, m2: Mono) -> Mono:
    d: dict[str, int] = {}
    for v, e in m1 + m2:
        d[v] = d.get(v, 0) + e
    return tuple(sorted(d.items()))


def p_mul(a: Poly, b: Poly) -> Poly:
    out: Poly = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = _mono_mul(m1, m2)
            out[m] = out.get(m, F(0)) + c1 * c2
            if not out[m]:
                del out[m]
    return out


def p_pow(a: Poly, n: int) -> Poly:
    out = p_const(1)
    for _ in range(n):
        out = p_mul(out, a)
    return out


def p_is_const(a: Poly) -> bool:
    return all(m == () for m in a)


def p_const_value(a: Poly) -> Fraction:
    return a.get((), F(0))


def p_degree(a: Poly) -> int:
    return max((sum(e for _, e in m) for m in a), default=0)


# ---------------------------------------------------------------- Einlesen

_TOKEN = re.compile(r"\s*(?:(\d+(?:[.,]\d+)?|[.,]\d+)|([a-z])|(\*\*|[-+*/^()]))")
_SUP_DIGITS = "⁰¹²³⁴⁵⁶⁷⁸⁹"
_RE_SUP = re.compile(f"[{_SUP_DIGITS}]+")


def normalize_term(text: str) -> str:
    s = str(text).strip().lower()
    for ch in "−–—‒":
        s = s.replace(ch, "-")
    for ch in "·×⋅∙":
        s = s.replace(ch, "*")
    s = s.replace(":", "/")
    # Hochgestellte Ziffern (x², x⁷, x¹²) wie ^2, ^7, ^12 lesen
    s = _RE_SUP.sub(lambda m: "^" + "".join(str(_SUP_DIGITS.index(c)) for c in m.group()), s)
    s = s.replace("**", "^")
    s = re.sub(r"\^\s*\(\s*(\d+)\s*\)", r"^\1", s)  # x^(7)
    # "y =", "f(x) =", "u =", "t(x) =" vorne weglassen
    s = re.sub(r"^\s*[a-z]\s*(?:\(\s*[a-z]\s*\)\s*)?=\s*", "", s)  # ohne doppeltes \s* (CodeQL)
    return s


@dataclass
class Parsed:
    poly: Poly
    summands: int  # Anzahl der Summanden auf oberster Ebene
    factored: bool  # oberste Ebene ist ein Produkt mit einer Klammer-Summe
    has_paren: bool


class _Parser:
    def __init__(self, text: str):
        self.toks: list[tuple[str, str]] = []
        pos = 0
        text = text.rstrip()
        while pos < len(text):
            m = _TOKEN.match(text, pos)
            if not m or m.end() == pos:
                raise TermError("Zeichen nicht erlaubt")
            if m.group(1):
                self.toks.append(("num", m.group(1)))
            elif m.group(2):
                self.toks.append(("var", m.group(2)))
            else:
                self.toks.append(("op", m.group(3)))
            pos = m.end()
        self.i = 0

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else ("end", "")

    def take(self):
        t = self.peek()
        self.i += 1
        return t

    def parse(self) -> Parsed:
        if not self.toks:
            raise TermError("leer")
        poly, summands, factored = self.expr()
        if self.peek()[0] != "end":
            raise TermError("Rest nicht lesbar")
        return Parsed(poly, summands, factored, any(t == ("op", "(") for t in self.toks))

    def expr(self):
        poly, factored = self.term()
        n = 1
        while self.peek() in (("op", "+"), ("op", "-")):
            op = self.take()[1]
            t, _ = self.term()
            poly = p_add(poly, t if op == "+" else p_neg(t))
            n += 1
        return poly, n, (factored if n == 1 else False)

    def term(self):
        poly, paren_sum = self.unary()
        factors = 1
        while True:
            t = self.peek()
            if t in (("op", "*"), ("op", "/")):
                self.take()
                f, ps = self.unary()
                if t[1] == "/":
                    if not p_is_const(f) or not p_const_value(f):
                        raise TermError("Teilen nur durch Zahlen")
                    f = p_const(1 / p_const_value(f))
                poly = p_mul(poly, f)
            elif t[0] == "var" or t == ("op", "("):
                f, ps = self.power()  # weggelassener Malpunkt
                poly = p_mul(poly, f)
            else:
                break
            paren_sum = paren_sum or ps
            factors += 1
        return poly, (paren_sum and factors > 1)

    def unary(self):
        t = self.peek()
        if t in (("op", "-"), ("op", "+")):
            self.take()
            f, ps = self.unary()
            return (p_neg(f) if t[1] == "-" else f), ps
        return self.power()

    def power(self):
        base, ps = self.atom()
        if self.peek() == ("op", "^"):
            self.take()
            k, v = self.take()
            if k != "num" or not v.isdigit() or int(v) > 12:
                raise TermError("Hochzahl muss eine ganze Zahl sein")
            base = p_pow(base, int(v))
        return base, ps

    def atom(self):
        k, v = self.take()
        if k == "num":
            return p_const(F(Decimal(v.replace(",", ".")))), False
        if k == "var":
            return p_var(v), False
        if (k, v) == ("op", "("):
            poly, n, _ = self.expr()
            if self.take() != ("op", ")"):
                raise TermError("Klammer fehlt")
            return poly, n > 1
        raise TermError("unerwartet")


def parse_term(text: str) -> Parsed | None:
    s = normalize_term(text)
    if not s:
        return None
    try:
        return _Parser(s).parse()
    except (TermError, ArithmeticError, ValueError):
        return None


# ---------------------------------------------------------------- Ausgeben

_SUP_OUT = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def _coef_text(c: Fraction) -> str:
    from .numbers import plain
    return plain(c).replace("−", "")


def _mono_sort_key(m: Mono, order: str):
    return (-sum(e for _, e in m), [order.index(v) if v in order else 99 for v, _ in m])


def poly_text(p: Poly, ascii_: bool = False, order: str = "xyzabnt") -> str:
    """Schulbuch-Schreibweise: 3x² − 2x + 1 (oder 3x^2-2x+1 mit ascii_)."""
    if not p:
        return "0"
    parts = []
    for m in sorted(p, key=lambda m: _mono_sort_key(m, order)):
        c = p[m]
        vs = "".join(v + ((("^" + str(e)) if ascii_ else str(e).translate(_SUP_OUT)) if e > 1 else "")
                     for v, e in m)
        mag = abs(c)
        if vs:
            cs = "" if mag == 1 else _coef_text(mag)
            if cs and "/" in cs:
                cs = f"({cs})" if ascii_ else cs + "·"
        else:
            cs = _coef_text(mag)
        body = cs + vs
        if not parts:
            parts.append(("-" if ascii_ else "−") + body if c < 0 else body)
        else:
            parts.append(("-" if ascii_ else " − ") + body if c < 0 else ("+" if ascii_ else " + ") + body)
    return "".join(parts)


def term_value(text: str) -> Poly:
    p = parse_term(text)
    if p is None:
        raise TermError(f"Term nicht lesbar: {text}")
    return p.poly


def p_diff(a: Poly, v: str = "x") -> Poly:
    """Ableitung nach v."""
    out: Poly = {}
    for m, c in a.items():
        d = dict(m)
        e = d.get(v, 0)
        if not e:
            continue
        if e == 1:
            del d[v]
        else:
            d[v] = e - 1
        mm = tuple(sorted(d.items()))
        out[mm] = out.get(mm, F(0)) + c * e
        if not out[mm]:
            del out[mm]
    return out


def p_integrate(a: Poly, v: str = "x") -> Poly:
    """Stammfunktion ohne Konstante."""
    out: Poly = {}
    for m, c in a.items():
        d = dict(m)
        e = d.get(v, 0)
        d[v] = e + 1
        out[tuple(sorted(d.items()))] = c / (e + 1)
    return out


def p_eval(a: Poly, x, v: str = "x") -> Fraction:
    """Wert eines Polynoms in einer Variablen."""
    x = F(x)
    total = F(0)
    for m, c in a.items():
        term = c
        for var, e in m:
            if var != v:
                raise TermError("weitere Variable")
            term *= x ** e
        total += term
    return total
