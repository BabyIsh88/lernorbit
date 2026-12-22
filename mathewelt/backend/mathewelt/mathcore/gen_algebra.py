"""Generatoren: Terme und lineare Gleichungen (Klasse 8)."""

from __future__ import annotations

from fractions import Fraction

from .algebra import Poly, p_add, p_const, p_mul, p_var, poly_text, term_value
from .build import dec_expr, expr_task, number_task, with_lines
from .numbers import F, fm, eur, genitive, num, paren, person
from .registry import generator

TT = "terme"
TG = "gleichungen"


def lin(a, b, v="x") -> str:
    """Schreibweise a·v + b, z. B. 3x − 5."""
    return poly_text(p_add(p_mul(p_const(a), p_var(v)), p_const(b)))


def lin_ascii(a, b, v="x") -> str:
    return poly_text(p_add(p_mul(p_const(a), p_var(v)), p_const(b)), ascii_=True)


def nz(rng, lo, hi):
    """Zufällige ganze Zahl ungleich 0."""
    while True:
        k = rng.randint(lo, hi)
        if k:
            return k


def sgn(k) -> str:
    """'+ 3' oder '− 3' für Anschluss in Termen."""
    return f"+ {num(k)}" if k >= 0 else f"− {num(-k)}"


# ---------------------------------------------------------------- Terme

@generator("term.zusammenfassen", TT, "Zusammenfassen", "Terme zusammenfassen",
           "Gleichartige Glieder addieren und subtrahieren")
def zusammenfassen(rng, level):
    if level == 1:
        a, b, c = rng.randint(2, 9), rng.randint(2, 9), rng.randint(1, 9)
        prompt_t = f"{a}x + {c} + {b}x"
        res = f"{a + b}x+{c}"
    elif level == 2:
        a, b, c, d = rng.randint(2, 12), nz(rng, -9, 9), rng.randint(2, 9), nz(rng, -9, 9)
        prompt_t = f"{a}x {sgn(c)} {sgn(b)}x {sgn(d)}"
        res = lin_ascii(a + b, c + d)
    else:
        a, b, c, d = nz(rng, -6, 9), nz(rng, -6, 6), nz(rng, -9, 9), nz(rng, -9, 9)
        prompt_t = f"{a}x² {sgn(c)}x {sgn(b)}x² {sgn(d)}x".replace("1x", "x")
        res = poly_text(term_value(f"{a}x^2+{c}x+{b}x^2+{d}x"), ascii_=True)
    import re
    prompt_t = re.sub(r"(?<!\d)1x", "x", prompt_t).replace("-", "−")
    hints = ["Fasse nur gleichartige Glieder zusammen: x mit x, x² mit x², Zahlen mit Zahlen.",
             "Achte auf das Rechenzeichen vor jedem Glied."]
    poly = term_value(res)
    if level == 1:
        groups = [("x-Glieder", [(a, 1), (b, 1)]), ("Zahlen", [(c, 0)])]
    elif level == 2:
        groups = [("x-Glieder", [(a, 1), (b, 1)]), ("Zahlen", [(c, 0), (d, 0)])]
    else:
        groups = [("x²-Glieder", [(a, 2), (b, 2)]), ("x-Glieder", [(c, 1), (d, 1)])]
    steps = ["Ordne die Glieder: gleichartige Glieder gehören zusammen."]
    for label, terms in groups:
        total = sum(k for k, _ in terms)
        if len(terms) == 1:
            steps.append(f"   {label}: Hier gibt es nur {_mono(*terms[0])}.")
        else:
            steps.append(f"   {label}: {_raw_sum(terms)} = {_mono(total, terms[0][1]) if total else '0'}")
    steps.append(f"Zusammengefasst: {poly_text(poly)}")
    return with_lines(expr_task(f"Fasse zusammen: {prompt_t}", res, hints, steps, f"tz:{prompt_t}", form="simplified"),
                      prompt_t)


def _xpow(d: int) -> Poly:
    p = p_const(1)
    for _ in range(d):
        p = p_mul(p, p_var("x"))
    return p


def _mono(c, d: int) -> str:
    """Ein Glied wie 6x, −12 oder 3x²."""
    return poly_text(p_mul(p_const(c), _xpow(d)))


