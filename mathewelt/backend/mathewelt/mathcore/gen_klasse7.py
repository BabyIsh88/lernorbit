"""Aufgabentypen für Klasse 7 (0.1.20): ergänzen rationale Zahlen, Koordinatensystem und Terme.

Rationale Zahlen ordnen, vergleichen, multiplizieren und dividieren, das erweiterte
Koordinatensystem und Terme aufstellen.
"""

from __future__ import annotations

from .build import compare_task, dec_expr, expr_task, number_task, set_task
from .numbers import F, fm, num, paren
from .registry import TOPICS, generator

RA = "rationale"
KO = "koordinaten"
TT = "terme"

if KO not in TOPICS:
    TOPICS[KO] = ("Koordinatensystem", "Punkte in allen vier Quadranten, spiegeln, Abstände", 6, 7)


def _rat(rng, level):
    """Rationale Zahl: Stufe 1 ganze Zahlen, 2 Dezimalzahlen, 3 auch Brüche."""
    if level == 1:
        v = 0
        while not v:
            v = rng.randint(-20, 20)
        return F(v)
    if level == 2:
        v = 0
        while not v:
            v = rng.randint(-99, 99)
        return F(v, 10)
    if rng.random() < .5:
        v = 0
        while not v:
            v = rng.randint(-250, 250)
        return F(v, 100)
    n = 0
    while not n:
        n = rng.randint(-11, 11)
    return F(n, rng.choice([2, 3, 4, 5, 6, 8]))


def _show(x):
    return fm(x) if x.denominator not in (1, 2, 4, 5, 10, 20, 25, 50, 100) else num(x)


# ---------------------------------------------------------------- Rationale Zahlen


@generator("rat.vergleichen", RA, "Vergleichen", "Rationale Zahlen vergleichen", "Größer, kleiner oder gleich")
def vergleichen(rng, level):
    a = _rat(rng, level)
    kind = rng.random()
    if kind < .3:
        b = -a  # Gegenzahl
    elif kind < .55 and level > 1 and a.denominator in (10, 100):
        b = a + F(rng.choice([-1, 1]), 10 if level == 2 else 100)
    else:
        b = _rat(rng, level)
    hints = ["Stell dir die Zahlengerade vor: Weiter rechts heißt größer.",
             "Jede positive Zahl ist größer als jede negative. Bei zwei negativen Zahlen ist die mit dem kleineren Betrag größer."]
    rel = "<" if a < b else ">" if a > b else "="
    steps = [f"{_show(a)} liegt auf der Zahlengerade {'links von' if a < b else 'rechts von' if a > b else 'genau auf'} {_show(b)}.",
             f"Also gilt {_show(a)} {rel} {_show(b)}."]
    return compare_task(f"Setze <, > oder = ein: {_show(a)} ☐ {_show(b)}", a, b, hints, steps, f"rv:{a}:{b}")


@generator("rat.ordnen", RA, "Ordnen", "Rationale Zahlen ordnen", "Der Größe nach ordnen")
def ordnen(rng, level):
    n = 4 if level < 3 else 5
    vals = set()
    while len(vals) < n:
        vals.add(_rat(rng, min(level, 2)))
    vals = list(vals)
    rng.shuffle(vals)
    asc = sorted(vals)
    hints = ["Beginne mit der kleinsten Zahl: Das ist die negative Zahl mit dem größten Betrag.",
             "Trenne die Zahlen mit ; (Strichpunkt)."]
    steps = ["Negative Zahlen zuerst, je weiter weg von 0, desto kleiner.",
             "Der Größe nach: " + " < ".join(num(x) for x in asc)]
    t = set_task("Ordne der Größe nach, mit der kleinsten Zahl zuerst: " + "; ".join(num(x) for x in vals),
                 asc, hints, steps, "ro:" + ",".join(map(str, sorted(vals))), ordered=True,
                 solution="; ".join(num(x) for x in asc))
    t.answer["order_hint"] = "Die Zahlen stimmen, aber die Reihenfolge noch nicht. Fang mit der kleinsten an."
    return t


