"""0.1.37: Ziehen und Setzen. Aufgaben, die man auf dem Tablet direkt in einer Zeichnung löst.

- Zahlenstrahl: einen Punkt an die richtige Stelle ziehen (Brüche, negative Zahlen, Dezimalzahlen).
- Koordinatensystem: Punkte setzen, spiegeln, verschieben, fehlenden Eckpunkt finden.
- Winkel: mit einem Geodreieck auf dem Bildschirm messen und selbst zeichnen.

Die Zeichnung steht in ``Task.board``. Geprüft wird wie immer deterministisch im Rechenkern
(siehe ``checker.py``): Zahlenstrahl und Gitterpunkte exakt, Winkel mit 1–2 Grad Toleranz.
"""

from __future__ import annotations

from math import gcd

from .numbers import F, fm, frac_markup, mixed_markup, num
from .registry import TOPICS, Task, generator

BR = "brueche"
RA = "rationale"
KO = "koordinaten"
WI = "winkel"

if KO not in TOPICS:  # pragma: no cover - kommt aus gen_klasse7
    TOPICS[KO] = ("Koordinatensystem", "Punkte in allen vier Quadranten, spiegeln, Abstände", 6, 7)
if WI not in TOPICS:  # pragma: no cover - kommt aus gen_klasse7_mehr
    TOPICS[WI] = ("Winkel", "Winkelarten, Neben- und Scheitelwinkel, Winkel an Parallelen, Winkelsummen", 7, 7)


# ================================================================ Zahlenstrahl


def _nl_task(prompt: str, value, lo, hi, step, labels, hints, steps, signature, solution, reveal=None) -> Task:
    value, lo, hi, step = F(value), F(lo), F(hi), F(step)
    ticks, tick = (hi - lo) / step, (value - lo) / step
    assert ticks.denominator == 1 and tick.denominator == 1 and 0 <= tick <= ticks, (value, lo, hi, step)
    return Task(
        prompt=prompt,
        answer={"type": "numberline", "value": str(value), "min": str(lo), "step": str(step), "ticks": int(ticks)},
        solution=solution, hints=hints, steps=steps, signature=signature, input="numberline",
        sample={"tick": int(tick), "x": str(value)},
        board={"kind": "numberline", "min": str(lo), "max": str(hi), "step": str(step), "labels": str(F(labels)),
               "label": "P"},
        reveal=reveal,
    )


def _ticks_word(n: int) -> str:
    return "1 Teilstrich" if n == 1 else f"{n} Teilstriche"


@generator("frac.zahlenstrahl", BR, "Brüche am Zahlenstrahl", "Brüche am Zahlenstrahl eintragen",
           "Einen Punkt an die richtige Stelle des Zahlenstrahls ziehen")
def frac_zahlenstrahl(rng, level):
    hi = rng.choice([1, 2]) if level == 1 else rng.choice([2, 3])
    if level == 1:
        d = rng.choice([2, 4, 5, 10])
        g = d
    elif level == 2:
        d = rng.choice([3, 4, 6, 8])
        g = d
    else:
        d = rng.choice([2, 3, 4, 5])
        g = d * rng.choice([2, 3])
        hi = 2 if g <= 8 else 1
    while True:
        n = rng.randint(1, hi * d - 1)
        if gcd(n, d) == 1 and (level < 2 or n > d or rng.random() < .3):
            break
    v = F(n, d)
    decimal = level == 3 and d in (2, 4, 5) and rng.random() < .4
    if decimal:
        shown = num(v)
    elif level >= 2 and v > 1 and rng.random() < .5:
        shown = mixed_markup(v)
    else:
        shown = frac_markup(n, d)
    k = g // d
    ticks = n * k
    one = frac_markup(1, g)
    hints = [f"Schau, in wie viele gleich große Teile die Strecke von 0 bis 1 geteilt ist. Jeder Teil ist {one}.",
             "Zähle von 0 aus so viele Teilstriche nach rechts, wie der Zähler sagt."]
    steps = [f"Von 0 bis 1 sind es {g} Teile, also ist ein Teilstrich {one}."]
    if decimal:
        hints.insert(1, "Schreib die Dezimalzahl zuerst als Bruch.")
        steps.append(f"{shown} = {frac_markup(n, d)}" + (f" = {frac_markup(ticks, g)}" if k > 1 else ""))
    elif level >= 2 and v > 1 and "{{m:" in shown:
        steps.append(f"{shown} = {frac_markup(n, d)}" + (f" = {frac_markup(ticks, g)}" if k > 1 else ""))
    elif k > 1:
        hints.insert(1, f"Erweitere {shown} so, dass der Nenner {g} ist.")
        steps.append(f"Erweitern mit {k}: {shown} = {frac_markup(ticks, g)}")
    steps.append(f"Also {_ticks_word(ticks)} von 0 aus nach rechts.")
    return _nl_task(f"Zieh den Punkt P auf dem Zahlenstrahl an die Stelle {shown}.", v, 0, hi, F(1, g), 1, hints,
                    steps, f"fz:{v}:{g}:{hi}:{decimal}", f"P = {shown}", reveal=len(steps) - 1)


