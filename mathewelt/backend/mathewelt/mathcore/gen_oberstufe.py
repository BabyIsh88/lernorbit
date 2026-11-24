"""Generatoren für Klasse 11–12: Ableitungen, Integrale, Exponential/Logarithmus, Vektoren, Stochastik.

Alle Ergebnisse werden exakt berechnet (Polynome mit Bruch-Koeffizienten). Nur wo es
in der Schule ohnehin gerundet wird (ln, Wahrscheinlichkeiten der Binomialverteilung,
nicht ganzzahlige Vektorlängen), gibt es gerundete Ergebnisse.
"""

from __future__ import annotations

import math
from fractions import Fraction

from .algebra import p_diff, p_eval, p_integrate, poly_text, term_value
from .build import approx, dec_expr, expr_task, number_task, rounded_task, set_task
from .gen_algebra import lin, lin_ascii, nz, sgn
from .numbers import F, approx_text, fm, pfm, frac_markup, is_finite_decimal, num, paren, person, pw
from .registry import generator

TA, TI, TE, TV, TS = "ableitungen", "integrale", "exp_log", "vektoren", "stochastik"


def poly_from(coefs) -> dict:
    """coefs[i] gehört zu x^i."""
    return term_value("+".join(f"({F(c)})*x^{i}" for i, c in enumerate(coefs) if c) or "0")


def show(p) -> str:
    return poly_text(p)


def ascii_(p) -> str:
    return poly_text(p, ascii_=True)


def _rand_poly(rng, level, deg=None):
    if level == 1:
        n = rng.randint(2, 5)
        return poly_from([0] * n + [nz(rng, -6, 6)])
    deg = deg or rng.randint(2, 4)
    coefs = [rng.randint(-9, 9) for _ in range(deg)] + [nz(rng, -5, 5)]
    if level == 3:
        coefs[deg] = F(nz(rng, -4, 4), rng.choice([2, 3, 4]))
        if deg >= 2:
            coefs[deg - 1] = F(rng.randint(-6, 6), rng.choice([1, 2]))
    return poly_from(coefs)


# ---------------------------------------------------------------- Ableitungen (Kl. 11–12)

@generator("abl.potenz", TA, "Ableitung bilden", "Ableitung mit Potenz-, Faktor- und Summenregel",
           "f'(x) von Polynomen")
def abl_potenz(rng, level):
    f = _rand_poly(rng, level)
    d = p_diff(f)
    hints = ["Potenzregel: (xⁿ)' = n · xⁿ⁻¹. Ein Faktor davor bleibt stehen.",
             "Zahlen ohne x fallen beim Ableiten weg. Summen leitest du Glied für Glied ab."]
    steps = [f"f(x) = {show(f)}", "Jedes Glied einzeln ableiten.", f"f'(x) = {show(d)}"]
    return expr_task(f"Bilde die Ableitung von f(x) = {show(f)}. Gib f'(x) an.", ascii_(d), hints, steps,
                     f"ap:{ascii_(f)}")


@generator("abl.stelle", TA, "Steigung an einer Stelle", "f'(a) berechnen", "Ableitung bilden und einsetzen")
def abl_stelle(rng, level):
    f = _rand_poly(rng, max(2, level))
    a = rng.randint(-3, 3)
    d = p_diff(f)
    val = p_eval(d, a)
    hints = ["Bilde zuerst die Ableitung f'(x).", f"Setze dann {num(a)} für x ein."]
    steps = [f"f'(x) = {show(d)}", f"f'({num(a)}) = {fm(val)}"]
    return number_task(f"Gegeben ist f(x) = {show(f)}. Berechne die Steigung des Graphen an der Stelle x = {num(a)}.",
                       val, hints, steps, f"as:{ascii_(f)}:{a}", expr=dec_expr(val))