@generator("rat.muldiv", RA, "Multiplizieren und Dividieren", "Rationale Zahlen mal und geteilt",
           "Vorzeichenregeln mit Dezimalzahlen und Brüchen")
def muldiv(rng, level):
    op = rng.choice(["·", ":"])
    if level == 1:
        a = F(rng.choice([-1, 1]) * rng.randint(2, 12))
        b = F(rng.choice([-1, 1]) * rng.randint(2, 9))
    elif level == 2:
        a = F(rng.choice([-1, 1]) * rng.randint(2, 60), 10)
        while abs(a) == 1:  # „1 · …“ wäre zu leicht (früher wurde hier ein Bruch eingesetzt)
            a = F(rng.choice([-1, 1]) * rng.randint(2, 60), 10)
        b = F(rng.choice([-1, 1]) * rng.randint(2, 9))
    else:
        a = F(rng.choice([-1, 1]) * rng.randint(1, 9), rng.choice([2, 3, 4, 5]))
        b = F(rng.choice([-1, 1]) * rng.randint(1, 9), rng.choice([2, 3, 4, 5, 6]))
    while abs(a) == 1 or abs(b) == 1:  # „· 1“ oder „: 1“ wäre zu leicht
        a = F(rng.choice([-1, 1]) * rng.randint(2, 9), rng.choice([2, 3, 4, 5]))
        b = F(rng.choice([-1, 1]) * rng.randint(2, 9), rng.choice([2, 3, 4, 5, 6]))
    if a > 0 and b > 0:
        a = -a
    if op == "·":
        res = a * b
    else:
        if level < 3:
            a = a * b  # geht glatt auf
        res = a / b
    sign = "plus" if res > 0 else "minus"
    same = (a < 0) == (b < 0)
    word = "mal" if op == "·" else "geteilt durch"
    hints = ["Gleiche Vorzeichen ergeben plus, verschiedene Vorzeichen ergeben minus.",
             "Rechne erst ohne Vorzeichen und setze das Vorzeichen am Ende."]
    if level == 3 and op == ":":
        hints.append("Durch einen Bruch teilst du, indem du mit seinem Kehrwert malnimmst.")
    steps = [f"Vorzeichen: {'gleich' if same else 'verschieden'}, also ist das Ergebnis {sign}.",
             f"Ohne Vorzeichen: {_show(abs(a))} {op} {_show(abs(b))} = {_show(abs(res))}",
             f"Ergebnis: {_show(res)}"]
    def show(x):
        t = _show(x)
        return f"({t})" if x < 0 else t
    prompt = f"Berechne {show(a)} {op} {show(b)}"
    if res.denominator not in (1, 2, 4, 5, 10, 20, 25, 50, 100):  # z. B. −35/6: als Dezimalzahl nicht genau
        prompt += ". Gib das Ergebnis als Bruch an."
    return number_task(prompt,
                       res, hints, steps, f"rm:{a}{op}{b}:{word}", expr=None if res.denominator not in (1, 2, 4, 5, 10, 20, 25, 50, 100) else dec_expr(res))


# ---------------------------------------------------------------- Koordinatensystem


def _pt(rng, level, allow_zero=False):
    hi = {1: 6, 2: 10, 3: 15}[level]
    while True:
        x, y = rng.randint(-hi, hi), rng.randint(-hi, hi)
        if allow_zero or (x and y):
            return x, y


def _p(x, y):
    return f"({num(x)} | {num(y)})"


@generator("koord.quadrant", KO, "Quadranten", "In welchem Quadranten liegt der Punkt?",
           "Vorzeichen der Koordinaten deuten")
