"""Generatoren: lineare Funktionen (Kl. 8), quadratische Gleichungen und Funktionen (Kl. 9)."""

from __future__ import annotations

from .algebra import poly_text, term_value
from .build import dec_expr, expr_task, number_task, set_task
from .gen_algebra import lin, lin_ascii, nz, sgn
from .numbers import F, fm, num, paren, pfm
from .registry import generator

TL = "lin_funktionen"
TQ = "quadratisch"
TF = "quad_funktionen"


def pt(x, y) -> str:
    return f"({fm(F(x))} | {fm(F(y))})"


def quad(a, b, c) -> str:
    return poly_text(term_value(f"{a}x^2+{b}x+{c}"))


# ---------------------------------------------------------------- lineare Funktionen

@generator("lf.steigung", TL, "Steigung", "Steigung aus zwei Punkten", "m = (y₂ − y₁) : (x₂ − x₁)")
def lf_steigung(rng, level):
    x1 = rng.randint(-5, 5)
    dx = rng.randint(1, 6)
    if level == 1:
        m = F(rng.randint(1, 5))
    elif level == 2:
        m = F(nz(rng, -5, 5))
    else:
        m = F(nz(rng, -7, 7), rng.choice([2, 3, 4]))
        dx = m.denominator * rng.randint(1, 2)
    y1 = rng.randint(-6, 6)
    x2, y2 = x1 + dx, y1 + m * dx
    hints = ["Steigung = Höhenunterschied : Seitenunterschied", "m = (y₂ − y₁) : (x₂ − x₁)"]
    steps = [f"y₂ − y₁ = {fm(y2)} − {pfm(y1)} = {fm(y2 - y1)}", f"x₂ − x₁ = {num(x2)} − {paren(x1)} = {num(dx)}",
             f"m = {fm(y2 - y1)} : {paren(dx)} = {fm(m)}"]
    prompt = f"Eine Gerade geht durch P{pt(x1, y1)} und Q{pt(x2, y2)}. Berechne die Steigung m."
    if F(m).denominator != 1:
        prompt += " Gib m als Bruch an, wenn es keine ganze Zahl ist."
    return number_task(prompt,
                       m, hints, steps, f"ls:{x1}:{y1}:{x2}:{y2}", expr=dec_expr(m))


@generator("lf.wert", TL, "Funktionswert", "Funktionswert und Nullstelle", "f(x) berechnen oder f(x) = 0 lösen")
def lf_wert(rng, level):
    m, b = nz(rng, -6, 6), nz(rng, -10, 10)
    f = lin(m, b)
    if level == 1 or rng.random() < 0.5:
        x = rng.randint(-6, 6) if level > 1 else rng.randint(0, 8)
        val = m * x + b
        hints = [f"Setze {num(x)} für x ein."]
        xs = '(' + num(x) + ')' if x < 0 else num(x)
        mx = xs if m == 1 else f"−{xs}" if m == -1 else f"{num(m)} · {xs}"
        steps = [f"f({num(x)}) = {mx} {sgn(b)} = {num(val)}"]
        return number_task(f"Gegeben ist f(x) = {f}. Berechne f({num(x)}).", val, hints, steps,
                           f"lw:{m}:{b}:{x}", expr=str(val))
    x0 = F(-b, m)
    hints = ["An der Nullstelle ist f(x) = 0.", f"Löse {f} = 0 nach x auf."]
    steps = [f"{f} = 0", f"{lin(m, 0)} = {num(-b)}"]
    if m == -1:
        steps.append(f"x = {fm(x0)}")
    elif m != 1:
        steps.append(f"x = {num(-b)} : {paren(m)} = {fm(x0)}")
    prompt = f"Berechne die Nullstelle von f(x) = {f}."
    if x0.denominator != 1:
        prompt += " Gib sie als Bruch an, wenn sie keine ganze Zahl ist."
    return number_task(prompt, x0, hints, steps, f"ln:{m}:{b}",
                       expr=dec_expr(x0))