@generator("abl.tangente", TA, "Tangente", "Tangentengleichung aufstellen", "y = f'(a)·(x − a) + f(a)")
def abl_tangente(rng, level):
    f = _rand_poly(rng, 2, deg=2 if level < 3 else 3)
    a = rng.randint(-3, 3)
    m, fa = p_eval(p_diff(f), a), p_eval(f, a)
    b = fa - m * a
    hints = ["Die Tangente hat die Steigung m = f'(a) und geht durch den Punkt (a | f(a)).",
             "Tangente: y = f'(a) · (x − a) + f(a). Gib nur den Term an, z. B. 3x − 2."]
    steps = [f"f({num(a)}) = {fm(fa)}", f"f'(x) = {show(p_diff(f))}, also m = f'({num(a)}) = {fm(m)}",
             f"b = f(a) − m · a = {fm(fa)} − {pfm(m)} · {paren(a)} = {fm(b)}", f"t(x) = {lin(m, b)}"]
    return expr_task(f"Bestimme die Gleichung der Tangente an f(x) = {show(f)} im Punkt mit x = {num(a)}.",
                     lin_ascii(m, b), hints, steps, f"at:{ascii_(f)}:{a}")


@generator("abl.extrem", TA, "Extremstellen", "Extremstellen berechnen", "f'(x) = 0 bei ganzrationalen Funktionen")
def abl_extrem(rng, level):
    r1 = rng.randint(-5, 5)
    r2 = r1 + rng.choice([2, 4, 6]) * (1 if rng.random() < 0.5 else -1)
    k = 3 if level < 3 else rng.choice([-3, 6, -6])
    # f'(x) = k(x − r1)(x − r2)  ->  f(x) = Stammfunktion + d
    dpoly = term_value(f"{k}*(x-({r1}))*(x-({r2}))")
    f = p_integrate(dpoly)
    c = rng.randint(-9, 9)
    if c:
        f = {**f, (): F(c)}
    hints = ["An einer Extremstelle ist die Steigung 0: Löse f'(x) = 0.",
             "Trenne die beiden Stellen mit ; (Strichpunkt)."]
    steps = [f"f'(x) = {show(dpoly)}", f"f'(x) = 0 ⇔ {show(dpoly)} = 0",
             f"x₁ = {num(r1)}, x₂ = {num(r2)} (f'' ≠ 0, also echte Extremstellen)"]
    return set_task(f"Berechne die Extremstellen von f(x) = {show(f)}.", [r1, r2], hints, steps,
                    f"ae:{ascii_(f)}")


@generator("abl.wende", TA, "Wendestelle", "Wendestelle berechnen", "f''(x) = 0 bei Funktionen 3. Grades")
def abl_wende(rng, level):
    a = nz(rng, -3, 3) if level > 1 else rng.choice([1, 2, -1])
    xw = rng.randint(-4, 4)
    b = -3 * a * xw
    c, d = rng.randint(-9, 9), rng.randint(-9, 9)
    f = poly_from([d, c, b, a])
    f2 = p_diff(p_diff(f))
    hints = ["An der Wendestelle ist die zweite Ableitung 0.", "Leite zweimal ab und löse f''(x) = 0."]
    steps = [f"f'(x) = {show(p_diff(f))}", f"f''(x) = {show(f2)}", f"f''(x) = 0 ⇔ x = {num(xw)}"]
    return number_task(f"Berechne die Wendestelle von f(x) = {show(f)}.", xw, hints, steps,
                       f"aw:{ascii_(f)}", expr=str(xw))


# ---------------------------------------------------------------- Integrale (Kl. 12)

@generator("int.stamm", TI, "Stammfunktion", "Stammfunktion bilden", "F(x) mit F'(x) = f(x)")
def int_stamm(rng, level):
    deg = rng.randint(1, 3)
    coefs = [rng.randint(-9, 9) for _ in range(deg)] + [nz(rng, -6, 6)]
    if level == 1:
        coefs = [0] * deg + [nz(rng, 1, 6) * (deg + 1)]
    elif level == 2:
        coefs = [c * (i + 1) for i, c in enumerate(coefs)]  # glatte Koeffizienten
    f = poly_from(coefs)
    big = p_integrate(f)
    hints = ["Umkehrung der Potenzregel: xⁿ wird zu xⁿ⁺¹ : (n + 1).",
             "Die Konstante C kannst du weglassen oder als + C anhängen."]
    steps = [f"f(x) = {show(f)}", "Jedes Glied: Hochzahl um 1 erhöhen und durch die neue Hochzahl teilen.",
             f"F(x) = {show(big)} + C"]
    t = expr_task(f"Gib eine Stammfunktion F von f(x) = {show(f)} an.", ascii_(big), hints, steps,
                  f"is:{ascii_(f)}", form="any")
    t.answer["form"] = "upto_const"
    t.solution += " + C"
    return t