@generator("rat.zahlenstrahl_setzen", RA, "Zahlen eintragen", "Zahlen am Zahlenstrahl eintragen",
           "Negative Zahlen und Dezimalzahlen auf den Zahlenstrahl ziehen")
def rat_zahlenstrahl_setzen(rng, level):
    if level == 1:
        lo, hi, step, labels = -10, 10, F(1), 5
    elif level == 2:
        lo, step, labels = rng.choice([-8, -6, -5, -4]), F(1, 2), 1
        hi = lo + 10
    else:
        lo, hi, step, labels = rng.choice([(-2, 2, F(1, 10), 1), (-3, 3, F(1, 4), 1)])
    n_ticks = int((hi - lo) / step)
    while True:
        v = lo + rng.randint(0, n_ticks) * step
        if v != 0 and (v < 0 or rng.random() < .3) and (level == 1 or v.denominator != 1):
            break
    as_frac = step == F(1, 4) and v.denominator == 4 and rng.random() < .5
    shown = fm(v) if as_frac else num(v)
    ticks = abs(v) / step
    side = "links" if v < 0 else "rechts"
    hints = ["Negative Zahlen liegen links von 0, positive rechts.",
             f"Ein Teilstrich ist {fm(step) if step.denominator in (2, 4) else num(step)}. Zähle von 0 aus."]
    steps = [f"{shown} ist {'negativ' if v < 0 else 'positiv'}, also liegt der Punkt {side} von 0.",
             f"Ein Teilstrich ist {fm(step) if step.denominator in (2, 4) else num(step)}.",
             f"{shown} heißt: {_ticks_word(int(ticks))} von 0 aus nach {side}."]
    return _nl_task(f"Zieh den Punkt P auf dem Zahlenstrahl an die Stelle {shown}.", v, lo, hi, step, labels,
                    hints, steps, f"rz:{v}:{step}:{lo}", f"P = {shown}", reveal=2)


# ================================================================ Koordinatensystem


def _pp(x, y) -> str:
    return f"({num(x)} | {num(y)})"


def _pt_task(prompt, want: dict, given: list, lines: list, place_lines: list, r: int, hints, steps, signature,
             reveal=None) -> Task:
    sol = ", ".join(f"{k}{_pp(*p)}" for k, p in want.items())
    return Task(
        prompt=prompt,
        answer={"type": "points", "points": {k: [int(x), int(y)] for k, (x, y) in want.items()}},
        solution=sol, hints=hints, steps=steps, signature=signature, input="points",
        sample={"points": {k: [int(x), int(y)] for k, (x, y) in want.items()}},
        board={"kind": "coord", "min": -r, "max": r,
               "points": [{"x": int(x), "y": int(y), "label": lab} for lab, (x, y) in given],
               "lines": lines, "place": list(want), "place_lines": place_lines},
        reveal=reveal,
    )