def _fac(c, d: int) -> str:
    """Faktor in einem Produkt: negative Glieder in Klammern, z. B. (−3x)."""
    t = _mono(c, d)
    return f"({t})" if c < 0 else t


def _poly(terms) -> Poly:
    out: Poly = {}
    for c, d in terms:
        out = p_add(out, p_mul(p_const(c), _xpow(d)))
    return out


def _ascii(terms) -> str:
    return poly_text(_poly(terms), ascii_=True)


def _products(left, right) -> tuple[list[str], Poly]:
    """Jedes Glied links mal jedes Glied rechts: Rechenzeilen und Ergebnis."""
    lines, total = [], {}
    for c1, d1 in left:
        for c2, d2 in right:
            lines.append(f"{_fac(c1, d1)} · {_fac(c2, d2)} = {_mono(c1 * c2, d1 + d2)}")
            total = p_add(total, _poly([(c1 * c2, d1 + d2)]))
    return lines, total


def _raw_sum(terms) -> str:
    """Glieder ohne Zusammenfassen hintereinander: 2x² − 16x − 5x + 40."""
    out = ""
    for c, d in terms:
        t = _mono(c, d)
        out = t if not out else f"{out} − {t[1:]}" if t.startswith("−") else f"{out} + {t}"
    return out


def _bracket(terms) -> str:
    return f"({poly_text(_poly(terms))})"


def _factor_shown(c, d: int) -> str:
    """Faktor vor der Klammer: 3, −2, −, x, −4x (ohne Malpunkt, wie im Heft)."""
    if d == 0:
        return "−" if c == -1 else num(c).replace("-", "−")
    return _mono(c, d)


MC_FIRST_ONLY = ("first_only", "Nimm jedes Glied in der Klammer mal, nicht nur das erste.")
MC_MINUS = ("minus_klammer", "Das Minus vor der Klammer gilt für jedes Glied in der Klammer: Alle Vorzeichen drehen sich um.")
MC_TWO = ("two_products", "Jedes Glied der ersten Klammer mal jedes Glied der zweiten: Das sind vier Produkte.")


@generator("term.ausmultiplizieren", TT, "Ausmultiplizieren", "Klammern ausmultiplizieren",
           "Leicht: Zahl mal Klammer · mittel: Minus vor der Klammer, x mal Klammer · schwer: zwei Klammern")