@generator("int.bestimmt", TI, "Bestimmtes Integral", "Integral berechnen", "∫ von a bis b mit Stammfunktion")
def int_bestimmt(rng, level):
    deg = 1 if level == 1 else rng.randint(2, 3)
    coefs = [rng.randint(-6, 6) for _ in range(deg)] + [nz(rng, -4, 4)]
    f = poly_from(coefs)
    a = rng.randint(-2, 1) if level > 1 else 0
    b = a + rng.randint(1, 3)
    big = p_integrate(f)
    val = p_eval(big, b) - p_eval(big, a)
    hints = ["Bilde eine Stammfunktion F.", f"Rechne F({num(b)}) − F({num(a)})."]
    steps = [f"F(x) = {show(big)}", f"F({num(b)}) = {fm(p_eval(big, b))}", f"F({num(a)}) = {fm(p_eval(big, a))}",
             f"Integral = {fm(p_eval(big, b))} − {pfm(p_eval(big, a))} = {fm(val)}"]
    bruch = "" if is_finite_decimal(F(val)) else " Gib das Ergebnis als Bruch an."
    return number_task(f"Berechne das Integral von {num(a)} bis {num(b)} über f(x) = {show(f)}.{bruch}", val, hints, steps,
                       f"ib:{ascii_(f)}:{a}:{b}", expr=dec_expr(val))


@generator("int.flaeche", TI, "Fläche unter der Kurve", "Fläche zwischen Parabel und x-Achse",
           "Nullstellen als Grenzen, dann integrieren")
def int_flaeche(rng, level):
    r1 = rng.randint(-4, 2)
    r2 = r1 + rng.randint(1, 5)
    k = rng.choice([1, -1]) if level < 3 else rng.choice([1, -1, 2, -2, 3])
    f = term_value(f"{k}*(x-({r1}))*(x-({r2}))")
    big = p_integrate(f)
    val = abs(p_eval(big, r2) - p_eval(big, r1))
    hints = ["Die Nullstellen sind die Grenzen der Fläche.", "Liegt die Fläche unter der x-Achse, wird das Integral negativ: Nimm den Betrag."]
    steps = [f"Nullstellen: x = {num(r1)} und x = {num(r2)}", f"F(x) = {show(big)}",
             f"|F({num(r2)}) − F({num(r1)})| = {fm(val)}"]
    bruch = "" if is_finite_decimal(F(val)) else " Gib sie als Bruch an (FE = Flächeneinheiten)."
    return number_task(f"Wie groß ist die Fläche, die der Graph von f(x) = {show(f)} mit der x-Achse einschließt?{bruch}",
                       val, hints, steps, f"if:{ascii_(f)}", expr=dec_expr(val), unit="FE")


# ---------------------------------------------------------------- Exponential und Logarithmus (Kl. 11)

def _log_word(b) -> str:
    return {10: "lg", 2: "log₂", 3: "log₃", 5: "log₅", 4: "log₄"}.get(b, f"log_{b}")