def quadrant(rng, level):
    x, y = _pt(rng, level)
    if level == 3:
        x, y = F(rng.randint(-95, 95), 10) or F(1, 2), F(rng.randint(-95, 95), 10) or F(-1, 2)
    q = 1 if x > 0 and y > 0 else 2 if x < 0 and y > 0 else 3 if x < 0 and y < 0 else 4
    hints = ["Die Quadranten zählt man gegen den Uhrzeigersinn, rechts oben ist I.",
             "I: x und y positiv. II: x negativ, y positiv. III: beide negativ. IV: x positiv, y negativ."]
    steps = [f"x = {num(x)} ist {'positiv' if x > 0 else 'negativ'}, y = {num(y)} ist {'positiv' if y > 0 else 'negativ'}.",
             f"Also liegt P im Quadranten {['I', 'II', 'III', 'IV'][q - 1]}, das ist Nummer {q}."]
    return number_task(f"In welchem Quadranten liegt P{_p(x, y)}? Gib die Nummer 1, 2, 3 oder 4 an.", q,
                       hints, steps, f"kq:{x}:{y}", form="integer")


@generator("koord.spiegeln", KO, "Spiegeln", "Punkte spiegeln", "An der x-Achse, y-Achse oder am Ursprung")
def spiegeln(rng, level):
    x, y = _pt(rng, level)
    axis = rng.choice(["x-Achse", "y-Achse"] if level == 1 else ["x-Achse", "y-Achse", "Ursprung"])
    nx, ny = (x, -y) if axis == "x-Achse" else (-x, y) if axis == "y-Achse" else (-x, -y)
    rule = {"x-Achse": "Bei der Spiegelung an der x-Achse ändert sich nur das Vorzeichen von y.",
            "y-Achse": "Bei der Spiegelung an der y-Achse ändert sich nur das Vorzeichen von x.",
            "Ursprung": "Bei der Spiegelung am Ursprung ändern sich beide Vorzeichen."}[axis]
    hints = [rule, "Gib die Koordinaten als x; y an."]
    steps = [rule, f"P{_p(x, y)} wird zu P'{_p(nx, ny)}."]
    t = set_task(f"Spiegle P{_p(x, y)} an der {axis}." if axis != "Ursprung" else f"Spiegle P{_p(x, y)} am Ursprung.",
                 [nx, ny], hints, steps, f"ks:{x}:{y}:{axis}", ordered=True, solution=f"P'{_p(nx, ny)}")
    t.prompt += " Gib die neuen Koordinaten als x; y an."
    if x.denominator == 1 and y.denominator == 1 and max(abs(x), abs(y)) <= 10:
        r = max(5, int(max(abs(x), abs(y))) + 1)
        t.visual = {"kind": "coord", "min": -r, "max": r, "points": [{"x": int(x), "y": int(y), "label": "P"}]}
    return t


@generator("koord.abstand", KO, "Abstände", "Abstand auf einer Parallelen zur Achse",
           "Wie weit liegen zwei Punkte auseinander?")
def abstand(rng, level):
    hi = {1: 8, 2: 15, 3: 40}[level]
    while True:
        a, b = rng.randint(-hi, hi), rng.randint(-hi, hi)
        if a != b and (a < 0 or b < 0):
            break
    c = rng.randint(-hi, hi)
    horiz = rng.random() < .5
    pa, pb = ((a, c), (b, c)) if horiz else ((c, a), (c, b))
    d = abs(a - b)
    axis = "x" if horiz else "y"
    hints = [f"Die beiden Punkte haben dieselbe {'y' if horiz else 'x'}-Koordinate. Vergleiche nur die {axis}-Werte.",
             "Liegen die Werte auf verschiedenen Seiten der 0, addierst du die Beträge."
             if (a < 0) != (b < 0) else "Beide Werte liegen auf derselben Seite der 0: Ziehe den kleineren Betrag vom größeren ab."]
    steps = [f"{axis}-Werte: {num(a)} und {num(b)}",
             f"Abstand: {num(max(a, b))} − {paren(min(a, b))} = {num(d)} Einheiten"]
    r = max(abs(v) for v in (*pa, *pb))
    vis = {"kind": "coord", "min": -r - 1, "max": r + 1,
           "points": [{"x": pa[0], "y": pa[1], "label": "A"}, {"x": pb[0], "y": pb[1], "label": "B"}]} if r <= 11 else None
    return number_task(f"Wie viele Einheiten liegen A{_p(*pa)} und B{_p(*pb)} auseinander?", d, hints, steps,
                       f"ka:{pa}:{pb}", expr=str(d), unit="Einheiten", visual=vis)


