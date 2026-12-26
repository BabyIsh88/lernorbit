"""0.1.55: Gleichungswaage. Lineare Gleichungen lösen, indem man auf beiden Seiten dasselbe wegnimmt.

Auf den Waagschalen liegen Pakete (jedes wiegt x) und Kugeln (jede wiegt 1). Deshalb kommen hier nur positive ganze
Zahlen vor, und jede Zwischenstufe lässt sich hinlegen. Die Waage steht in ``Task.board``
(``{"kind": "scale", "left": {"x": 3, "n": 4}, "right": {"x": 0, "n": 10}}``) und ist das Werkzeug; geprüft wird
wie bei jeder Zahl die eingetragene Lösung. Die Schritte an der Waage kommen als Rechenweg mit (``Task.lines``).
"""

from __future__ import annotations

from .algebra import p_add, p_const, p_mul, p_var, poly_text
from .build import number_task, with_lines
from .registry import Task, generator

TG = "gleichungen"
MAX_N = {1: 20, 2: 24, 3: 30}  # so viele Kugeln passen gut lesbar auf eine Schale


def _side(x: int, n: int) -> str:
    return poly_text(p_add(p_mul(p_const(x), p_var("x")), p_const(n)))


def _packs(k: int) -> str:
    return "1 Paket" if k == 1 else f"{k} Pakete"


def _balls(k: int) -> str:
    return "1 Kugel" if k == 1 else f"{k} Kugeln"


def _numbers(rng, level: int) -> tuple[int, int, int, int, int]:
    """a·x + b = c·x + d mit a > c und d > b, alles auf der Waage darstellbar."""
    while True:
        if level == 1:
            a, c = rng.randint(2, 4), 0
            x, b = rng.randint(2, 9), rng.randint(1, 9)
        elif level == 2:
            c = rng.randint(1, 3)
            a = c + rng.randint(2, 3)
            x, b = rng.randint(2, 8), rng.randint(1, 9)
        else:
            c = rng.randint(2, 4)
            a = c + rng.randint(2, 5)
            x, b = rng.randint(3, 9), rng.randint(0, 12)
        d = (a - c) * x + b
        if a <= 8 and d <= MAX_N[level]:
            return a, b, c, d, x


@generator("gl.waage", TG, "Waage-Modell", "Gleichungen mit der Waage lösen",
           "Auf beiden Seiten dasselbe wegnehmen, bis ein Paket x allein liegt")
def gl_waage(rng, level) -> Task:
    a, b, c, d, x = _numbers(rng, level)
    flip = level > 1 and rng.random() < .5  # die Seite mit mehr Paketen liegt mal links, mal rechts

    def eq(ax, bn, cx, dn) -> str:
        left, right = _side(ax, bn), _side(cx, dn)
        return f"{right} = {left}" if flip else f"{left} = {right}"

    k, rest = a - c, d - b
    start = eq(a, b, c, d)
    hints, steps = [], []
    if c:
        hints.append("Auf beiden Seiten liegen Pakete. Nimm links und rechts gleich viele Pakete weg, bis nur noch auf einer Seite welche liegen.")
        steps.append(f"Auf beiden Seiten {_packs(c)} wegnehmen (− {_side(c, 0)}): {eq(k, b, 0, d)}")
    if b:
        hints.append("Nimm auf beiden Seiten gleich viele Kugeln weg, bis die Pakete allein auf ihrer Schale liegen.")
        steps.append(f"Auf beiden Seiten {_balls(b)} wegnehmen (− {b}): {eq(k, 0, 0, rest)}")
    hints.append("Liegen Pakete und Kugeln getrennt, verteilst du die Kugeln gerecht auf die Pakete.")
    reveal = len(steps)
    steps.append(f"Beide Seiten durch {k} teilen (: {k}): {eq(1, 0, 0, x)}")
    if c:
        check = f"links {_probe(*((c, d) if flip else (a, b)), x)}, rechts {_probe(*((a, b) if flip else (c, d)), x)}"
    else:
        check = f"{_probe(a, b, x)}, das passt"
    steps.append(f"Probe mit x = {x}: {check}.")
    misc = [{"value": rest, "code": "not_divided",
             "hint": f"So viel wiegen {_packs(k)} zusammen. Wie viel wiegt eins davon?"}]
    if b and d % k == 0:
        misc.append({"value": d // k, "code": "not_removed",
                     "hint": "Bei den Paketen liegen noch Kugeln. Nimm sie zuerst auf beiden Seiten weg."})
    task = number_task(f"Löse mit der Waage: {start}", x, hints, steps, f"gw:{start}", expr=f"F({d}-{b},{a}-{c})",
                       misconceptions=misc, reveal=reveal)
    more, less = {"x": a, "n": b}, {"x": c, "n": d}
    task.board = {"kind": "scale", "left": less if flip else more, "right": more if flip else less}
    return with_lines(task, start)


def _probe(k: int, n: int, x: int) -> str:
    """Rechnung einer Seite: 3 · 2 + 4 = 10."""
    if not k:
        return str(n)
    if k == 1 and not n:
        return str(x)
    return f"{f'{k} · {x}' if k > 1 else x}{f' + {n}' if n else ''} = {k * x + n}"