@generator("log.berechnen", TE, "Logarithmus berechnen", "Logarithmen ohne Rechner", "log_b(x) = ? weil b^? = x")
def log_berechnen(rng, level):
    b = rng.choice([2, 3, 5, 10])
    k = rng.randint(1, 5 if b == 2 else 4 if b == 3 else 3) if level == 1 else rng.randint(-3, 5)
    if b > 3 and k > 4:
        k = 3
    x = F(b) ** k
    shown = num(x) if x.denominator == 1 or b == 10 else fm(x)
    hints = [f"Frage: {b} hoch wie viel ergibt {shown}?", "Ein Ergebnis kleiner als 1 bedeutet eine negative Hochzahl."]
    steps = [f"{pw(b, k)} = {shown}", f"Also {_log_word(b)}({shown}) = {num(k)}"]
    return number_task(f"Berechne ohne Taschenrechner: {_log_word(b)}({shown})", k, hints, steps,
                       f"lb:{b}:{k}", expr=str(k))


@generator("log.gleichung", TE, "Exponentialgleichungen", "b^x = c lösen", "Mit Logarithmus oder durch Vergleichen")
def log_gleichung(rng, level):
    b = rng.choice([2, 3, 4, 5])
    k = rng.randint(1, 6 if b == 2 else 4)
    a = 1 if level < 3 else rng.choice([2, 3, 5])
    rhs = a * b ** k
    if level == 2 and rng.random() < 0.5:
        # b^(x + s) = c
        s = nz(rng, -3, 3)
        x = k - s
        hints = [f"Schreibe {rhs} als Potenz von {b}.", "Vergleiche dann die Hochzahlen."]
        steps = [f"{rhs} = {pw(b, k)}", f"x {sgn(s)} = {k}", f"x = {num(x)}"]
        return number_task(f"Löse: {pw(b, f'x {sgn(s)}')} = {rhs}", x, hints, steps, f"lgs:{b}:{s}:{k}", expr=str(x))
    left = f"{a} · {pw(b, 'x')}" if a != 1 else pw(b, "x")
    hints = ([f"Teile zuerst durch {a}."] if a != 1 else []) + [f"Schreibe {rhs // a} als Potenz von {b}, oder nutze den Logarithmus."]
    steps = ([f": {a}: {pw(b, 'x')} = {rhs // a}"] if a != 1 else []) + [f"{rhs // a} = {pw(b, k)}", f"x = {k}"]
    return number_task(f"Löse: {left} = {rhs}", k, hints, steps, f"lg:{a}:{b}:{k}", expr=str(k))


@generator("log.ln", TE, "Natürlicher Logarithmus", "e^x = c mit ln lösen", "Ergebnis auf zwei Nachkommastellen")
def log_ln(rng, level):
    c = rng.randint(2, 50)
    a = 1 if level == 1 else rng.randint(2, 5)
    k = 1 if level < 3 else rng.choice([2, 3, F(1, 2)])
    rhs = a * c
    x = math.log(c) / float(k)
    ex = "x" if k == 1 else f"{fm(F(k))}·x" if isinstance(k, Fraction) else f"{k}x"
    left = pw("e", ex) if k != 1 else "eˣ"
    left = f"{a} · {left}" if a != 1 else left
    hints = ([f"Teile zuerst durch {a}."] if a != 1 else []) + ["Wende auf beiden Seiten ln an: ln(eᵘ) = u."]
    steps = ([f"{pw('e', ex)} = {c}"] if a != 1 else []) + [f"{ex} = ln({c}) ≈ {math.log(c):.4f}".replace(".", ",")]
    if k != 1:
        steps.append(f"x ≈ {x:.4f}".replace(".", ","))
    return rounded_task(f"Löse: {left} = {rhs}. Runde auf zwei Nachkommastellen.", x, 2, hints, steps,
                        f"ll:{a}:{c}:{k}")


# ---------------------------------------------------------------- Vektoren (Kl. 11–12)

def vec(v) -> str:
    return "(" + "; ".join(num(F(x)) for x in v) + ")"


QUADS = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 6, 7, 11), (3, 4, 12, 13), (2, 10, 11, 15)]