def ausmultiplizieren(rng, level):
    """Stufen wie im Unterricht: erst Zahl · Klammer, dann Minus und x vor der Klammer, dann zwei Klammern."""
    a, b = rng.randint(1, 9), nz(rng, -9, 9)
    br = [(a, 1), (b, 0)]
    kind = "zahl" if level == 1 else rng.choice(["minus", "minus", "x"]) if level == 2 else rng.choice(["minusx", "zwei", "zwei", "summe"])
    misc = []
    hints = ["Jedes Glied in der Klammer wird malgenommen.", "Fasse am Ende zusammen."]
    if kind in ("zahl", "minus", "x", "minusx"):
        if kind == "zahl":
            f = (rng.randint(2, 9), 0)
        elif kind == "minus":
            f = (-rng.choice([1, 1, 2, 3, 4, 5, 6, 7, 8, 9]), 0)
            hints = ["Ein Minus vor der Klammer heißt: mal (−1). Jedes Vorzeichen in der Klammer dreht sich um.",
                     "Minus mal Minus ergibt Plus, Minus mal Plus ergibt Minus."]
        elif kind == "x":
            f = (rng.choice([1, 1, 2, 3, 4, 5]), 1)
            hints = ["Nimm x mit jedem Glied in der Klammer mal.", "x · x = x²"]
        else:
            f = (-rng.randint(1, 6), 1)
            hints = ["Nimm den Faktor vor der Klammer mit jedem Glied mal. x · x = x².",
                     "Minus mal Minus ergibt Plus, Minus mal Plus ergibt Minus."]
        shown = f"{_factor_shown(*f)}{_bracket(br)}"
        lines, poly = _products([f], br)
        what = "das Minus (also −1)" if f == (-1, 0) else _factor_shown(*f)
        steps = [f"Nimm {what} mit jedem Glied in der Klammer mal:", *lines, f"Zusammen: {poly_text(poly)}"]
        if f == (-1, 0):
            steps = ["Ein Minus vor der Klammer heißt: mal (−1). Jedes Vorzeichen in der Klammer dreht sich um.",
                     *lines, f"Zusammen: {poly_text(poly)}"]
        c, d = f
        misc.append({"value": _ascii([(c * a, d + 1), (b, 0)]), **dict(zip(("code", "hint"), MC_FIRST_ONLY))})
        if c < 0:
            misc.append({"value": _ascii([(c * a, d + 1), (-c * b, d)]), **dict(zip(("code", "hint"), MC_MINUS))})
        res = _ascii([(c * a, d + 1), (c * b, d)])
    elif kind == "zwei":
        cc, dd = rng.randint(1, 4), nz(rng, -9, 9)
        br = [(rng.randint(1, 4), 1), (b, 0)]
        br2 = [(cc, 1), (dd, 0)]
        shown = f"{_bracket(br)}{_bracket(br2)}"
        lines, poly = _products(br, br2)
        raw = [(c1 * c2, d1 + d2) for c1, d1 in br for c2, d2 in br2]
        steps = ["Jedes Glied der ersten Klammer mal jedes Glied der zweiten Klammer:", *lines,
                 f"Alles zusammen: {_raw_sum(raw)}", f"Gleichartige Glieder zusammengefasst: {poly_text(poly)}"]
        hints = ["Jedes Glied der ersten Klammer mal jedes Glied der zweiten: Das sind vier Produkte.",
                 "Fasse danach die Glieder mit x zusammen."]
        misc.append({"value": _ascii([(br[0][0] * cc, 2), (b * dd, 0)]), **dict(zip(("code", "hint"), MC_TWO))})
        res = poly_text(poly, ascii_=True)
    else:  # summe: 3(x + 2) − 2(x − 4)
        k1, k2 = rng.randint(2, 9), nz(rng, -6, 6)
        br2 = [(rng.randint(1, 5), 1), (nz(rng, -9, 9), 0)]
        l1, p1 = _products([(k1, 0)], br)
        l2, p2 = _products([(k2, 0)], br2)
        poly = p_add(p1, p2)
        if len(poly) < 2:
            return ausmultiplizieren(rng, level)
        op = "+" if k2 > 0 else "−"
        shown = f"{k1}{_bracket(br)} {op} {abs(k2) if abs(k2) != 1 else ''}{_bracket(br2)}"
        steps = [f"Erste Klammer: {k1} mit jedem Glied malnehmen:", *l1,
                 f"Zweite Klammer: {'das Minus (also −1)' if k2 == -1 else num(k2).replace('-', '−')} mit jedem Glied malnehmen (das Rechenzeichen davor gehört dazu):", *l2,
                 f"Alles zusammen: {_raw_sum([(k1 * c, d) for c, d in br] + [(k2 * c, d) for c, d in br2])}",
                 f"Zusammengefasst: {poly_text(poly)}"]
        hints = ["Multipliziere jede Klammer einzeln aus. Das Rechenzeichen vor der zweiten Zahl gehört zum Faktor.",
                 "Fasse danach die Glieder mit x und die Zahlen zusammen."]
        if k2 < 0:
            wrong = p_add(p1, p_add(_poly([(k2 * br2[0][0], 1)]), _poly([(-k2 * br2[1][0], 0)])))
            misc.append({"value": poly_text(wrong, ascii_=True), **dict(zip(("code", "hint"), MC_MINUS))})
        res = poly_text(poly, ascii_=True)
    task = expr_task(f"Multipliziere aus: {shown}", res, hints, steps, f"ta:{shown}", form="simplified")
    task.reveal = 1  # vor dem letzten Versuch nur die Anleitung, nicht die Teilprodukte
    want = term_value(res)
    task.answer["misconceptions"] = [m for m in misc if term_value(m["value"]) != want]
    return with_lines(task, shown)


@generator("term.binomisch", TT, "Binomische Formeln", "Binomische Formeln anwenden",
           "(a + b)², (a − b)², (a + b)(a − b)")
