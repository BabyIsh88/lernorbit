"""Generatoren: Pythagoras (Kl. 9), Kreis und Zylinder (Kl. 8), Trigonometrie (Kl. 10).

Gerundete Ergebnisse: Die Prüfung akzeptiert jede Antwort mit höchstens der
verlangten Zahl an Nachkommastellen, die höchstens eine halbe Einheit der
letzten Stelle vom exakten Wert abweicht.
"""

from __future__ import annotations

import math

from .build import number_task, rounded_task
from .numbers import F, approx_text, num, person
from .registry import generator

TP = "pythagoras"
TK = "kreis"
TT = "trigonometrie"

TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (20, 21, 29), (9, 40, 41)]


def d(x: float, places: int = 2) -> str:
    """Kommazahl für Lösungswege (mit Zusatzstelle, wenn die Anzeige sonst falsch aufrunden lässt)."""
    return approx_text(x, places)


# ---------------------------------------------------------------- Pythagoras

@generator("pyth.hypotenuse", TP, "Hypotenuse", "Hypotenuse berechnen", "c² = a² + b²")
def hypotenuse(rng, level):
    if level == 1:
        a, b, c = rng.choice(TRIPLES[:5])
        k = rng.randint(1, 4)
        if rng.random() < 0.5:
            a, b = b, a
        a, b, c = a * k, b * k, c * k
    else:
        a, b = rng.randint(2, 15), rng.randint(2, 15)
        if level == 3:
            a, b = a + F(rng.randint(1, 9), 10), b
        c = math.sqrt(a * a + b * b)
    hints = ["Die Hypotenuse liegt dem rechten Winkel gegenüber und ist die längste Seite.", "c² = a² + b², danach die Wurzel ziehen."]
    steps = [f"c² = {num(a)}² + {num(b)}² = {num(a * a)} + {num(b * b)} = {num(a * a + b * b)}",
             f"c = √{num(a * a + b * b)}" + (f" = {num(c)}" if level == 1 else f" = {d(c, 3)}" if float(c).is_integer() else f" ≈ {d(c, 3)}")]
    prompt = f"In einem rechtwinkligen Dreieck sind die Katheten a = {num(a)} cm und b = {num(b)} cm lang. Wie lang ist die Hypotenuse c?"
    if level == 1:
        return number_task(prompt, c, hints, steps, f"ph:{a}:{b}", expr=str(c), unit="cm")
    return rounded_task(prompt + " Runde auf eine Nachkommastelle.", float(c), 1, hints, steps, f"ph:{a}:{b}", unit="cm")


@generator("pyth.kathete", TP, "Kathete", "Kathete berechnen", "a² = c² − b²")
def kathete(rng, level):
    if level == 1:
        a, b, c = rng.choice(TRIPLES)
        k = rng.randint(1, 3)
        a, b, c = a * k, b * k, c * k
        if rng.random() < 0.5:
            a, b = b, a
    else:
        b = rng.randint(2, 12)
        c = b + rng.randint(2, 10)
        a = math.sqrt(c * c - b * b)
    hints = ["Die Hypotenuse c ist die längste Seite.", "Stelle um: a² = c² − b², danach die Wurzel ziehen."]
    steps = [f"a² = {c}² − {b}² = {c * c} − {b * b} = {c * c - b * b}",
             f"a = √{c * c - b * b}" + (f" = {int(a)}" if level == 1 or float(a).is_integer() else f" ≈ {d(a, 3)}")]
    prompt = f"Ein rechtwinkliges Dreieck hat die Hypotenuse c = {c} cm und die Kathete b = {b} cm. Wie lang ist die Kathete a?"
    if level == 1:
        return number_task(prompt, a, hints, steps, f"pk:{b}:{c}", expr=str(a), unit="cm")
    return rounded_task(prompt + " Runde auf eine Nachkommastelle.", a, 1, hints, steps, f"pk:{b}:{c}", unit="cm")