def _walk(x, y) -> str:
    parts = []
    parts.append("auf der y-Achse bleiben" if x == 0 else f"{num(abs(x))} nach {'rechts' if x > 0 else 'links'}")
    parts.append("auf der x-Achse bleiben" if y == 0 else f"{num(abs(y))} nach {'oben' if y > 0 else 'unten'}")
    return ", dann ".join(parts)


def _names(labels: list[str]) -> str:
    return labels[0] if len(labels) == 1 else ", ".join(labels[:-1]) + " und " + labels[-1]


def _figure(n: int) -> tuple[str, list]:
    """Name und Verbindungslinien der Figur aus n Punkten."""
    labs = ["A", "B", "C"][:n]
    if n == 1:
        return "den Punkt A", []
    if n == 2:
        return "die Strecke AB", [["A", "B"]]
    return "das Dreieck ABC", [["A", "B"], ["B", "C"], ["C", "A"]]


def _primed(lines):
    return [[a + "'", b + "'"] for a, b in lines]


def _distinct_points(rng, n: int, r: int, axis_ok: bool) -> list[tuple[int, int]]:
    while True:
        pts = [(rng.randint(-r, r), rng.randint(-r, r)) for _ in range(n)]
        if len(set(pts)) < n:
            continue
        if not axis_ok and any(x == 0 or y == 0 for x, y in pts):
            continue
        if n == 3:
            (ax, ay), (bx, by), (cx, cy) = pts
            if (bx - ax) * (cy - ay) - (by - ay) * (cx - ax) == 0:  # nicht auf einer Linie
                continue
        if any(x < 0 for x, _ in pts) or any(y < 0 for _, y in pts):
            return pts


@generator("koord.setzen", KO, "Punkte setzen", "Punkte ins Koordinatensystem setzen",
           "Punkte mit gegebenen Koordinaten antippen, in allen vier Quadranten")
def koord_setzen(rng, level):
    n, r = {1: (1, 5), 2: (2, 6), 3: (3, 7)}[level]
    pts = _distinct_points(rng, n, r, axis_ok=level == 3)
    if level == 3 and not any(x == 0 or y == 0 for x, y in pts):
        i = rng.randrange(n)
        x, y = pts[i]
        cand = (0, y) if rng.random() < .5 else (x, 0)
        if cand not in pts and cand != (0, 0):
            pts[i] = cand
    labs = ["A", "B", "C"][:n]
    want = dict(zip(labs, pts))
    pretty = _names([f"{k}{_pp(*p)}" for k, p in want.items()])
    hints = ["Die erste Zahl ist der x-Wert: so weit gehst du nach rechts (plus) oder links (minus).",
             "Die zweite Zahl ist der y-Wert: so weit gehst du dann nach oben (plus) oder unten (minus)."]
    steps = ["Start immer im Ursprung (0 | 0)."] + [f"{k}{_pp(*p)}: {_walk(*p)}." for k, p in want.items()]
    word = "den Punkt" if n == 1 else "die Punkte"
    return _pt_task(f"Setze {word} {pretty} ins Koordinatensystem.", want, [], [], [], r + 1, hints, steps,
                    f"ks:{pts}")


@generator("koord.spiegeln_setzen", KO, "Spiegeln zum Setzen", "Figuren spiegeln und Bildpunkte setzen",
           "Bildpunkte nach einer Spiegelung an einer Achse oder am Ursprung antippen")
