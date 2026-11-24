"""Generatoren: Bruchrechnung."""

from __future__ import annotations

from math import gcd

from .build import compare_task, dec_expr, number_task
from .fracsteps import Way, teile
from .numbers import F, eur, fm, fmt_decimal, frac_markup, genitive, mixed_markup, num, person
from .registry import generator

T = "brueche"


def lcm(a: int, b: int) -> int:
    return a * b // gcd(a, b)


def _proper(rng, dmin=2, dmax=9):
    d = rng.randint(dmin, dmax)
    n = rng.randint(1, d - 1)
    g = gcd(n, d)
    return n // g, d // g


def fx(n, d):
    """Bruch-Markup ohne Kürzen."""
    return frac_markup(n, d)


def fe(x: F) -> str:
    return f"F({x.numerator},{x.denominator})"


# ------------------------------------------------------------------ Verstehen

@generator("frac.verstehen", T, "Brüche verstehen", "Brüche verstehen",
           "Bruchteile erkennen und von Größen berechnen")
def verstehen(rng, level):
    if level == 1:
        n = rng.choice([3, 4, 5, 6, 8, 9, 10, 12])
        k = rng.randint(1, n - 1)
        thing = rng.choice([("Eine Pizza", "Stücke"), ("Eine Schokoladentafel", "Stücke"), ("Ein Kuchen", "Stücke"),
                            ("Eine Torte", "Stücke"), ("Ein Blech Pizza", "Stücke"), ("Ein Laib Brot", "Scheiben")])
        who, _ = person(rng)
        return number_task(
            f"{thing[0]} ist in {n} gleich große {thing[1]} geteilt. {who} isst {k} davon. "
            f"Welchen Bruchteil hat {who} gegessen? Schreibe ihn als Bruch, z. B. 5/7.",
            F(k, n),
            ["Der Nenner sagt, in wie viele gleiche Teile das Ganze geteilt ist.",
             "Der Zähler sagt, wie viele Teile genommen werden."],
            [f"Das Ganze hat {n} Teile, also Nenner {n}.", (f"Genommen wird 1 Teil, also Zähler 1." if k == 1 else f"Genommen werden {k} Teile, also Zähler {k}."),
             f"Bruchteil: {fx(k, n)}" + (f" = {fm(F(k, n))}" if gcd(k, n) > 1 else "")],
            f"fve1:{k}/{n}", expr=f"F({k},{n})", visual={"kind": "pie", "n": k, "d": n})
    if level == 2:
        n, d = _proper(rng, 2, 10)
        whole = d * rng.randint(2, 12)
        res = F(n, d) * whole
        return number_task(
            f"Wie viel sind {fx(n, d)} von {whole}?",
            res,
            [f"Berechne zuerst {fx(1, d)} von {whole}: Teile {whole} durch {d}.",
             f"Nimm das Ergebnis dann {n}-mal."],
            [f"{fx(1, d)} von {whole} = {whole} : {d} = {whole // d}",
             f"{fx(n, d)} von {whole} = {whole // d} · {n} = {res}"],
            f"fve2:{n}/{d}*{whole}", expr=f"F({n},{d})*{whole}",
            visual={"kind": "bars", "bars": [{"n": n, "d": d, "label": f"{n}/{d} von {whole}"}]})
    n, d = _proper(rng, 3, 10)
    if n == 1:
        n, d = 2, max(d, 3) if gcd(2, max(d, 3)) == 1 else 5
    unit = rng.randint(2, 12)
    part = n * unit
    whole = d * unit
    return number_task(
        f"{fx(n, d)} einer Zahl sind {part}. Wie heißt die Zahl?",
        whole,
        [f"Wenn {fx(n, d)} gleich {part} sind, wie viel ist dann {fx(1, d)}?",
         f"{fx(1, d)} ist {part} : {n} = {unit}. Das Ganze hat {d} solche Teile."],
        [f"{fx(1, d)} der Zahl: {part} : {n} = {unit}",
         f"Die ganze Zahl ({fx(d, d)}): {unit} · {d} = {whole}"],
        f"fve3:{n}/{d}={part}", expr=f"F({part})/F({n},{d})",
        visual={"kind": "bars", "bars": [{"n": n, "d": d, "label": f"{n}/{d} = {part}"}]})


# ------------------------------------------------------------------ Kürzen / Erweitern