@generator("pyth.sach", TP, "Sachaufgaben", "Pythagoras im Alltag", "Leiter, Diagonale, Abkürzung")
def pyth_sach(rng, level):
    name, pron = person(rng)
    kind = rng.choice(["leiter", "diagonale", "weg"])
    if kind == "leiter":
        l, w = rng.randint(4, 8), F(rng.randint(10, 25), 10)
        h = math.sqrt(l * l - float(w) ** 2)
        prompt = (f"Eine {l} m lange Leiter lehnt an einer Wand. Ihr Fuß steht {num(w)} m von der Wand entfernt. "
                  "In welcher Höhe berührt sie die Wand? Runde auf eine Nachkommastelle.")
        steps = [f"Die Leiter ist die Hypotenuse: h² = {l}² − {num(w)}²", f"h = √{num(l * l - w * w)} ≈ {d(h, 3)} m"]
        return rounded_task(prompt, h, 1, ["Zeichne ein Dreieck: Wand, Boden, Leiter.", "Die Leiter ist die längste Seite."],
                            steps, f"psl:{l}:{w}", unit="m")
    if kind == "diagonale":
        a, b = rng.randint(30, 80), rng.randint(20, 60)
        if b > a:  # Bildschirme sind breiter als hoch
            a, b = b, a
        diag = math.sqrt(a * a + b * b)
        prompt = f"Ein Bildschirm ist {a} cm breit und {b} cm hoch. Wie lang ist die Diagonale? Runde auf eine Nachkommastelle."
        steps = [f"d² = {a}² + {b}² = {a * a + b * b}", f"d = √{a * a + b * b} ≈ {d(diag, 3)} cm"]
        return rounded_task(prompt, diag, 1, ["Die Diagonale teilt das Rechteck in zwei rechtwinklige Dreiecke."],
                            steps, f"psd:{a}:{b}", unit="cm")
    a, b, c = rng.choice(TRIPLES)
    k = rng.choice([10, 20, 50])
    a, b, c = a * k, b * k, c * k
    prompt = (f"{name} geht {a} m nach Osten und dann {b} m nach Norden. Wie viele Meter würde {pron} sparen, "
              "wenn {pron} direkt quer über die Wiese ginge?").replace("{pron}", pron)
    steps = [f"Direkter Weg: √({a}² + {b}²) = {c} m", f"Ersparnis: {a} + {b} − {c} = {a + b - c} m"]
    return number_task(prompt, a + b - c, ["Der direkte Weg ist die Hypotenuse.", "Ziehe ihn vom Umweg ab."],
                       steps, f"psw:{a}:{b}", expr=str(a + b - c), unit="m")


# ---------------------------------------------------------------- Kreis und Zylinder

@generator("kreis.umfang", TK, "Umfang", "Kreisumfang", "u = 2·π·r = π·d")
def kreis_umfang(rng, level):
    r = rng.randint(1, 20) if level == 1 else rng.randint(2, 30) if level == 2 else F(rng.randint(15, 150), 10)
    use_d = level > 1 and rng.random() < 0.5
    u = 2 * math.pi * float(r)
    given = f"den Durchmesser d = {num(2 * F(r))} cm" if use_d else f"den Radius r = {num(r)} cm"
    hints = ["u = 2 · π · r oder u = π · d", "Nimm für π die Taste deines Rechners oder 3,14159."]
    steps = [f"u = π · {num(2 * F(r))}" if use_d else f"u = 2 · π · {num(r)}", f"u ≈ {d(u, 3)} cm"]
    return rounded_task(f"Ein Kreis hat {given}. Berechne den Umfang. Runde auf eine Nachkommastelle.",
                        u, 1, hints, steps, f"ku:{r}:{use_d}", unit="cm")