@generator("vek.verbindung", TV, "Verbindungsvektor", "Vektor von A nach B", "AB = B − A")
def vek_verbindung(rng, level):
    lo, hi = (0, 9) if level == 1 else (-9, 9)
    A = [rng.randint(lo, hi) for _ in range(3)]
    B = [rng.randint(lo, hi) for _ in range(3)]
    ab = [b - a for a, b in zip(A, B)]
    hints = ["Spitze minus Fuß: AB = B − A.", "Gib die drei Koordinaten so ein: x; y; z"]
    steps = [f"AB = {vec(B)} − {vec(A)}", f"AB = {vec(ab)}"]
    return set_task(f"Gegeben sind A{vec(A)} und B{vec(B)}. Berechne den Vektor AB.", ab, hints, steps,
                    f"vv:{A}:{B}", ordered=True, solution=vec(ab))


@generator("vek.betrag", TV, "Länge eines Vektors", "Betrag berechnen", "|v| = √(x² + y² + z²)")
def vek_betrag(rng, level):
    if level < 3:
        q = list(rng.choice(QUADS))
        n = q.pop()
        rng.shuffle(q)
        v = [x * rng.choice([1, -1]) for x in q] if level == 2 else q
        hints = ["|v| = √(x² + y² + z²)"]
        steps = [f"x² + y² + z² = {' + '.join(str(x * x) for x in v)} = {n * n}", f"|v| = √{n * n} = {n}"]
        return number_task(f"Berechne die Länge des Vektors v = {vec(v)}.", n, hints, steps, f"vb:{v}", expr=str(n))
    v = [rng.randint(-9, 9) for _ in range(3)]
    s = sum(x * x for x in v) or 1
    v = v if any(v) else [1, 0, 0]
    hints = ["|v| = √(x² + y² + z²)", "Runde auf eine Nachkommastelle."]
    steps = [f"x² + y² + z² = {s}", f"|v| = √{s} ≈ {approx_text(math.sqrt(s), 3)}"]
    return rounded_task(f"Berechne die Länge des Vektors v = {vec(v)}. Runde auf eine Nachkommastelle.", math.sqrt(s), 1,
                        hints, steps, f"vbr:{v}")


@generator("vek.skalar", TV, "Skalarprodukt", "Skalarprodukt und Orthogonalität", "a · b = a₁b₁ + a₂b₂ + a₃b₃")
def vek_skalar(rng, level):
    a = [rng.randint(-6, 6) for _ in range(3)]
    b = [rng.randint(-6, 6) for _ in range(3)]
    if level < 3:
        val = sum(x * y for x, y in zip(a, b))
        hints = ["Multipliziere die Koordinaten paarweise und addiere."]
        steps = [" + ".join(f"{paren(x)} · {paren(y)}" for x, y in zip(a, b)) + f" = {num(val)}"]
        return number_task(f"Berechne das Skalarprodukt von a = {vec(a)} und b = {vec(b)}.", val, hints, steps,
                           f"vs:{a}:{b}", expr=str(val))
    # t so wählen, dass a ⟂ (b1, b2, t): a1b1 + a2b2 + a3·t = 0
    a[2] = nz(rng, -4, 4)
    t = rng.randint(-6, 6)
    b[1] = rng.randint(-6, 6)
    # b0 passend wählen: a0*b0 = -(a1*b1 + a2*t) braucht Teilbarkeit -> a0 = 1 oder -1
    a[0] = rng.choice([1, -1])
    b[0] = -(a[1] * b[1] + a[2] * t) * a[0]
    hints = ["Zwei Vektoren sind orthogonal, wenn ihr Skalarprodukt 0 ist.", "Stelle die Gleichung a · b = 0 auf und löse nach t."]
    steps = [f"{paren(a[0])} · {paren(b[0])} + {paren(a[1])} · {paren(b[1])} + {paren(a[2])} · t = 0", f"t = {num(t)}"]
    bt = f"({num(b[0])}; {num(b[1])}; t)"
    return number_task(f"Für welches t sind a = {vec(a)} und b = {bt} orthogonal?", t, hints, steps,
                       f"vo:{a}:{b[:2]}", expr=str(t))