@generator("frac.kuerzen", T, "Kürzen", "Brüche kürzen", "Brüche vollständig kürzen")
def kuerzen(rng, level):
    if level == 1:
        n, d = _proper(rng, 2, 7)
        k = rng.randint(2, 7)
    elif level == 2:
        n, d = _proper(rng, 3, 12)
        k = rng.randint(3, 12)
    else:
        n, d = _proper(rng, 5, 17)
        k = rng.choice([12, 14, 15, 16, 18, 21, 24, 25, 28])
    N, D = n * k, d * k
    g = gcd(N, D)
    way = Way()
    way.add("Beim Kürzen teilst du Zähler und Nenner durch dieselbe Zahl. Der Wert des Bruchs bleibt gleich.")
    rn, rd = way.reduce(N, D)
    # Ab dem ersten Schritt, in dem durch etwas geteilt wird, steht (ein Teil) des Ergebnisses da
    way.reveal = next(i for i, x in enumerate(way.steps) if " : " in x and "Teiler" not in x)
    way.add(f"Ergebnis: {fx(rn, rd)}. Probe: {rn} und {rd} haben außer 1 keinen gemeinsamen Teiler mehr.")
    return way.apply(number_task(
        f"Kürze {fx(N, D)} vollständig.",
        F(N, D),
        ["Suche eine Zahl, durch die Zähler und Nenner beide teilbar sind.",
         f"Der größte gemeinsame Teiler von {N} und {D} ist {g}."],
        [], f"fku:{N}/{D}", form="reduced", expr=f"F({N},{D})",
        misconceptions=[], visual={"kind": "bars", "bars": [{"n": N, "d": D}]} if D <= 24 else None))


@generator("frac.erweitern", T, "Erweitern", "Brüche erweitern", "Auf einen vorgegebenen Nenner erweitern")
def erweitern(rng, level):
    if level == 1:
        n, d = _proper(rng, 2, 7)
        k = rng.randint(2, 6)
    elif level == 2:
        n, d = _proper(rng, 2, 10)
        k = rng.randint(3, 10)
    else:
        n, d = _proper(rng, 6, 15)
        k = rng.randint(6, 15)
    D = d * k
    return number_task(
        f"Erweitere {fx(n, d)} auf den Nenner {D}. Gib den ganzen Bruch ein, also Zähler und Nenner.",
        F(n, d),
        [f"Mit welcher Zahl musst du {d} malnehmen, um {D} zu erhalten?",
         f"Nimm den Zähler mit derselben Zahl ({k}) mal."],
        [f"Der Nenner soll von {d} auf {D} wachsen. Frage: {d} · ? = {D}",
         f"   Rechne {D} : {d} = {k}. Du erweiterst also mit {k}.",
         "Beim Erweitern nimmst du Zähler und Nenner mit derselben Zahl mal:",
         f"   Nenner: {d} · {k} = {D}",
         f"   Zähler: {n} · {k} = {n * k}",
         f"Ergebnis: {fx(n, d)} = {fx(n * k, D)}. Die Teile sind kleiner, dafür sind es mehr. Der Wert bleibt gleich."],
        f"fer:{n}/{d}->{D}", form=f"den:{D}", expr=f"F({n},{d})", reveal=4,
        visual={"kind": "bars", "bars": [{"n": n, "d": d}, {"n": 0, "d": D, "label": f"?/{D}"}]} if D <= 30 else None)


# ------------------------------------------------------------------ Vergleichen