# ---------------------------------------------------------------- Terme aufstellen

_PHRASES = [
    ("das {a}fache einer Zahl x, vermehrt um {b}", "{a}x+{b}"),
    ("das {a}fache einer Zahl x, vermindert um {b}", "{a}x-{b}"),
    ("die Summe aus dem {a}fachen von x und {b}", "{a}x+{b}"),
    ("die Differenz aus {b} und dem {a}fachen von x", "{b}-{a}x"),
    ("das {a}fache der Summe aus x und {b}", "{a}*(x+{b})"),
    ("das {a}fache der Differenz aus x und {b}", "{a}*(x-{b})"),
    ("eine Zahl x, vermindert um ihr {a}faches", "x-{a}x"),
    ("das Produkt aus {a} und einer Zahl x, vermehrt um das Doppelte von x", "{a}x+2x"),
]
_WORDS = {2: "Doppelte", 3: "Dreifache", 4: "Vierfache", 5: "Fünffache", 6: "Sechsfache", 7: "Siebenfache",
          8: "Achtfache", 9: "Neunfache", 10: "Zehnfache"}


def _phrase(text: str, a: int) -> str:
    w = _WORDS[a]
    return (text.replace("das {a}fache", "das " + w).replace("dem {a}fachen", "dem " + w + "n")
            .replace("ihr {a}faches", "ihr " + w + "s").replace("{a}", str(a)))


@generator("term.aufstellen", TT, "Terme aufstellen", "Terme aus Text aufstellen", "Text in einen Term übersetzen")
def aufstellen(rng, level):
    if level == 1:
        idx = rng.randrange(0, 3)
    elif level == 2:
        idx = rng.randrange(0, 6)
    else:
        idx = rng.randrange(0, len(_PHRASES))
    text, form = _PHRASES[idx]
    if level == 3 and rng.random() < .5:
        kind = "geo"
    else:
        kind = "text"
    a, b = rng.randint(2, 10), rng.randint(1, 20)
    if kind == "geo":
        w = rng.randint(2, 15)
        shape = rng.choice(["Umfang", "Flächeninhalt"])
        prompt = (f"Ein Rechteck ist x cm lang und {w} cm breit. Stelle einen Term für den {shape} auf.")
        ans = f"2x+{2 * w}" if shape == "Umfang" else f"{w}x"
        hints = ["Umfang: alle Seiten addieren. Flächeninhalt: Länge mal Breite."]
        steps = ([f"u = x + {w} + x + {w}", f"u = 2x + {2 * w}"] if shape == "Umfang" else [f"A = x · {w} = {w}x"])
        return expr_task(prompt, ans, hints, steps, f"ta:geo:{shape}:{w}")
    phrase = _phrase(text, a).replace("{b}", str(b))
    ans = form.format(a=a, b=b)
    hints = ["„Das Dreifache von x“ heißt 3x, „vermehrt um“ heißt plus, „vermindert um“ heißt minus.",
             "„Das Dreifache der Summe“ heißt: erst die Summe in Klammern, dann mal 3."]
    steps = [f"Übersetze Stück für Stück: {phrase}",
             f"Term: {ans.replace('*', ' · ').replace('-', ' − ').replace('+', ' + ')}"]
    return expr_task(f"Schreibe als Term: {phrase[0].upper() + phrase[1:]}.", ans, hints, steps,
                     f"ta:{idx}:{a}:{b}")