@generator("lf.gleichung", TL, "Funktionsgleichung", "Funktionsgleichung aufstellen",
           "y = mx + b aus Steigung und Punkt oder zwei Punkten")
def lf_gleichung(rng, level):
    m, b = nz(rng, -5, 5), rng.randint(-9, 9)
    x1 = nz(rng, -4, 4)
    y1 = m * x1 + b
    if level == 1:
        prompt = f"Eine Gerade hat die Steigung m = {num(m)} und schneidet die y-Achse bei {num(b)}. Gib die Funktionsgleichung an."
        steps = ["y = m · x + b", f"y = {lin(m, b)}"]
    elif level == 2:
        prompt = f"Eine Gerade hat die Steigung m = {num(m)} und geht durch P{pt(x1, y1)}. Gib die Funktionsgleichung an."
        steps = [f"Punkt einsetzen: {num(y1)} = {num(m)} · {'(' + num(x1) + ')' if x1 < 0 else num(x1)} + b",
                 f"b = {num(b)}", f"y = {lin(m, b)}"]
    else:
        x2 = x1 + rng.randint(1, 4)
        y2 = m * x2 + b
        prompt = f"Eine Gerade geht durch P{pt(x1, y1)} und Q{pt(x2, y2)}. Gib die Funktionsgleichung an."
        steps = [f"m = ({num(y2)} − {paren(y1)}) : ({num(x2)} − {paren(x1)}) = {num(m)}",
                 f"P einsetzen: b = {num(y1)} − {paren(m)} · {paren(x1)} = {num(b)}", f"y = {lin(m, b)}"]
    hints = ["Die Form ist y = m·x + b. m ist die Steigung, b der y-Achsenabschnitt.",
             "Schreibe nur den Term, z. B. 2x − 3 (oder y = 2x − 3)."]
    return expr_task(prompt, lin_ascii(m, b), hints, steps, f"lg:{level}:{m}:{b}:{x1}")


# ---------------------------------------------------------------- quadratische Gleichungen

@generator("qg.rein", TQ, "Reinquadratisch", "x² = c lösen", "Zwei Lösungen ±√c")
def qg_rein(rng, level):
    r = rng.randint(1, 20) if level == 1 else rng.randint(1, 12)
    a = 1 if level == 1 else rng.randint(2, 5)
    c = rng.randint(0, 20) if level == 3 else 0
    rhs = a * r * r - c
    left = f"{'' if a == 1 else a}x²" + (f" − {c}" if c else "")
    hints = ["Ziehe die Wurzel. Steht noch etwas neben x², bringe es vorher auf die andere Seite."
             if a == 1 and not c else "Bringe alles außer x² auf die andere Seite, dann ziehe die Wurzel.",
             "Denk an beide Lösungen: plus und minus! Trenne sie mit ; (Strichpunkt)."]
    steps = ([f"+ {c}: {'' if a == 1 else a}x² = {a * r * r}"] if c else []) + \
            ([f": {a}: x² = {r * r}"] if a != 1 else []) + [f"x = {r} oder x = −{r}"]
    return set_task(f"Löse: {left} = {num(rhs)}", [r, -r], hints, steps, f"qr:{a}:{c}:{r}")


@generator("qg.nullprodukt", TQ, "Satz vom Nullprodukt", "(x − a)(x − b) = 0",
           "Ein Produkt ist 0, wenn ein Faktor 0 ist")
