"""Mehr Aufgabentypen für Klasse 7 (und Wiederholung Klasse 5/6).

Zuordnungen (erkennen, Dreisatz mit Zwischenschritt, Alltag, Faktor, Lücken, Graph, Preisvergleich),
rationale Zahlen (Betrag, Klammern, Rechenketten, Temperatur, Kontostand, Zahlengerade, fehlende Zahl,
Höhen), Terme (zwei Variablen, gleichartige Glieder, Minusklammer, Term und Text, Figuren, Wertetabelle,
Produkte), Koordinaten (Mittelpunkt, Verschieben, fehlender Eckpunkt, Flächen), Brüche und
Dezimalzahlen gemischt, Rückwärtsrechnen, Prozent-Grundlagen sowie die neuen Themen Winkel und Daten.

Alle Ergebnisse werden exakt mit ``Fraction`` berechnet; ``expr`` rechnet unabhängig nach.
"""

from __future__ import annotations

from math import gcd

from .algebra import poly_text, term_value
from .build import expr_task, number_task, set_task, with_lines
from .numbers import F, eur, fm, num, paren, person
from .registry import TOPICS, generator

ZU = "zuordnungen"
RA = "rationale"
TT = "terme"
KO = "koordinaten"
BR = "brueche"
GL = "gleichungen"
PR = "prozent"
WI = "winkel"
DA = "daten"

if KO not in TOPICS:  # pragma: no cover - kommt aus gen_klasse7
    TOPICS[KO] = ("Koordinatensystem", "Punkte in allen vier Quadranten, spiegeln, Abstände", 6, 7)
if WI not in TOPICS:
    TOPICS[WI] = ("Winkel", "Winkelarten, Neben- und Scheitelwinkel, Winkel an Parallelen, Winkelsummen", 7, 7)
if DA not in TOPICS:
    TOPICS[DA] = ("Daten auswerten", "Mittelwert, Median, Spannweite und relative Häufigkeit", 6, 7)


# ---------------------------------------------------------------- Hilfen


def q(x) -> str:
    """Zahl als Fraction-Ausdruck für die unabhängige Nachrechnung."""
    x = F(x)
    return f"F({x.numerator},{x.denominator})"


def nz(rng, lo, hi) -> int:
    while True:
        k = rng.randint(lo, hi)
        if k:
            return k


def pl(n, one: str, many: str) -> str:
    """„1 Stunde“, „3 Stunden“, „2,5 Stunden“."""
    return f"{num(n)} {one if F(n) == 1 else many}"


def sg(x) -> str:
    """Anschluss in Rechnungen: „+ 3“ bzw. „− 3“."""
    x = F(x)
    return f"+ {num(x)}" if x >= 0 else f"− {num(-x)}"


DATIV = {"Tage": "Tagen", "Punkte": "Punkten", "Tore": "Toren"}


def choice_text(options: list[str]) -> str:
    return " ".join(f"({i}) {o}" for i, o in enumerate(options, 1))


# ================================================================ Zuordnungen


_ERKENNEN_SAETZE = [
    ("Anzahl gekaufter Brötchen → Preis", 1),
    ("gefahrene Zeit bei gleichbleibender Geschwindigkeit → zurückgelegte Strecke", 1),
    ("Anzahl der Runden auf dem Sportplatz → gelaufene Strecke", 1),
    ("getankte Liter Benzin → Preis", 1),
    ("Anzahl der Kuchenstücke (gleich groß) → Gewicht aller Stücke", 1),
    ("Anzahl gleich starker Pumpen → Zeit, bis ein Becken voll ist", 2),
    ("Geschwindigkeit → Fahrzeit für dieselbe Strecke", 2),
    ("Anzahl der Kinder, die eine Pizza gerecht teilen → Anteil für jedes Kind", 2),
    ("Anzahl der Personen, die sich einen Gewinn teilen → Betrag für jede Person", 2),
    ("Breite eines Rechtecks → Länge bei gleichem Flächeninhalt", 2),
    ("Alter eines Kindes → Körpergröße", 3),
    ("gefahrene Kilometer mit dem Taxi (mit Grundgebühr) → Fahrpreis", 3),
    ("Uhrzeit → Temperatur draußen", 3),
    ("Schuhgröße → Körpergröße", 3),
    ("Anzahl der Monate → Handykosten mit Grundgebühr und einmaligem Anschlusspreis", 3),
]
_ARTEN = ["proportional", "antiproportional", "weder proportional noch antiproportional"]


@generator("zuord.erkennen", ZU, "Zuordnung erkennen", "Proportional, antiproportional oder keins?",
           "Quotienten- und Produktgleichheit prüfen")
def zuord_erkennen(rng, level):
    ask = f" Gib 1, 2 oder 3 ein: {choice_text(_ARTEN)}."
    hints = ["Proportional: Alle Quotienten y : x sind gleich (doppelt so viel x – doppelt so viel y).",
             "Antiproportional: Alle Produkte x · y sind gleich (doppelt so viel x – halb so viel y).",
             "„Je mehr, desto mehr“ allein reicht nicht: Es muss genau das Doppelte, Dreifache … sein."]
    if level == 3 and rng.random() < .5:
        text, kind = rng.choice(_ERKENNEN_SAETZE)
        why = {1: "Doppelt so viel auf der linken Seite ergibt doppelt so viel auf der rechten Seite.",
               2: "Doppelt so viel auf der linken Seite ergibt nur halb so viel auf der rechten Seite.",
               3: "Es gibt keinen festen Faktor: Weder Quotient noch Produkt bleiben gleich."}[kind]
        steps = [why, f"Die Zuordnung ist {_ARTEN[kind - 1]}: Antwort {kind}."]
        return number_task(f"Wie ist diese Zuordnung? {text}." + ask, kind, hints, steps,
                           f"zer:s:{text}", form="integer")
    kinds = [1, 2] if level == 1 else [1, 2, 3]
    kind = rng.choice(kinds)
    n = 3 if level == 1 else 4
    if kind == 1:
        k = F(rng.randint(2, 9)) if level < 3 else F(rng.randint(3, 40), rng.choice([2, 4, 5, 10]))
        xs = sorted(rng.sample(range(1, 11), n))
        ys = [k * x for x in xs]
    elif kind == 2:
        tot = rng.choice([24, 36, 48, 60, 72, 120] if level < 3 else [60, 72, 90, 120, 144, 180, 240])
        ds = [d for d in range(1, 31) if tot % d == 0 and d < tot]
        xs = sorted(rng.sample(ds, n))
        ys = [F(tot, x) for x in xs]
    else:
        k, b = rng.randint(2, 6), rng.randint(1, 9) * rng.choice([1, 1, -1])
        xs = sorted(rng.sample(range(1, 11), n))
        ys = [F(k * x + b) for x in xs]
        if any(y <= 0 for y in ys):
            ys = [F(k * x + abs(b)) for x in xs]
    tab = f"x: {'; '.join(num(x) for x in xs)} → y: {'; '.join(num(y) for y in ys)}"
    quot = "; ".join(num(y / x) if (y / x).denominator in (1, 2, 4, 5, 10, 20, 25, 50, 100) else fm(y / x)
                     for x, y in zip(xs, ys))
    prod = "; ".join(num(x * y) for x, y in zip(xs, ys))
    concl = {1: "Alle Quotienten sind gleich, also proportional",
             2: "Alle Produkte sind gleich, also antiproportional",
             3: "Weder die Quotienten noch die Produkte sind alle gleich, also weder noch"}[kind]
    steps = [f"Quotienten y : x: {quot}", f"Produkte x · y: {prod}", f"{concl}: Antwort {kind}."]
    return number_task(f"Wie ist diese Zuordnung? {tab}." + ask, kind, hints, steps,
                       f"zer:t:{xs}:{ys}", form="integer")


# (Ware, Einheit Einzahl, Einheit Mehrzahl, Teiler-Name)
_DREISATZ_PROP = [
    ("Äpfel", "kg", "kg"), ("Stoff", "m", "m"), ("Kabel", "m", "m"), ("Saft", "Flasche", "Flaschen"),
    ("Joghurt", "Becher", "Becher"), ("Farbe", "Eimer", "Eimer"), ("Kartoffeln", "kg", "kg"),
]
# realistischer Preis je Einheit in halben Euro (von, bis)
_PREIS = {"Äpfel": (3, 7), "Stoff": (8, 24), "Kabel": (2, 6), "Saft": (2, 5), "Joghurt": (1, 2), "Farbe": (30, 60),
          "Kartoffeln": (2, 4)}
_DREISATZ_ANTI = [
    # (Text mit {a} {x} {b}, Wesen Mehrzahl, Einheit Einzahl, Einheit Mehrzahl)
    ("{a} Personen streichen einen Zaun in {x}. Wie lange brauchen {b} Personen, wenn alle gleich schnell arbeiten?",
     "Personen", "Stunde", "Stunden"),
    ("{a} gleich starke Pumpen leeren einen Teich in {x}. Wie lange brauchen {b} solche Pumpen?",
     "Pumpen", "Stunde", "Stunden"),
    ("Ein Futtervorrat reicht für {a} Pferde {x}. Wie lange reicht er für {b} Pferde?", "Pferde", "Tag", "Tage"),
    ("{a} Bagger brauchen {x}, um eine Baugrube auszuheben. Wie lange brauchen {b} gleiche Bagger?",
     "Bagger", "Tag", "Tage"),
]


def _menge(n, good):
    name, one, many = good
    return f"{pl(n, one, many)} {name}"


@generator("zuord.zweischritt", ZU, "Dreisatz mit Zwischenschritt", "Dreisatz in zwei Schritten",
           "Über einen geschickten Zwischenwert rechnen, auch zusammengesetzter Dreisatz")
def zuord_zweischritt(rng, level):
    if level == 1:
        good = rng.choice(_DREISATZ_PROP)
        g = rng.randint(2, 6)
        m, n = rng.sample([2, 3, 4, 5, 7], 2)
        a, b = g * m, g * n
        unit_price = F(rng.randint(*_PREIS[good[0]]), 2)
        pa, pg, pb = unit_price * a, unit_price * g, unit_price * b
        hints = [f"Rechne nicht über 1, sondern über {_menge(g, good)}: Das passt in beide Mengen.",
                 f"Teile beide Seiten durch {m} und multipliziere dann mit {n}."]
        steps = [f"{_menge(a, good)} kosten {eur(pa)} €.",
                 f": {m} → {_menge(g, good)} kosten {eur(pa)} € : {m} = {eur(pg)} €.",
                 f"· {n} → {_menge(b, good)} kosten {eur(pg)} € · {n} = {eur(pb)} €."]
        return number_task(f"{_menge(a, good)} kosten {eur(pa)} €. Wie viel kosten {_menge(b, good)}? "
                           "Gib den Preis in € an.", pb, hints, steps, f"zz:p:{good[0]}:{unit_price}:{a}:{b}",
                           expr=f"{q(pa)}/{a}*{b}", unit="€")
    if level == 2:
        text, who, one, many = rng.choice(_DREISATZ_ANTI)
        g = rng.randint(2, 4)
        m, n = rng.sample([2, 3, 4, 5], 2)
        a, b = g * m, g * n
        x = n * rng.randint(1, 4)
        total = x * m  # Zeit für g Personen
        res = F(total, n)
        hints = ["Antiproportional: halb so viele brauchen doppelt so lange.",
                 f"Rechne über {g} {who}: Das passt zu beiden Anzahlen."]
        steps = [f"{a} {who} brauchen {pl(x, one, many)}.",
                 f": {m} → {g} {who} brauchen {m}-mal so lange: {x} · {m} = {pl(total, one, many)}.",
                 f"· {n} → {b} {who} brauchen nur den {n}. Teil: {total} : {n} = {pl(res, one, many)}."]
        prompt = text.format(a=a, b=b, x=pl(x, one, many)) + f" Gib die Zeit in {DATIV.get(many, many)} an."
        return number_task(prompt, res, hints, steps, f"zz:a:{who}:{a}:{x}:{b}",
                           expr=f"F({a}*{x},{b})", unit=many)
    # Stufe 3: zusammengesetzter Dreisatz
    if rng.random() < .5:
        m1, h1 = rng.randint(2, 6), rng.randint(2, 8)
        rate = rng.randint(3, 15)  # Teile pro Maschine und Stunde
        m2, h2 = rng.randint(2, 9), rng.randint(2, 10)
        while (m2, h2) == (m1, h1):
            m2 = rng.randint(2, 9)
        p1, p2 = rate * m1 * h1, rate * m2 * h2
        hints = ["Ändere immer nur eine Größe: erst die Anzahl der Maschinen, dann die Stunden.",
                 "Mehr Maschinen und mehr Stunden ergeben jeweils mehr Teile (beides proportional)."]
        steps = [f"{m1} Maschinen in {pl(h1, 'Stunde', 'Stunden')}: {p1} Teile",
                 f"1 Maschine in {pl(h1, 'Stunde', 'Stunden')}: {p1} : {m1} = {p1 // m1} Teile",
                 f"1 Maschine in 1 Stunde: {p1 // m1} : {h1} = {rate} Teile",
                 f"{m2} Maschinen in {pl(h2, 'Stunde', 'Stunden')}: {rate} · {m2} · {h2} = {p2} Teile"]
        return number_task(f"{m1} gleiche Maschinen stellen in {pl(h1, 'Stunde', 'Stunden')} {p1} Teile her. "
                           f"Wie viele Teile stellen {m2} solche Maschinen in {pl(h2, 'Stunde', 'Stunden')} her?",
                           p2, hints, steps, f"zz:m:{m1}:{h1}:{rate}:{m2}:{h2}",
                           expr=f"F({p1},{m1}*{h1})*{m2}*{h2}", unit="Teile")
    # Zaun: Arbeiter (antiproportional) und Länge (proportional)
    while True:
        w1, w2 = rng.sample([2, 3, 4, 5, 6, 8], 2)
        l1 = rng.choice([40, 60, 80, 90, 120])
        l2 = rng.choice([40, 60, 80, 90, 120, 150, 180])
        d1 = rng.randint(2, 9)
        d2 = F(d1 * w1 * l2, w2 * l1)
        if d2.denominator == 1 and l2 != l1 and 1 < d2 <= 30 and (d1 * l2) % l1 == 0:
            break
    hints = ["Ändere immer nur eine Größe: erst die Länge, dann die Anzahl der Arbeiter.",
             "Mehr Meter dauern länger (proportional), mehr Arbeiter sind schneller (antiproportional)."]
    steps = [f"{w1} Arbeiter für {l1} m: {pl(d1, 'Tag', 'Tage')}",
             f"{w1} Arbeiter für {l2} m: {d1} · {l2} : {l1} = {pl(F(d1 * l2, l1), 'Tag', 'Tage')}",
             f"1 Arbeiter für {l2} m: {num(F(d1 * l2, l1))} · {w1} = {pl(F(d1 * l2 * w1, l1), 'Tag', 'Tage')}",
             f"{w2} Arbeiter für {l2} m: {num(F(d1 * l2 * w1, l1))} : {w2} = {pl(d2, 'Tag', 'Tage')}"]
    return number_task(f"{w1} Arbeiter bauen {l1} m Zaun in {pl(d1, 'Tag', 'Tagen')}. Wie viele Tage brauchen {w2} Arbeiter "
                       f"für {l2} m Zaun, wenn alle gleich schnell arbeiten?", d2, hints, steps,
                       f"zz:z:{w1}:{l1}:{d1}:{w2}:{l2}", expr=f"F({d1},1)*{l2}/{l1}*{w1}/{w2}", unit="Tage")