def koord_spiegeln_setzen(rng, level):
    n = level
    axis = rng.choice(["x", "y"] if level < 3 else ["x", "y", "o"])
    while True:
        pts = _distinct_points(rng, n, 5, axis_ok=False)
        img = [(x, -y) if axis == "x" else (-x, y) if axis == "y" else (-x, -y) for x, y in pts]
        if not set(img) & set(pts):
            break
    labs = ["A", "B", "C"][:n]
    name, lines = _figure(n)
    want = {k + "'": p for k, p in zip(labs, img)}
    where = {"x": "an der x-Achse", "y": "an der y-Achse", "o": "am Ursprung (0 | 0)"}[axis]
    rule = {"x": "Beim Spiegeln an der x-Achse bleibt x gleich, y bekommt das andere Vorzeichen.",
            "y": "Beim Spiegeln an der y-Achse bleibt y gleich, x bekommt das andere Vorzeichen.",
            "o": "Beim Spiegeln am Ursprung bekommen x und y beide das andere Vorzeichen."}[axis]
    given = list(zip(labs, pts))
    pretty = _names([f"{k}{_pp(*p)}" for k, p in given])
    hints = [rule, "Der Bildpunkt ist genauso weit von der Spiegelachse entfernt wie der Punkt, nur auf der anderen Seite."
             if axis != "o" else "Der Bildpunkt liegt genau gegenüber, gleich weit vom Ursprung entfernt."]
    steps = [rule] + [f"{k}{_pp(*p)} wird zu {k}'{_pp(*q)}" for (k, p), q in zip(given, img)]
    prompt = (f"Spiegle {name} {where}. " + ("" if n == 1 else f"Es gilt {pretty}. ")
              + (f"A liegt bei {_pp(*pts[0])}. " if n == 1 else "")
              + f"Setze {'den Bildpunkt' if n == 1 else 'die Bildpunkte'} {_names(list(want))}.")
    return _pt_task(prompt, want, given, lines, _primed(lines), 6, hints, steps, f"kss:{axis}:{pts}", reveal=1)


@generator("koord.verschieben_setzen", KO, "Verschieben zum Setzen", "Figuren verschieben und Bildpunkte setzen",
           "Punkte, Strecken und Dreiecke verschieben und neu einzeichnen")
def koord_verschieben_setzen(rng, level):
    n = level
    while True:
        pts = _distinct_points(rng, n, 5, axis_ok=True)
        dx, dy = rng.randint(-6, 6), rng.randint(-6, 6)
        if level == 1 and rng.random() < .5:
            dx, dy = (dx, 0) if rng.random() < .5 else (0, dy)
        img = [(x + dx, y + dy) for x, y in pts]
        if (dx or dy) and all(abs(c) <= 6 for p in img for c in p) and (level == 1 or (dx and dy)):
            break

    def move(dx, dy):
        parts = []
        if dx:
            parts.append(f"{num(abs(dx))} {'Einheit' if abs(dx) == 1 else 'Einheiten'} nach {'rechts' if dx > 0 else 'links'}")
        if dy:
            parts.append(f"{num(abs(dy))} {'Einheit' if abs(dy) == 1 else 'Einheiten'} nach {'oben' if dy > 0 else 'unten'}")
        return " und ".join(parts)

    labs = ["A", "B", "C"][:n]
    name, lines = _figure(n)
    given = list(zip(labs, pts))
    want = {k + "'": p for k, p in zip(labs, img)}
    pretty = _names([f"{k}{_pp(*p)}" for k, p in given])
    hints = ["Jeder Punkt wird gleich weit verschoben. Rechts und links ändern nur x, oben und unten nur y.",
             "Rechts und oben heißt plus, links und unten heißt minus."]
    sx = f"{'+' if dx >= 0 else '−'} {num(abs(dx))}"
    sy = f"{'+' if dy >= 0 else '−'} {num(abs(dy))}"
    steps = [f"Jeder Punkt: x {sx}, y {sy}."] + [f"{k}{_pp(*p)} wird zu {k}'{_pp(*q)}" for (k, p), q in zip(given, img)]
    prompt = (f"Verschiebe {name} um {move(dx, dy)}. " + (f"Es gilt {pretty}. " if n > 1 else f"A liegt bei {_pp(*pts[0])}. ")
              + f"Setze {'den Bildpunkt' if n == 1 else 'die Bildpunkte'} {_names(list(want))}.")
    return _pt_task(prompt, want, given, lines, _primed(lines), 7, hints, steps, f"kvs:{dx}:{dy}:{pts}", reveal=1)