def binomisch(rng, level):
    kind = rng.choice([1, 2, 3])
    a = 1 if level == 1 else rng.randint(1, 3) if level == 2 else rng.randint(2, 5)
    b = rng.randint(1, 9)
    ax = "x" if a == 1 else f"{a}x"
    if kind == 1:
        shown, res, formel = f"({ax} + {b})²", f"({a}x+{b})^2", "(a + b)² = a² + 2ab + b²"
    elif kind == 2:
        shown, res, formel = f"({ax} − {b})²", f"({a}x-{b})^2", "(a − b)² = a² − 2ab + b²"
    else:
        shown, res, formel = f"({ax} + {b})({ax} − {b})", f"({a}x+{b})*({a}x-{b})", "(a + b)(a − b) = a² − b²"
    poly = term_value(res)
    hints = [f"Nutze die Formel {formel}.", f"Hier ist a = {ax} und b = {b}."]
    a2 = f"a² = ({ax})² = {a * a if a != 1 else ''}x²" if a != 1 else "a² = x²"
    steps = [formel, f"a = {ax}, b = {b}", f"   {a2}"]
    if kind != 3:
        steps.append(f"   2ab = 2 · {ax} · {b} = {2 * a * b}x")
    steps += [f"   b² = {b}² = {b * b}", f"Ergebnis: {poly_text(poly)}"]
    return with_lines(expr_task(f"Löse mit einer binomischen Formel auf: {shown}", poly_text(poly, ascii_=True),
                                hints, steps, f"tb:{res}", form="simplified"), shown)


@generator("term.ausklammern", TT, "Ausklammern", "Gemeinsamen Faktor ausklammern",
           "Den größten gemeinsamen Faktor vor die Klammer schreiben")
def ausklammern(rng, level):
    k = rng.randint(2, 9)
    a, b = rng.randint(1, 9), nz(rng, -9, 9)
    from math import gcd
    while gcd(a, abs(b)) != 1:
        a, b = rng.randint(1, 9), nz(rng, -9, 9)
    if level < 3:
        inner_a = f"{a}x+{b}"
        res = f"{k}*({inner_a})"
        sample = f"{k}({lin_ascii(a, b)})"
        steps = [f"Alle Glieder sind durch {k} teilbar.", f"{k} vor die Klammer: {k}({lin(a, b)})"]
        if level == 2:
            k2 = k
            res = f"{k2}x*({inner_a})"
            sample = f"{k2}x({lin_ascii(a, b)})"
            steps = [f"Alle Glieder enthalten {k2}x.", f"{k2}x vor die Klammer: {k2}x({lin(a, b)})"]
    else:
        res = f"{k}x^2*({a}x+{b})"
        sample = f"{k}x^2({lin_ascii(a, b)})"
        steps = [f"Alle Glieder enthalten {k}x².", f"{k}x² vor die Klammer: {k}x²({lin(a, b)})"]
    poly = term_value(res)
    hints = ["Suche den größten Faktor, der in jedem Glied steckt (Zahl und x).",
             "Teile jedes Glied durch diesen Faktor, das Ergebnis kommt in die Klammer."]
    return with_lines(expr_task(f"Klammere so viel wie möglich aus: {poly_text(poly)}", res, hints, steps,
                                f"tk:{res}", form="factored", sample=sample), poly_text(poly))


@generator("term.einsetzen", TT, "Termwert", "Termwert berechnen", "Eine Zahl für x einsetzen")
def einsetzen(rng, level):
    if level == 1:
        a, b, x = rng.randint(2, 9), rng.randint(1, 20), rng.randint(1, 10)
        t, val = f"{lin(a, b)}", a * x + b
    elif level == 2:
        a, b, x = nz(rng, -9, 9), nz(rng, -20, 20), nz(rng, -6, 6)
        t, val = f"{lin(a, b)}", a * x + b
    else:
        a, b, c, x = nz(rng, -3, 3), nz(rng, -9, 9), nz(rng, -9, 9), nz(rng, -5, 5)
        t = poly_text(term_value(f"{a}x^2+{b}x+{c}"))
        val = a * x * x + b * x + c
    xs = f"({num(x)})" if x < 0 else num(x)
    hints = [f"Ersetze jedes x durch {xs}.", "Erst Potenzen, dann Punkt- vor Strichrechnung."]

    def times(k, v):  # 1 · x als x zeigen, −1 · x als −x
        return v if k == 1 else f"−{v}" if k == -1 else f"{num(k)} · {v}"

    def plus_times(k, v):
        return f"{'+' if k > 0 else '−'} {times(abs(k), v)}"
    if level < 3:
        calc = f"{times(a, xs)} {sgn(b)} = {num(a * x)} {sgn(b)}"
    else:
        calc = f"{times(a, xs + '²')} {plus_times(b, xs)} {sgn(c)} = {num(a * x * x)} {sgn(b * x)} {sgn(c)}"
    steps = [f"Setze {xs} für x ein: {calc}", f"Ergebnis: {num(val)}"]
    return number_task(f"Berechne den Wert des Terms {t} für x = {num(x)}.", val, hints, steps,
                       f"te:{t}:{x}", expr=str(val))