# Alltag: (Vorlage, Grundgröße Einzahl, Mehrzahl, Zielgröße Einheit, Wert pro Grundeinheit als (min, max, Nenner))
_ALLTAG = [
    ("rezept", "Für {a} braucht man {va} Mehl. Wie viel Gramm Mehl braucht man für {b}?",
     ("Person", "Personen"), "g", (40, 120, 1)),
    ("rezept2", "Für {a} braucht man {va} Milch. Wie viele Milliliter Milch braucht man für {b}?",
     ("Person", "Personen"), "ml", (50, 150, 1)),
    ("lohn", "{who} bekommt für {a} Babysitten {va} €. Wie viel Euro bekommt {pr} für {b}?",
     ("Stunde", "Stunden"), "€", (8, 14, 1)),
    ("drucker", "Ein Drucker druckt in {a} {va} Seiten. Wie viele Seiten druckt er in {b}?",
     ("Minute", "Minuten"), "Seiten", (8, 30, 1)),
    ("hahn", "Ein tropfender Wasserhahn verliert in {a} {va} Liter Wasser. Wie viele Liter verliert er in {b}?",
     ("Stunde", "Stunden"), "Liter", (1, 9, 10)),
    ("rad", "{who} fährt mit dem Rad gleichmäßig schnell und schafft in {a} {va} km. Wie viele Kilometer schafft "
     "{pr} in {b}?", ("Stunde", "Stunden"), "km", (12, 20, 1)),
    ("auto", "Ein Auto verbraucht auf {a} {va} Liter Benzin. Wie viele Liter verbraucht es auf {b}?",
     ("km", "km"), "Liter", (5, 8, 100)),
    ("zug", "Ein Güterzug fährt gleichmäßig schnell und legt in {a} {va} km zurück. Wie viele Kilometer schafft er "
     "in {b}?", ("Minute", "Minuten"), "km", (1, 2, 1)),
]


@generator("zuord.alltag", ZU, "Rezepte und Alltag", "Dreisatz im Alltag",
           "Rezepte, Verbrauch, Lohn und Strecken umrechnen")