@generator("kreis.flaeche", TK, "Fläche", "Kreisfläche", "A = π·r²")
def kreis_flaeche(rng, level):
    r = rng.randint(1, 20) if level == 1 else rng.randint(2, 25) if level == 2 else F(rng.randint(15, 120), 10)
    use_d = level > 1 and rng.random() < 0.5
    a = math.pi * float(r) ** 2
    given = f"den Durchmesser d = {num(2 * F(r))} cm" if use_d else f"den Radius r = {num(r)} cm"
    hints = ["A = π · r²"] + (["Achtung: Der Radius ist der halbe Durchmesser."] if use_d else [])
    steps = ([f"r = {num(2 * F(r))} : 2 = {num(r)} cm"] if use_d else []) + [
        f"A = π · {num(r)}² = π · {num(F(r) ** 2)}", f"A ≈ {d(a, 3)} cm²"]
    return rounded_task(f"Ein Kreis hat {given}. Berechne die Fläche. Runde auf eine Nachkommastelle.",
                        a, 1, hints, steps, f"kf:{r}:{use_d}", unit="cm²")


@generator("kreis.zylinder", TK, "Zylinder", "Volumen und Oberfläche des Zylinders", "V = π·r²·h")
def zylinder(rng, level):
    r, h = rng.randint(2, 10), rng.randint(3, 20)
    if level < 3 or rng.random() < 0.5:
        v = math.pi * r * r * h
        hints = ["Volumen = Grundfläche · Höhe", "Die Grundfläche ist ein Kreis: π · r²."]
        steps = [f"G = π · {r}² ≈ {d(math.pi * r * r, 3)} cm²", f"V = π · {r}² · {h} ≈ {d(v, 3)} cm³"]
        return rounded_task(f"Eine Dose (Zylinder) hat den Radius {r} cm und die Höhe {h} cm. "
                            "Wie groß ist ihr Volumen? Runde auf eine Nachkommastelle.", v, 1, hints, steps,
                            f"kzv:{r}:{h}", unit="cm³")
    o = 2 * math.pi * r * r + 2 * math.pi * r * h
    hints = ["Oberfläche = 2 · Grundfläche + Mantel", "Mantel = Umfang · Höhe = 2 · π · r · h"]
    steps = [f"2 · G = 2 · π · {r}² ≈ {d(2 * math.pi * r * r, 3)} cm²",
             f"M = 2 · π · {r} · {h} ≈ {d(2 * math.pi * r * h, 3)} cm²", f"O ≈ {d(o, 3)} cm²"]
    return rounded_task(f"Ein Zylinder hat den Radius {r} cm und die Höhe {h} cm. Wie groß ist seine Oberfläche? "
                        "Runde auf eine Nachkommastelle.", o, 1, hints, steps, f"kzo:{r}:{h}", unit="cm²")


# ---------------------------------------------------------------- Trigonometrie

FUNCS = {"sin": ("Gegenkathete", "Hypotenuse"), "cos": ("Ankathete", "Hypotenuse"), "tan": ("Gegenkathete", "Ankathete")}


@generator("trig.seite", TT, "Seiten berechnen", "Seite mit sin, cos oder tan",
           "Fehlende Seite im rechtwinkligen Dreieck")
def trig_seite(rng, level):
    f = rng.choice(["sin", "cos", "tan"])
    alpha = rng.choice([30, 45, 60]) if level == 1 else rng.randint(15, 75)
    known_len = rng.randint(3, 20)
    top, bottom = FUNCS[f]
    val = getattr(math, f)(math.radians(alpha))
    want_top = level < 3 or rng.random() < 0.5
    if want_top:
        res = known_len * val
        prompt = (f"In einem rechtwinkligen Dreieck ist α = {alpha}° und die {bottom} {known_len} cm lang. "
                  f"Wie lang ist die {top} von α?")
        steps = [f"{f}(α) = {top} : {bottom}", f"{top} = {bottom} · {f}({alpha}°) = {known_len} · {d(val, 4)}",
                 f"≈ {d(res, 3)} cm"]
    else:
        res = known_len / val
        prompt = (f"In einem rechtwinkligen Dreieck ist α = {alpha}° und die {top} von α {known_len} cm lang. "
                  f"Wie lang ist die {bottom}?")
        steps = [f"{f}(α) = {top} : {bottom}", f"{bottom} = {top} : {f}({alpha}°) = {known_len} : {d(val, 4)}",
                 f"≈ {d(res, 3)} cm"]
    hints = ["Merke: sin = Gegenkathete : Hypotenuse, cos = Ankathete : Hypotenuse, tan = Gegenkathete : Ankathete.",
             f"Hier passt {f}, weil {top} und {bottom} vorkommen. Stelle den Taschenrechner auf Grad (DEG)."]
    return rounded_task(prompt + " Runde auf eine Nachkommastelle.", res, 1, hints, steps,
                        f"ts:{f}:{alpha}:{known_len}:{want_top}", unit="cm")