# ---------------------------------------------------------------- lineare Gleichungen

def _eq_steps(a, b, c, d, x):
    """Lösungsweg für a·x + b = c·x + d."""
    steps = []
    if c:
        steps.append(f"Bringe alle x auf eine Seite: {'−' if c > 0 else '+'} {lin(abs(c), 0)} auf beiden Seiten.")
    steps.append(f"{lin(a - c, b)} = {num(d)}")
    steps.append(f"{'−' if b > 0 else '+'} {num(abs(b))} auf beiden Seiten: {lin(a - c, 0)} = {num(d - b)}")
    if a - c != 1:
        steps.append(f": {paren(a - c)} auf beiden Seiten: x = {fm(F(x))}")
    return steps


@generator("gl.einfach", TG, "Einfache Gleichungen", "ax + b = c",
           "Lineare Gleichung mit einem x-Glied")
def gl_einfach(rng, level):
    x = rng.randint(1, 12) if level == 1 else nz(rng, -12, 12)
    a = rng.randint(2, 9) if level < 3 else rng.choice([-1, 1]) * rng.randint(2, 9)  # nie „teile durch 1“
    b = rng.randint(1, 20) if level == 1 else nz(rng, -20, 20)
    if level == 3:
        x = F(nz(rng, -9, 9), rng.choice([2, 3, 4, 5]))
        if x.denominator == 1:
            x = F(x.numerator * 2 + 1, 2)
    c = a * x + b
    hints = [f"Bringe zuerst die {num(abs(b))} auf die andere Seite.", f"Teile dann durch {num(a)}."]
    steps = [f"{lin(a, b)} = {fm(c)}",
             f"{'−' if b > 0 else '+'} {num(abs(b))} auf beiden Seiten: {lin(a, 0)} = {fm(c - b)}",
             f": {paren(a)} auf beiden Seiten: x = {fm(F(x))}"]
    prompt = f"Löse die Gleichung: {lin(a, b)} = {fm(c)}"
    if level == 3:  # x ist hier ein Bruch wie 9/4 oder −8/3: als Dezimalzahl nicht genau eingebbar
        prompt = f"Löse die Gleichung {lin(a, b)} = {fm(c)}. Gib x als Bruch an (Zähler/Nenner)."
    return with_lines(number_task(prompt, x, hints, steps, f"ge:{a}:{b}:{c}", expr=dec_expr(F(x))),
                      f"{lin(a, b)} = {fm(c)}")


@generator("gl.beidseitig", TG, "x auf beiden Seiten", "ax + b = cx + d",
           "x-Glieder auf beiden Seiten der Gleichung")
def gl_beidseitig(rng, level):
    x = rng.randint(1, 10) if level == 1 else nz(rng, -10, 10)
    a = rng.randint(3, 9)
    c = rng.randint(1, a - 1) if level == 1 else nz(rng, -6, 6)
    while c == a:
        c = nz(rng, -6, 6)
    b = nz(rng, -15, 15)
    d = (a - c) * x + b
    hints = ["Sammle alle x auf einer Seite und alle Zahlen auf der anderen.",
             "Was du links machst, musst du auch rechts machen."]
    steps = _eq_steps(a, b, c, d, x)
    return with_lines(number_task(f"Löse die Gleichung: {lin(a, b)} = {lin(c, d)}", x, hints, steps,
                                  f"gb:{a}:{b}:{c}:{d}", expr=str(x)), f"{lin(a, b)} = {lin(c, d)}")


@generator("gl.klammern", TG, "Gleichungen mit Klammern", "Erst Klammern auflösen, dann lösen",
           "k(ax + b) = cx + d")