def zuord_alltag(rng, level):
    kind, text, (one, many), unit, (lo, hi, den) = rng.choice(_ALLTAG)
    rate = F(rng.randint(lo, hi), den)
    if kind == "auto":
        a = 100
        b = rng.choice([50, 150, 200, 250, 300, 400, 450] if level < 3 else [120, 180, 240, 350, 420, 560, 640])
        rate = F(rng.randint(45, 85), 10) / 100
    elif level == 1:
        a = rng.randint(2, 5)
        b = a * rng.randint(2, 4)
    elif level == 2:
        a, b = rng.sample(range(2, 11), 2)
    else:
        a, b = rng.sample(range(3, 16), 2)
        if kind in ("rezept", "rezept2", "lohn", "drucker"):
            rate = rate + F(rng.choice([1, 2, 3]), 2) if kind == "lohn" else rate
    if kind in ("rezept", "rezept2") and level > 1:
        rate = F(rng.randint(lo // 5, hi // 5) * 5)
    va, vb = rate * a, rate * b
    if kind == "auto":
        va_t = num(va)
        a_t, b_t = f"{a} km", f"{b} km"
    else:
        va_t = (f"{num(va)} g" if unit == "g" else f"{num(va)} ml" if unit == "ml" else
                eur(va) if unit == "€" else num(va))
        a_t, b_t = pl(a, one, many), pl(b, one, many)
    who, pr = person(rng)
    prompt = text.format(a=a_t, b=b_t, va=va_t, who=who, pr=pr)
    prompt = prompt[0].upper() + prompt[1:]
    show = eur if unit == "€" else num
    per1 = "100 km" if kind == "auto" else pl(1, one, many)
    hints = ["Die Zuordnung ist proportional: doppelt so viel, doppelt so viel.",
             f"Rechne zuerst aus, wie viel es für {per1} ist."]
    if kind == "auto":
        steps = [f"Auf 1 km: {num(va)} : 100 = {num(rate)} Liter",
                 f"Auf {b} km: {num(rate)} · {b} = {num(vb)} Liter"]
    else:
        u = f" {unit}"
        steps = [f"Für {per1}: {show(va)} : {a} = {show(rate)}{u}",
                 f"Für {b_t}: {show(rate)} · {b} = {show(vb)}{u}"]
    return number_task(prompt, vb, hints, steps, f"zl:{kind}:{rate}:{a}:{b}",
                       expr=f"{q(va)}/{a}*{b}", unit=unit)


@generator("zuord.faktor", ZU, "Proportionalitätsfaktor", "Faktor und Produkt bestimmen",
           "Quotientengleichheit und Produktgleichheit nutzen")
def zuord_faktor(rng, level):
    if level == 3 and rng.random() < .6:
        k = F(rng.choice([24, 36, 48, 60, 72, 90, 120]) * rng.choice([1, 1, F(1, 2), F(1, 10)]))
        x = F(rng.choice([2, 3, 4, 5, 6, 8]))
        y = k / x
        hints = ["Bei antiproportionalen Zuordnungen ist das Produkt x · y für alle Wertepaare gleich.",
                 "Multipliziere die beiden Werte eines Paares."]
        steps = [f"Produkt: x · y = {num(x)} · {num(y) if (y * 1000).denominator == 1 else fm(y)}",
                 f"x · y = {num(k)}"]
        return number_task(f"Eine Zuordnung ist antiproportional. Zu x = {num(x)} gehört y = "
                           f"{num(y) if (y * 1000).denominator == 1 else fm(y)}. Welchen Wert hat das Produkt x · y "
                           "für alle Wertepaare?", k, hints, steps, f"zf:a:{x}:{y}", expr=f"{q(x)}*{q(y)}")
    if level == 1:
        k = F(rng.randint(2, 12))
    elif level == 2:
        k = F(rng.randint(3, 49), rng.choice([2, 4, 5, 10]))
        while k.denominator == 1:
            k = F(rng.randint(3, 49), 10)
    else:
        k = F(rng.randint(11, 99), rng.choice([4, 20, 100]))
        while k.denominator == 1:
            k = F(rng.randint(11, 99), 100)
    x = F(rng.randint(2, 12))
    y = k * x
    hints = ["Bei proportionalen Zuordnungen ist der Quotient y : x für alle Wertepaare gleich.",
             "Dieser Quotient heißt Proportionalitätsfaktor k. Es gilt y = k · x."]
    steps = [f"k = y : x = {num(y)} : {num(x)}", f"k = {num(k)}"]
    t = number_task(f"Eine Zuordnung ist proportional. Zu x = {num(x)} gehört y = {num(y)}. "
                    "Bestimme den Proportionalitätsfaktor k mit y = k · x.", k, hints, steps,
                    f"zf:p:{x}:{y}", expr=f"{q(y)}/{q(x)}")
    return t


@generator("zuord.luecken", ZU, "Wertetabelle mit Lücken", "Mehrere Lücken in einer Wertetabelle",
           "Proportionale oder antiproportionale Tabellen vervollständigen")
def zuord_luecken(rng, level):
    anti = level > 1 and rng.random() < .5
    nmiss = 2 if level < 3 else 3
    if anti:
        tot = rng.choice([36, 48, 60, 72, 120, 144, 180, 240])
        ds = [d for d in range(1, 41) if tot % d == 0 and d < tot]
        xs = sorted(rng.sample(ds, nmiss + 1))
        ys = [F(tot, x) for x in xs]
    else:
        k = F(rng.randint(2, 9)) if level == 1 else F(rng.randint(3, 39), rng.choice([2, 4, 5]))
        xs = sorted(rng.sample(range(1, 13 if level < 3 else 21), nmiss + 1))
        ys = [k * x for x in xs]
    known = rng.randrange(nmiss + 1)
    rule = "antiproportional" if anti else "proportional"
    cells = "; ".join(f"x = {num(x)} → y = {num(y) if i == known else '?'}" for i, (x, y) in enumerate(zip(xs, ys)))
    miss = [y for i, y in enumerate(ys) if i != known]
    x0, y0 = xs[known], ys[known]
    if anti:
        c = x0 * y0
        hints = ["Antiproportional: Das Produkt x · y ist immer gleich.",
                 f"Rechne zuerst das Produkt {num(x0)} · {num(y0)} aus."]
        steps = [f"x · y = {num(x0)} · {num(y0)} = {num(c)}"] + \
                [f"x = {num(x)}: y = {num(c)} : {num(x)} = {num(y)}" for i, (x, y) in enumerate(zip(xs, ys)) if i != known]
    else:
        k = y0 / x0
        hints = ["Proportional: Der Quotient y : x ist immer gleich.",
                 f"Rechne zuerst aus, welcher y-Wert zu x = 1 gehört: {num(y0)} : {num(x0)}."]
        steps = [f"k = y : x = {num(y0)} : {num(x0)} = {num(k)}"] + \
                [f"x = {num(x)}: y = {num(k)} · {num(x)} = {num(y)}" for i, (x, y) in enumerate(zip(xs, ys)) if i != known]
    t = set_task(f"Die Zuordnung ist {rule}. Ergänze die fehlenden y-Werte: {cells}. "
                 "Gib sie von links nach rechts an und trenne sie mit einem Strichpunkt (;).", miss, hints, steps,
                 f"zlu:{rule}:{xs}:{ys[0]}:{known}", ordered=True, solution="; ".join(num(y) for y in miss))
    t.reveal = 1
    return t


@generator("zuord.graph", ZU, "Graph einer Zuordnung", "Punkte auf dem Graphen einer Zuordnung",
           "Fehlende Koordinate eines Punktes auf dem Graphen bestimmen")
def zuord_graph(rng, level):
    anti = level == 3 and rng.random() < .5
    if anti:
        tot = rng.choice([12, 18, 24, 36, 48])
        ds = [d for d in range(1, 13) if tot % d == 0]
        x1, x2 = rng.sample(ds, 2)
        y1, y2 = F(tot, x1), F(tot, x2)
        hints = ["Der Graph einer antiproportionalen Zuordnung ist eine gebogene Kurve (Hyperbel). Dort ist x · y "
                 "immer gleich.", f"Rechne {num(x1)} · {num(y1)} aus."]
        steps = [f"x · y = {num(x1)} · {num(y1)} = {tot}", f"y = {tot} : {num(x2)} = {num(y2)}"]
        prompt = (f"Der Graph einer antiproportionalen Zuordnung geht durch den Punkt P({num(x1)} | {num(y1)}). "
                  f"Welchen y-Wert hat der Punkt Q auf dem Graphen mit x = {num(x2)}?")
        sig = f"zg:a:{x1}:{tot}:{x2}"
        exp = f"{q(x1)}*{q(y1)}/{x2}"
    else:
        k = F(rng.randint(2, 4)) if level == 1 else F(rng.choice([1, 3, 5, 7, 9]), 2)
        x1 = rng.randint(1, 4) if level == 1 else rng.choice([2, 4, 6])
        x2 = rng.choice([x for x in range(1, 11) if x != x1])
        y1, y2 = k * x1, k * x2
        hints = ["Der Graph einer proportionalen Zuordnung ist eine Gerade durch den Ursprung O(0 | 0).",
                 f"Bestimme zuerst, um wie viel y steigt, wenn x um 1 größer wird: {num(y1)} : {x1}."]
        steps = [f"k = {num(y1)} : {x1} = {num(k)}", f"y = {num(k)} · {x2} = {num(y2)}"]
        prompt = (f"Der Graph einer proportionalen Zuordnung ist eine Gerade durch den Ursprung und durch "
                  f"P({x1} | {num(y1)}). Welchen y-Wert hat der Punkt Q auf dieser Geraden mit x = {x2}?")
        sig = f"zg:p:{x1}:{y1}:{x2}"
        exp = f"{q(y1)}/{x1}*{x2}"
    vis = None
    if y1.denominator == 1 and 0 < y1 <= 12 and x1 <= 12:
        vis = {"kind": "coord", "min": -1, "max": 12, "points": [{"x": int(x1), "y": int(y1), "label": "P"}]}
    return number_task(prompt, y2, hints, steps, sig, expr=exp, visual=vis)


_PACKUNGEN = [("Müsli", "g", 100), ("Saft", "ml", 100), ("Waschmittel", "g", 100), ("Reis", "g", 100),
              ("Mineralwasser", "ml", 100), ("Nudeln", "g", 100)]


@generator("zuord.preisvergleich", ZU, "Preisvergleich", "Welche Packung ist günstiger?",
           "Preise über den Grundpreis vergleichen")
def zuord_preisvergleich(rng, level):
    ware, u, base = rng.choice(_PACKUNGEN)
    while True:
        p1, p2 = rng.sample(range(12, 60, 2), 2)  # Cent je 100 g bzw. 100 ml
        s1, s2 = rng.sample([250, 400, 500, 750, 1000, 1500] if level > 1 else [200, 500, 1000], 2)
        c1, c2 = F(p1 * s1, 100 * 100), F(p2 * s2, 100 * 100)
        if (c1 * 100).denominator == 1 and (c2 * 100).denominator == 1 and abs(p1 - p2) >= 4:
            break
    cheap = 1 if p1 < p2 else 2
    pb = F(min(p1, p2), 100)
    hints = [f"Rechne für beide Packungen aus, was {base} {u} kosten (Grundpreis).",
             f"Eine Packung mit {s1} {u} enthält {num(F(s1, base))}-mal {base} {u}."]
    steps = [f"Packung 1: {eur(c1)} € : {num(F(s1, base))} = {eur(F(p1, 100))} € für {base} {u}",
             f"Packung 2: {eur(c2)} € : {num(F(s2, base))} = {eur(F(p2, 100))} € für {base} {u}"]
    intro = (f"{ware} gibt es in zwei Packungen. Packung 1: {s1} {u} für {eur(c1)} €. "
             f"Packung 2: {s2} {u} für {eur(c2)} €.")
    if level == 1:
        steps.append(f"Packung {cheap} ist günstiger.")
        return number_task(intro + " Welche Packung ist im Verhältnis günstiger? Gib 1 oder 2 ein.", cheap, hints,
                           steps, f"zpv:{ware}:{p1}:{s1}:{p2}:{s2}", form="integer")
    steps.append(f"Packung {cheap} ist günstiger: {eur(pb)} € für {base} {u}.")
    t = number_task(intro + f" Wie viel kosten {base} {u} bei der günstigeren Packung? Gib den Preis in € an.",
                    pb, hints, steps, f"zpv:{ware}:{p1}:{s1}:{p2}:{s2}",
                    expr=f"{q(c1 if cheap == 1 else c2)}/{s1 if cheap == 1 else s2}*{base}", unit="€")
    t.reveal = 2
    return t


# ================================================================ Rationale Zahlen


def _rz(rng, level, hi=None):
    """Zahl ≠ 0: Stufe 1 ganz, Stufe 2 ganz (größer), Stufe 3 Dezimalzahl mit einer Stelle."""
    if level == 1:
        return F(nz(rng, -(hi or 12), hi or 12))
    if level == 2:
        return F(nz(rng, -(hi or 30), hi or 30))
    return F(nz(rng, -(hi or 15) * 10, (hi or 15) * 10), 10)


@generator("rat.betrag", RA, "Betrag und Gegenzahl", "Betrag und Gegenzahl",
           "Abstand von 0 und Spiegelung an der 0")
def rat_betrag(rng, level):
    hints = ["Der Betrag ist der Abstand einer Zahl von 0. Er ist nie negativ: |−5| = 5 und |5| = 5.",
             "Die Gegenzahl liegt auf der anderen Seite der 0, gleich weit entfernt: Die Gegenzahl von −5 ist 5."]
    kinds = ["betrag", "gegen"] if level == 1 else ["betrag", "gegen", "summe", "differenz"] if level == 2 \
        else ["summe", "differenz", "minusbetrag", "welche", "gegen"]
    kind = rng.choice(kinds)
    if level == 3 and kind == "gegen":
        a = F(nz(rng, -11, 11), rng.choice([2, 3, 4, 5]))
        a_t = fm(a)
    else:
        a = _rz(rng, level)
        a_t = num(a)
    if kind == "betrag":
        res = abs(a)
        steps = [f"{a_t} ist {pl(abs(a), 'Einheit', 'Einheiten')} von 0 entfernt.", f"|{a_t}| = {num(res)}"]
        return number_task(f"Gib den Betrag an: |{a_t}|", res, hints, steps, f"rb:b:{a}", expr=q(abs(a)))
    if kind == "gegen":
        res = -a
        steps = [f"Spiegle {a_t} an der 0: Das Vorzeichen wechselt.", f"Die Gegenzahl von {a_t} ist {fm(res)}."]
        return number_task(f"Gib die Gegenzahl von {a_t} an.", res, hints, steps, f"rb:g:{a}", expr=f"-{q(a)}")
    if kind == "welche":
        b = abs(_rz(rng, 2))
        steps = [f"Zwei Zahlen sind {pl(b, 'Einheit', 'Einheiten')} von 0 entfernt: eine links, eine rechts.",
                 f"Lösungen: −{num(b)} und {num(b)}"]
        return set_task(f"Welche Zahlen haben den Betrag {num(b)}? Gib beide an und trenne sie mit einem Strichpunkt (;).", [-b, b],
                        hints, steps, f"rb:w:{b}", solution=f"−{num(b)}; {num(b)}")
    b = _rz(rng, level)
    if kind == "summe":
        res = abs(a) + abs(b)
        p = f"|{num(a)}| + |{num(b)}|"
        steps = [f"|{num(a)}| = {num(abs(a))} und |{num(b)}| = {num(abs(b))}", f"{num(abs(a))} + {num(abs(b))} = {num(res)}"]
        e = f"{q(abs(a))}+{q(abs(b))}"
    elif kind == "differenz":
        res = abs(a) - abs(b)
        p = f"|{num(a)}| − |{num(b)}|"
        steps = [f"|{num(a)}| = {num(abs(a))} und |{num(b)}| = {num(abs(b))}", f"{num(abs(a))} − {num(abs(b))} = {num(res)}"]
        e = f"{q(abs(a))}-{q(abs(b))}"
    else:
        res = -abs(a) + abs(b)
        p = f"−|{num(a)}| + |{num(b)}|"
        steps = [f"|{num(a)}| = {num(abs(a))}, davor steht ein Minus: −{num(abs(a))}",
                 f"−{num(abs(a))} + {num(abs(b))} = {num(res)}"]
        e = f"-{q(abs(a))}+{q(abs(b))}"
    return number_task(f"Berechne {p}", res, hints, steps, f"rb:{kind}:{a}:{b}", expr=e)


def _signed(x, plus_sign=True) -> str:
    """Zahl mit Vorzeichen in Klammern: (+3), (−7)."""
    x = F(x)
    return f"(+{num(x)})" if x > 0 and plus_sign else f"({num(x)})"


@generator("rat.klammern", RA, "Klammern und Vorzeichen", "Vorzeichen und Rechenzeichen zusammenfassen",
           "Plus und Minus vor Klammern mit Vorzeichen auflösen")
def rat_klammern(rng, level):
    n = 2 if level == 1 else rng.choice([3, 4])
    if level == 3:
        n = 4
    vals = [_rz(rng, min(level, 2), 15) if level < 3 else _rz(rng, 3, 9) for _ in range(n)]
    ops = [rng.choice(["+", "−"]) for _ in range(n - 1)]
    first = num(vals[0]) if vals[0] > 0 else _signed(vals[0])
    prompt = first + "".join(f" {o} {_signed(v)}" for o, v in zip(ops, vals[1:]))
    total = vals[0]
    short = num(vals[0])
    for o, v in zip(ops, vals[1:]):
        eff = v if o == "+" else -v
        total += eff
        short += f" {sg(eff)}"
    hints = ["Gleiche Zeichen hintereinander ergeben plus: + (+3) = + 3 und − (−3) = + 3.",
             "Verschiedene Zeichen ergeben minus: + (−3) = − 3 und − (+3) = − 3."]
    steps = [f"Ohne Klammern: {short}", f"Von links nach rechts gerechnet: {num(total)}"]
    return number_task(f"Schreibe ohne Klammern und berechne: {prompt}", total, hints, steps,
                       f"rk:{vals}:{ops}", expr="+".join(f"({'-' if o == '−' else ''}{q(v)})"
                                                         for o, v in zip(["+"] + ops, vals)))


@generator("rat.kette", RA, "Rechenketten", "Rechenketten mit Vorzeichen",
           "Schritt für Schritt von einer Startzahl aus rechnen")
def rat_kette(rng, level):
    hi = {1: 12, 2: 20, 3: 15}[level]
    x = F(nz(rng, -hi, hi))
    if level == 3:
        x = F(nz(rng, -90, 90), 10)
    start = x
    nops = 3 if level == 1 else 4
    words, steps, ex = [], [], q(x)
    for i in range(nops):
        kinds = ["add", "sub"] if level == 1 else ["add", "sub", "mul", "div"]
        if i == 0 and level > 1:
            kinds = ["add", "sub"]
        k = rng.choice(kinds)
        if k == "div" and (x == 0 or not any((x / d).denominator == 1 or level == 3 and (x / d * 10).denominator == 1
                                             for d in (-5, -4, -3, -2, 2, 3, 4, 5))):
            k = "mul"
        if k == "mul" and abs(x) > 40:
            k = "sub" if x > 0 else "add"
        if k in ("add", "sub"):
            v = F(nz(rng, -hi, hi)) if level < 3 else F(nz(rng, -60, 60), 10)
            new = x + v if k == "add" else x - v
            words.append(f"{'addiere' if k == 'add' else 'subtrahiere'} {num(v)}")
            steps.append(f"{num(x)} {'+' if k == 'add' else '−'} {paren(v)} = {num(new)}")
            ex = f"({ex}){'+' if k == 'add' else '-'}{q(v)}"
        elif k == "mul":
            v = F(rng.choice([-4, -3, -2, 2, 3, 4]) if level < 3 else rng.choice([-3, -2, 2, 3]))
            new = x * v
            words.append(f"multipliziere mit {num(v)}")
            steps.append(f"{num(x)} · {paren(v)} = {num(new)}")
            ex = f"({ex})*{q(v)}"
        else:
            ds = [d for d in (-5, -4, -3, -2, 2, 3, 4, 5)
                  if (x / d).denominator == 1 or level == 3 and (x / d * 10).denominator == 1]
            v = F(rng.choice(ds))
            new = x / v
            words.append(f"dividiere durch {num(v)}")
            steps.append(f"{num(x)} : {paren(v)} = {num(new)}")
            ex = f"({ex})/{q(v)}"
        x = new
    hints = ["Rechne Schritt für Schritt und schreibe jedes Zwischenergebnis auf.",
             "Minus mal minus ergibt plus. Subtrahieren einer negativen Zahl heißt addieren."]
    chain = ", ".join(words[:-1]) + f" und dann {words[-1]}"
    prompt = f"Starte bei {num(start)}. {chain[0].upper()}{chain[1:]}. Welche Zahl erhältst du?"
    return number_task(prompt, x, hints, steps, f"rkt:{start}:{'|'.join(words)}", expr=ex)


_ORTE = ["in Oberhof", "in Erfurt", "in Moskau", "in Oslo", "in Helsinki", "auf der Zugspitze", "in Jena",
         "auf dem Brocken"]


@generator("rat.temperatur", RA, "Temperaturen", "Temperaturen und Temperaturunterschiede",
           "Sachaufgaben mit Temperaturen unter null")
def rat_temperatur(rng, level):
    ort = rng.choice(_ORTE)
    kind = rng.choice(["waermer", "kaelter", "steigt", "faellt"] if level < 3 else
                      ["waermer", "kaelter", "faellt", "mittel", "start"])
    hints = ["Stell dir ein Thermometer vor: Wärmer heißt nach oben, kälter heißt nach unten.",
             "Liegt eine Temperatur unter und eine über 0 °C, rechnest du bis 0 und dann weiter."]

    def temp(lo, hi):
        return F(rng.randint(lo, hi)) if level < 3 else F(rng.randint(lo * 10, hi * 10), 10)

    if kind in ("waermer", "kaelter"):
        lo = temp(-15, -1)
        hi = temp(-3, 14 if level == 1 else 20)
        while hi <= lo:
            hi = temp(-3, 14)
        res = hi - lo
        if kind == "waermer":
            prompt = (f"Morgens um 7 Uhr sind es {ort} {num(lo)} °C, mittags {num(hi)} °C. Um wie viel Grad ist "
                      "es wärmer geworden?")
        else:
            prompt = (f"Mittags sind es {ort} {num(hi)} °C, nachts {num(lo)} °C. Um wie viel Grad ist es kälter "
                      "geworden?")
        steps = ["Unterschied = höhere Temperatur − tiefere Temperatur",
                 f"{num(hi)} − {paren(lo)} = {num(res)} Grad"]
        return number_task(prompt, res, hints, steps, f"rt:{kind}:{lo}:{hi}", expr=f"{q(hi)}-{q(lo)}",
                           unit="Grad")
    if kind == "steigt":
        a, d = temp(-15, -1), temp(3, 18)
        res = a + d
        prompt = (f"Morgens sind es {ort} {num(a)} °C. Bis zum Mittag steigt die Temperatur um {num(d)} Grad. "
                  "Wie viel Grad Celsius sind es mittags?")
        steps = [f"Steigen heißt addieren: {num(a)} + {num(d)}", f"{num(a)} + {num(d)} = {num(res)} °C"]
        return number_task(prompt, res, hints, steps, f"rt:s:{a}:{d}", expr=f"{q(a)}+{q(d)}", unit="°C")
    if kind == "faellt":
        start = temp(1, 9)
        d = start + temp(2, 12)
        res = start - d
        prompt = (f"Am Abend sind es {ort} {num(start)} °C. In der Nacht fällt die Temperatur um {num(d)} Grad. "
                  "Wie viel Grad Celsius sind es dann?")
        steps = [f"Fallen heißt subtrahieren: {num(start)} − {num(d)}", f"{num(start)} − {num(d)} = {num(res)} °C"]
        return number_task(prompt, res, hints, steps, f"rt:f:{start}:{d}", expr=f"{q(start)}-{q(d)}", unit="°C")
    if kind == "start":
        d, end = temp(3, 15), temp(-6, 4)
        res = end - d
        prompt = (f"Die Temperatur {ort} ist vom Morgen bis zum Mittag um {num(d)} Grad gestiegen. Mittags sind es "
                  f"{num(end)} °C. Wie viel Grad Celsius waren es am Morgen?")
        steps = ["Rückwärts rechnen: Vom Wert am Mittag die Erwärmung abziehen.",
                 f"{num(end)} − {num(d)} = {num(res)} °C"]
        return number_task(prompt, res, hints, steps, f"rt:r:{end}:{d}", expr=f"{q(end)}-{q(d)}", unit="°C")
    while True:  # Mittelwert von vier ganzen Temperaturen
        vals = [F(rng.randint(-12, 6)) for _ in range(4)]
        if sum(vals) % 4 == 0 and any(v < 0 for v in vals) and len(set(vals)) > 2:
            break
    res = sum(vals) / 4
    tage = ["Montag", "Dienstag", "Mittwoch", "Donnerstag"]
    prompt = (f"Morgens um 7 Uhr wurde {ort} gemessen: " + ", ".join(f"{t} {num(v)} °C" for t, v in zip(tage, vals))
              + ". Berechne die Durchschnittstemperatur in °C.")
    steps = [f"Summe: {' + '.join(paren(v) for v in vals)} = {num(sum(vals))}",
             f"Durchschnitt: {num(sum(vals))} : 4 = {num(res)} °C"]
    return number_task(prompt, res, [hints[0], "Durchschnitt: alle Werte addieren und durch die Anzahl teilen."],
                       steps, f"rt:m:{vals}", expr="(" + "+".join(q(v) for v in vals) + ")/4", unit="°C")


_KONTEN = [("Der Sportverein", "des Sportvereins"), ("Familie Krause", "von Familie Krause"),
           ("Frau Schmidt", "von Frau Schmidt"), ("Herr Yilmaz", "von Herrn Yilmaz"),
           ("Die Theatergruppe", "der Theatergruppe")]


def pe(x) -> str:
    """Geldbetrag, negative in Klammern: (−12,50)."""
    return f"({eur(x)})" if F(x) < 0 else eur(x)


@generator("rat.konto", RA, "Kontostand", "Kontostand und Schulden",
           "Guthaben, Abbuchungen und Einzahlungen mit negativen Zahlen")
def rat_konto(rng, level):
    def money(lo, hi):
        if level == 1:
            return F(rng.randint(lo, hi) * 5)
        if level == 2:
            return F(rng.randint(lo * 2, hi * 2), 2)
        return F(rng.randint(lo * 20, hi * 20) * 5, 100)

    who, gen = rng.choice(_KONTEN)
    hints = ["Guthaben ist positiv, Schulden (ein Minus auf dem Konto) sind negativ.",
             "Abbuchen heißt subtrahieren, Einzahlen heißt addieren."]
    neg = " Gib einen negativen Kontostand mit Minus an."
    kind = rng.choice(["ab", "ein"] if level == 1 else ["ab", "ein", "folge", "ausgleich"])
    if kind == "ab":
        a = money(4, 30)
        d = a + money(2, 30)
        res = a - d
        prompt = (f"{who} hat {eur(a)} € auf dem Konto. Dann werden {eur(d)} € abgebucht. Wie viel Euro zeigt der "
                  "Kontostand danach?" + neg)
        steps = [f"Abbuchen heißt subtrahieren: {eur(a)} − {eur(d)}", f"Kontostand: {eur(res)} €"]
        e = f"{q(a)}-{q(d)}"
    elif kind == "ein":
        a = -money(4, 40)
        d = money(2, 50)
        res = a + d
        prompt = (f"Das Konto {gen} steht bei {eur(a)} €. Dann werden {eur(d)} € eingezahlt. Wie viel Euro zeigt der "
                  "Kontostand danach?" + neg)
        steps = [f"Einzahlen heißt addieren: {eur(a)} + {eur(d)}", f"Kontostand: {eur(res)} €"]
        e = f"{q(a)}+{q(d)}"
    elif kind == "folge":
        a = money(5, 40)
        moves = [-(a + money(1, 20)), money(2, 25), -money(2, 25)]
        res = a + sum(moves)
        parts = [f"{'eine Einzahlung von' if m > 0 else 'eine Abbuchung von'} {eur(abs(m))} €" for m in moves]
        prompt = (f"{who} hat {eur(a)} € auf dem Konto. Danach gibt es nacheinander {parts[0]}, {parts[1]} und "
                  f"{parts[2]}. Wie viel Euro zeigt der Kontostand am Ende?" + neg)
        cur, steps = a, []
        for m in moves:
            new = cur + m
            steps.append(f"{eur(cur)} {'+' if m > 0 else '−'} {eur(abs(m))} = {eur(new)}")
            cur = new
        steps.append(f"Kontostand am Ende: {eur(res)} €")
        e = q(a) + "".join(f"+{q(m)}" for m in moves)
    else:
        a = -money(5, 60)
        target = money(1, 20) if rng.random() < .6 else F(0)
        res = target - a
        goal = "ausgeglichen ist (0 €)" if target == 0 else f"danach {eur(target)} € Guthaben hat"
        prompt = f"{who} hat {eur(a)} € auf dem Konto. Wie viel Euro müssen eingezahlt werden, damit das Konto {goal}?"
        steps = [f"Gesucht ist der Abstand von {eur(a)} bis {eur(target)}: {eur(target)} − {pe(a)}",
                 f"Einzahlung: {eur(res)} €"]
        e = f"{q(target)}-{q(a)}"
    return number_task(prompt, res, hints, steps, f"rko:{kind}:{a}:{res}", expr=e, unit="€")

@generator("rat.zahlengerade", RA, "Zahlengerade", "Rechnen an der Zahlengerade",
           "Mitte, Abstände und Schritte auf der Zahlengeraden")
def rat_zahlengerade(rng, level):
    kind = rng.choice(["mitte", "kleiner", "groesser", "anzahl"] if level < 3 else ["mitte", "kleiner", "groesser"])
    hints = ["Stell dir die Zahlengerade vor: rechts größer, links kleiner.",
             "Abstand zweier Zahlen: größere minus kleinere Zahl."]
    vis = None
    if kind == "mitte":
        while True:
            a, b = (F(rng.randint(-10, 10)) for _ in range(2)) if level == 1 else \
                (F(rng.randint(-30, 30)) for _ in range(2)) if level == 2 else \
                (F(rng.randint(-90, 90), 10) for _ in range(2))
            if a < b and (a < 0 or b < 0) and ((a + b) / 2 * (1 if level < 3 else 10)).denominator == 1 and b - a >= 2:
                break
        res = (a + b) / 2
        steps = [f"Abstand: {num(b)} − {paren(a)} = {num(b - a)}, die Hälfte ist {num((b - a) / 2)}",
                 f"Mitte: {num(a)} + {num((b - a) / 2)} = {num(res)}"]
        prompt = f"Welche Zahl liegt auf der Zahlengeraden genau in der Mitte zwischen {num(a)} und {num(b)}?"
        e = f"({q(a)}+{q(b)})/2"
        if level == 1:
            vis = {"kind": "numberline", "min": -10, "max": 10,
                   "points": [{"x": int(a), "label": "A"}, {"x": int(b), "label": "B"}]}
        sig = f"rz:m:{a}:{b}"
    elif kind in ("kleiner", "groesser"):
        a = _rz(rng, level)
        d = abs(_rz(rng, level))
        res = a - d if kind == "kleiner" else a + d
        word = "kleiner" if kind == "kleiner" else "größer"
        steps = [f"Um {num(d)} {word} heißt: {num(d)} Schritte nach {'links' if kind == 'kleiner' else 'rechts'}.",
                 f"{num(a)} {'−' if kind == 'kleiner' else '+'} {num(d)} = {num(res)}"]
        prompt = f"Welche Zahl ist um {num(d)} {word} als {num(a)}?"
        e = f"{q(a)}{'-' if kind == 'kleiner' else '+'}{q(d)}"
        sig = f"rz:{kind}:{a}:{d}"
    else:
        a = F(rng.randint(-15 if level == 2 else -8, -1))
        b = F(rng.randint(1, 15 if level == 2 else 8))
        res = b - a - 1
        steps = [f"Zwischen {num(a)} und 0 liegen {num(-a - 1)} ganze Zahlen, dazu kommt die 0, "
                 f"zwischen 0 und {num(b)} liegen {num(b - 1)}.",
                 f"{num(-a - 1)} + 1 + {num(b - 1)} = {num(res)}"]
        prompt = f"Wie viele ganze Zahlen liegen zwischen {num(a)} und {num(b)}? Zähle {num(a)} und {num(b)} nicht mit."
        e = f"{q(b)}-{q(a)}-1"
        sig = f"rz:n:{a}:{b}"
        hints = ["Zähle die ganzen Zahlen links von 0, die 0 selbst und die ganzen Zahlen rechts von 0.",
                 "Die beiden Randzahlen zählen nicht mit."]
    return number_task(prompt, res, hints, steps, sig, expr=e, visual=vis, unit="Zahlen" if kind == "anzahl" else "")


@generator("rat.fehlend", RA, "Fehlende Zahl", "Welche Zahl fehlt?",
           "Platzhalter mit der Umkehraufgabe bestimmen")
def rat_fehlend(rng, level):
    op = rng.choice(["+", "−"] if level == 1 else ["+", "−", "·", ":"])
    pos = rng.choice([0, 1])
    if level == 3 and op in "+−":
        a, x = F(nz(rng, -99, 99), 10), F(nz(rng, -99, 99), 10)
    else:
        a, x = F(nz(rng, -15, 15)), F(nz(rng, -15, 15))
    if op in "·:":
        a = F(rng.choice([-1, 1]) * rng.randint(2, 9))
        x = F(rng.choice([-1, 1]) * rng.randint(2, 9))
    box = "☐"
    if op == "+":
        res = a + x
        left = f"{num(a)} + {box}" if pos else f"{box} + {paren(a)}"
        umk, e = f"{num(res)} − {paren(a)}", f"{q(res)}-{q(a)}"
    elif op == "−" and pos:
        res = a - x
        left, umk, e = f"{num(a)} − {box}", f"{num(a)} − {paren(res)}", f"{q(a)}-{q(res)}"
    elif op == "−":
        res = x - a
        left, umk, e = f"{box} − {paren(a)}", f"{num(res)} + {paren(a)}", f"{q(res)}+{q(a)}"
    elif op == "·":
        res = a * x
        left = f"{paren(a)} · {box}" if pos else f"{box} · {paren(a)}"
        umk, e = f"{num(res)} : {paren(a)}", f"{q(res)}/{q(a)}"
    else:
        res = x
        x = res * a
        left, umk, e = f"{box} : {paren(a)}", f"{num(res)} · {paren(a)}", f"{q(res)}*{q(a)}"
    hints = ["Nutze die Umkehraufgabe: Plus wird zu Minus, mal wird zu geteilt und umgekehrt.",
             "Mach am Ende die Probe: Setze deine Zahl ein und rechne nach."]
    steps = [f"Umkehraufgabe: ☐ = {umk}", f"☐ = {num(x)}",
             f"Probe: {left.replace(box, paren(x))} = {num(res)}"]
    return number_task(f"Welche Zahl gehört in das Kästchen? {left} = {num(res)}", x, hints, steps,
                       f"rf:{left}:{res}", expr=e, reveal=1)


@generator("rat.hoehe", RA, "Höhen und Tiefen", "Höhen über und unter dem Meeresspiegel",
           "Höhenunterschiede mit negativen Zahlen")
def rat_hoehe(rng, level):
    hints = ["Höhen unter dem Meeresspiegel sind negativ, Höhen darüber sind positiv.",
             "Höhenunterschied: höhere Höhe minus tiefere Höhe."]
    kind = rng.choice(["taucher", "unterschied", "aufzug"] if level < 3 else ["unterschied", "taucher", "uboot"])
    sign = " Gib die Höhe mit Vorzeichen an (unter dem Meeresspiegel negativ)."
    if kind == "taucher":
        start = F(-rng.randint(8, 40))
        up = rng.random() < .5
        d = F(rng.randint(3, int(-start))) if up else F(rng.randint(3, 25))
        if level == 3:
            start -= F(rng.randint(1, 9), 10)
            d = d - F(rng.randint(1, 9), 10) if up else d + F(5, 10)
        res = start + d if up else start - d
        prompt = (f"Eine Taucherin befindet sich {num(-start)} m unter dem Meeresspiegel ({num(start)} m). Sie "
                  f"{'steigt' if up else 'taucht'} {num(d)} m {'auf' if up else 'tiefer'}. In welcher Höhe ist sie "
                  "jetzt?" + sign)
        steps = ["Aufsteigen heißt addieren." if up else "Tiefer tauchen heißt subtrahieren.",
                 f"{num(start)} {'+' if up else '−'} {num(d)} = {num(res)} m"]
        e = f"{q(start)}{'+' if up else '-'}{q(d)}"
    elif kind == "unterschied":
        a = F(rng.randint(10, 300) if level == 1 else rng.randint(100, 3000))
        b = F(-rng.randint(5, 60) if level == 1 else -rng.randint(10, 400))
        if level == 3:
            b -= F(rng.randint(1, 9), 10)
        thing = rng.choice([("Ein Hubschrauber", "fliegt"), ("Eine Möwe", "fliegt"), ("Ein Ballon", "schwebt")]) \
            if level == 1 else rng.choice([("Ein Flugzeug", "fliegt"), ("Ein Hubschrauber", "fliegt")])
        res = a - b
        prompt = (f"{thing[0]} {thing[1]} {num(a)} m über dem Meer. Genau darunter ist ein Taucher in {num(-b)} m "
                  f"Tiefe ({num(b)} m). Wie groß ist der Höhenunterschied?")
        steps = [f"Höhenunterschied: {num(a)} − {paren(b)}", f"{num(a)} + {num(-b)} = {num(res)} m"]
        e = f"{q(a)}-{q(b)}"
    elif kind == "aufzug":
        start = F(rng.randint(-3, 6))
        d = F(rng.randint(2, 8))
        res = start - d
        floor_t = "im Erdgeschoss (0)" if start == 0 else f"im Stockwerk {num(start)}"
        prompt = (f"In einem Hochhaus mit Tiefgarage haben die Untergeschosse negative Nummern (−1, −2, …). Ein "
                  f"Aufzug ist {floor_t} und fährt {num(d)} Stockwerke nach unten. In welchem Stockwerk hält er? "
                  "Gib die Nummer an.")
        steps = [f"Nach unten heißt subtrahieren: {num(start)} − {num(d)}", f"{num(start)} − {num(d)} = {num(res)}"]
        return number_task(prompt, res, hints, steps, f"rh:{kind}:{start}:{d}", expr=f"{q(start)}-{q(d)}")
    else:
        a = F(-rng.randint(60, 300))
        d = F(rng.randint(10, int(-a) - 10)) + F(rng.randint(0, 9), 10)
        res = a + d
        prompt = (f"Ein U-Boot fährt in {num(-a)} m Tiefe ({num(a)} m). Es steigt um {num(d)} m. In welcher Höhe ist "
                  "es jetzt?" + sign)
        steps = ["Steigen heißt addieren.", f"{num(a)} + {num(d)} = {num(res)} m"]
        e = f"{q(a)}+{q(d)}"
    return number_task(prompt, res, hints, steps, f"rh:{kind}:{e}", expr=e, unit="m")


# ================================================================ Terme


def _coef_term(c, var: str, first: bool) -> str:
    """Glied mit Vorzeichen: „3a“, „− a“, „+ 2b“; first=True ohne Plus."""
    c = F(c)
    body = (var if abs(c) == 1 and var else f"{num(abs(c))}{var}")
    if first:
        return ("−" if c < 0 else "") + body
    return f"{'−' if c < 0 else '+'} {body}"


def _sum_text(terms) -> str:
    """[(3, 'a'), (-1, 'b'), (5, '')] -> „3a − b + 5“."""
    return " ".join(_coef_term(c, v, i == 0) for i, (c, v) in enumerate(terms))


_ASCII = {"a": "a", "b": "b", "x": "x", "y": "y", "ab": "a*b", "a²": "a^2", "x²": "x^2", "xy": "x*y", "": "1"}


def _poly(terms):
    return term_value("+".join(f"({F(c)})*{_ASCII[v]}" for c, v in terms) or "0")


_WERT2 = [
    # (Term, Einsetzen, Rechnung)
    ("{k}a + {m}b", "{k} · {A} + {m} · {B}", lambda a, b, k, m: k * a + m * b),
    ("{k}a − {m}b", "{k} · {A} − {m} · {B}", lambda a, b, k, m: k * a - m * b),
    ("a · b + {m}", "{A} · {B} + {m}", lambda a, b, k, m: a * b + m),
    ("{k} · (a + b)", "{k} · ({A} + {B})", lambda a, b, k, m: k * (a + b)),
    ("{k} · (a − b)", "{k} · ({A} − {B})", lambda a, b, k, m: k * (a - b)),
    ("a² − {m}b", "{A}² − {m} · {B}", lambda a, b, k, m: a * a - m * b),
    ("a · b − {k}a", "{A} · {B} − {k} · {A}", lambda a, b, k, m: a * b - k * a),
]


@generator("term.wert2", TT, "Termwert mit zwei Variablen", "Termwert mit zwei Variablen",
           "Zahlen für a und b einsetzen, auch negative")
def term_wert2(rng, level):
    forms = _WERT2[:3] if level == 1 else _WERT2[:5] if level == 2 else _WERT2
    idx = rng.randrange(len(forms))
    text, sub, fn = forms[idx]
    k, m = rng.randint(2, 9), rng.randint(2, 9)
    if level == 1:
        a, b = F(rng.randint(1, 10)), F(rng.randint(1, 10))
    else:
        a, b = F(nz(rng, -9, 9)), F(nz(rng, -9, 9))
        if a > 0 and b > 0:
            a = -a
    val = fn(a, b, k, m)
    term = text.format(k=k, m=m)
    calc = sub.format(k=k, m=m, A=paren(a), B=paren(b))
    hints = ["Ersetze a und b durch die Zahlen. Setze negative Zahlen in Klammern.",
             "Rechne dann: Klammern zuerst, dann Potenzen, dann Punkt vor Strich."]
    steps = [f"Einsetzen: {calc}", f"Ergebnis: {num(val)}"]
    e = sub.format(k=k, m=m, A=f"({q(a)})", B=f"({q(b)})").replace("·", "*").replace("−", "-").replace("²", "**2")
    return number_task(f"Berechne den Wert des Terms {term} für a = {num(a)} und b = {num(b)}.", val, hints, steps,
                       f"tw2:{idx}:{k}:{m}:{a}:{b}", expr=e)


@generator("term.gleichartig", TT, "Gleichartige Glieder", "Gleichartige Glieder zusammenfassen",
           "Terme mit mehreren Variablen ordnen und zusammenfassen")
def term_gleichartig(rng, level):
    if level == 1:
        vars_ = ["a", "b"]
    elif level == 2:
        vars_ = ["a", "b", ""]
    else:
        vars_ = rng.choice([["x", "y", "xy", ""], ["a", "b", "ab", "a²"]])
    while True:
        terms = []
        for v in vars_:
            for _ in range(2 if v in ("a", "b", "x", "y") or level == 3 else 1):
                c = rng.randint(1, 9) if level == 1 else nz(rng, -9, 9)
                terms.append((F(c), v))
        rng.shuffle(terms)
        if level == 1 and terms[0][0] < 0:
            continue
        poly = _poly(terms)
        if len(poly) >= 2:
            break
    groups = []
    for v in vars_:
        part = [(c, w) for c, w in terms if w == v]
        if not part:
            continue
        tot = sum(c for c, _ in part)
        if len(part) > 1:
            shown = _coef_term(tot, v, True) if tot else "0"
            groups.append(f"{_sum_text(part)} = {shown}")
    sorted_terms = [t for v in vars_ for t in terms if t[1] == v]
    hints = ["Gleichartig sind nur Glieder mit genau denselben Variablen: a mit a, b mit b, ab mit ab, Zahlen mit Zahlen.",
             "Das Rechenzeichen vor einem Glied gehört zu ihm, wenn du umsortierst."]
    steps = [f"Sortieren: {_sum_text(sorted_terms)}", "Zusammenfassen: " + "; ".join(groups),
             f"Ergebnis: {poly_text(poly)}"]
    t = expr_task(f"Fasse zusammen: {_sum_text(terms)}", poly_text(poly, ascii_=True), hints, steps,
                  f"tg:{terms}", form="simplified")
    t.reveal = 1
    return with_lines(t, _sum_text(terms))


@generator("term.minusklammer", TT, "Minusklammer auflösen", "Plus- und Minusklammern auflösen",
           "Klammern weglassen, bei Minus alle Vorzeichen umdrehen")
def term_minusklammer(rng, level):
    v = rng.choice(["x", "a", "y"])

    def inner():
        return [(F(rng.randint(2, 9) if level == 1 else nz(rng, -9, 9)), v), (F(nz(rng, -12, 12)), "")]

    def first():
        return [(F(rng.randint(2, 15)), v)] if rng.random() < .6 else [(F(rng.randint(5, 30)), "")]

    if level == 1:
        parts = [(1, first()), (rng.choice([1, -1]), inner())]
    elif level == 2:
        parts = [(1, first()), (-1, inner())] if rng.random() < .5 else [(1, None), (1, inner()), (-1, inner())]
    else:
        k = rng.choice([-1, -2, -3, -4])
        parts = rng.choice([[(1, first()), (-1, inner()), (1, inner())], [(1, first()), (k, inner())]])
    shown, flat = [], []
    for i, (s, ts) in enumerate(parts):
        if ts is None:
            continue
        if s == 1 and i == 0:
            shown.append(_sum_text(ts))
            flat += ts
            continue
        if not shown:  # beginnt mit einer Klammer
            shown.append(f"({_sum_text(ts)})")
        elif abs(s) == 1:
            shown.append(f"{'+' if s > 0 else '−'} ({_sum_text(ts)})")
        else:
            shown.append(f"− {abs(s)}({_sum_text(ts)})")
        flat += [(c * s, w) for c, w in ts]
    prompt_t = " ".join(shown)
    poly = _poly(flat)
    if not poly:
        return term_minusklammer(rng, level)
    hints = ["Steht ein Plus vor der Klammer, lässt du die Klammer einfach weg.",
             "Steht ein Minus vor der Klammer, drehst du beim Weglassen jedes Vorzeichen in der Klammer um."]
    if level == 3:
        hints.append("Steht eine Zahl mit Minus vor der Klammer, multiplizierst du jedes Glied mit dieser negativen Zahl.")
    steps = [f"Ohne Klammern: {_sum_text(flat)}", f"Zusammengefasst: {poly_text(poly)}"]
    return with_lines(expr_task(f"Löse die Klammern auf und fasse zusammen: {prompt_t}", poly_text(poly, ascii_=True),
                                hints, steps, f"tm:{prompt_t}", form="simplified"), prompt_t)


_VIELFACH = {2: "Doppelte", 3: "Dreifache", 4: "Vierfache", 5: "Fünffache", 6: "Sechsfache"}
_TEXTE = [
    ("{a}x + {b}", "das {W} von x, vermehrt um {b}"),
    ("{a} · (x + {b})", "das {W} der Summe aus x und {b}"),
    ("{a}x − {b}", "das {W} von x, vermindert um {b}"),
    ("{a} · (x − {b})", "das {W} der Differenz aus x und {b}"),
    ("{b} − {a}x", "die Differenz aus {b} und dem {W}n von x"),
    ("x : {a} + {b}", "x geteilt durch {a}, vermehrt um {b}"),
    ("(x + {b}) : {a}", "die Summe aus x und {b}, geteilt durch {a}"),
    ("x + {a} · {b}", "x vermehrt um das Produkt aus {a} und {b}"),
]
_GRUPPEN = [[0, 1, 5, 6], [2, 3, 4], [0, 1, 7], [1, 6, 7]]


@generator("term.text", TT, "Term und Text", "Welcher Text passt zum Term?",
           "Terme in Worten beschreiben")
def term_text(rng, level):
    group = rng.choice(_GRUPPEN[:2] if level == 1 else _GRUPPEN)
    idx = rng.sample(group, 3)
    a = rng.randint(2, 6)
    b = rng.randint(2, 9)   # 0.1.31: nicht 1, sonst entstehen Terme wie „x + 2 · 1“
    while b == a:
        b = rng.randint(2, 9)
    target = idx[0]
    rng.shuffle(idx)
    opts = [_TEXTE[i][1].format(a=a, b=b, W=_VIELFACH[a]) for i in idx]
    ans = idx.index(target) + 1
    term = _TEXTE[target][0].format(a=a, b=b)
    hints = ["Schau, was zuletzt gerechnet wird: Das bestimmt, ob es eine Summe, Differenz, ein Produkt oder ein "
             "Quotient ist.",
             "Eine Klammer heißt: Was in der Klammer steht, wird zuerst gerechnet und zusammen genommen."]
    steps = [f"Im Term {term} wird zuletzt {'multipliziert' if '· (' in term else 'geteilt' if ') :' in term else 'addiert' if ' + ' in term.split(')')[-1] else 'subtrahiert'}.",
             f"Passend: ({ans}) {opts[ans - 1]}"]
    return number_task(f"Welcher Text passt zum Term {term}? {choice_text(opts)}. Gib 1, 2 oder 3 ein.", ans, hints,
                       steps, f"tt:{target}:{a}:{b}:{idx}", form="integer")


@generator("term.figur", TT, "Terme an Figuren", "Terme für Umfang und Kantenlänge",
           "Einen Term für Umfang, Fläche oder Kantenlänge einer Figur aufstellen")
def term_figur(rng, level):
    b = rng.randint(2, 9)
    k = rng.randint(2, 4)
    kinds = ["quadrat", "laenger", "dreieck", "wuerfel"] if level < 3 else ["laenger", "fach", "flaeche", "quader", "dreieck"]
    if level == 2:
        kinds += ["fach"]
    kind = rng.choice(kinds)
    hints = ["Zeichne eine Skizze und schreibe an jede Seite ihre Länge.",
             "Umfang: alle Seiten addieren. Gleiche Glieder fasst du dann zusammen."]
    if kind == "quadrat":
        prompt = f"Ein Quadrat hat die Seitenlänge (x + {b}) cm. Stelle einen Term für den Umfang u in cm auf."
        ans, steps = f"4x+{4 * b}", [f"u = 4 · (x + {b})", f"u = 4x + {4 * b}"]
    elif kind == "laenger":
        prompt = (f"Ein Rechteck ist x cm breit und {b} cm länger als breit. Stelle einen Term für den Umfang u in cm auf.")
        ans, steps = f"4x+{2 * b}", [f"Länge: x + {b}", f"u = 2 · x + 2 · (x + {b})", f"u = 4x + {2 * b}"]
    elif kind == "dreieck":
        prompt = (f"In einem gleichschenkligen Dreieck ist jeder Schenkel x cm lang. Die Basis ist {b} cm kürzer als ein "
                  "Schenkel. Stelle einen Term für den Umfang u in cm auf.")
        ans, steps = f"3x-{b}", [f"Basis: x − {b}", f"u = x + x + (x − {b})", f"u = 3x − {b}"]
    elif kind == "wuerfel":
        prompt = "Ein Würfel hat die Kantenlänge x cm. Stelle einen Term für die Summe aller Kantenlängen in cm auf."
        ans, steps = "12x", ["Ein Würfel hat 12 gleich lange Kanten.", "Summe: 12 · x = 12x"]
        hints = ["Zähle, wie viele Kanten ein Würfel hat.", "Alle Kanten eines Würfels sind gleich lang."]
    elif kind == "fach":
        w = _VIELFACH[k]
        prompt = (f"Ein Rechteck ist x cm breit. Seine Länge ist das {w} der Breite. "
                  "Stelle einen Term für den Umfang u in cm auf.")
        ans, steps = f"{2 * k + 2}x", [f"Länge: {k}x", f"u = 2 · x + 2 · {k}x", f"u = {2 * k + 2}x"]
    elif kind == "flaeche":
        w = _VIELFACH[k]
        prompt = (f"Ein Rechteck ist x cm breit. Seine Länge ist das {w} der Breite. "
                  "Stelle einen Term für den Flächeninhalt A in cm² auf.")
        ans, steps = f"{k}x^2", [f"Länge: {k}x", f"A = {k}x · x = {k}x²"]
        hints = ["Flächeninhalt eines Rechtecks: Länge mal Breite.", "x · x schreibt man als x²."]
    else:
        prompt = (f"Ein Quader ist x cm lang, (x + {b}) cm breit und doppelt so hoch wie lang. Stelle einen Term für die "
                  "Summe aller Kantenlängen in cm auf.")
        ans = f"16x+{4 * b}"
        steps = ["Ein Quader hat je 4 Kanten jeder Länge.", f"Summe: 4 · x + 4 · (x + {b}) + 4 · 2x",
                 f"Summe: 16x + {4 * b}"]
        hints = ["Ein Quader hat 12 Kanten: je 4 gleich lange Kanten für Länge, Breite und Höhe.",
                 "Die Höhe ist doppelt so groß wie die Länge, also 2x."]
    return expr_task(prompt, ans, hints, steps, f"tf:{kind}:{b}:{k}")


_TERME_TAB = [
    ("{k}x {c}", "{k} · {X} {c}", lambda x, k, c: k * x + c),
    ("−{k}x {c}", "−{k} · {X} {c}", lambda x, k, c: -k * x + c),
    ("x² {c}", "{X}² {c}", lambda x, k, c: x * x + c),
    ("{k} · (x {c})", "{k} · ({X} {c})", lambda x, k, c: k * (x + c)),
]


@generator("term.wertetabelle", TT, "Wertetabelle für Terme", "Wertetabelle zu einem Term",
           "Mehrere Werte einsetzen, auch negative")
def term_wertetabelle(rng, level):
    forms = _TERME_TAB[:1] if level == 1 else _TERME_TAB[:2] if level == 2 else _TERME_TAB
    i = rng.randrange(len(forms))
    text, sub, fn = forms[i]
    k = rng.randint(2, 6)
    c = nz(rng, -9, 9) if level > 1 else rng.randint(1, 9)
    xs = sorted(rng.sample([-3, -2, -1, 0, 1, 2, 3, 4], 3)) if level > 1 else sorted(rng.sample(range(0, 7), 3))
    term = text.format(k=k, c=sg(c))
    vals = [F(fn(x, k, c)) for x in xs]
    hints = ["Setze jeden x-Wert einzeln ein. Negative Zahlen kommen in Klammern.",
             "Trenne die drei Ergebnisse mit einem Strichpunkt (;)."]
    steps = [f"x = {num(x)}: {sub.format(k=k, c=sg(c), X=paren(x))} = {num(v)}" for x, v in zip(xs, vals)]
    steps.append("Werte: " + "; ".join(num(v) for v in vals))
    t = set_task(f"Berechne den Wert des Terms {term} für x = {num(xs[0])}, x = {num(xs[1])} und x = {num(xs[2])}. "
                 "Gib die drei Werte in dieser Reihenfolge an und trenne sie mit einem Strichpunkt (;).", vals, hints,
                 steps, f"twt:{i}:{k}:{c}:{xs}", ordered=True, solution="; ".join(num(v) for v in vals))
    t.answer["order_hint"] = "Die Werte stimmen, aber nicht die Reihenfolge. Fang mit dem ersten x-Wert an."
    t.reveal = 0
    return t


@generator("term.produkt", TT, "Produkte vereinfachen", "Produkte vereinfachen",
           "Zahlen mit Zahlen und Variablen mit Variablen multiplizieren")
def term_produkt(rng, level):
    if level == 1:
        a, b = rng.randint(2, 9), rng.randint(2, 9)
        v1, v2 = rng.choice([("a", "b"), ("x", "y"), ("x", ""), ("", "a")])
    elif level == 2:
        a, b = nz(rng, -9, 9), nz(rng, -9, 9)
        v1, v2 = rng.choice([("a", "b"), ("x", "y"), ("x", ""), ("", "y"), ("a", "c")])
    else:
        a, b = nz(rng, -9, 9), nz(rng, -9, 9)
        v1, v2 = rng.choice([("x", "x"), ("a", "a"), ("a", "b"), ("x", "xy")])
    while abs(a) == 1 or abs(b) == 1:
        a, b = nz(rng, -9, 9), nz(rng, -9, 9)

    def fac(c, v):
        s = f"{num(c)}{v}"
        return f"({s})" if c < 0 else s
    prompt_t = f"{fac(a, v1)} · {fac(b, v2)}"
    ans = term_value(f"({a})*({b})" + (f"*{v1}" if v1 else "") + ("*" + "*".join(v2) if v2 else ""))
    hints = ["Multipliziere die Zahlen miteinander und schreibe die Variablen dahinter.",
             "Minus mal minus ergibt plus, minus mal plus ergibt minus. a · a schreibt man als a²."]
    vv = "·".join(x for x in (v1, v2) if x)
    steps = [f"Zahlen: {paren(a)} · {paren(b)} = {num(a * b)}" + (f"; Variablen: {vv}" if vv else ""),
             f"Ergebnis: {poly_text(ans)}"]
    return expr_task(f"Vereinfache: {prompt_t}", poly_text(ans, ascii_=True), hints, steps,
                     f"tp:{a}{v1}:{b}{v2}", form="simplified")


# ================================================================ Koordinaten


def _pp(x, y) -> str:
    return f"({num(x)} | {num(y)})"


def _vis(points, lim=10):
    if all(F(c).denominator == 1 and abs(c) <= lim for p in points for c in p[:2]):
        r = max(4, max(abs(int(c)) for p in points for c in p[:2]) + 1)
        return {"kind": "coord", "min": -r, "max": r,
                "points": [{"x": int(x), "y": int(y), "label": lab} for x, y, lab in points]}
    return None


@generator("koord.mittelpunkt", KO, "Mittelpunkt einer Strecke", "Mittelpunkt einer Strecke",
           "Mittelpunkt zweier Punkte in allen vier Quadranten")
def koord_mittelpunkt(rng, level):
    hi = {1: 6, 2: 12, 3: 12}[level]
    while True:
        ax, ay, bx, by = (rng.randint(-hi, hi) for _ in range(4))
        ok = level == 3 or ((ax + bx) % 2 == 0 and (ay + by) % 2 == 0)
        if ok and (ax, ay) != (bx, by) and min(ax, ay, bx, by) < 0 and (level < 3 or (ax + bx) % 2 or (ay + by) % 2):
            break
    mx, my = F(ax + bx, 2), F(ay + by, 2)
    hints = ["Der Mittelpunkt liegt genau in der Mitte: Seine x-Koordinate ist der Mittelwert der beiden x-Werte.",
             "Für y genauso: (y-Wert von A + y-Wert von B) : 2. Gib M als x; y an."]
    steps = ["M = ((x von A + x von B) : 2 | (y von A + y von B) : 2)",
             f"x: ({num(ax)} + {paren(bx)}) : 2 = {num(mx)}",
             f"y: ({num(ay)} + {paren(by)}) : 2 = {num(my)}",
             f"M{_pp(mx, my)}"]
    t = set_task(f"Bestimme den Mittelpunkt M der Strecke AB mit A{_pp(ax, ay)} und B{_pp(bx, by)}. "
                 "Gib die Koordinaten von M als x; y an.", [mx, my], hints, steps, f"km:{ax}:{ay}:{bx}:{by}",
                 ordered=True, solution=f"M{_pp(mx, my)}")
    t.reveal = 1
    t.visual = _vis([(ax, ay, "A"), (bx, by, "B")])
    return t


@generator("koord.verschieben", KO, "Verschieben", "Punkte verschieben",
           "Nach links, rechts, oben oder unten verschieben, auch rückwärts")
def koord_verschieben(rng, level):
    hi = {1: 6, 2: 10, 3: 10}[level]
    x, y = rng.randint(-hi, hi), rng.randint(-hi, hi)
    dx, dy = nz(rng, -8, 8), nz(rng, -8, 8)
    if level == 1 and rng.random() < .5:
        dy = 0 if rng.random() < .5 else dy
        dx = dx if dy else dx
    def move_text(dx, dy):
        parts = []
        if dx:
            parts.append(f"{pl(abs(dx), 'Einheit', 'Einheiten')} nach {'rechts' if dx > 0 else 'links'}")
        if dy:
            parts.append(f"{pl(abs(dy), 'Einheit', 'Einheiten')} nach {'oben' if dy > 0 else 'unten'}")
        return " und ".join(parts)
    hints = ["Nach rechts oder links ändert sich nur x: rechts plus, links minus.",
             "Nach oben oder unten ändert sich nur y: oben plus, unten minus."]
    if level < 3 or rng.random() < .4:
        nx, ny = x + dx, y + dy
        steps = [f"x: {num(x)} {sg(dx)} = {num(nx)}", f"y: {num(y)} {sg(dy)} = {num(ny)}", f"P'{_pp(nx, ny)}"]
        t = set_task(f"Verschiebe P{_pp(x, y)} um {move_text(dx, dy)}. Gib die Koordinaten des neuen Punktes P' "
                     "als x; y an.", [nx, ny], hints, steps, f"kv:{x}:{y}:{dx}:{dy}", ordered=True,
                     solution=f"P'{_pp(nx, ny)}")
        t.visual = _vis([(x, y, "P")])
        t.reveal = 0 if not (dx and dy) else 1
        return t
    nx, ny = x + dx, y + dy
    steps = ["Rückwärts: die Verschiebung umkehren.", f"x: {num(nx)} {sg(-dx)} = {num(x)}",
             f"y: {num(ny)} {sg(-dy)} = {num(y)}", f"P{_pp(x, y)}"]
    t = set_task(f"Ein Punkt P wurde um {move_text(dx, dy)} verschoben und liegt jetzt bei P'{_pp(nx, ny)}. "
                 "Wo lag P vorher? Gib die Koordinaten als x; y an.", [x, y],
                 hints + ["Rechne rückwärts: Was nach rechts geschoben wurde, schiebst du wieder nach links."], steps,
                 f"kvr:{x}:{y}:{dx}:{dy}", ordered=True, solution=f"P{_pp(x, y)}")
    t.reveal = 1
    return t


@generator("koord.eckpunkt", KO, "Fehlender Eckpunkt", "Fehlenden Eckpunkt bestimmen",
           "Vierten Eckpunkt eines Rechtecks oder Parallelogramms finden")
def koord_eckpunkt(rng, level):
    hi = {1: 6, 2: 9, 3: 8}[level]
    while True:
        x1, x2 = sorted(rng.sample(range(-hi, hi + 1), 2))
        y1, y2 = sorted(rng.sample(range(-hi, hi + 1), 2))
        if min(x1, y1) < 0:
            break
    para = level == 3 and rng.random() < .6
    if para:
        s = nz(rng, -3, 3)
        A, B, C = (x1, y1), (x2, y1), (x2 + s, y2)
        D = (x1 + s, y2)
        name = "Parallelogramms"
        hints = ["Im Parallelogramm sind gegenüberliegende Seiten parallel und gleich lang.",
                 "Gehe von A aus genauso weit, wie man von B nach C geht."]
        steps = [f"Von B nach C: x ändert sich um {num(C[0] - B[0])}, y um {num(C[1] - B[1])}.",
                 f"D: ({num(A[0])} {sg(C[0] - B[0])} | {num(A[1])} {sg(C[1] - B[1])})", f"D{_pp(*D)}"]
    else:
        A, B, C, D = (x1, y1), (x2, y1), (x2, y2), (x1, y2)
        name = "Rechtecks"
        hints = ["Die Seiten des Rechtecks liegen parallel zu den Achsen.",
                 "D liegt genau über bzw. unter A und auf gleicher Höhe wie C."]
        steps = [f"D hat denselben x-Wert wie A: {num(A[0])}", f"D hat denselben y-Wert wie C: {num(C[1])}",
                 f"D{_pp(*D)}"]
    pts = [A, B, C]
    t = set_task(f"A{_pp(*A)}, B{_pp(*B)} und C{_pp(*C)} sind Eckpunkte des {name} ABCD. Bestimme den Eckpunkt D. "
                 "Gib die Koordinaten als x; y an.", list(D), hints, steps, f"ke:{para}:{pts}", ordered=True,
                 solution=f"D{_pp(*D)}")
    t.visual = _vis([(*A, "A"), (*B, "B"), (*C, "C")])
    t.reveal = 1
    return t


@generator("koord.flaeche", KO, "Flächen im Koordinatensystem", "Flächeninhalte im Koordinatensystem",
           "Rechtecke und rechtwinklige Dreiecke über alle Quadranten")
def koord_flaeche(rng, level):
    hi = {1: 6, 2: 9, 3: 9}[level]
    while True:
        x1, x2 = sorted(rng.sample(range(-hi, hi + 1), 2))
        y1, y2 = sorted(rng.sample(range(-hi, hi + 1), 2))
        if x1 < 0 < x2 or y1 < 0 < y2:
            break
    w, h = x2 - x1, y2 - y1
    tri = level == 3 and rng.random() < .6
    hints = ["Lies die Seitenlängen über die Koordinaten ab: Breite = größerer x-Wert − kleinerer x-Wert.",
             "Liegen die Werte auf verschiedenen Seiten der 0, addierst du die Beträge."]
    if tri:
        A, B, C = (x1, y1), (x2, y1), (x1, y2)
        area = F(w * h, 2)
        hints.append("Rechtwinkliges Dreieck: A = Grundseite · Höhe : 2.")
        steps = [f"Grundseite AB: {num(x2)} − {paren(x1)} = {w} cm", f"Höhe AC: {num(y2)} − {paren(y1)} = {h} cm",
                 f"A = {w} · {h} : 2 = {num(area)} cm²"]
        prompt = (f"Das Dreieck ABC hat die Eckpunkte A{_pp(*A)}, B{_pp(*B)} und C{_pp(*C)}. Bei A ist ein rechter "
                  "Winkel. Eine Einheit ist 1 cm lang. Berechne den Flächeninhalt in cm².")
        vis = _vis([(*A, "A"), (*B, "B"), (*C, "C")])
    else:
        area = F(w * h)
        steps = [f"Breite: {num(x2)} − {paren(x1)} = {w} cm", f"Höhe: {num(y2)} − {paren(y1)} = {h} cm",
                 f"A = {w} · {h} = {num(area)} cm²"]
        prompt = (f"Ein Rechteck hat die Eckpunkte A{_pp(x1, y1)}, B{_pp(x2, y1)}, C{_pp(x2, y2)} und D{_pp(x1, y2)}. "
                  "Eine Einheit ist 1 cm lang. Berechne den Flächeninhalt in cm².")
        vis = _vis([(x1, y1, "A"), (x2, y1, "B"), (x2, y2, "C"), (x1, y2, "D")])
    return number_task(prompt, area, hints, steps, f"kf:{tri}:{x1}:{x2}:{y1}:{y2}",
                       expr=f"F(({x2})-({x1}))*(({y2})-({y1})){'/2' if tri else ''}", unit="cm²", visual=vis)


# ================================================================ Brüche und Dezimalzahlen


def _fd(x) -> str:
    """Bruch als Markup, negative mit Minus davor."""
    return fm(F(x))


@generator("frac.mix_dezimal", BR, "Bruch und Dezimalzahl gemischt", "Brüche und Dezimalzahlen gemischt",
           "Bruch in Dezimalzahl umwandeln und rechnen")
def frac_mix_dezimal(rng, level):
    dens = [2, 4, 5, 10] if level == 1 else [2, 4, 5, 8, 20, 25]
    d = rng.choice(dens)
    n = rng.randint(1, 2 * d - 1)
    while gcd(n, d) != 1:
        n = rng.randint(1, 2 * d - 1)
    fr = F(n, d)
    dz = F(rng.randint(1, 49), 10) if level < 3 else F(rng.randint(1, 299), 100)
    ops = ["+", "−"] if level < 3 else ["+", "−", "·"]
    op = rng.choice(ops)
    if level == 3 and rng.random() < .4:
        fr = -fr
    order = rng.random() < .5
    l, r = (fr, dz) if order else (dz, fr)
    res = l + r if op == "+" else l - r if op == "−" else l * r
    shown = lambda v: (f"({_fd(v)})" if v < 0 else _fd(v)) if v == fr else num(v)  # noqa: E731
    dec = lambda v: paren(v) if v == fr else num(v)  # noqa: E731
    hints = ["Schreibe den Bruch zuerst als Dezimalzahl: Erweitere so, dass im Nenner 10, 100 oder 1000 steht.",
             "Rechne dann mit den beiden Dezimalzahlen."]
    steps = [f"{_fd(fr)} = {num(fr)}", f"{dec(l)} {op} {dec(r)} = {num(res)}"]
    return number_task(f"Berechne {shown(l)} {op} {shown(r)}. Gib das Ergebnis als Dezimalzahl an.", res, hints, steps,
                       f"fmd:{l}:{op}:{r}", form="decimal",
                       expr=f"{q(l)}{'+' if op == '+' else '-' if op == '−' else '*'}{q(r)}")


_ANTEILE = [
    ("In der Klasse 7b sind {n} Kinder. {k} davon fahren mit dem Bus zur Schule. Welcher Anteil der Kinder fährt mit "
     "dem Bus?", 15, 32),
    ("{who} hat {n} € gespart und gibt davon {k} € für ein Buch aus. Welchen Anteil des Ersparten gibt {pr} aus?", 10, 80),
    ("Eine Schulstunde dauert {n} Minuten. Nach {k} Minuten schreibt die Klasse einen Test. Welcher Anteil der Stunde "
     "ist da schon vorbei?", 45, 45),
    ("Ein Fußballspiel der Jugend dauert {n} Minuten. {who} spielt davon {k} Minuten. Welchen Anteil des Spiels spielt "
     "{pr}?", 60, 80),
    ("Von {n} Losen sind {k} Gewinne. Welcher Anteil der Lose gewinnt?", 20, 200),
]


@generator("frac.anteil", BR, "Anteile bestimmen", "Anteile als Bruch angeben",
           "„k von n“ als gekürzten Bruch schreiben")
def frac_anteil(rng, level):
    text, lo, hi = rng.choice(_ANTEILE)
    while True:
        n = rng.randint(lo, hi)
        if "Minuten" in text and "Schulstunde" not in text:
            n = rng.choice([60, 70, 80])
        k = rng.randint(2, n // 3 if "Losen" in text else n - 1)
        g = gcd(k, n)
        if (g > 1 or level == 1) and (level > 1 or g in (1, 2, 3, 4, 5)) and (level < 3 or g >= 4):
            break
    who, pr = person(rng)
    prompt = text.format(n=n, k=k, who=who, pr=pr) + " Gib den Anteil als vollständig gekürzten Bruch an."
    res = F(k, n)
    hints = [f"Der Anteil ist „Teil durch Ganzes“: {{{{f:{k}/{n}}}}}.",
             f"Kürze mit dem größten gemeinsamen Teiler von {k} und {n}."]
    steps = [f"Anteil: {{{{f:{k}/{n}}}}}"]
    if g > 1:
        steps.append(f"Kürzen mit {g}: {{{{f:{k}/{n}}}}} = {fm(res)}")
    else:
        steps.append(f"{{{{f:{k}/{n}}}}} lässt sich nicht kürzen.")
    return number_task(prompt, res, hints, steps, f"fa:{text[:12]}:{n}:{k}", form="reduced", expr=f"F({k},{n})",
                       reveal=1)


@generator("frac.ordnen", BR, "Brüche und Dezimalzahlen ordnen", "Brüche und Dezimalzahlen ordnen",
           "Gemischte Zahlenreihen der Größe nach ordnen")
def frac_ordnen(rng, level):
    from .numbers import approx_text, is_finite_decimal
    n = 4 if level < 3 else 5
    vals = {}
    while len(vals) < n:
        if rng.random() < .5:
            d = rng.choice([2, 3, 4, 5, 6, 8] if level == 1 else [3, 4, 5, 6, 7, 8, 9, 12])
            x = F(rng.randint(1, d - 1 if level < 3 else 2 * d), d)
            if level == 3 and rng.random() < .4:
                x = -x
            shown = _fd(x)
        else:
            x = F(rng.randint(1, 99), 100 if level > 1 else 10)
            if level == 3 and rng.random() < .4:
                x = -x
            shown = num(x)
        if x not in vals and x.denominator != 1:
            vals[x] = shown
    items = list(vals.items())
    rng.shuffle(items)
    asc = sorted(vals)

    def dec(x):
        return num(x) if is_finite_decimal(x) else "≈ " + approx_text(x, 3).replace("-", "−")
    hints = ["Schreibe alle Zahlen als Dezimalzahl, dann kannst du sie leicht vergleichen.",
             "Trenne die Zahlen mit ; (Strichpunkt). Brüche darfst du als 3/4 eingeben."]
    def as_dec(x, s):
        if "{{f:" not in s:
            return s
        return f"{s} = {num(x)}" if is_finite_decimal(x) else f"{s} {dec(x)}"
    steps = ["Als Dezimalzahl: " + "; ".join(as_dec(x, s) for x, s in items),
             "Der Größe nach: " + " < ".join(vals[x] for x in asc)]
    t = set_task("Ordne der Größe nach, mit der kleinsten Zahl zuerst: " + "; ".join(s for _, s in items),
                 asc, hints, steps, "fo:" + ",".join(map(str, sorted(vals))), ordered=True,
                 solution="; ".join(vals[x] for x in asc))
    t.answer["order_hint"] = "Die Zahlen stimmen, aber die Reihenfolge noch nicht. Fang mit der kleinsten an."
    return t


# ================================================================ Gleichungen


@generator("gl.rueckwaerts", GL, "Rückwärtsrechnen", "Zahlenrätsel durch Rückwärtsrechnen lösen",
           "Gleichungen durch Umkehren der Rechenschritte lösen")
def gl_rueckwaerts(rng, level):
    nops = 2 if level < 3 else 3
    x = F(rng.randint(2, 15)) if level == 1 else F(nz(rng, -12, 12))
    cur, ops = x, []
    for i in range(nops):
        kinds = ["mul", "add", "sub"] if level < 3 else ["mul", "add", "sub", "div"]
        if i == 0:
            kinds = ["mul"] + (["div"] if level == 3 else [])
        elif ops[-1][0] in ("mul", "div"):  # nie „: 5“ direkt nach „· 5“
            kinds = ["add", "sub"]
        else:
            kinds = ["mul", "div"] if level == 3 else ["add", "sub"]
        k = rng.choice(kinds)
        if k == "div":
            ds = [d for d in (2, 3, 4, 5) if (cur / d).denominator == 1]
            if not ds:
                k = "mul"
        if k == "mul":
            v = F(rng.randint(2, 6) if level < 3 else rng.choice([-3, -2, 2, 3, 4, 5]))
            cur = cur * v
        elif k == "div":
            v = F(rng.choice(ds))
            cur = cur / v
        elif k == "add":
            v = F(rng.randint(2, 20))
            cur = cur + v
        else:
            v = F(rng.randint(2, 20))
            cur = cur - v
        ops.append((k, v))
    res = cur
    words = {"mul": ("multipliziere", "mit {v}"), "div": ("dividiere", "durch {v}"), "add": ("addiere", "{v}"),
             "sub": ("subtrahiere", "{v}")}
    told = []
    for i, (k, v) in enumerate(ops):
        verb, obj = words[k]
        adv = "sie" if i == 0 else "zum Schluss" if i == nops - 1 and nops == 3 else "dann"
        if i == 0 and k in ("add", "sub"):
            adv = "zu ihr" if k == "add" else "von ihr"
        told.append(f"{verb} {adv} {obj.format(v=num(v))}")
    if nops == 2:
        story = f"Ich {told[0]} und {told[1]}."
    else:
        story = f"Ich {told[0]}, {told[1]} und {told[2]}."
    inv = {"mul": ":", "div": "·", "add": "−", "sub": "+"}
    steps = ["Rechne rückwärts und kehre jeden Schritt um: aus + wird −, aus · wird : und umgekehrt."]
    back = res
    for k, v in reversed(ops):
        new = back / v if k == "mul" else back * v if k == "div" else back - v if k == "add" else back + v
        steps.append(f"{num(back)} {inv[k]} {paren(v)} = {num(new)}")
        back = new
    reveal = len(steps) - 1
    probe = x
    chain = num(x)
    for k, v in ops:
        probe = probe * v if k == "mul" else probe / v if k == "div" else probe + v if k == "add" else probe - v
    steps.append(f"Die Zahl ist {num(x)}. Probe: Vorwärts gerechnet ergibt sich {num(probe)}.")
    _ = chain
    hints = ["Fang beim Ergebnis an und gehe die Schritte von hinten nach vorne.",
             "Kehre jeden Schritt um: Plus wird Minus, mal wird geteilt."]
    e = q(res)
    for k, v in reversed(ops):
        e = f"({e}){ {'mul': '/', 'div': '*', 'add': '-', 'sub': '+'}[k] }{q(v)}"
    return number_task(f"Ich denke mir eine Zahl. {story} Ich erhalte {num(res)}. Wie heißt meine Zahl?", x, hints,
                       steps, f"glr:{x}:{ops}", expr=e, reveal=reveal)


@generator("gl.einsetzen", GL, "Lösung durch Einsetzen", "Welche Zahl löst die Gleichung?",
           "Zahlen einsetzen und prüfen")
def gl_einsetzen(rng, level):
    from .gen_algebra import lin
    x = nz(rng, -6, 8) if level > 1 else rng.randint(1, 8)
    a = rng.randint(2, 6)
    c = rng.randint(0, a - 1) if level < 3 else nz(rng, -4, 4)
    while c == a:
        c = nz(rng, -4, 4)
    b = nz(rng, -15, 15) if level > 1 else rng.randint(1, 15)
    d = (a - c) * x + b
    cands = {x}
    while len(cands) < 4:
        cands.add(rng.randint(-6, 9) if level > 1 else rng.randint(0, 10))
    cands = sorted(cands)
    left = lin(a, b)
    right = lin(c, d) if c else num(d)
    steps = []
    for v in cands:
        lv, rv = a * v + b, c * v + d
        steps.append(f"x = {num(v)}: links {num(lv)}, rechts {num(rv)} – {'stimmt' if lv == rv else 'stimmt nicht'}")
    reveal = cands.index(x)
    steps.append(f"Lösung: x = {num(x)}")
    hints = ["Setze jede Zahl für x ein und rechne beide Seiten aus.",
             "Die Lösung ist die Zahl, bei der links und rechts dasselbe herauskommt."]
    lst = ", ".join(num(v) for v in cands[:-1]) + f" und {num(cands[-1])}"
    return number_task(f"Welche der Zahlen {lst} löst die Gleichung {left} = {right}? Gib diese Zahl an.", x, hints,
                       steps, f"gle:{a}:{b}:{c}:{d}:{cands}", expr=f"F({d}-({b}),{a}-({c}))", reveal=reveal)


# ================================================================ Prozent


@generator("proz.umwandeln", PR, "Prozent, Bruch, Dezimalzahl", "Prozent, Bruch und Dezimalzahl umwandeln",
           "Zwischen Prozentschreibweise, Bruch und Dezimalzahl wechseln")
def proz_umwandeln(rng, level):
    kind = rng.choice(["b2p", "p2d", "p2b", "d2p"])
    if level == 1:
        p = F(rng.choice([10, 20, 25, 30, 40, 50, 60, 70, 75, 80, 90]))
    elif level == 2:
        p = F(rng.choice([5, 15, 35, 45, 55, 65, 85, 95, 4, 8, 12, 2, 1]))
    else:
        p = rng.choice([F(25, 2), F(75, 2), F(5, 2), F(125), F(150), F(175, 2), F(1, 2), F(140), F(45, 2)])
    x = p / 100
    hints = ["Prozent heißt „von Hundert“: 1 % ist ein Hundertstel, also {{f:1/100}}.",
             "Von der Dezimalzahl zu Prozent: mal 100. Von Prozent zur Dezimalzahl: durch 100."]
    if kind == "b2p":
        prompt = f"Schreibe {fm(x)} in Prozent."
        steps = [f"{fm(x)} = {num(x)}", f"{num(x)} = {num(p)} %"]
        return number_task(prompt, p, hints, steps, f"pu:b2p:{p}", expr=f"{q(x)}*100", unit="%")
    if kind == "d2p":
        steps = [f"{num(x)} · 100 = {num(p)}", f"{num(x)} = {num(p)} %"]
        return number_task(f"Schreibe {num(x)} in Prozent.", p, hints, steps, f"pu:d2p:{p}", expr=f"{q(x)}*100",
                           unit="%", reveal=0)
    if kind == "p2d":
        steps = [f"{num(p)} % = {num(p)} : 100", f"{num(p)} : 100 = {num(x)}"]
        return number_task(f"Schreibe {num(p)} % als Dezimalzahl.", x, hints, steps, f"pu:p2d:{p}", form="decimal",
                           expr=f"{q(p)}/100")
    if x.denominator == 1:
        p, x = F(40), F(2, 5)
    raw = f"{{{{f:{num(p) if p.denominator == 1 else num(p * 10)}/{100 if p.denominator == 1 else 1000}}}}}"
    steps = [f"{num(p)} % = {raw}", f"Gekürzt: {fm(x)}"]
    return number_task(f"Schreibe {num(p)} % als vollständig gekürzten Bruch.", x, hints, steps, f"pu:p2b:{p}",
                       form="reduced", expr=f"{q(p)}/100")


_KOPF = [(50, 2, None), (25, 4, None), (10, 10, None), (20, 5, None), (1, 100, None), (75, 4, 3), (5, 20, None),
         (30, 10, 3), (40, 5, 2), (12.5, 8, None)]
_GROESSEN = [("€", "€"), ("kg", "kg"), ("m", "m"), ("Liter", "Liter"), ("km", "km")]


@generator("proz.kopf", PR, "Prozente im Kopf", "Prozente im Kopf rechnen",
           "50 %, 25 %, 10 %, 1 % und Co. schnell berechnen")
def proz_kopf(rng, level):
    pool = _KOPF[:4] if level == 1 else _KOPF[:8] if level == 2 else _KOPF
    p, div, mult = rng.choice(pool)
    p = F(str(p))
    unit, _ = rng.choice(_GROESSEN)
    g = F(div * rng.randint(2, 30 if level < 3 else 90))
    if level == 3 and rng.random() < .3:
        g = F(div * rng.randint(2, 40), 10)
    part = g / div
    res = part * (mult or 1)
    show = eur if unit == "€" else num
    hints = [f"{num(p)} % sind {fm(p / 100)} vom Ganzen.",
             f"Teile also durch {div}" + (f" und nimm das Ergebnis mal {mult}." if mult else ".")]
    steps = [f"{num(p)} % = {fm(p / 100)}", f"{show(g)} {unit} : {div} = {show(part)} {unit}"]
    if mult:
        steps.append(f"{show(part)} {unit} · {mult} = {show(res)} {unit}")
    return number_task(f"Berechne {num(p)} % von {show(g)} {unit}.", res, hints, steps, f"pk:{p}:{g}:{unit}",
                       expr=f"{q(g)}*{q(p)}/100", unit=unit)


# ================================================================ Winkel

_WARTEN = ["spitzer Winkel", "rechter Winkel", "stumpfer Winkel", "gestreckter Winkel", "überstumpfer Winkel"]


def deg(x) -> str:
    return f"{num(x)}°"


@generator("winkel.arten", WI, "Winkelarten", "Winkelarten erkennen",
           "Spitz, recht, stumpf, gestreckt oder überstumpf")
def winkel_arten(rng, level):
    kinds = [1, 2, 3] if level == 1 else [1, 2, 3, 4, 5]
    kind = rng.choice(kinds)
    if kind == 1:
        a = F(rng.randint(5, 89))
    elif kind == 2:
        a = F(90)
    elif kind == 3:
        a = F(rng.randint(91, 179))
    elif kind == 4:
        a = F(180)
    else:
        a = F(rng.randint(181, 359))
    if level == 3 and kind in (1, 3, 5):
        a = a + F(rng.choice([-1, 1]) * rng.randint(1, 9), 10)
        lo, hi = {1: (0, 90), 3: (90, 180), 5: (180, 360)}[kind]
        if not lo < a < hi:
            a = F(lo + hi, 2) + F(1, 2)
    hints = ["Ein rechter Winkel hat genau 90°, ein gestreckter genau 180°.",
             "Spitz: kleiner als 90°. Stumpf: zwischen 90° und 180°. Überstumpf: zwischen 180° und 360°."]
    rng_text = {1: "kleiner als 90°", 2: "genau 90°", 3: "zwischen 90° und 180°", 4: "genau 180°",
                5: "zwischen 180° und 360°"}[kind]
    steps = [f"{deg(a)} ist {rng_text}.", f"Also ist α ein {_WARTEN[kind - 1]}: Antwort {kind}."]
    opts = _WARTEN if level > 1 else _WARTEN[:3]
    return number_task(f"Welche Winkelart hat der Winkel α = {deg(a)}? {choice_text(opts)}. "
                       f"Gib die Nummer ein.", kind, hints, steps, f"wa:{a}", form="integer")


@generator("winkel.neben", WI, "Neben- und Scheitelwinkel", "Neben- und Scheitelwinkel",
           "Winkel an zwei sich schneidenden Geraden")
def winkel_neben(rng, level):
    hints = ["Nebenwinkel liegen nebeneinander an einer Geraden und ergänzen sich zu 180°.",
             "Scheitelwinkel liegen sich gegenüber und sind gleich groß."]
    if level == 3 and rng.random() < .6:
        if rng.random() < .5:
            d = F(rng.randint(1, 8) * 10)
            big = (180 + d) / 2
            steps = ["Der kleinere Winkel sei x, der größere x + " + deg(d) + ".",
                     f"x + x + {deg(d)} = 180°, also 2x = {deg(180 - d)} und x = {deg((180 - d) / 2)}",
                     f"Der größere Winkel: {deg((180 - d) / 2)} + {deg(d)} = {deg(big)}"]
            return number_task(f"Zwei Geraden schneiden sich. Ein Winkel ist um {deg(d)} größer als sein Nebenwinkel. "
                               "Wie groß ist der größere der beiden Winkel?", big, hints, steps, f"wn:d:{d}",
                               expr=f"(180+{q(d)})/2", unit="°", reveal=2)
        k = rng.choice([2, 3, 4, 5, 8, 9])
        small = F(180, k + 1)
        big = small * k
        steps = [f"Der kleinere Winkel sei x, der größere {k}x.", f"x + {k}x = 180°, also {k + 1}x = 180° und "
                 f"x = {deg(small)}", f"Der größere Winkel: {k} · {deg(small)} = {deg(big)}"]
        return number_task(f"Zwei Geraden schneiden sich. Ein Winkel ist {k}-mal so groß wie sein Nebenwinkel. "
                           "Wie groß ist der größere der beiden Winkel?", big, hints, steps, f"wn:k:{k}",
                           expr=f"F(180*{k},{k + 1})", unit="°", reveal=2)
    a = F(rng.randint(15, 165))
    if level == 3:
        a += F(rng.randint(1, 9), 10)
    kind = rng.choice(["neben", "scheitel"] if level == 1 else ["neben", "scheitel", "gegenueber_neben"])
    if kind == "neben":
        res = 180 - a
        steps = ["Nebenwinkel ergänzen sich zu 180°.", f"β = 180° − {deg(a)} = {deg(res)}"]
        q_t = "Wie groß ist sein Nebenwinkel β?"
    elif kind == "scheitel":
        res = a
        steps = ["Scheitelwinkel sind gleich groß.", f"β = {deg(a)}"]
        q_t = "Wie groß ist sein Scheitelwinkel β?"
    else:
        res = 180 - a
        steps = ["Der Scheitelwinkel von α ist auch " + deg(a) + ".",
                 f"Sein Nebenwinkel ergänzt ihn zu 180°: 180° − {deg(a)} = {deg(res)}"]
        q_t = "Wie groß ist der Nebenwinkel β des Scheitelwinkels von α?"
    return number_task(f"Zwei Geraden schneiden sich. Einer der vier Winkel ist α = {deg(a)}. {q_t}", res, hints,
                       steps, f"wn:{kind}:{a}", expr=f"{q(res)}", unit="°")


@generator("winkel.parallelen", WI, "Stufen- und Wechselwinkel", "Winkel an geschnittenen Parallelen",
           "Stufenwinkel, Wechselwinkel und ihre Nebenwinkel")
def winkel_parallelen(rng, level):
    a = F(rng.randint(20, 160))
    while a == 90:
        a = F(rng.randint(20, 160))
    if level == 3:
        a += F(rng.choice([0, 5]), 10)
    intro = (f"Zwei parallele Geraden g und h werden von einer dritten Geraden geschnitten. Am Schnittpunkt mit g "
             f"liegt der Winkel α = {deg(a)}.")
    hints = ["An geschnittenen Parallelen sind Stufenwinkel (F-Figur) und Wechselwinkel (Z-Figur) gleich groß.",
             "Nebenwinkel ergänzen sich zu 180°."]
    kinds = ["stufen", "wechsel"] if level == 1 else ["stufen", "wechsel", "neben_stufen", "neben_wechsel"]
    if level == 3 and rng.random() < .4:
        k = rng.choice([2, 3, 4, 5])
        small = F(180, k + 1)
        big = small * k
        steps = [f"Der kleinere Winkel an g sei x, der größere {k}x: x + {k}x = 180°.",
                 f"{k + 1}x = 180°, also x = {deg(small)} und der größere Winkel ist {deg(big)}.",
                 f"Der Stufenwinkel an h ist gleich groß: {deg(big)}"]
        return number_task("Zwei parallele Geraden g und h werden von einer dritten Geraden geschnitten. An g ist "
                           f"ein Winkel {k}-mal so groß wie sein Nebenwinkel. Wie groß ist der Stufenwinkel des größeren "
                           "Winkels an h?", big, hints, steps, f"wp:k:{k}", expr=f"F(180*{k},{k + 1})", unit="°",
                           reveal=1)
    kind = rng.choice(kinds)
    word = {"stufen": "der Stufenwinkel β von α", "wechsel": "der Wechselwinkel β von α",
            "neben_stufen": "der Nebenwinkel β des Stufenwinkels von α",
            "neben_wechsel": "der Nebenwinkel β des Wechselwinkels von α"}[kind]
    if kind in ("stufen", "wechsel"):
        res = a
        steps = [f"{'Stufenwinkel' if kind == 'stufen' else 'Wechselwinkel'} an Parallelen sind gleich groß.",
                 f"β = {deg(a)}"]
    else:
        res = 180 - a
        steps = [f"Der {'Stufenwinkel' if kind == 'neben_stufen' else 'Wechselwinkel'} an h ist {deg(a)} groß.",
                 f"Sein Nebenwinkel: 180° − {deg(a)} = {deg(res)}"]
    return number_task(f"{intro} Wie groß ist {word} am Schnittpunkt mit h?", res, hints, steps,
                       f"wp:{kind}:{a}", expr=q(res), unit="°")


@generator("winkel.dreieck", WI, "Winkelsumme im Dreieck", "Winkelsumme im Dreieck",
           "Fehlende Innenwinkel mit 180° berechnen")
def winkel_dreieck(rng, level):
    hints = ["Die drei Innenwinkel eines Dreiecks ergeben zusammen 180°.",
             "Ziehe die bekannten Winkel von 180° ab."]
    kind = "zwei" if level == 1 else rng.choice(["zwei", "gs_basis", "gs_spitze", "recht"]) if level == 2 else \
        rng.choice(["verh", "doppelt", "gs_spitze", "zwei"])
    if kind == "zwei":
        a = F(rng.randint(20, 110))
        b = F(rng.randint(15, 160 - int(a)))
        if level == 3:
            a += F(rng.randint(1, 9), 10)
        res = 180 - a - b
        steps = [f"γ = 180° − {deg(a)} − {deg(b)}", f"γ = {deg(res)}"]
        return number_task(f"In einem Dreieck ist α = {deg(a)} und β = {deg(b)}. Wie groß ist der Winkel γ?", res,
                           hints, steps, f"wd:z:{a}:{b}", expr=f"180-{q(a)}-{q(b)}", unit="°")
    if kind == "recht":
        a = F(rng.randint(10, 80))
        res = 90 - a
        steps = ["Der rechte Winkel ist γ = 90°.", f"β = 180° − 90° − {deg(a)} = {deg(res)}"]
        return number_task(f"In einem rechtwinkligen Dreieck ist γ = 90° und α = {deg(a)}. Wie groß ist der Winkel β?",
                           res, hints, steps, f"wd:r:{a}", expr=f"180-90-{q(a)}", unit="°")
    if kind == "gs_basis":
        base = F(rng.randint(20, 85))
        res = 180 - 2 * base
        steps = ["Im gleichschenkligen Dreieck sind die beiden Basiswinkel gleich groß.",
                 f"Winkel an der Spitze: 180° − 2 · {deg(base)} = {deg(res)}"]
        return number_task(f"In einem gleichschenkligen Dreieck ist jeder Basiswinkel {deg(base)} groß. Wie groß ist "
                           "der Winkel an der Spitze?", res, hints + ["Die beiden Basiswinkel sind gleich groß."],
                           steps, f"wd:gb:{base}", expr=f"180-2*{q(base)}", unit="°")
    if kind == "gs_spitze":
        top = F(rng.randint(10, 160)) if level == 2 else F(rng.randint(10, 160)) + F(rng.choice([0, 5]), 10)
        res = (180 - top) / 2
        steps = ["Im gleichschenkligen Dreieck sind die beiden Basiswinkel gleich groß.",
                 f"Beide Basiswinkel zusammen: 180° − {deg(top)} = {deg(180 - top)}",
                 f"Ein Basiswinkel: {deg(180 - top)} : 2 = {deg(res)}"]
        return number_task(f"In einem gleichschenkligen Dreieck ist der Winkel an der Spitze {deg(top)} groß. Wie groß "
                           "ist ein Basiswinkel?", res, hints + ["Die beiden Basiswinkel sind gleich groß."], steps,
                           f"wd:gs:{top}", expr=f"(180-{q(top)})/2", unit="°")
    if kind == "doppelt":
        while True:
            g = F(rng.randint(20, 120))
            if (180 - g) % 3 == 0:
                break
        a = (180 - g) / 3
        steps = ["α + 2α + γ = 180°, also 3α = 180° − γ.", f"3α = 180° − {deg(g)} = {deg(180 - g)}",
                 f"α = {deg(180 - g)} : 3 = {deg(a)}"]
        return number_task(f"In einem Dreieck ist γ = {deg(g)}. Der Winkel β ist doppelt so groß wie α. Wie groß ist "
                           "der Winkel α?", a, hints, steps, f"wd:d:{g}", expr=f"(180-{q(g)})/3", unit="°", reveal=2)
    while True:
        r = [rng.randint(1, 6) for _ in range(3)]
        if 180 % sum(r) == 0 and len(set(r)) > 1:
            break
    unit_ = F(180, sum(r))
    which = rng.randrange(3)
    names = ["α", "β", "γ"]
    res = unit_ * r[which]
    steps = [f"Teile: {r[0]} + {r[1]} + {r[2]} = {sum(r)}", f"Ein Teil: 180° : {sum(r)} = {deg(unit_)}",
             f"{names[which]} = {r[which]} · {deg(unit_)} = {deg(res)}"]
    return number_task(f"Die Winkel α, β und γ eines Dreiecks stehen im Verhältnis {r[0]} : {r[1]} : {r[2]}. Wie groß "
                       f"ist der Winkel {names[which]}?", res, hints + ["Teile 180° in so viele gleiche Teile, wie "
                                                                         "das Verhältnis zusammen ergibt."],
                       steps, f"wd:v:{r}:{which}", expr=f"F(180,{sum(r)})*{r[which]}", unit="°")


@generator("winkel.viereck", WI, "Winkelsumme im Viereck", "Winkelsumme im Viereck",
           "Fehlende Winkel mit 360° berechnen, auch im Parallelogramm und Drachen")
def winkel_viereck(rng, level):
    hints = ["Die vier Innenwinkel eines Vierecks ergeben zusammen 360°.",
             "Ein Viereck lässt sich in zwei Dreiecke zerlegen: 2 · 180° = 360°."]
    kind = "drei" if level == 1 else rng.choice(["drei", "para_neben", "para_gegen"]) if level == 2 else \
        rng.choice(["drachen", "trapez", "drei"])
    if kind == "drei":
        while True:
            a, b, c = (F(rng.randint(50, 150)) for _ in range(3))
            if level == 3:
                a += F(5, 10)
            d = 360 - a - b - c
            if 30 <= d <= 170:
                break
        steps = [f"δ = 360° − {deg(a)} − {deg(b)} − {deg(c)}", f"δ = {deg(d)}"]
        return number_task(f"In einem Viereck ABCD ist α = {deg(a)}, β = {deg(b)} und γ = {deg(c)}. Wie groß ist der "
                           "Winkel δ?", d, hints, steps, f"wv:d:{a}:{b}:{c}", expr=f"360-{q(a)}-{q(b)}-{q(c)}", unit="°")
    a = F(rng.randint(35, 145))
    while a == 90:
        a = F(rng.randint(35, 145))
    if kind == "para_neben":
        res = 180 - a
        steps = ["Im Parallelogramm ergänzen sich benachbarte Winkel zu 180°.", f"β = 180° − {deg(a)} = {deg(res)}"]
        return number_task(f"In einem Parallelogramm ABCD ist α = {deg(a)}. Wie groß ist der Winkel β?", res,
                           hints + ["Im Parallelogramm sind gegenüberliegende Winkel gleich groß."], steps,
                           f"wv:pn:{a}", expr=f"180-{q(a)}", unit="°")
    if kind == "para_gegen":
        steps = ["Im Parallelogramm sind gegenüberliegende Winkel gleich groß.", f"γ = α = {deg(a)}"]
        return number_task(f"In einem Parallelogramm ABCD ist α = {deg(a)}. Wie groß ist der Winkel γ?", a,
                           hints + ["Im Parallelogramm sind gegenüberliegende Winkel gleich groß."], steps,
                           f"wv:pg:{a}", expr=q(a), unit="°")
    if kind == "trapez":
        res = 180 - a
        steps = ["Im gleichschenkligen Trapez ABCD mit AB ∥ CD ergänzen sich α und δ zu 180°.",
                 f"δ = 180° − {deg(a)} = {deg(res)}"]
        return number_task(f"In einem gleichschenkligen Trapez ABCD mit AB ∥ CD ist α = {deg(a)}. Wie groß ist der "
                           "Winkel δ?", res, hints + ["Die Winkel an einem Schenkel (α und δ) ergänzen sich zu 180°."],
                           steps, f"wv:t:{a}", expr=f"180-{q(a)}", unit="°")
    while True:
        a, c = F(rng.randint(40, 150)), F(rng.randint(40, 150))
        if (360 - a - c) % 2 == 0 and 30 <= (360 - a - c) / 2 <= 160 and a != c:
            break
    res = (360 - a - c) / 2
    steps = ["Im Drachenviereck sind β und δ gleich groß.", f"β + δ = 360° − {deg(a)} − {deg(c)} = {deg(360 - a - c)}",
             f"β = {deg(360 - a - c)} : 2 = {deg(res)}"]
    return number_task(f"In einem Drachenviereck ABCD ist α = {deg(a)} und γ = {deg(c)}. Die Winkel β und δ sind gleich "
                       "groß. Wie groß ist der Winkel β?", res, hints, steps, f"wv:dr:{a}:{c}",
                       expr=f"(360-{q(a)}-{q(c)})/2", unit="°")


# ================================================================ Daten


# (Satz mit {who}, {werte}, Einheit, Einheit für die Antwort, min, max, Skala)
_REIHEN = [
    ("{who} hat in den letzten Mathetests diese Punktzahlen erreicht: {werte}.", "Punkte", 8, 30, 1),
    ("Eine Handballmannschaft hat in den letzten Spielen so viele Tore geworfen: {werte}.", "Tore", 14, 36, 1),
    ("{who} hat an mehreren Tagen gemessen, wie viele Minuten der Schulweg dauert: {werte}.", "Minuten", 9, 25, 1),
    ("{who} springt beim Weitsprung diese Weiten in Metern: {werte}.", "m", 250, 420, 100),
    ("In einer Woche fiel an den Regentagen so viel Regen in Litern pro Quadratmeter: {werte}.", "Liter", 1, 40, 1),
    ("Die Kinder einer Lerngruppe sind so groß (in cm): {werte}.", "cm", 140, 175, 1),
]


def _werte(vals) -> str:
    return "; ".join(num(v) for v in vals)


def _reihe(rng, level, n, cond):
    text, unit, lo, hi, sc = rng.choice(_REIHEN)
    for _ in range(2000):
        vals = [F(rng.randint(lo, hi), sc) for _ in range(n)]
        if cond(vals, sc):
            return text, unit, vals
    raise RuntimeError("keine passende Reihe")  # pragma: no cover


@generator("daten.mittelwert", DA, "Mittelwert", "Mittelwert (Durchschnitt) berechnen",
           "Alle Werte addieren und durch die Anzahl teilen")
def daten_mittelwert(rng, level):
    n = rng.choice([4, 5]) if level == 1 else rng.choice([5, 6, 8])
    if level == 3 and rng.random() < .5:
        while True:
            vals = [F(rng.randint(-8, 9)) for _ in range(n)]
            if sum(vals) % n == 0 or (sum(vals) * 10 / n).denominator == 1 and any(v < 0 for v in vals):
                if any(v < 0 for v in vals):
                    break
        text, unit = "Um 7 Uhr morgens wurden diese Temperaturen in °C gemessen: {werte}.", "°C"
    else:
        def cond(v, sc):
            m = sum(v) / n * sc
            return m.denominator == 1 if level == 1 else (m * 10).denominator == 1
        text, unit, vals = _reihe(rng, level, n, cond)
    who, pr = person(rng)
    mean = sum(vals) / n
    hints = ["Mittelwert = Summe aller Werte : Anzahl der Werte.", f"Es sind {n} Werte."]
    steps = [f"Summe: {' + '.join(paren(v) for v in vals)} = {num(sum(vals))}",
             f"Mittelwert: {num(sum(vals))} : {n} = {num(mean)} {unit}"]
    return number_task(text.format(who=who, werte=_werte(vals)) + f" Berechne den Mittelwert in {DATIV.get(unit, unit)}.", mean, hints,
                       steps, f"dm:{vals}", expr="(" + "+".join(q(v) for v in vals) + f")/{n}", unit=unit)


@generator("daten.median", DA, "Median (Zentralwert)", "Median (Zentralwert) bestimmen",
           "Werte ordnen und den mittleren Wert finden")
def daten_median(rng, level):
    n = rng.choice([5, 7]) if level == 1 else rng.choice([6, 8]) if level == 2 else rng.choice([7, 8, 9])
    if level == 3 and rng.random() < .5:
        vals = [F(rng.randint(-9, 9)) for _ in range(n)]
        text, unit = "Um 7 Uhr morgens wurden diese Temperaturen in °C gemessen: {werte}.", "°C"
    else:
        text, unit, vals = _reihe(rng, level, n, lambda v, sc: True)
    who, pr = person(rng)
    srt = sorted(vals)
    if n % 2:
        med = srt[n // 2]
        how = f"Bei {n} Werten steht der Median an Stelle {n // 2 + 1}: {num(med)}"
    else:
        a, b = srt[n // 2 - 1], srt[n // 2]
        med = (a + b) / 2
        how = f"Bei {n} Werten liegt der Median zwischen Stelle {n // 2} und {n // 2 + 1}: ({num(a)} + {paren(b)}) : 2 = {num(med)}"
    hints = ["Ordne die Werte zuerst der Größe nach.",
             "Der Median steht genau in der Mitte. Bei einer geraden Anzahl ist er der Mittelwert der beiden mittleren Werte."]
    steps = [f"Geordnet: {_werte(srt)}", how + f" {unit}"]
    return number_task(text.format(who=who, werte=_werte(vals)) + f" Bestimme den Median (Zentralwert) in {DATIV.get(unit, unit)}.", med,
                       hints, steps, f"dme:{vals}", expr=f"({q(sorted(vals)[(n - 1) // 2])}+{q(sorted(vals)[n // 2])})/2",
                       unit=unit)


@generator("daten.spannweite", DA, "Spannweite", "Spannweite bestimmen",
           "Größter minus kleinster Wert")
def daten_spannweite(rng, level):
    n = rng.choice([5, 6, 7])
    hints = ["Spannweite = größter Wert − kleinster Wert.", "Suche zuerst den größten und den kleinsten Wert."]
    if level == 3 and rng.random() < .4:
        lo = F(rng.randint(-12, -1))
        s = F(rng.randint(5, 25))
        hi = lo + s
        steps = ["Spannweite = größter Wert − kleinster Wert, also größter Wert = kleinster Wert + Spannweite.",
                 f"Größter Wert: {num(lo)} + {num(s)} = {num(hi)} °C"]
        return number_task(f"In einer Woche lag die tiefste Temperatur bei {num(lo)} °C. Die Spannweite der "
                           f"Temperaturen betrug {num(s)} Grad. Welche Temperatur war die höchste? Gib sie in °C an.",
                           hi, hints, steps, f"ds:r:{lo}:{s}", expr=f"{q(lo)}+{q(s)}", unit="°C")
    if level >= 2 and rng.random() < .5:
        vals = [F(rng.randint(-12, 12 if level == 2 else 20)) for _ in range(n)]
        if min(vals) >= 0:
            vals[0] = F(-rng.randint(1, 9))
        text, unit = "Um 7 Uhr morgens wurden diese Temperaturen in °C gemessen: {werte}.", "Grad"
    else:
        text, unit, vals = _reihe(rng, level, n, lambda v, sc: len(set(v)) > 2)
    who, pr = person(rng)
    res = max(vals) - min(vals)
    steps = [f"Größter Wert: {num(max(vals))}, kleinster Wert: {num(min(vals))}",
             f"Spannweite: {num(max(vals))} − {paren(min(vals))} = {num(res)} {unit}"]
    return number_task(text.format(who=who, werte=_werte(vals)) + f" Bestimme die Spannweite in {DATIV.get(unit, unit)}.", res, hints,
                       steps, f"ds:{vals}", expr=f"{q(max(vals))}-{q(min(vals))}", unit=unit)


_FEHLWERT = [
    ("Eine Handballmannschaft hat in {n} Spielen im Durchschnitt {m} Tore geworfen. In den ersten Spielen waren es "
     "{werte} Tore. Wie viele Tore waren es im letzten Spiel?", "Tore", 15, 35),
    ("{who} hat in {n} Tests im Durchschnitt {m} Punkte erreicht. In den ersten Tests waren es {werte} Punkte. "
     "Wie viele Punkte hatte {pr} im letzten Test?", "Punkte", 10, 30),
    ("{who} liest an {n} Tagen im Durchschnitt {m} Seiten. An den ersten Tagen waren es {werte} Seiten. Wie viele "
     "Seiten liest {pr} am letzten Tag?", "Seiten", 8, 40),
]


@generator("daten.fehlwert", DA, "Fehlender Wert beim Mittelwert", "Fehlenden Wert aus dem Mittelwert bestimmen",
           "Vom Durchschnitt auf die Summe und den fehlenden Wert schließen")
def daten_fehlwert(rng, level):
    text, unit, lo, hi = rng.choice(_FEHLWERT)
    n = rng.choice([3, 4]) if level == 1 else rng.choice([4, 5, 6])
    while True:
        known = [rng.randint(lo, hi) for _ in range(n - 1)]
        m = F(rng.randint(lo + 2, hi - 2))
        if level == 3:
            m += F(rng.randint(1, 4), 5) if n == 5 else F(1, 2) if n % 2 == 0 else 0
        last = m * n - sum(known)
        if last.denominator == 1 and lo <= last <= hi + 5 and last >= 2:
            break
    who, pr = person(rng)
    werte = ", ".join(str(k) for k in known[:-1]) + f" und {known[-1]}"
    hints = [f"Durchschnitt mal Anzahl ergibt die Summe aller {n} Werte.",
             "Ziehe von dieser Summe die bekannten Werte ab."]
    steps = [f"Summe aller Werte: {num(m)} · {n} = {num(m * n)}",
             f"Bekannte Werte: {' + '.join(map(str, known))} = {sum(known)}",
             f"Fehlender Wert: {num(m * n)} − {sum(known)} = {num(last)} {unit}"]
    return number_task(text.format(n=n, m=num(m), werte=werte, who=who, pr=pr), last, hints, steps,
                       f"df:{unit}:{m}:{known}", expr=f"{q(m)}*{n}-{sum(known)}", unit=unit)


_HAEUFIG = [
    ("Ein Würfel wurde {n}-mal geworfen. Dabei fiel {k}-mal eine Sechs.", "die relative Häufigkeit der Sechs"),
    ("Eine Münze wurde {n}-mal geworfen. Dabei lag {k}-mal „Kopf“ oben.", "die relative Häufigkeit von „Kopf“"),
    ("Ein Glücksrad wurde {n}-mal gedreht. Es blieb {k}-mal auf Rot stehen.", "die relative Häufigkeit von Rot"),
    ("Bei einer Umfrage unter {n} Kindern nannten {k} Kinder Mathe als Lieblingsfach.",
     "die relative Häufigkeit der Antwort Mathe"),
]


@generator("daten.haeufigkeit", DA, "Relative Häufigkeit", "Relative Häufigkeit berechnen",
           "Anteil als Bruch oder in Prozent, auch rückwärts")
def daten_haeufigkeit(rng, level):
    text, what = rng.choice(_HAEUFIG)
    hints = ["Relative Häufigkeit = absolute Häufigkeit : Anzahl aller Versuche.",
             "Für Prozent: Erweitere den Bruch auf den Nenner 100 oder rechne mal 100."]
    if level == 3 and rng.random() < .5:
        n = rng.choice([40, 60, 80, 120, 150, 200, 240, 300])
        ps = [p for p in range(5, 80, 5) if (n * p) % 100 == 0]
        p = rng.choice(ps)
        k = n * p // 100
        steps = [f"{p} % von {n}: {n} · {p} : 100", f"{n * p} : 100 = {k} Kinder"]
        return number_task(f"Bei einer Umfrage unter {n} Kindern gaben {p} % an, dass sie ein Haustier haben. Wie viele "
                           "Kinder waren das?", k, hints, steps, f"dh:r:{n}:{p}", expr=f"F({n}*{p},100)", unit="Kinder")
    if level == 1:
        n = rng.choice([20, 25, 50, 100])
        k = rng.randint(2, n - 2)
        p = F(k * 100, n)
        steps = [f"Relative Häufigkeit: {{{{f:{k}/{n}}}}}", f"{{{{f:{k}/{n}}}}} = {{{{f:{num(p)}/100}}}} = {num(p)} %"]
        return number_task(text.format(n=n, k=k) + f" Gib {what} in Prozent an.", p, hints, steps,
                           f"dh:p:{text[:8]}:{n}:{k}", expr=f"F({k}*100,{n})", unit="%", reveal=1)
    n = rng.choice([12, 18, 20, 24, 30, 36, 40, 60]) if level == 2 else rng.choice([45, 48, 72, 75, 90, 120])
    while True:
        k = rng.randint(2, n - 2)
        if gcd(k, n) > 1:
            break
    res = F(k, n)
    steps = [f"Relative Häufigkeit: {{{{f:{k}/{n}}}}}", f"Gekürzt mit {gcd(k, n)}: {fm(res)}"]
    return number_task(text.format(n=n, k=k) + f" Gib {what} als vollständig gekürzten Bruch an.", res, hints, steps,
                       f"dh:b:{text[:8]}:{n}:{k}", form="reduced", expr=f"F({k},{n})", reveal=1)