@generator("vek.mittelpunkt", TV, "Mittelpunkt", "Mittelpunkt einer Strecke", "M = (A + B) : 2")
def vek_mittelpunkt(rng, level):
    A = [rng.randint(-9, 9) for _ in range(3)]
    B = [rng.randint(-9, 9) for _ in range(3)]
    if level == 1:
        B = [a + 2 * rng.randint(-4, 4) for a in A]
    M = [F(a + b, 2) for a, b in zip(A, B)]
    hints = ["Mittelpunkt: Koordinaten addieren und halbieren.", "Gib die drei Koordinaten so ein: x; y; z"]
    steps = [f"M = ({vec(A)} + {vec(B)}) : 2", f"M = {vec(M)}"]
    return set_task(f"Berechne den Mittelpunkt M der Strecke von A{vec(A)} nach B{vec(B)}.", M, hints, steps,
                    f"vm:{A}:{B}", ordered=True, solution=vec(M))


# ---------------------------------------------------------------- Stochastik (Kl. 11–12)

@generator("sto.laplace", TS, "Laplace-Wahrscheinlichkeit", "Günstige durch mögliche Ergebnisse",
           "Würfel, Urne, Glücksrad")
def sto_laplace(rng, level):
    kind = rng.choice(["wuerfel", "urne"]) if level == 1 else rng.choice(["urne", "zwei_wuerfel"])
    if kind == "wuerfel":
        k = rng.choice([("eine gerade Zahl", 3), ("eine Zahl größer als 4", 2), ("eine 6", 1), ("höchstens eine 2", 2),
                        ("eine Primzahl", 3)])
        p = F(k[1], 6)
        prompt = f"Ein Würfel wird einmal geworfen. Wie groß ist die Wahrscheinlichkeit für {k[0]}?"
        steps = [f"Günstig: {k[1]}, möglich: 6", f"P = {frac_markup(k[1], 6)} = {fm(p)}"]
    elif kind == "urne":
        r, b, g = rng.randint(1, 8), rng.randint(1, 8), rng.choice([0, 2, 3, 4, 5, 6])
        n = r + b + g
        p = F(r, n)
        prompt = ((f"In einer Urne liegen {r} rote, {b} blaue und {g} grüne" if g else f"In einer Urne liegen {r} rote und {b} blaue") +
                  " Kugeln. Du ziehst eine Kugel. Wie groß ist die Wahrscheinlichkeit für Rot?")
        steps = [f"Günstig: {r}, möglich: {n}", f"P = {frac_markup(r, n)} = {fm(p)}"]
    else:
        s = rng.randint(3, 11)
        fav = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
        p = F(fav, 36)
        prompt = f"Zwei Würfel werden geworfen. Wie groß ist die Wahrscheinlichkeit, dass die Augensumme {s} ist?"
        steps = [f"Paare mit Summe {s}: {fav} von 36", f"P = {frac_markup(fav, 36)} = {fm(p)}"]
    hints = ["P = Anzahl günstiger Ergebnisse : Anzahl möglicher Ergebnisse",
             "Du kannst als Bruch (z. B. 1/6) oder Dezimalzahl antworten."]
    return number_task(prompt, p, hints, steps, f"sl:{prompt}", expr=dec_expr(p))