@generator("trig.winkel", TT, "Winkel berechnen", "Winkel mit sin⁻¹, cos⁻¹, tan⁻¹",
           "Winkel aus zwei Seiten berechnen")
def trig_winkel(rng, level):
    f = rng.choice(["sin", "cos", "tan"])
    top, bottom = FUNCS[f]
    if f == "tan":
        a, b = rng.randint(2, 20), rng.randint(2, 20)
    else:
        b = rng.randint(5, 25)
        a = rng.randint(1, b - 1)
    ang = math.degrees(getattr(math, "a" + f)(a / b))
    places = 0 if level == 1 else 1
    hints = [f"{f}(α) = {top} : {bottom} = {a} : {b}", f"Mit {f}⁻¹ (Taste SHIFT) bekommst du den Winkel. Rechner auf Grad (DEG)."]
    steps = [f"{f}(α) = {a} : {b} ≈ {d(a / b, 4)}", f"α = {f}⁻¹({d(a / b, 4)}) ≈ {d(ang, 3)}°"]
    word = "ganze Grad" if places == 0 else "eine Nachkommastelle"
    return rounded_task(f"In einem rechtwinkligen Dreieck ist die {top} von α {a} cm und die {bottom} {b} cm lang. "
                        f"Wie groß ist α? Runde auf {word}.", ang, places, hints, steps, f"tw:{f}:{a}:{b}", unit="°")


@generator("trig.sach", TT, "Sachaufgaben", "Trigonometrie im Alltag", "Steigung, Höhe, Schatten")
def trig_sach(rng, level):
    kind = rng.choice(["rampe", "baum"])
    if kind == "rampe":
        l, alpha = rng.randint(3, 12), rng.randint(5, 25)
        h = l * math.sin(math.radians(alpha))
        prompt = (f"Eine {l} m lange Rampe steigt mit einem Winkel von {alpha}° an. Wie hoch ist ihr Ende? "
                  "Runde auf zwei Nachkommastellen.")
        steps = [f"Die Rampe ist die Hypotenuse, die Höhe ist die Gegenkathete.", f"h = {l} · sin({alpha}°) ≈ {d(h, 4)} m"]
        return rounded_task(prompt, h, 2, ["Welche Seite ist bekannt, welche gesucht? Dann sin, cos oder tan wählen."],
                            steps, f"tsr:{l}:{alpha}", unit="m")
    s, alpha = rng.randint(5, 30), rng.randint(20, 70)
    h = s * math.tan(math.radians(alpha))
    prompt = (f"Ein Baum wirft einen {s} m langen Schatten. Die Sonnenstrahlen treffen unter einem Winkel von {alpha}° "
              "auf den Boden. Wie hoch ist der Baum? "
              "Runde auf eine Nachkommastelle.")
    steps = ["Der Schatten ist die Ankathete, die Baumhöhe die Gegenkathete.", f"h = {s} · tan({alpha}°) ≈ {d(h, 3)} m"]
    return rounded_task(prompt, h, 1, ["Zeichne ein Dreieck aus Baum, Schatten und Sonnenstrahl."],
                        steps, f"tsb:{s}:{alpha}", unit="m")