@generator("koord.eckpunkt_setzen", KO, "Eckpunkt setzen", "Fehlenden Eckpunkt setzen",
           "Vierten Eckpunkt eines Rechtecks oder Parallelogramms antippen")
def koord_eckpunkt_setzen(rng, level):
    hi = {1: 5, 2: 6, 3: 5}[level]
    para = level == 3
    while True:
        x1, x2 = sorted(rng.sample(range(-hi, hi + 1), 2))
        y1, y2 = sorted(rng.sample(range(-hi, hi + 1), 2))
        s = rng.choice([-3, -2, -1, 1, 2, 3])
        if min(x1, y1) < 0 and (not para or (-6 <= x1 + s and x2 + s <= 6)):
            break
    if para:
        A, B, C, D = (x1, y1), (x2, y1), (x2 + s, y2), (x1 + s, y2)
        name = "Parallelogramms"
        hints = ["Im Parallelogramm sind gegenüberliegende Seiten parallel und gleich lang.",
                 "Geh von A aus genauso, wie man von B nach C geht."]
        steps = [f"Von B nach C: {_walk(C[0] - B[0], C[1] - B[1])}.".replace("bleiben, dann", "bleiben und"),
                 f"Von A aus genauso: D{_pp(*D)}"]
    else:
        if level == 2 and rng.random() < .5:  # andere Ecke fehlt
            A, B, C, D = (x2, y1), (x2, y2), (x1, y2), (x1, y1)
        else:
            A, B, C, D = (x1, y1), (x2, y1), (x2, y2), (x1, y2)
        name = "Rechtecks"
        hints = ["Die Seiten des Rechtecks liegen parallel zu den Achsen.",
                 "D liegt genau über oder unter A und auf gleicher Höhe wie C."]
        steps = [f"D hat denselben x-Wert wie A: {num(A[0])}", f"D hat denselben y-Wert wie C: {num(C[1])}",
                 f"D{_pp(*D)}"]
    given = [("A", A), ("B", B), ("C", C)]
    return _pt_task(f"A{_pp(*A)}, B{_pp(*B)} und C{_pp(*C)} sind Eckpunkte des {name} ABCD. "
                    "Setze den fehlenden Eckpunkt D.", {"D": D}, given, [["A", "B"], ["B", "C"]],
                    [["C", "D"], ["D", "A"]], 7, hints, steps, f"kes:{para}:{A}:{B}:{C}", reveal=len(steps) - 1)


# ================================================================ Winkel mit dem Geodreieck

GEO_HINTS = ["Leg den Mittelpunkt des Geodreiecks (die kleine 0 an der langen Kante) genau auf den Scheitelpunkt S.",
             "Dreh das Geodreieck, bis die lange Kante auf einem Schenkel liegt. Dann liest du am anderen Schenkel ab."]
SCALE_HINT = ("Spitz oder stumpf? Ein spitzer Winkel ist kleiner als 90°, ein stumpfer größer. "
              "So merkst du, ob du an der richtigen Skala abliest.")
WRONG_SCALE = ("Du hast wahrscheinlich an der falschen Skala abgelesen. Ist der Winkel spitz (kleiner als 90°) oder "
               "stumpf (größer als 90°)? Nimm die Skala, die am ersten Schenkel mit 0 beginnt.")
TOOL_FOR_LEVEL = {1: "fixed", 2: "vertex", 3: "free"}


def _angle_spec(value, tol, near):
    return {"value": str(F(value)), "tol": tol, "near": [n for n in near if abs(F(n["value"]) - F(value)) > 2 * tol]}


@generator("winkel.messen", WI, "Winkel messen", "Winkel mit dem Geodreieck messen",
           "Winkel mit einem Geodreieck auf dem Bildschirm messen, auch überstumpfe")