@generator("frac.vergleichen", T, "Vergleichen", "Brüche vergleichen", "Größer, kleiner oder gleich?")
def vergleichen(rng, level):
    if level == 1:
        d = rng.randint(3, 12)
        a, b = rng.sample(range(1, d), 2) if d > 2 else (1, 1)
        left, right = (a, d), (b, d)
        if rng.random() < 0.4:
            n = rng.randint(1, 5)
            d1, d2 = rng.sample(range(n + 1, n + 9), 2)
            left, right = (n, d1), (n, d2)
        hints = ["Bei gleichem Nenner ist der Bruch mit dem größeren Zähler größer.",
                 "Bei gleichem Zähler ist der Bruch mit dem kleineren Nenner größer, weil die Teile größer sind."]
    elif level == 2:
        while True:
            left, right = _proper(rng, 2, 10), _proper(rng, 2, 10)
            if left[1] != right[1]:
                break
        if rng.random() < 0.25:  # gleichwertig
            k = rng.randint(2, 4)
            right = (left[0] * k, left[1] * k)
        hints = ["Bringe beide Brüche auf einen gemeinsamen Nenner.",
                 f"Ein gemeinsamer Nenner ist {lcm(left[1], right[1])}."]
    else:
        while True:
            a, b = _proper(rng, 5, 15), _proper(rng, 5, 15)
            if F(*a) != F(*b) and abs(F(*a) - F(*b)) < F(1, 6):
                break
        left, right = a, b
        if rng.random() < 0.3:
            w = rng.randint(1, 3)
            left = (left[0] + w * left[1], left[1])
            right = (right[0] + w * right[1], right[1])
        if left[0] == right[0]:
            hints = ["Beide Brüche haben denselben Zähler.",
                     "Bei gleichem Zähler ist der Bruch mit dem kleineren Nenner größer, weil die Teile größer sind."]
        else:
            hints = ["Die Brüche liegen nah beieinander. Bringe sie auf einen gemeinsamen Nenner.",
                     f"Ein gemeinsamer Nenner ist {lcm(left[1], right[1])}."]
    L, R = F(*left), F(*right)
    m = lcm(left[1], right[1])
    ln, rn = left[0] * (m // left[1]), right[0] * (m // right[1])
    sym = "<" if L < R else ">" if L > R else "="
    way = Way()
    word = {"<": "kleiner als", ">": "größer als", "=": "gleich groß wie"}[sym]
    if left[1] == right[1]:
        way.add(f"Beide Brüche haben den Nenner {m}. Die Teile sind also gleich groß.",
                f"   Vergleiche nur die Zähler: {left[0]} und {right[0]}.")
    elif left[0] == right[0]:
        way.add(f"Beide Brüche haben den Zähler {left[0]}. Du hast also gleich viele Teile.",
                f"   Je größer der Nenner, desto kleiner die Teile. {fx(1, left[1])} ist "
                f"{'größer' if left[1] < right[1] else 'kleiner'} als {fx(1, right[1])}.")
    else:
        way.common_denominator(left[1], right[1])
        way.add("Erweitere beide Brüche auf diesen Nenner:")
        way.expand(*left, m)
        way.expand(*right, m)
        way.add(f"Jetzt haben beide den Nenner {m}. Vergleiche die Zähler: {ln} und {rn}.")
    way.add(f"Also ist {fx(*left)} {word} {fx(*right)}: {fx(*left)} {sym} {fx(*right)}")
    steps = way.steps
    t = compare_task(f"Setze <, > oder = ein: {fx(*left)} ☐ {fx(*right)}", L, R, hints, steps,
                     f"fvg:{left}?{right}")
    if L <= 1 and R <= 1 and max(left[1], right[1]) <= 24:
        t.visual = {"kind": "bars", "bars": [{"n": left[0], "d": left[1]}, {"n": right[0], "d": right[1]}]}
    return t


# ------------------------------------------------------------------ Addieren / Subtrahieren

def _addsub(rng, level, op):
    sign = "+" if op == "add" else "−"
    if level == 1:
        d = rng.randint(3, 12)
        if op == "add":
            a = rng.randint(1, d - 2)
            b = rng.randint(1, d - 1 - a)
        else:
            a = rng.randint(2, d - 1)
            b = rng.randint(1, a - 1)
        x, y = (a, d), (b, d)
        mixed = False
    elif level == 2:
        while True:
            x, y = _proper(rng, 2, 10), _proper(rng, 2, 10)
            if x[1] != y[1] and lcm(x[1], y[1]) <= 40 and (op == "add" or F(*x) > F(*y)):
                break
        mixed = False
    else:
        while True:
            x, y = _proper(rng, 2, 9), _proper(rng, 2, 9)
            if x[1] != y[1]:
                break
        wx, wy = rng.randint(1, 4), rng.randint(0, 3)
        if op == "sub" and wx <= wy:
            wx = wy + 1
        x = (x[0] + wx * x[1], x[1])
        y = (y[0] + wy * y[1], y[1])
        if op == "sub" and F(*x) <= F(*y):
            x = (x[0] + x[1], x[1])
        mixed = True
    X, Y = F(*x), F(*y)
    res = X + Y if op == "add" else X - Y
    m = lcm(x[1], y[1])
    xn, yn = x[0] * (m // x[1]), y[0] * (m // y[1])
    rn = xn + yn if op == "add" else xn - yn
    left = mixed_markup(X) if mixed else fx(*x)
    right = mixed_markup(Y) if mixed else fx(*y)
    way = Way()
    if mixed:
        way.add("Wandle die gemischten Zahlen in Brüche um.")
        for f_, (nn, dd) in ((X, x), (Y, y)):
            w_ = nn // dd
            if w_:
                way.mixed_to_improper(w_, nn - w_ * dd, dd, title=False)
        way.add(f"Die Aufgabe heißt jetzt: {fx(*x)} {sign} {fx(*y)}")
    if x[1] == y[1]:
        way.add(f"Beide Brüche haben schon den gleichen Nenner {m}. Du kannst direkt rechnen.")
    else:
        way.common_denominator(x[1], y[1])
        way.add("Erweitere beide Brüche auf den Nenner " + str(m) + ":")
        way.expand(*x, m)
        way.expand(*y, m)
        way.add(f"Die Aufgabe heißt jetzt: {fx(xn, m)} {sign} {fx(yn, m)}")
    way.result_here()
    way.add(f"{'Addiere' if op == 'add' else 'Subtrahiere'} die Zähler, der Nenner {m} bleibt gleich:",
            f"   {xn} {sign} {yn} = {rn}, also {fx(xn, m)} {sign} {fx(yn, m)} = {fx(rn, m)}")
    way.finish(rn, m, mixed=mixed)
    steps = way.steps
    hints = (["Bei gleichem Nenner rechnest du nur mit den Zählern. Der Nenner bleibt gleich."] if x[1] == y[1] else
             ["Du brauchst zuerst einen gemeinsamen Nenner.", f"Ein gemeinsamer Nenner ist {m}."])
    if mixed:
        hints = ["Wandle die gemischten Zahlen zuerst in Brüche um."] + hints[-1:]
    misc = []
    if op == "add":
        misc.append({"value": F(x[0] + y[0], x[1] + y[1]), "code": "added_denominators",
                     "hint": "Nenner werden nicht addiert! Bringe die Brüche auf einen gemeinsamen Nenner."})
    else:
        if x[1] + 0 != y[1] and (x[1] - y[1]) != 0:
            misc.append({"value": F(x[0] - y[0], abs(x[1] - y[1]) or 1), "code": "subtracted_denominators",
                         "hint": "Nenner werden nicht subtrahiert! Bringe die Brüche auf einen gemeinsamen Nenner."})
    prompt = f"Berechne {left} {sign} {right}"
    if mixed:
        prompt += ". Antworte als Bruch oder als gemischte Zahl."
    return number_task(prompt, res, hints, steps, f"f{op}:{x}{sign}{y}",
                       expr=f"{fe(X)}{'+' if op == 'add' else '-'}{fe(Y)}", misconceptions=misc, reveal=way.reveal)


@generator("frac.addieren", T, "Addieren", "Brüche addieren", "Gleichnamige und ungleichnamige Brüche addieren")
def addieren(rng, level):
    return _addsub(rng, level, "add")


@generator("frac.subtrahieren", T, "Subtrahieren", "Brüche subtrahieren",
           "Gleichnamige und ungleichnamige Brüche subtrahieren")
def subtrahieren(rng, level):
    return _addsub(rng, level, "sub")


# ------------------------------------------------------------------ Multiplizieren / Dividieren

@generator("frac.multiplizieren", T, "Multiplizieren", "Brüche multiplizieren",
           "Bruch mal Zahl und Bruch mal Bruch")
def multiplizieren(rng, level):
    if level == 1:
        x = _proper(rng, 2, 10)
        k = rng.randint(2, 9)
        X = F(*x)
        res = X * k
        way = Way()
        way.add(f"Bruch mal Zahl: Du nimmst {k}-mal {fx(*x)}. Das sind {k}-mal so viele {teile(x[1])}.",
                f"   Deshalb nimmst du nur den Zähler mal {k}. Der Nenner {x[1]} bleibt gleich.")
        way.result_here()
        way.add(f"   Zähler: {x[0]} · {k} = {x[0] * k}, also {fx(*x)} · {k} = {fx(x[0] * k, x[1])}")
        way.finish(x[0] * k, x[1])
        return way.apply(number_task(
            f"Berechne {fx(*x)} · {k}", res,
            ["Bei Bruch mal Zahl nimmst du nur den Zähler mal.", f"Rechne {x[0]} · {k} im Zähler."],
            [], f"fmu1:{x}*{k}", expr=f"{fe(X)}*{k}"))
    if level == 2:
        x, y = _proper(rng, 2, 10), _proper(rng, 2, 10)
        left, right = fx(*x), fx(*y)
        X, Y = F(*x), F(*y)
    else:
        x = _proper(rng, 2, 6)
        w = rng.randint(1, 3)
        x = (x[0] + w * x[1], x[1])
        y = _proper(rng, 2, 9)
        X, Y = F(*x), F(*y)
        left, right = mixed_markup(X), fx(*y)
    res = X * Y
    pn, pd = x[0] * y[0], x[1] * y[1]
    way = Way()
    if level == 3:
        w_ = x[0] // x[1]
        way.add(f"Wandle {left} in einen Bruch um. Mit gemischten Zahlen kann man nicht direkt malnehmen.")
        way.mixed_to_improper(w_, x[0] - w_ * x[1], x[1], title=False)
        way.add(f"Die Aufgabe heißt jetzt: {fx(*x)} · {right}")
    way.add("Brüche malnehmen: Zähler mal Zähler und Nenner mal Nenner. Einen gemeinsamen Nenner brauchst du dafür nicht.")
    way.result_here()
    way.add(f"   Zähler: {x[0]} · {y[0]} = {pn}",
            f"   Nenner: {x[1]} · {y[1]} = {pd}",
            f"   Also {fx(*x)} · {right} = {fx(pn, pd)}")
    way.finish(pn, pd, mixed=level == 3)
    steps = way.steps
    hints = ["Rechne Zähler mal Zähler und Nenner mal Nenner.",
             "Du kannst vor dem Ausrechnen über Kreuz kürzen, das macht die Zahlen kleiner."]
    if level == 3:
        hints = ["Wandle die gemischte Zahl zuerst in einen Bruch um."] + hints[:1]
    return number_task(f"Berechne {left} · {right}", res, hints, steps, f"fmu:{x}*{y}",
                       expr=f"{fe(X)}*{fe(Y)}", reveal=way.reveal)


@generator("frac.dividieren", T, "Dividieren", "Brüche dividieren", "Durch eine Zahl und durch einen Bruch teilen")
def dividieren(rng, level):
    if level == 1:
        x = _proper(rng, 2, 9)
        k = rng.randint(2, 6)
        X = F(*x)
        res = X / k
        way = Way()
        way.add(f"Bruch durch Zahl: Du teilst jedes Stück noch einmal in {k} gleiche Teile. "
                f"Die Teile werden {k}-mal kleiner.",
                f"   Deshalb nimmst du den Nenner mal {k}. Der Zähler {x[0]} bleibt gleich.",
                f"   Das ist dasselbe wie: mal den Kehrwert {fx(1, k)}.")
        way.result_here()
        way.add(f"   Nenner: {x[1]} · {k} = {x[1] * k}, also {fx(*x)} : {k} = {fx(x[0], x[1] * k)}")
        way.finish(x[0], x[1] * k)
        return way.apply(number_task(
            f"Berechne {fx(*x)} : {k}", res,
            ["Teilen durch eine Zahl heißt: Nenner mit der Zahl malnehmen.",
             f"Rechne {x[1]} · {k} im Nenner (oder teile den Zähler, wenn es aufgeht)."],
            [], f"fdi1:{x}:{k}", expr=f"{fe(X)}/{k}"))
    if level == 2:
        x, y = _proper(rng, 2, 10), _proper(rng, 2, 10)
        X, Y = F(*x), F(*y)
        left = fx(*x)
    else:
        x = _proper(rng, 2, 6)
        w = rng.randint(1, 3)
        x = (x[0] + w * x[1], x[1])
        y = _proper(rng, 2, 9)
        X, Y = F(*x), F(*y)
        left = mixed_markup(X)
    res = X / Y
    way = Way()
    if level == 3:
        w_ = x[0] // x[1]
        way.add(f"Wandle {left} in einen Bruch um.")
        way.mixed_to_improper(w_, x[0] - w_ * x[1], x[1], title=False)
        way.add(f"Die Aufgabe heißt jetzt: {fx(*x)} : {fx(*y)}")
    pn, pd = x[0] * y[1], x[1] * y[0]
    way.add("Durch einen Bruch teilst du, indem du mit seinem Kehrwert malnimmst.",
            f"   Kehrwert von {fx(*y)}: Zähler und Nenner tauschen die Plätze. Das ergibt {fx(y[1], y[0])}.",
            f"   Aus dem Geteiltzeichen wird ein Malzeichen: {fx(*x)} : {fx(*y)} = {fx(*x)} · {fx(y[1], y[0])}",
            "Jetzt malnehmen: Zähler mal Zähler und Nenner mal Nenner.")
    way.result_here()
    way.add(f"   Zähler: {x[0]} · {y[1]} = {pn}",
            f"   Nenner: {x[1]} · {y[0]} = {pd}",
            f"   Also {fx(*x)} · {fx(y[1], y[0])} = {fx(pn, pd)}")
    way.finish(pn, pd, mixed=level == 3)
    steps = way.steps
    hints = ["Durch einen Bruch teilt man, indem man mit dem Kehrwert malnimmt.",
             f"Der Kehrwert von {fx(*y)} ist {fx(y[1], y[0])}."]
    if level == 3:
        hints = ["Wandle die gemischte Zahl zuerst in einen Bruch um."] + hints
    return number_task(f"Berechne {left} : {fx(*y)}", res, hints[:2], steps, f"fdi:{x}:{y}",
                       expr=f"{fe(X)}/{fe(Y)}", reveal=way.reveal,
                       misconceptions=[{"value": X * Y, "code": "multiplied",
                                        "hint": "Du hast malgenommen. Beim Teilen nimmst du mit dem Kehrwert mal."}])


# ------------------------------------------------------------------ Gemischte Zahlen

@generator("frac.gemischt", T, "Gemischte Zahlen", "Gemischte Zahlen",
           "Gemischte Zahlen und unechte Brüche umwandeln")
def gemischt(rng, level):
    n, d = _proper(rng, 2, 9 if level < 3 else 12)
    w = rng.randint(1, 4 if level < 3 else 9)
    X = F(w * d + n, d)
    if level == 1 or (level == 3 and rng.random() < 0.5):
        N = w * d + n
        way = Way()
        way.add(f"{fx(N, d)} heißt: {N} {teile(d)}. {fx(d, d)} sind ein Ganzes. "
                f"Du suchst, wie viele Ganze darin stecken und was übrig bleibt.")
        way.result_here()
        way.improper_to_mixed(N, d, title=False)
        way.add(f"Probe: {w} · {d} + {n} = {N}. Stimmt!")
        return way.apply(number_task(
            f"Schreibe {fx(N, d)} als gemischte Zahl.", X,
            [f"Wie oft passt {d} in {N}? Das ist der ganze Teil.", "Der Rest kommt in den Zähler, der Nenner bleibt."],
            [], f"fgm1:{N}/{d}", form="mixed", expr=f"F({N},{d})"))
    way = Way()
    way.add(f"{mixed_markup(X)} heißt: {w} Ganze und noch {fx(n, d)}. Zähle, wie viele {teile(d)} das insgesamt sind.")
    way.result_here()
    way.mixed_to_improper(w, n, d, title=False)
    way.add(f"Kurz gerechnet: Ganze mal Nenner plus Zähler: {w} · {d} + {n} = {w * d + n}. Der Nenner {d} bleibt.")
    return way.apply(number_task(
        f"Schreibe {mixed_markup(X)} als Bruch.", X,
        ["Ein Ganzes hat so viele Teile, wie der Nenner angibt.",
         f"{w} {'Ganzes ist' if w == 1 else 'Ganze sind'} {w} · {d} = {w * d} Teile. "
         f"Zähle {'den 1 Teil' if n == 1 else f'die {n} Teile'} dazu."],
        [], f"fgm2:{w} {n}/{d}", form="improper", expr=f"F({w * d + n},{d})"))


# ------------------------------------------------------------------ Dezimalzahlen

_NICE_DEN = {1: [2, 4, 5, 10, 20, 25], 2: [4, 8, 20, 25, 50], 3: [8, 16, 40, 125, 200]}


@generator("frac.dezimal", T, "Dezimalzahlen", "Brüche und Dezimalzahlen",
           "Brüche in Dezimalzahlen umwandeln und umgekehrt")
def dezimal(rng, level):
    d = rng.choice(_NICE_DEN[level])
    n = rng.randint(1, d - 1)
    X = F(n, d)
    if level >= 2 and rng.random() < 0.4:
        X = X + rng.randint(0, 3)
    if rng.random() < 0.6:
        k = 0
        while (X.denominator * 1) % 1 == 0 and (10**k) % X.denominator != 0:
            k += 1
        factor = 10**k // X.denominator
        if factor == 1:  # Nenner ist schon 10, 100 oder 1000: kein Erweitern nötig
            hints = [f"Der Nenner ist schon {10**k}.",
                     f"{10**k} hat {k} Null{'en' if k > 1 else ''}, also {k} Nachkommastelle{'n' if k > 1 else ''}."]
            steps = [f"Der Nenner ist schon {10**k}, also {k} Nachkommastelle{'n' if k > 1 else ''}.",
                     f"{fx(X.numerator, X.denominator)} = {fmt_decimal(X)}"]
        else:
            hints = ["Erweitere den Bruch so, dass im Nenner 10, 100 oder 1000 steht.",
                     f"{X.denominator} · {factor} = {10**k}."]
            steps = [f"Erweitern mit {factor}: {fx(X.numerator, X.denominator)} = {fx(X.numerator * factor, 10**k)}",
                     f"{fx(X.numerator * factor, 10**k)} = {fmt_decimal(X)}"]
        return number_task(
            f"Schreibe {fm(X) if X < 1 else fx(X.numerator, X.denominator)} als Dezimalzahl.", X,
            hints, steps, f"fdz1:{X}", form="decimal", expr=fe(X))
    places = len(fmt_decimal(X).split(",")[1]) if "," in fmt_decimal(X) else 0
    den = 10**places
    num_ = int(X * den)
    g = gcd(num_, den)
    return number_task(
        f"Schreibe {fmt_decimal(X)} als vollständig gekürzten Bruch.", X,
        [f"{fmt_decimal(X)} hat {places} Nachkommastelle{'n' if places > 1 else ''}, also Nenner {den}.",
         "Kürze dann so weit wie möglich."],
        [f"{fmt_decimal(X)} = {fx(num_, den)}",
         f"Kürzen mit {g}: {fx(num_ // g, den // g)}" if g > 1 else "Der Bruch lässt sich nicht weiter kürzen."],
        f"fdz2:{X}", form="reduced", expr=fe(X))


# ------------------------------------------------------------------ Sachaufgaben

def _s_klasse(rng, level):
    n, d = _proper(rng, 3, 8)
    kids = d * rng.randint(3, 4)
    res = F(n, d) * kids
    who, _ = person(rng)
    return number_task(
        f"In {genitive(who)} Klasse sind {kids} Kinder. {fx(n, d)} davon kommen mit dem Fahrrad. Wie viele Kinder sind das?",
        res, [f"Berechne {fx(n, d)} von {kids}.",
              f"{fx(1, d)} von {kids} ist {kids} : {d} = {kids // d}." if n != 1 else f"Teile {kids} durch {d}."],
        [f"{fx(1, d)} von {kids} = {kids} : {d} = {kids // d}"]
        + ([f"{fx(n, d)} von {kids} = {kids // d} · {n} = {res}"] if n != 1 else []),
        f"fsa:kl:{n}/{d}*{kids}", unit="Kinder", expr=f"F({n},{d})*{kids}")


def _s_geld(rng, level):
    n, d = _proper(rng, 2, 5)
    money = d * rng.randint(2, 6) * (1 if level < 3 else 5)
    spent = F(n, d) * money
    rest = money - spent
    who, pr = person(rng)
    return number_task(
        f"{who} hat {money} € Taschengeld. {pr.capitalize()} gibt {fx(n, d)} davon für ein Buch aus. "
        f"Wie viel Euro hat {pr} noch?",
        rest, [f"Berechne zuerst, wie viel {fx(n, d)} von {money} € sind.", "Ziehe das dann vom Taschengeld ab."],
        [f"Wie viel sind {fx(n, d)} von {money} €?",
         f"   {fx(1, d)} von {money} €: {money} € : {d} = {eur(F(money, d))} €",
         *([f"   {fx(n, d)} von {money} €: {eur(F(money, d))} € · {n} = {eur(spent)} €"] if n != 1 else []),
         f"Ziehe das vom Taschengeld ab: {money} € − {eur(spent)} € = {eur(rest)} €"],
        f"fsa:geld:{n}/{d}*{money}", unit="€", expr=f"{money}-F({n},{d})*{money}")


def _s_kuchen(rng, level):
    while True:
        a, b = _proper(rng, 2, 6), _proper(rng, 2, 6)
        A, B = F(*a), F(*b)
        if A + B < 1 and a[1] != b[1]:
            break
    rest = 1 - A - B
    m = lcm(a[1], b[1])
    who, _ = person(rng)
    return number_task(
        f"Von einem Kuchen isst Oma {fx(*a)} und {who} {fx(*b)}. Welcher Bruchteil des Kuchens ist noch übrig?",
        rest, ["Rechne zuerst aus, wie viel zusammen gegessen wurde.", "Der ganze Kuchen ist 1. Ziehe das Gegessene davon ab."],
        _kuchen_steps(a, b, m),
        f"fsa:ku:{a}+{b}", expr=f"1-{fe(A)}-{fe(B)}")


def _kuchen_steps(a, b, m):
    way = Way()
    way.add("Wie viel wurde zusammen gegessen?")
    way.common_denominator(a[1], b[1])
    way.expand(*a, m)
    way.expand(*b, m)
    an, bn = a[0] * (m // a[1]), b[0] * (m // b[1])
    way.add(f"   Zusammen: {fx(an, m)} + {fx(bn, m)} = {fx(an + bn, m)}",
            f"Der ganze Kuchen ist 1 = {fx(m, m)}.",
            f"   Übrig: {fx(m, m)} − {fx(an + bn, m)} = {fx(m - an - bn, m)}")
    way.finish(m - an - bn, m)
    return way.steps


def _s_strecke(rng, level):
    n, d = _proper(rng, 2, 5)
    km = F(rng.randint(2, 9) * d, rng.choice([1, 2]))
    while (km * F(n, d)).denominator not in (1, 2, 4, 5, 10):
        km = F(rng.randint(2, 9) * d)
    res = km * F(n, d)
    who, _ = person(rng)
    return number_task(
        f"Eine Radtour ist {num(km) if km.denominator == 1 else fmt_decimal(km)} km lang. "
        f"{who} ist schon {fx(n, d)} der Strecke gefahren. Wie viele Kilometer sind das?",
        res, [f"Berechne {fx(n, d)} von {num(km) if km.denominator == 1 else fmt_decimal(km)} km.",
              "Teile durch den Nenner und nimm mit dem Zähler mal."],
        [f"{fx(n, d)} · {num(km) if km.denominator == 1 else fmt_decimal(km)} km = {fmt_decimal(res)} km"],
        f"fsa:st:{n}/{d}*{km}", unit="km", expr=f"F({n},{d})*{fe(km)}")


def _s_zeit(rng, level):
    d = rng.choice([2, 3, 4, 5, 6, 10, 12] if level < 3 else [3, 4, 5, 6, 10, 12, 15, 20])
    n = rng.randint(1, d - 1)
    while gcd(n, d) != 1:
        n = rng.randint(1, d - 1)
    res = 60 * n // d
    return number_task(
        f"Wie viele Minuten sind {fx(n, d)} Stunde?",
        res, ["Eine Stunde hat 60 Minuten.", f"Berechne {fx(n, d)} von 60."],
        [f"{fx(1, d)} Stunde = 60 : {d} = {60 // d} Minuten"]
        + ([f"{fx(n, d)} Stunde = {60 // d} · {n} = {res} Minuten"] if n != 1 else []),
        f"fsa:zeit:{n}/{d}", unit="min", expr=f"F({n},{d})*60")


def _s_tank(rng, level):
    n, d = _proper(rng, 2, 5 if level == 1 else 8)
    liter = d * rng.randint(2, 10) * (1 if level == 1 else 5)
    res = F(n, d) * liter
    return number_task(
        f"Ein Wassertank fasst {liter} Liter. Er ist zu {fx(n, d)} gefüllt. Wie viele Liter Wasser sind darin?",
        res, [f"Berechne {fx(n, d)} von {liter} Litern.",
              f"{fx(1, d)} von {liter} ist {liter} : {d} = {liter // d}." if n != 1 else f"Teile {liter} durch {d}."],
        [f"{fx(1, d)} von {liter} Litern = {liter} : {d} = {liter // d} Liter"]
        + ([f"{fx(n, d)} von {liter} Litern = {liter // d} · {n} = {res} Liter"] if n != 1 else []),
        f"fsa:tank:{n}/{d}*{liter}", unit="Liter", expr=f"F({n},{d})*{liter}")


def _s_ganzes(rng, level):
    n, d = _proper(rng, 3, 10)
    while n == 1:
        n, d = _proper(rng, 3, 10)
    unit = rng.randint(3, 15)
    part, whole = n * unit, d * unit
    return number_task(
        f"Bei einem Schulfest sind {part} Kinder aus Klasse 7. Das sind {fx(n, d)} aller Gäste. "
        "Wie viele Gäste sind insgesamt da?",
        whole, [f"{fx(n, d)} sind {part}. Wie viel ist dann {fx(1, d)}?", f"Teile {part} durch {n} und nimm das Ergebnis mal {d}."],
        [f"{fx(1, d)} aller Gäste: {part} : {n} = {unit}", f"Alle Gäste ({fx(d, d)}): {unit} · {d} = {whole}"],
        f"fsa:ganz:{n}/{d}={part}", unit="Gäste", expr=f"F({part})/F({n},{d})")


@generator("frac.sach", T, "Sachaufgaben", "Sachaufgaben mit Brüchen", "Bruchteile im Alltag")
def sach(rng, level):
    if level == 1:
        return rng.choice([_s_klasse, _s_zeit, _s_tank])(rng, level)
    if level == 2:
        return rng.choice([_s_klasse, _s_geld, _s_kuchen, _s_zeit, _s_tank])(rng, level)
    return rng.choice([_s_geld, _s_kuchen, _s_strecke, _s_zeit, _s_tank, _s_ganzes])(rng, level)