def qg_nullprodukt(rng, level):
    p, q = nz(rng, -9, 9), nz(rng, -9, 9)
    while q == p:
        q = nz(rng, -9, 9)
    if level == 1:
        shown = f"(x {sgn(-p)})(x {sgn(-q)})"
    elif level == 2:
        shown = f"x(x {sgn(-q)})"
        p = 0
    else:
        # ausgeklammert: x² + bx = 0 oder kx(x − q) = 0
        k = rng.randint(2, 5)
        shown = quad(k, -k * q, 0)
        p = 0
    hints = ["Ein Produkt ist 0, wenn einer der Faktoren 0 ist.",
             ("Klammere zuerst x aus (mit der Zahl davor). " if level == 3 else "Setze jeden Faktor einzeln gleich 0. ")
             + "Trenne die Lösungen mit einem Strichpunkt (;)."]
    steps = ([f"{lin(k, 0)} ausklammern: {lin(k, 0)} · (x {sgn(-q)}) = 0"] if level == 3 else []) + \
            [f"Erster Faktor 0: x = {num(p)}", f"Zweiter Faktor 0: x = {num(q)}"]
    return set_task(f"Löse: {shown} = 0", [p, q], hints, steps, f"qn:{level}:{p}:{q}")


@generator("qg.pq", TQ, "p-q-Formel", "Quadratische Gleichungen lösen",
           "x² + px + q = 0 mit p-q-Formel oder Mitternachtsformel")
def qg_pq(rng, level):
    r1, r2 = nz(rng, -9, 9), rng.randint(-9, 9)
    a = 1 if level < 3 else rng.choice([2, 3, -1, -2])
    b, c = -a * (r1 + r2), a * r1 * r2
    shown = quad(a, b, c)
    p, q = F(b, a), F(c, a)
    if r1 == r2:
        hints = ["Nutze die p-q-Formel: x = −p/2 ± √((p/2)² − q).", "Hier ist die Wurzel 0, es gibt nur eine Lösung."]
    else:
        hints = ["Nutze die p-q-Formel: x = −p/2 ± √((p/2)² − q).", "Trenne die beiden Lösungen mit ; (Strichpunkt)."]
    if a != 1:
        hints.insert(0, f"Teile zuerst durch {num(a)}, damit vor x² eine 1 steht.")
    disc = (p / 2) ** 2 - q
    steps = ([f": {num(a)}: {poly_text(term_value(f'x^2+({p})x+({q})'))} = 0"] if a != 1 else []) + \
            [f"p = {fm(p)}, q = {fm(q)}", f"(p/2)² − q = {fm(disc)}",
             f"x = {fm(-p / 2)} ± √{fm(disc)} = {fm(-p / 2)} ± {fm(F(abs(r1 - r2), 2))}",
             f"x₁ = {num(r1)}, x₂ = {num(r2)}" if r1 != r2 else f"x = {num(r1)}"]
    return set_task(f"Löse: {shown} = 0", [r1, r2], hints, steps, f"qp:{a}:{r1}:{r2}")


# ---------------------------------------------------------------- quadratische Funktionen

@generator("qf.scheitel", TF, "Scheitelpunkt", "Scheitelpunkt ablesen oder berechnen",
           "Aus Scheitelpunktform oder durch quadratische Ergänzung")
def qf_scheitel(rng, level):
    d_, e = nz(rng, -6, 6), rng.randint(-9, 9)
    a = 1 if level < 3 else rng.choice([-1, 2, -2])
    if level == 1:
        shown = f"{'' if a == 1 else num(a)}(x {sgn(-d_)})² {sgn(e)}" if e else f"(x {sgn(-d_)})²"
        hints = ["In der Form f(x) = (x − d)² + e ist S(d | e).", "Achte auf das Vorzeichen in der Klammer!"]
        steps = [f"f(x) = {shown}", f"d = {num(d_)}, e = {num(e)}", f"S{pt(d_, e)}"]
    else:
        shown = quad(a, -2 * a * d_, a * d_ * d_ + e)
        hints = ["Bringe die Funktion mit quadratischer Ergänzung in die Form a(x − d)² + e.",
             f"Der x-Wert des Scheitels ist −b : (2a)."]
        bb = -2 * a * d_
        minus_b = f"−({num(bb)})" if bb < 0 else num(-bb)
        two_a = "2" if a == 1 else f"(2 · {paren(a)})"
        steps = [f"x_S = {minus_b} : {two_a} = {num(d_)}",
                 f"y_S = f({num(d_)}) = {num(e)}", f"S{pt(d_, e)}"]
    hints.append("Gib den Scheitelpunkt so ein: x; y (z. B. 2; −3).")
    return set_task(f"Bestimme den Scheitelpunkt von f(x) = {shown}.", [d_, e], hints, steps,
                    f"qs:{level}:{a}:{d_}:{e}", ordered=True, solution=f"S{pt(d_, e)}")