def winkel_messen(rng, level):
    reflex = level == 3 and rng.random() < .4
    if level == 1:
        d = rng.randrange(20, 165, 5)
        rot = rng.choice([0, 0, 180])
    elif not reflex:
        d = rng.randint(15, 165)
        rot = rng.randrange(0, 360, 5)
    else:
        d = rng.randint(195, 345)
        rot = rng.randrange(0, 360, 5)
    flip = rng.random() < .5
    hints = list(GEO_HINTS)
    if reflex:
        inner = 360 - d
        hints.append("Das Geodreieck misst nur bis 180°. Miss den Winkel auf der anderen Seite und rechne dann 360° minus "
                     "diesen Wert.")
        steps = ["α ist überstumpf, also größer als 180°.", "Mittelpunkt auf S, lange Kante auf einen Schenkel legen.",
                 f"Den Winkel auf der anderen Seite messen: {inner}°", f"α = 360° − {inner}° = {d}°"]
        near = [{"value": inner, "code": "reflex_inner",
                 "hint": "Das ist der Winkel auf der anderen Seite. α ist überstumpf, also rechne 360° minus deinen Wert."}]
        reveal = 2
        what = "den überstumpfen Winkel α"
    else:
        hints.append(SCALE_HINT)
        kind = "spitz, also kleiner als 90°" if d < 90 else "stumpf, also größer als 90°" if d > 90 else "ein rechter Winkel"
        steps = ["Mittelpunkt des Geodreiecks auf S legen.", "Lange Kante genau auf einen Schenkel legen.",
                 f"α ist {kind}.", f"Am anderen Schenkel ablesen: α = {d}°"]
        near = [{"value": 180 - d, "code": "wrong_scale", "hint": WRONG_SCALE}]
        reveal = 3
        what = "den Winkel α"
    return Task(
        prompt=f"Miss {what} mit dem Geodreieck. Du kannst es verschieben und drehen.",
        answer={"type": "number", "form": "integer", "unit_note": "°", **_angle_spec(d, 2, near)},
        solution=f"{d}°", hints=hints, steps=steps, signature=f"wm:{d}:{rot}:{flip}", input="number",
        sample={"text": str(d)}, unit="°", reveal=reveal,
        board={"kind": "angle", "deg": d, "rot": rot, "flip": flip, "tool": TOOL_FOR_LEVEL[level]},
    )


@generator("winkel.zeichnen", WI, "Winkel zeichnen", "Winkel mit dem Geodreieck zeichnen",
           "Den zweiten Schenkel ziehen, bis der Winkel stimmt")
def winkel_zeichnen(rng, level):
    if level == 1:
        d = rng.randrange(20, 170, 10)
        rot = 0
    elif level == 2:
        d = rng.randrange(15, 170, 5)
        rot = rng.randrange(0, 360, 15)
    else:
        d = rng.randint(10, 170)
        rot = rng.randrange(0, 360, 5)
    hints = ["Leg den Mittelpunkt des Geodreiecks auf S und die lange Kante auf den ersten Schenkel.",
             f"Such auf der Skala, die am ersten Schenkel mit 0 beginnt, die {d}. Zieh den zweiten Schenkel genau dorthin.",
             SCALE_HINT]
    kind = "spitz" if d < 90 else "stumpf" if d > 90 else "ein rechter Winkel"
    steps = ["Mittelpunkt des Geodreiecks auf S legen, lange Kante auf den ersten Schenkel.",
             f"{d}° ist {kind}" + (", also kleiner als 90°." if d < 90 else ", also größer als 90°." if d > 90 else "."),
             f"Auf der Skala, die am ersten Schenkel mit 0 beginnt, bis {d}° gehen und den zweiten Schenkel dorthin ziehen."]
    return Task(
        prompt=f"Zeichne den Winkel α = {d}°. Der erste Schenkel liegt schon. Zieh den zweiten Schenkel mit dem Finger.",
        answer={"type": "angle", **_angle_spec(d, 1, [{"value": 180 - d, "code": "wrong_scale", "hint": WRONG_SCALE}])},
        solution=f"α = {d}°", hints=hints, steps=steps, signature=f"wz:{d}:{rot}", input="angle",
        sample={"deg": d}, unit="°", reveal=2,
        board={"kind": "angle_draw", "rot": rot, "tool": TOOL_FOR_LEVEL[level]},
    )