def gl_klammern(rng, level):
    x = nz(rng, -8, 8)
    k, a, b = rng.randint(2, 6), rng.randint(1, 4), nz(rng, -9, 9)
    c = rng.randint(0, k * a - 1) if level < 3 else nz(rng, -5, 5)
    while c == k * a:
        c = nz(rng, -5, 5)
    d = (k * a - c) * x + k * b
    left = f"{k}({lin(a, b)})"
    right = lin(c, d) if c else num(d)
    hints = [f"Multipliziere zuerst die Klammer aus: {k} · jedes Glied.", "Danach wie gewohnt: x auf eine Seite."]
    steps = [f"Klammer auflösen: {lin(k * a, k * b)} = {right}"] + _eq_steps(k * a, k * b, c, d, x)
    return with_lines(number_task(f"Löse die Gleichung: {left} = {right}", x, hints, steps,
                                  f"gk:{k}:{a}:{b}:{c}:{d}", expr=str(x)), f"{left} = {right}")


@generator("gl.sach", TG, "Zahlenrätsel und Sachaufgaben", "Gleichung aufstellen und lösen",
           "Aus einem Text eine Gleichung machen")
def gl_sach(rng, level):
    name, pron = person(rng)
    kind = rng.choice(["raetsel", "alter", "kosten"]) if level > 1 else "raetsel"
    unit = ""
    if kind == "raetsel":
        x, a, b = rng.randint(2, 20), rng.randint(2, 6), rng.randint(1, 30)
        prompt = f"{name} denkt sich eine Zahl, nimmt sie mal {a} und addiert {b}. Das Ergebnis ist {a * x + b}. Welche Zahl ist es?"
        sig = prompt
        eq = f"{a}x + {b} = {a * x + b}"
        what = "Nenne die gedachte Zahl x und schreibe den Text als Gleichung."
        solve = [f"− {b} auf beiden Seiten: {a}x = {a * x}", f": {a} auf beiden Seiten: x = {x}"]
    elif kind == "alter":
        x, diff = rng.randint(5, 14), rng.randint(20, 35)
        prompt = (f"{genitive(name)} Mutter ist {diff} Jahre älter als {name}. Zusammen sind sie {2 * x + diff} Jahre alt. "
                  f"Wie alt ist {name}?")
        sig = prompt.replace(genitive(name), name + "s", 1)  # Signatur wie bisher
        eq = f"x + (x + {diff}) = {2 * x + diff}"
        what = f"Nenne {genitive(name)} Alter x. Dann ist die Mutter x + {diff} Jahre alt."
        solve = [f"Zusammenfassen: 2x + {diff} = {2 * x + diff}", f"− {diff} auf beiden Seiten: 2x = {2 * x}",
                 f": 2 auf beiden Seiten: x = {x}"]
        unit = "Jahre"
    else:
        x, grund = rng.randint(2, 9), rng.choice([3, 4, 5, 6])
        preis = F(rng.choice([150, 175, 200, 250]), 100)
        total = grund + preis * x
        prompt = (f"Ein Fahrrad auszuleihen kostet {grund} € Grundgebühr und {eur(preis)} € pro Stunde. "
                  f"{name} bezahlt insgesamt {eur(total)} €. Wie viele Stunden fährt {pron}?")
        sig = (f"Ein Fahrradverleih kostet {grund} € Grundgebühr und {eur(preis)} € pro Stunde. "
               f"{name} bezahlt {eur(total)} €. Wie viele Stunden fährt {pron}?")  # Signatur wie bisher
        eq = f"{grund} + {num(preis)}x = {num(total)}"
        what = "Nenne die Anzahl der Stunden x und schreibe den Text als Gleichung."
        solve = [f"− {grund} auf beiden Seiten: {num(preis)}x = {num(total - grund)}",
                 f": {num(preis)} auf beiden Seiten: x = {x}"]
        unit = "Stunden"
    hints = [what, f"Die Gleichung lautet: {eq}"]
    steps = [f"Gleichung: {eq}", *solve]
    if unit:
        steps.append(f"{name} ist {x} Jahre alt." if kind == "alter" else f"{name} fährt {x} Stunden.")
    return number_task(prompt, x, hints, steps, f"gs:{kind}:{sig}", expr=str(x), unit=unit)