@generator("qf.nullstellen", TF, "Nullstellen", "Nullstellen einer Parabel", "f(x) = 0 lösen")
def qf_nullstellen(rng, level):
    r1, r2 = nz(rng, -8, 8), nz(rng, -8, 8)
    while r2 == r1:
        r2 = nz(rng, -8, 8)
    a = 1 if level < 3 else rng.choice([-1, 2, 3])
    shown = quad(a, -a * (r1 + r2), a * r1 * r2)
    if level == 1:
        shown = f"(x {sgn(-r1)})(x {sgn(-r2)})"
    hints = ["Nullstellen: Setze f(x) = 0 und löse die Gleichung.", "Trenne die Lösungen mit ; (Strichpunkt)."]
    if level == 1:
        steps = [f"{shown} = 0", "Ein Produkt ist 0, wenn ein Faktor 0 ist.",
                 f"x {sgn(-r1)} = 0 oder x {sgn(-r2)} = 0", f"x₁ = {num(r1)}, x₂ = {num(r2)}"]
    else:
        p, q = F(-(r1 + r2)), F(r1 * r2)
        disc = (p / 2) ** 2 - q
        steps = [f"{shown} = 0"]
        if a != 1:
            steps.append(f": {paren(a)} auf beiden Seiten: {quad(1, int(p), int(q))} = 0")
        steps += [f"p-q-Formel mit p = {fm(p)}, q = {fm(q)}: (p/2)² − q = {fm(disc)}",
                  f"x = {fm(-p / 2)} ± {fm(F(abs(r1 - r2), 2))}", f"x₁ = {num(min(r1, r2))}, x₂ = {num(max(r1, r2))}"]
    return set_task(f"Berechne die Nullstellen von f(x) = {shown}.", [r1, r2], hints, steps,
                    f"qnu:{level}:{a}:{r1}:{r2}")


@generator("qf.wert", TF, "Funktionswert", "Funktionswert einer Parabel", "f(x) für eine Zahl berechnen")
def qf_wert(rng, level):
    a = 1 if level == 1 else nz(rng, -3, 3)
    b, c = rng.randint(-6, 6), rng.randint(-9, 9)
    x = rng.randint(-4, 4)
    shown = quad(a, b, c)
    val = a * x * x + b * x + c
    xs = f"({num(x)})" if x < 0 else num(x)
    hints = [f"Setze {xs} für jedes x ein.", "Erst quadrieren, dann malnehmen, dann addieren."]
    lead = f"{xs}²" if a == 1 else f"−{xs}²" if a == -1 else f"{num(a)} · {xs}²"
    mid = "" if not b else f" + {xs}" if b == 1 else f" − {xs}" if b == -1 else f" {sgn(b)} · {xs}"
    first = lead + mid + (f" {sgn(c)}" if c else "")
    second = num(a * x * x) + (f" {sgn(b * x)}" if b * x else "") + (f" {sgn(c)}" if c else "")
    steps = [f"f({num(x)}) = {first}"]
    if second != num(val):
        steps.append(f"= {second} = {num(val)}")
    else:
        steps.append(f"= {num(val)}")
    return number_task(f"Gegeben ist f(x) = {shown}. Berechne f({num(x)}).", val, hints, steps,
                       f"qw:{a}:{b}:{c}:{x}", expr=str(val))