@generator("sto.baum", TS, "Baumdiagramm", "Zweistufige Zufallsexperimente", "Pfadregel, mit und ohne Zurücklegen")
def sto_baum(rng, level):
    r, b = rng.randint(2, 7), rng.randint(2, 7)
    n = r + b
    back = level == 1
    kind = rng.choice(["rr", "verschieden"]) if level == 3 else "rr"
    if back:
        p = F(r, n) ** 2
        steps = [f"P(rot) = {frac_markup(r, n)}", f"P(rot, rot) = {frac_markup(r, n)} · {frac_markup(r, n)} = {fm(p)}"]
        how = "mit Zurücklegen"
    elif kind == "rr":
        p = F(r, n) * F(r - 1, n - 1)
        steps = [f"1. Zug: {frac_markup(r, n)}", f"2. Zug: noch {r - 1} rote von {n - 1}",
                 f"P = {frac_markup(r, n)} · {frac_markup(r - 1, n - 1)} = {fm(p)}"]
        how = "ohne Zurücklegen"
    else:
        p = F(r, n) * F(b, n - 1) + F(b, n) * F(r, n - 1)
        steps = [f"P(rot, blau) = {frac_markup(r, n)} · {frac_markup(b, n - 1)}",
                 f"P(blau, rot) = {frac_markup(b, n)} · {frac_markup(r, n - 1)}",
                 f"Summe = {fm(p)}"]
        how = "ohne Zurücklegen"
    what = "zwei rote Kugeln" if kind == "rr" or back else "zwei verschiedenfarbige Kugeln"
    prompt = f"In einer Urne sind {r} rote und {b} blaue Kugeln. Du ziehst zweimal {how}. Wie groß ist die Wahrscheinlichkeit für {what}?"
    hints = ["Pfadregel: Wahrscheinlichkeiten entlang eines Pfades malnehmen.",
             "Mehrere passende Pfade: Wahrscheinlichkeiten addieren." if kind != "rr" else
             ("Ohne Zurücklegen ändert sich der Inhalt der Urne nach dem 1. Zug." if not back else "Mit Zurücklegen bleibt alles gleich.")]
    return number_task(prompt, p, hints, steps, f"sb:{r}:{b}:{back}:{kind}", expr=dec_expr(p))


@generator("sto.binomkoeff", TS, "Binomialkoeffizient", "n über k berechnen", "Anzahl der Möglichkeiten")
def sto_binomkoeff(rng, level):
    n = rng.randint(4, 8) if level == 1 else rng.randint(6, 15)
    k = rng.randint(1, min(3, n - 1)) if level == 1 else rng.randint(2, n - 2)
    val = math.comb(n, k)
    name, pron = person(rng)
    if level == 3:
        prompt = f"{name} wählt aus {n} Büchern {k} für den Urlaub aus. Wie viele Möglichkeiten hat {pron}?"
    else:
        prompt = f"Berechne den Binomialkoeffizienten „{n} über {k}“."
    hints = ["n über k = n! : (k! · (n − k)!)", "Die Reihenfolge spielt keine Rolle."]
    steps = [f"{n} über {k} = {n}! : ({k}! · {n - k}!)", f"= {val}"]
    return number_task(prompt, val, hints, steps, f"sk:{n}:{k}:{level == 3}", expr=str(val))


@generator("sto.binomial", TS, "Binomialverteilung", "P(X = k) und Erwartungswert", "Bernoulli-Formel")
def sto_binomial(rng, level):
    n = rng.randint(3, 6) if level == 1 else rng.randint(5, 12)
    p = rng.choice([F(1, 2), F(1, 6), F(1, 4), F(3, 10), F(2, 5), F(7, 10)])
    if level == 1 and rng.random() < 0.5:
        e = n * p
        hints = ["Erwartungswert der Binomialverteilung: E(X) = n · p"]
        steps = [f"E(X) = {n} · {fm(p)} = {fm(e)}"]
        return number_task(f"Ein Zufallsexperiment mit Trefferwahrscheinlichkeit p = {fm(p)} wird {n}-mal wiederholt. "
                           "Wie viele Treffer erwartest du (Erwartungswert)?", e, hints, steps, f"se:{n}:{p}",
                           expr=dec_expr(e))
    k = rng.randint(0, n)
    exact = math.comb(n, k) * F(p) ** k * (1 - F(p)) ** (n - k)  # exakt, damit genau gerundet wird
    hints = ["P(X = k) = (n über k) · pᵏ · (1 − p)ⁿ⁻ᵏ", "Runde auf vier Nachkommastellen."]
    steps = [f"P(X = {k}) = ({n} über {k}) · {pw(f'({fm(p)})', k)} · {pw(f'({fm(1 - p)})', n - k)}",
             f"= {math.comb(n, k)} · … {approx(exact, 6)}"]
    return rounded_task(f"X ist binomialverteilt mit n = {n} und p = {fm(p)}. Berechne P(X = {k}). "
                        "Runde auf vier Nachkommastellen.", exact, 4, hints, steps, f"sbin:{n}:{p}:{k}")
