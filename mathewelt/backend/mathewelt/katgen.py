"""Aufgaben mit Zufallswerten für die Katalogfächer (Lernorbit 0.1.43).

Wie in Mathe erzeugt ein Generator bei jedem Stellen neue Werte. Im Paket steht dafür eine Aufgabe mit
``"format": "gen"`` und ``"gen": "<kennung>"``. Beim Start einer Serie wird daraus eine ganz normale Aufgabe
(mc, short, cloze, …) gebaut, mit derselben Prüfung wie alle anderen Aufgaben. Die erzeugte Aufgabe wird in
``lw_tasks.gen`` gespeichert, damit Neuladen und Prüfen dieselben Werte sehen. Kommt sie aus dem Fehlerheft
wieder, gibt es neue Werte.

Jeder Generator gibt ein Wörterbuch wie eine Paket-Aufgabe zurück (ohne id/topic). Rechenergebnisse werden
exakt mit Decimal bzw. Fraction gebildet, damit nie ein Rundungsfehler die richtige Antwort verwirft.
"""
from __future__ import annotations

import random
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

GENS: dict[str, dict] = {}


def gen(gid: str, subject: str, title: str):
    def deco(fn):
        GENS[gid] = {"id": gid, "subject": subject, "title": title, "func": fn}
        return fn
    return deco


def generate(gid: str, rng: random.Random) -> dict:
    """-> {"format": ..., **daten} einer normalen Aufgabe."""
    t = GENS[gid]["func"](rng)
    t.setdefault("strict", False)
    return t


# ---------------------------------------------------------------- Hilfen

def de(x, nd: int | None = None) -> str:
    """Zahl deutsch schreiben: 2.5 -> "2,5", ohne überflüssige Nullen; nd rundet kaufmännisch."""
    d = Decimal(str(x)) if not isinstance(x, Fraction) else Decimal(x.numerator) / Decimal(x.denominator)
    if nd is not None:
        d = d.quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)
    s = format(d.normalize(), "f")
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s == "-0":
        s = "0"
    ip, _, fp = s.partition(".")
    neg = ip.startswith("-")
    ip = ip.lstrip("-")
    if len(ip) > 4:  # Tausenderpunkte erst ab 10.000, wie in den Aufgabentexten üblich
        ip = f"{int(ip):,}".replace(",", ".")
    return ("-" if neg else "") + ip + ("," + fp if fp else "")


def num(x, nd: int | None = None) -> str:
    """Zahl für erlaubte Antworten (ohne Tausenderpunkte, damit die Prüfung sie als Zahl liest)."""
    return de(x, nd).replace(".", "")


def calc(q: str, value, unit: str, explain: str, hint: str = "", nd: int | None = None) -> dict:
    """Rechenaufgabe: die Zahl muss genau stimmen, die Einheit darf fehlen, aber nicht falsch sein."""
    v = num(value, nd)
    answers = [f"{v} {unit}".strip()]
    return {"format": "short", "q": q, "answers": answers, "explain": explain, "hint": hint, "strict": True}


def mc(q: str, right: str, wrong: list[str], explain: str, hint: str = "") -> dict:
    opts = [right] + [w for w in dict.fromkeys(wrong) if w != right]
    return {"format": "mc", "q": q, "options": opts, "answer": 0, "explain": explain, "hint": hint}


def pick(rng, seq):
    return seq[rng.randrange(len(seq))]


# ================================================================ Physik

MATERIALS = [  # Name, Dichte in g/cm³ (Tafelwerte)
    ("Aluminium", Decimal("2.7")), ("Eisen", Decimal("7.9")), ("Kupfer", Decimal("8.9")), ("Blei", Decimal("11.3")),
    ("Gold", Decimal("19.3")), ("Silber", Decimal("10.5")), ("Glas", Decimal("2.5")), ("Eis", Decimal("0.9")),
    ("Wasser", Decimal("1")), ("Holz (Eiche)", Decimal("0.8")), ("Zink", Decimal("7.1")), ("Messing", Decimal("8.5")),
]


@gen("phy.dichte", "physik", "Dichte berechnen")
def _phy_dichte(rng):
    name, rho = pick(rng, MATERIALS)
    v = rng.choice([2, 4, 5, 8, 10, 12, 15, 20, 25, 40, 50])
    m = rho * v
    return calc(f"Ein Körper hat eine Masse von {de(m)} g und ein Volumen von {v} cm³. Berechne seine Dichte in g/cm³.",
                rho, "g/cm³", f"ρ = m : V = {de(m)} g : {v} cm³ = {de(rho)} g/cm³. Das passt zu {name}.",
                "Dichte = Masse geteilt durch Volumen.")


@gen("phy.dichte_masse", "physik", "Masse aus der Dichte")
def _phy_dichte_masse(rng):
    name, rho = pick(rng, MATERIALS)
    v = rng.choice([2, 3, 5, 6, 10, 15, 20, 30, 50, 100])
    m = rho * v
    return calc(f"Ein Würfel aus {name} hat ein Volumen von {v} cm³. Die Dichte von {name} ist {de(rho)} g/cm³. "
                f"Wie groß ist seine Masse in Gramm?", m, "g",
                f"m = ρ · V = {de(rho)} g/cm³ · {v} cm³ = {de(m)} g.", "Masse = Dichte mal Volumen.")


@gen("phy.dichte_volumen", "physik", "Volumen aus der Dichte")
def _phy_dichte_volumen(rng):
    name, rho = pick(rng, MATERIALS)
    v = rng.choice([2, 4, 5, 10, 20, 25, 50])
    m = rho * v
    return calc(f"Ein Gegenstand aus {name} (ρ = {de(rho)} g/cm³) hat eine Masse von {de(m)} g. "
                f"Wie groß ist sein Volumen in cm³?", v, "cm³",
                f"V = m : ρ = {de(m)} g : {de(rho)} g/cm³ = {v} cm³.", "Volumen = Masse geteilt durch Dichte.")


TRAVEL = [("Ein Radfahrer", 12, 30), ("Ein Zug", 60, 240), ("Ein Auto", 40, 130), ("Eine Läuferin", 6, 15),
          ("Ein Schiff", 15, 40), ("Ein Bus", 30, 80)]


@gen("phy.geschwindigkeit", "physik", "Durchschnittsgeschwindigkeit")
def _phy_v(rng):
    who, lo, hi = pick(rng, TRAVEL)
    v = rng.randrange(lo, hi + 1, 2 if hi > 50 else 1)
    t = Fraction(rng.choice([1, 2, 3, 4, 5, 6]), rng.choice([1, 2, 4]))
    s = v * t
    if s.denominator != 1:
        t, s = Fraction(2), Fraction(2 * v)
    th = de(t)
    return calc(f"{who} legt in {th} Stunde{'' if t == 1 else 'n'} {de(s)} km zurück. Berechne die Durchschnittsgeschwindigkeit in km/h.",
                v, "km/h", f"v = s : t = {de(s)} km : {th} h = {v} km/h.", "Geschwindigkeit = Weg geteilt durch Zeit.")


@gen("phy.weg", "physik", "Weg aus Geschwindigkeit und Zeit")
def _phy_s(rng):
    v = rng.choice([2, 3, 4, 5, 8, 10, 12, 15, 20, 25])
    t = rng.choice([4, 5, 6, 8, 10, 12, 15, 20, 30, 40])
    return calc(f"Ein Spielzeugauto fährt {t} s lang mit {v} m/s. Welchen Weg legt es zurück (in m)?", v * t, "m",
                f"s = v · t = {v} m/s · {t} s = {v * t} m.", "Weg = Geschwindigkeit mal Zeit.")


@gen("phy.zeit", "physik", "Zeit aus Weg und Geschwindigkeit")
def _phy_t(rng):
    v = rng.choice([40, 50, 60, 80, 90, 100, 120])
    t = Fraction(rng.choice([1, 2, 3, 4, 5, 6]), 2)
    s = v * t
    return calc(f"Eine Familie fährt {de(s)} km mit durchschnittlich {v} km/h. Wie viele Stunden dauert die Fahrt?",
                t, "h", f"t = s : v = {de(s)} km : {v} km/h = {de(t)} h.", "Zeit = Weg geteilt durch Geschwindigkeit.")


@gen("phy.kmh_ms", "physik", "km/h und m/s umrechnen")
def _phy_kmh(rng):
    ms = rng.choice([5, 10, 15, 20, 25, 30, 35, 40])
    kmh = Fraction(ms * 36, 10)
    if rng.random() < 0.5:
        return calc(f"Rechne {ms} m/s in km/h um.", kmh, "km/h",
                    f"{ms} m/s · 3,6 = {de(kmh)} km/h. In einer Stunde (3600 s) schafft man 3600-mal so viel, das sind 3,6-mal so viele Kilometer.",
                    "Von m/s nach km/h: mal 3,6.")
    return calc(f"Rechne {de(kmh)} km/h in m/s um.", ms, "m/s", f"{de(kmh)} km/h : 3,6 = {ms} m/s.",
                "Von km/h nach m/s: durch 3,6.")


@gen("phy.gewichtskraft", "physik", "Gewichtskraft")
def _phy_fg(rng):
    m = Decimal(rng.choice([2, 5, 8, 12, 25, 40, 55, 70])) if rng.random() < 0.6 else Decimal(rng.choice([150, 250, 500, 750])) / 1000
    g = Decimal("9.81")
    f = m * g
    mt = f"{de(m)} kg" if m >= 1 else f"{int(m * 1000)} g"
    return calc(f"Berechne die Gewichtskraft eines Körpers mit der Masse {mt} auf der Erde (g = 9,81 N/kg). "
                f"Runde auf zwei Nachkommastellen.", f, "N",
                f"F = m · g = {de(m)} kg · 9,81 N/kg = {de(f, 2)} N." + (" Gramm vorher in Kilogramm umrechnen." if m < 1 else ""),
                "Gewichtskraft = Masse (in kg) mal Ortsfaktor.", nd=2)


@gen("phy.auflagedruck", "physik", "Auflagedruck")
def _phy_p(rng):
    a = rng.choice([2, 4, 5, 8, 10, 20, 25, 50])
    p = rng.choice([2, 3, 4, 5, 6, 10, 12, 15])
    f = a * p
    return calc(f"Eine Kiste drückt mit {f} N auf eine Fläche von {a} cm². Wie groß ist der Auflagedruck in N/cm²?",
                p, "N/cm²", f"p = F : A = {f} N : {a} cm² = {p} N/cm².", "Druck = Kraft geteilt durch Fläche.")


@gen("phy.ohm", "physik", "Ohmsches Gesetz")
def _phy_ohm(rng):
    r = rng.choice([2, 4, 5, 10, 20, 25, 40, 50, 100])
    i = Fraction(rng.choice([1, 2, 3, 4, 5, 6, 8]), rng.choice([1, 2, 10]))
    u = r * i
    while u.denominator != 1:
        i = Fraction(rng.choice([1, 2, 3, 4, 5]))
        u = r * i
    kind = rng.randrange(3)
    if kind == 0:
        return calc(f"An einem Widerstand liegt eine Spannung von {de(u)} V an. Es fließt ein Strom von {de(i)} A. "
                    f"Wie groß ist der Widerstand in Ω?", r, "Ω", f"R = U : I = {de(u)} V : {de(i)} A = {r} Ω.",
                    "R = U : I (Spannung geteilt durch Stromstärke).")
    if kind == 1:
        return calc(f"Durch einen Widerstand von {r} Ω fließt ein Strom von {de(i)} A. Welche Spannung liegt an (in V)?",
                    u, "V", f"U = R · I = {r} Ω · {de(i)} A = {de(u)} V.", "U = R · I.")
    return calc(f"An einem Widerstand von {r} Ω liegt eine Spannung von {de(u)} V. Wie groß ist die Stromstärke in A?",
                i, "A", f"I = U : R = {de(u)} V : {r} Ω = {de(i)} A.", "I = U : R.")


@gen("phy.wirkungsgrad", "physik", "Wirkungsgrad")
def _phy_eta(rng):
    dev = pick(rng, [("Eine LED-Lampe", (80, 95)), ("Eine Glühlampe", (5, 10)), ("Ein Elektromotor", (70, 90)),
                     ("Ein Automotor", (25, 40)), ("Ein Wasserkocher", (85, 95)), ("Ein Kohlekraftwerk", (35, 45))])
    eta = rng.randint(*dev[1])
    e_in = rng.choice([100, 200, 400, 500, 1000, 2000])
    e_out = Fraction(eta * e_in, 100)
    return calc(f"{dev[0]} bekommt {e_in} J Energie zugeführt und gibt davon {de(e_out)} J als nutzbare Energie ab. "
                f"Wie groß ist der Wirkungsgrad in Prozent?", eta, "%",
                f"η = E_nutz : E_zu = {de(e_out)} J : {e_in} J = {de(Fraction(eta, 100))} = {eta} %. "
                f"Der Rest wird vor allem zu Wärme (entwertet).", "Nutzbare Energie geteilt durch zugeführte Energie, dann mal 100 %.")


@gen("phy.arbeit_leistung", "physik", "Arbeit und Leistung")
def _phy_w(rng):
    f = rng.choice([50, 100, 200, 250, 400, 500])
    s = rng.choice([2, 3, 4, 5, 6, 10])
    w = f * s
    if rng.random() < 0.5:
        return calc(f"Jonas hebt eine Kiste mit einer Kraft von {f} N um {s} m an. Wie viel mechanische Arbeit verrichtet er (in J)?",
                    w, "J", f"W = F · s = {f} N · {s} m = {w} J (1 N · m = 1 J).", "Arbeit = Kraft mal Weg.")
    t = pick(rng, [d for d in (2, 4, 5, 10, 20, 25, 50) if w % d == 0] or [1])
    return calc(f"Ein Kran verrichtet {w} J Arbeit in {t} s. Wie groß ist seine Leistung in W?", w // t, "W",
                f"P = W : t = {w} J : {t} s = {w // t} W.", "Leistung = Arbeit geteilt durch Zeit.")


@gen("phy.waerme", "physik", "Wärme berechnen")
def _phy_q(rng):
    m = Decimal(rng.choice([1, 2, 3, 5])) / rng.choice([1, 2, 10])
    dt = rng.choice([10, 20, 25, 30, 40, 50, 60, 80])
    c = Decimal("4.19")
    q = c * m * dt
    return calc(f"{de(m)} kg Wasser werden um {dt} K erwärmt (c = 4,19 kJ/(kg·K)). Wie viel Wärme ist nötig? "
                f"Runde auf eine Nachkommastelle (in kJ).", q, "kJ",
                f"Q = c · m · ΔT = 4,19 kJ/(kg·K) · {de(m)} kg · {dt} K = {de(q, 1)} kJ.",
                "Grundgleichung der Wärmelehre: Q = c · m · ΔT.", nd=1)


@gen("phy.kelvin", "physik", "Celsius und Kelvin")
def _phy_k(rng):
    c = rng.choice([-40, -20, -10, 0, 15, 20, 25, 37, 60, 100])
    if rng.random() < 0.5:
        return calc(f"Rechne {c} °C in Kelvin um.", c + 273, "K", f"{c} °C + 273 = {c + 273} K.",
                    "Zur Celsius-Temperatur 273 addieren.")
    return calc(f"Rechne {c + 273} K in Grad Celsius um.", c, "°C", f"{c + 273} K − 273 = {c} °C.",
                "Von der Kelvin-Temperatur 273 abziehen.")


@gen("phy.reflexion", "physik", "Reflexionsgesetz")
def _phy_refl(rng):
    a = rng.choice([15, 20, 25, 30, 35, 40, 50, 55, 60, 65, 70])
    if rng.random() < 0.5:
        return calc(f"Ein Lichtstrahl trifft unter einem Einfallswinkel von {a}° (zum Lot gemessen) auf einen Spiegel. "
                    f"Wie groß ist der Reflexionswinkel?", a, "°", f"Einfallswinkel = Reflexionswinkel = {a}°.",
                    "Reflexionsgesetz: Einfallswinkel und Reflexionswinkel sind gleich groß.")
    return calc(f"Ein Lichtstrahl bildet mit der Spiegelfläche einen Winkel von {a}°. Wie groß ist der Reflexionswinkel "
                f"(zum Lot gemessen)?", 90 - a, "°",
                f"Das Lot steht senkrecht auf dem Spiegel: Einfallswinkel = 90° − {a}° = {90 - a}°, der Reflexionswinkel ist genauso groß.",
                "Winkel immer zum Lot messen, nicht zur Spiegelfläche.")


@gen("phy.mittelwert", "physik", "Mittelwert von Messwerten")
def _phy_mean(rng):
    n = rng.choice([3, 4, 5])
    base = rng.choice([12, 15, 18, 20, 24, 30])
    vals = [Decimal(base) / 10 + Decimal(rng.randint(-3, 3)) / 10 for _ in range(n)]
    mean = sum(vals) / n
    unit, what = pick(rng, [("s", "Fallzeiten"), ("cm", "Längen"), ("N", "Kräfte")])
    return calc(f"Bei einem Versuch wurden diese {what} gemessen: {'; '.join(de(v) + ' ' + unit for v in vals)}. "
                f"Berechne den Mittelwert. Runde auf zwei Nachkommastellen.", mean, unit,
                f"({' + '.join(de(v) for v in vals)}) : {n} = {de(sum(vals))} : {n} ≈ {de(mean, 2)} {unit}.",
                "Alle Werte addieren und durch die Anzahl der Messungen teilen.", nd=2)


@gen("phy.licht_laufzeit", "physik", "Lichtgeschwindigkeit")
def _phy_c(rng):
    body, km = pick(rng, [("vom Mond zur Erde", 384000), ("von einem Satelliten zur Erde", 36000),
                          ("um den Äquator (einmal herum)", 40000), ("von Berlin nach New York", 6300)])
    t = Fraction(km, 300000)
    return calc(f"Licht legt etwa 300.000 km pro Sekunde zurück. Wie lange braucht es {body} ({de(km)} km)? "
                f"Gib die Zeit in Sekunden an, gerundet auf zwei Nachkommastellen.", t, "s",
                f"t = s : c = {de(km)} km : 300.000 km/s ≈ {de(t, 2)} s.", "Zeit = Weg geteilt durch Geschwindigkeit.", nd=2)


# ================================================================ Chemie

ATOM = {"H": 1, "C": 12, "N": 14, "O": 16, "Na": 23, "Mg": 24, "Al": 27, "S": 32, "Cl": Decimal("35.5"), "K": 39,
        "Ca": 40, "Fe": 56, "Cu": Decimal("63.5"), "Zn": Decimal("65.4")}
COMPOUNDS = [  # Formel (Anzeige), Name, Bestandteile
    ("H₂O", "Wasser", {"H": 2, "O": 1}), ("CO₂", "Kohlenstoffdioxid", {"C": 1, "O": 2}),
    ("NaCl", "Natriumchlorid", {"Na": 1, "Cl": 1}), ("MgO", "Magnesiumoxid", {"Mg": 1, "O": 1}),
    ("CaCO₃", "Calciumcarbonat", {"Ca": 1, "C": 1, "O": 3}), ("NaOH", "Natriumhydroxid", {"Na": 1, "O": 1, "H": 1}),
    ("HCl", "Chlorwasserstoff", {"H": 1, "Cl": 1}), ("H₂SO₄", "Schwefelsäure", {"H": 2, "S": 1, "O": 4}),
    ("CH₄", "Methan", {"C": 1, "H": 4}), ("NH₃", "Ammoniak", {"N": 1, "H": 3}), ("O₂", "Sauerstoff", {"O": 2}),
    ("Fe₂O₃", "Eisen(III)-oxid", {"Fe": 2, "O": 3}), ("CuO", "Kupfer(II)-oxid", {"Cu": 1, "O": 1}),
    ("CaO", "Calciumoxid", {"Ca": 1, "O": 1}), ("Al₂O₃", "Aluminiumoxid", {"Al": 2, "O": 3}),
    ("MgCl₂", "Magnesiumchlorid", {"Mg": 1, "Cl": 2}), ("KCl", "Kaliumchlorid", {"K": 1, "Cl": 1}),
    ("SO₂", "Schwefeldioxid", {"S": 1, "O": 2}), ("Ca(OH)₂", "Calciumhydroxid", {"Ca": 1, "O": 2, "H": 2}),
]


def _molar(parts: dict) -> Decimal:
    return sum((Decimal(str(ATOM[e])) * n for e, n in parts.items()), Decimal(0))


def _masses_text(parts: dict) -> str:
    return ", ".join(f"M({e}) = {de(ATOM[e])} g/mol" for e in parts)


@gen("che.molare_masse", "chemie", "Molare Masse berechnen")
def _che_m(rng):
    f, name, parts = pick(rng, COMPOUNDS)
    mm = _molar(parts)
    sum_text = " + ".join(f"{n} · {de(ATOM[e])}" if n > 1 else de(ATOM[e]) for e, n in parts.items())
    return calc(f"Berechne die molare Masse von {name} ({f}). Gegeben: {_masses_text(parts)}.", mm, "g/mol",
                f"M({f}) = {sum_text} = {de(mm)} g/mol.", "Atommassen addieren, Indexzahlen beachten.")


@gen("che.stoffmenge", "chemie", "Stoffmenge aus der Masse")
def _che_n(rng):
    f, name, parts = pick(rng, COMPOUNDS)
    mm = _molar(parts)
    n = Fraction(rng.choice([1, 2, 3, 4, 5, 10]), rng.choice([1, 2, 10]))
    m = mm * Decimal(n.numerator) / Decimal(n.denominator)
    return calc(f"Wie viel Mol sind {de(m)} g {name} ({f})? Die molare Masse beträgt {de(mm)} g/mol.", n, "mol",
                f"n = m : M = {de(m)} g : {de(mm)} g/mol = {de(n)} mol.", "Stoffmenge = Masse geteilt durch molare Masse.")


@gen("che.masse", "chemie", "Masse aus der Stoffmenge")
def _che_mass(rng):
    f, name, parts = pick(rng, COMPOUNDS)
    mm = _molar(parts)
    n = Decimal(rng.choice([1, 2, 3, 5])) / rng.choice([1, 2, 10])
    return calc(f"Welche Masse haben {de(n)} mol {name} ({f})? M = {de(mm)} g/mol.", mm * n, "g",
                f"m = n · M = {de(n)} mol · {de(mm)} g/mol = {de(mm * n)} g.", "Masse = Stoffmenge mal molare Masse.")


@gen("che.massenanteil", "chemie", "Massenanteil eines Elements")
def _che_w(rng):
    f, name, parts = pick(rng, [c for c in COMPOUNDS if len(c[2]) >= 2])
    e = pick(rng, list(parts))
    mm = _molar(parts)
    part = Decimal(str(ATOM[e])) * parts[e]
    w = part / mm * 100
    return calc(f"Wie viel Prozent der Masse von {name} ({f}) entfallen auf das Element {e}? {_masses_text(parts)}. "
                f"Runde auf eine Nachkommastelle.", w, "%",
                f"M({f}) = {de(mm)} g/mol; Anteil {e}: {de(part)} g/mol : {de(mm)} g/mol · 100 % ≈ {de(w, 1)} %.",
                "Masse des Elements in der Formel geteilt durch die molare Masse, mal 100 %.", nd=1)


ELEMENTS = [  # Symbol, Name, Ordnungszahl, Massenzahl, Hauptgruppe, Periode
    ("H", "Wasserstoff", 1, 1, 1, 1), ("He", "Helium", 2, 4, 8, 1), ("Li", "Lithium", 3, 7, 1, 2),
    ("C", "Kohlenstoff", 6, 12, 4, 2), ("N", "Stickstoff", 7, 14, 5, 2), ("O", "Sauerstoff", 8, 16, 6, 2),
    ("F", "Fluor", 9, 19, 7, 2), ("Ne", "Neon", 10, 20, 8, 2), ("Na", "Natrium", 11, 23, 1, 3),
    ("Mg", "Magnesium", 12, 24, 2, 3), ("Al", "Aluminium", 13, 27, 3, 3), ("Si", "Silicium", 14, 28, 4, 3),
    ("P", "Phosphor", 15, 31, 5, 3), ("S", "Schwefel", 16, 32, 6, 3), ("Cl", "Chlor", 17, 35, 7, 3),
    ("Ar", "Argon", 18, 40, 8, 3), ("K", "Kalium", 19, 39, 1, 4), ("Ca", "Calcium", 20, 40, 2, 4),
]


@gen("che.atombau", "chemie", "Protonen, Neutronen, Elektronen")
def _che_atom(rng):
    sym, name, z, a, hg, per = pick(rng, ELEMENTS)
    kind = rng.randrange(3)
    if kind == 0:
        return calc(f"Ein {name}-Atom ({sym}) hat die Ordnungszahl {z} und die Massenzahl {a}. Wie viele Neutronen hat es?",
                    a - z, "", f"Neutronen = Massenzahl − Ordnungszahl = {a} − {z} = {a - z}.",
                    "Die Massenzahl zählt Protonen und Neutronen zusammen.")
    if kind == 1:
        return calc(f"Wie viele Elektronen hat ein ungeladenes {name}-Atom (Ordnungszahl {z})?", z, "",
                    f"Im ungeladenen Atom gibt es gleich viele Elektronen wie Protonen: {z}.",
                    "Ordnungszahl = Zahl der Protonen = Zahl der Elektronen im Atom.")
    return calc(f"{name} steht in der {hg}. Hauptgruppe und der {per}. Periode. Wie viele Außenelektronen hat ein {name}-Atom?",
                hg if sym != "He" else 2, "", f"Die Hauptgruppennummer gibt die Zahl der Außenelektronen an: {hg if sym != 'He' else 2}."
                + (" Helium ist die Ausnahme mit 2." if sym == "He" else ""), "Schau auf die Hauptgruppe.")


@gen("che.schalen", "chemie", "Schalenmodell")
def _che_shell(rng):
    sym, name, z, a, hg, per = pick(rng, ELEMENTS)
    return calc(f"Wie viele besetzte Elektronenschalen hat ein {name}-Atom? (Es steht in der {per}. Periode.)", per, "",
                f"Die Periodennummer gibt die Zahl der besetzten Schalen an: {per}.", "Periode = Zeile im PSE.")


IONS_POS = [("Na", "Natrium", 1), ("K", "Kalium", 1), ("Mg", "Magnesium", 2), ("Ca", "Calcium", 2), ("Al", "Aluminium", 3),
            ("Zn", "Zink", 2), ("Fe", "Eisen(III)", 3), ("Cu", "Kupfer(II)", 2)]
IONS_NEG = [("Cl", "chlorid", 1), ("O", "oxid", 2), ("S", "sulfid", 2), ("F", "fluorid", 1), ("Br", "bromid", 1)]
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def _formula(cat, cq, an, aq) -> tuple[str, str]:
    from math import gcd
    g = gcd(cq, aq)
    nc, na = aq // g, cq // g
    plain = f"{cat}{nc if nc > 1 else ''}{an}{na if na > 1 else ''}"
    return plain, plain.translate(SUB)


@gen("che.ionenformel", "chemie", "Verhältnisformel eines Salzes")
def _che_formula(rng):
    cat, cname, cq = pick(rng, IONS_POS)
    an, aname, aq = pick(rng, IONS_NEG)
    plain, pretty = _formula(cat, cq, an, aq)
    name = cname.split("(")[0] + ("(" + cname.split("(")[1] if "(" in cname else "") + aname
    ch = lambda q, s: ("" if q == 1 else str(q)) + s
    return {"format": "short",
            "q": f"Ein Salz besteht aus {cat}{ch(cq, '+')}-Ionen und {an}{ch(aq, '−')}-Ionen. Wie lautet die Verhältnisformel? "
                 f"(Zahlen einfach dahinter schreiben, z. B. MgCl2)",
            "answers": [pretty, plain], "exact": False, "strict": True,
            "explain": f"Die Ladungen müssen sich ausgleichen: {name} = {pretty}.",
            "hint": "Positive und negative Ladungen müssen zusammen null ergeben (kleinstes gemeinsames Vielfaches)."}


@gen("che.ionenladung", "chemie", "Ionenladung aus der Hauptgruppe")
def _che_charge(rng):
    sym, name, z, a, hg, per = pick(rng, [e for e in ELEMENTS if e[4] in (1, 2, 3, 6, 7) and e[0] != "H"])
    q = {1: "+", 2: "2+", 3: "3+", 6: "2−", 7: "−"}[hg]
    wrong = ["+", "2+", "3+", "2−", "−"]
    return mc(f"{name} steht in der {hg}. Hauptgruppe. Welche Ladung hat sein Ion meistens?", f"{sym}{q}",
              [f"{sym}{w}" for w in wrong],
              f"Atome der {hg}. Hauptgruppe {'geben ' + str(hg) if hg <= 3 else 'nehmen ' + str(8 - hg)} Elektron{'' if hg in (1, 7) else 'en'} "
              f"{'ab' if hg <= 3 else 'auf'} und erreichen so die Edelgaskonfiguration: {sym}{q}.",
              "Bis zur 3. Hauptgruppe werden Elektronen abgegeben, ab der 5. aufgenommen.")


@gen("che.ph", "chemie", "pH-Wert einordnen")
def _che_ph(rng):
    ph = rng.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])
    right = "sauer" if ph < 7 else "neutral" if ph == 7 else "basisch (alkalisch)"
    return mc(f"Eine Lösung hat den pH-Wert {ph}. Wie reagiert sie?", right,
              ["sauer", "neutral", "basisch (alkalisch)"],
              "pH unter 7 ist sauer, genau 7 neutral, über 7 basisch. Je weiter weg von 7, desto stärker.",
              "Die Mitte der pH-Skala ist 7.")


@gen("che.massenerhaltung", "chemie", "Gesetz von der Erhaltung der Masse")
def _che_mass_cons(rng):
    a = rng.choice([2, 3, 4, 5, 6, 8, 12, 24])
    b = rng.choice([1, 2, 3, 4, 8, 16])
    metal, prod = pick(rng, [("Magnesium", "Magnesiumoxid"), ("Eisen", "Eisenoxid"), ("Kupfer", "Kupferoxid")])
    return calc(f"{a} g {metal} reagieren vollständig mit {b} g Sauerstoff. Wie viel Gramm {prod} entstehen?", a + b, "g",
                f"Bei einer chemischen Reaktion bleibt die Masse erhalten: {a} g + {b} g = {a + b} g.",
                "Masse der Ausgangsstoffe = Masse der Reaktionsprodukte.")


# ================================================================ Geografie

@gen("geo.massstab", "geografie", "Maßstab: Karte → Wirklichkeit")
def _geo_scale(rng):
    m = rng.choice([10000, 25000, 50000, 100000, 200000, 500000, 1000000])
    cm = Decimal(rng.choice([1, 2, 3, 4, 5, 6, 8, 12])) / rng.choice([1, 1, 2])
    real_cm = cm * m
    km = real_cm / 100000
    return calc(f"Auf einer Karte im Maßstab 1 : {de(m)} sind zwei Orte {de(cm)} cm voneinander entfernt. "
                f"Wie weit sind sie in Wirklichkeit entfernt (in km)?", km, "km",
                f"{de(cm)} cm · {de(m)} = {de(real_cm)} cm = {de(km)} km (100.000 cm = 1 km).",
                "Kartenstrecke mal Maßstabszahl, dann in km umrechnen.")


@gen("geo.massstab_karte", "geografie", "Maßstab: Wirklichkeit → Karte")
def _geo_scale2(rng):
    m = rng.choice([25000, 50000, 100000, 250000, 500000, 1000000])
    cm = rng.choice([1, 2, 3, 4, 5, 6, 8, 10])
    km = Decimal(cm * m) / 100000
    return calc(f"Zwei Städte liegen {de(km)} km auseinander. Wie viele Zentimeter sind das auf einer Karte im Maßstab 1 : {de(m)}?",
                cm, "cm", f"{de(km)} km = {de(km * 100000)} cm; {de(km * 100000)} cm : {de(m)} = {cm} cm.",
                "Wirkliche Strecke in cm umrechnen und durch die Maßstabszahl teilen.")


CITIES = [("Berlin", 13), ("London", 0), ("Moskau", 38), ("Peking", 116), ("Tokio", 140), ("New York", -74),
          ("Rio de Janeiro", -43), ("Kairo", 31), ("Sydney", 151), ("Delhi", 77), ("Chicago", -88), ("Lima", -77)]


@gen("geo.ortszeit", "geografie", "Ortszeit über die Längengrade")
def _geo_time(rng):
    lon1 = rng.choice([0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, -15, -30, -45, -60, -75, -90, -105, -120])
    lon2 = rng.choice([x for x in range(-165, 180, 15) if x != lon1])
    h = rng.randint(6, 18)
    diff = (lon2 - lon1) // 15
    h2 = (h + diff) % 24
    ew = lambda x: f"{abs(x)}° {'Ost' if x > 0 else 'West'}" if x else "0° (Nullmeridian)"
    return calc(f"Am Ort A ({ew(lon1)}) ist es {h} Uhr Ortszeit. Wie spät ist es am Ort B ({ew(lon2)})? "
                f"Gib nur die volle Stunde an (0 bis 23).", h2, "Uhr",
                f"Die Erde dreht sich in 24 Stunden um 360°, also 15° pro Stunde. Unterschied: {abs(lon2 - lon1)}° = "
                f"{abs(diff)} Stunden. Im Osten ist es später, im Westen früher: {h} {'+' if diff > 0 else '−'} {abs(diff)} = {h2} Uhr.",
                "15 Längengrade = 1 Stunde. Nach Osten später, nach Westen früher.")


@gen("geo.halbkugel", "geografie", "Lage im Gradnetz")
def _geo_hemi(rng):
    lat = rng.choice([x for x in range(-70, 71, 5) if x])
    lon = rng.choice([x for x in range(-170, 171, 10) if x])
    ns = "Nordhalbkugel" if lat > 0 else "Südhalbkugel"
    ow = "Osthalbkugel" if lon > 0 else "Westhalbkugel"
    right = f"{ns} und {ow}"
    opts = [f"{a} und {b}" for a in ("Nordhalbkugel", "Südhalbkugel") for b in ("Osthalbkugel", "Westhalbkugel")]
    return mc(f"Ein Ort liegt bei {abs(lat)}° {'N' if lat > 0 else 'S'} und {abs(lon)}° {'O' if lon > 0 else 'W'}. "
              f"Auf welchen Halbkugeln liegt er?", right, opts,
              "N/S kommt vom Breitengrad (nördlich oder südlich vom Äquator), O/W vom Längengrad (östlich oder westlich vom Nullmeridian).",
              "Breite: Äquator. Länge: Nullmeridian durch Greenwich.")


CLIMATES = [  # Ort, Monatsmittel Temperatur (°C), Niederschlag (mm), grob nach Klimatabellen
    ("Erfurt", [-1, 0, 4, 8, 13, 16, 18, 18, 14, 9, 4, 1], [27, 26, 35, 41, 59, 70, 62, 58, 42, 33, 36, 34]),
    ("Rom", [8, 9, 11, 14, 18, 22, 25, 25, 22, 17, 13, 9], [70, 60, 55, 60, 40, 20, 15, 25, 70, 110, 100, 80]),
    ("Manaus", [26, 26, 26, 26, 27, 27, 27, 28, 28, 28, 28, 27], [260, 290, 310, 290, 230, 110, 70, 40, 60, 110, 160, 220]),
    ("Kairo", [14, 15, 18, 21, 25, 27, 28, 28, 26, 24, 20, 16], [5, 4, 4, 1, 1, 0, 0, 0, 0, 1, 3, 6]),
    ("Moskau", [-7, -6, -1, 6, 13, 17, 19, 17, 11, 5, -1, -5], [52, 41, 35, 37, 49, 80, 85, 82, 68, 71, 55, 52]),
]


@gen("geo.klimadiagramm", "geografie", "Klimadaten auswerten")
def _geo_climate(rng):
    place, temps, rain = pick(rng, CLIMATES)
    jitter = [rng.randint(-1, 1) for _ in range(12)]
    temps = [t + j for t, j in zip(temps, jitter)]
    months = "Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez".split()
    kind = rng.randrange(3)
    if kind == 0:
        total = sum(rain)
        return calc(f"Monatliche Niederschläge in {place} (mm): " + ", ".join(f"{m} {r}" for m, r in zip(months, rain))
                    + ". Wie hoch ist der Jahresniederschlag?", total, "mm",
                    f"Alle 12 Monate addieren: {total} mm.", "Jahresniederschlag = Summe aller Monate.")
    if kind == 1:
        amp = max(temps) - min(temps)
        return calc(f"Monatsmitteltemperaturen eines Ortes (°C): " + ", ".join(f"{m} {de(t)}" for m, t in zip(months, temps))
                    + ". Wie groß ist die Jahresschwankung (Temperaturamplitude)?", amp, "K",
                    f"Wärmster Monat {max(temps)} °C minus kältester Monat {min(temps)} °C = {amp} K.",
                    "Höchster minus niedrigster Monatswert.")
    mean = Fraction(sum(temps), 12)
    return calc(f"Monatsmitteltemperaturen eines Ortes (°C): " + ", ".join(f"{m} {de(t)}" for m, t in zip(months, temps))
                + ". Berechne die Jahresmitteltemperatur, gerundet auf eine Nachkommastelle.", mean, "°C",
                f"Summe {sum(temps)} °C : 12 ≈ {de(mean, 1)} °C.", "Alle 12 Werte addieren und durch 12 teilen.", nd=1)


@gen("geo.hoehentemperatur", "geografie", "Temperatur in der Höhe")
def _geo_height(rng):
    t0 = rng.randint(10, 30)
    h = rng.choice([500, 1000, 1500, 2000, 2500, 3000, 3500, 4000])
    t = Decimal(t0) - Decimal("0.6") * h / 100
    return calc(f"Im Tal (0 m) sind es {t0} °C. Pro 100 m Höhe nimmt die Temperatur um 0,6 °C ab. "
                f"Wie warm ist es auf einem Berg in {de(h)} m Höhe?", t, "°C",
                f"{de(h)} m : 100 = {h // 100}; {h // 100} · 0,6 °C = {de(Decimal('0.6') * h / 100)} °C; "
                f"{t0} °C − {de(Decimal('0.6') * h / 100)} °C = {de(t)} °C.",
                "Erst ausrechnen, wie viele 100-m-Stufen es sind.")


COUNTRIES = [("Deutschland", 84, 357), ("Frankreich", 68, 544), ("Polen", 37, 313), ("Niederlande", 18, 42),
             ("Ägypten", 112, 1002), ("Brasilien", 216, 8516), ("Japan", 124, 378), ("Indien", 1430, 3287),
             ("Australien", 27, 7692), ("Kanada", 40, 9985)]


@gen("geo.bevoelkerungsdichte", "geografie", "Bevölkerungsdichte")
def _geo_density(rng):
    name, mio, tkm2 = pick(rng, COUNTRIES)
    d = Fraction(mio * 1000, tkm2)
    return calc(f"{name} hat etwa {mio} Millionen Einwohner auf {de(tkm2 * 1000)} km². Wie groß ist die "
                f"Bevölkerungsdichte in Einwohnern pro km²? Runde auf ganze Zahlen.", d, "E/km²",
                f"{de(mio * 1000000)} : {de(tkm2 * 1000)} ≈ {de(d, 0)} Einwohner pro km².",
                "Einwohnerzahl geteilt durch Fläche.", nd=0)


@gen("geo.wachstum", "geografie", "Natürliches Bevölkerungswachstum")
def _geo_growth(rng):
    g = rng.randint(7, 40)
    s = rng.randint(5, 14)
    return calc(f"In einem Land kommen auf 1000 Einwohner im Jahr {g} Geburten und {s} Sterbefälle. "
                f"Wie groß ist das natürliche Wachstum in Promille?", g - s, "‰",
                f"Geburtenrate − Sterberate = {g} ‰ − {s} ‰ = {g - s} ‰." + (" Ein negativer Wert heißt: die Bevölkerung schrumpft." if g < s else ""),
                "Geburten minus Sterbefälle (je 1000 Einwohner).")


# ================================================================ Biologie

@gen("bio.vergroesserung", "biologie", "Vergrößerung am Mikroskop")
def _bio_mag(rng):
    ok = rng.choice([5, 10, 15])
    ob = rng.choice([4, 10, 40, 100])
    if rng.random() < 0.6:
        return calc(f"Ein Mikroskop hat ein Okular mit {ok}-facher und ein Objektiv mit {ob}-facher Vergrößerung. "
                    f"Wie stark ist die Gesamtvergrößerung?", ok * ob, "",
                    f"Gesamtvergrößerung = Okular · Objektiv = {ok} · {ob} = {ok * ob}-fach.",
                    "Die beiden Vergrößerungen werden multipliziert.")
    real = rng.choice([10, 20, 25, 50])  # µm
    total = ok * ob
    bild = Decimal(real * total) / 1000  # mm
    return calc(f"Unter dem Mikroskop ({total}-fach) erscheint eine Zelle {de(bild)} mm groß. Wie groß ist sie wirklich (in µm)?",
                real, "µm", f"{de(bild)} mm : {total} = {de(bild / total)} mm = {real} µm (1 mm = 1000 µm).",
                "Bildgröße durch Vergrößerung teilen, dann in µm umrechnen.")


@gen("bio.beine", "biologie", "Beine zählen: Insekten und Spinnen")
def _bio_legs(rng):
    ins = rng.randint(1, 6)
    sp = rng.randint(1, 5)
    i_name = pick(rng, ["Käfer", "Ameisen", "Bienen", "Marienkäfer", "Heuschrecken"])
    return calc(f"In einem Terrarium leben {ins} {i_name} und {sp} Spinnen. Wie viele Beine haben alle Tiere zusammen?",
                ins * 6 + sp * 8, "", f"Insekten haben 6 Beine, Spinnen 8: {ins} · 6 + {sp} · 8 = {ins * 6 + sp * 8}.",
                "Insekten: 3 Beinpaare. Spinnentiere: 4 Beinpaare.")


@gen("bio.bakterien", "biologie", "Bakterien vermehren sich")
def _bio_bact(rng):
    every = rng.choice([20, 30])
    hours = rng.choice([1, 2, 3])
    start = rng.choice([1, 2, 5, 10])
    k = hours * 60 // every
    return calc(f"Eine Bakterienart teilt sich unter guten Bedingungen alle {every} Minuten. Zu Beginn {'ist es ein Bakterium' if start == 1 else f'sind es {start} Bakterien'}. "
                f"Wie viele sind es nach {hours} Stunde{'n' if hours > 1 else ''}?", start * 2 ** k, "",
                f"In {hours * 60} Minuten gibt es {k} Teilungen. Jede verdoppelt: {start} · 2^{k} = {start * 2 ** k}.",
                "Bei jeder Teilung verdoppelt sich die Zahl.")


FOODS = [("Haferflocken", 1550), ("Vollkornbrot", 900), ("Apfel", 230), ("Banane", 380), ("Käse (Gouda)", 1500),
         ("Schokolade", 2250), ("Kartoffeln", 300), ("Joghurt", 250), ("Nudeln (gekocht)", 600)]


@gen("bio.energie", "biologie", "Energiegehalt von Lebensmitteln")
def _bio_energy(rng):
    name, kj = pick(rng, FOODS)
    g = rng.choice([20, 40, 50, 80, 120, 150, 200, 250])
    e = Fraction(kj * g, 100)
    return calc(f"100 g {name} enthalten etwa {kj} kJ. Wie viel Energie nimmt man mit {g} g auf? Runde auf ganze kJ.",
                e, "kJ", f"{kj} kJ : 100 · {g} = {de(e, 0)} kJ.", "Erst für 1 g ausrechnen, dann mit der Menge malnehmen.", nd=0)


@gen("bio.herz", "biologie", "Herzschläge zählen")
def _bio_heart(rng):
    puls = rng.choice([60, 65, 70, 75, 80, 90])
    if rng.random() < 0.5:
        mins = rng.choice([10, 15, 30, 60])
        return calc(f"Ein Herz schlägt {puls}-mal pro Minute. Wie oft schlägt es in {mins} Minuten?", puls * mins, "",
                    f"{puls} · {mins} = {puls * mins} Schläge.", "Schläge pro Minute mal Minuten.")
    vol = rng.choice([60, 70, 80])
    return calc(f"Bei jedem Schlag pumpt das Herz etwa {vol} ml Blut. Der Puls ist {puls} pro Minute. "
                f"Wie viele Liter Blut pumpt es in einer Minute?", Fraction(vol * puls, 1000), "l",
                f"{vol} ml · {puls} = {vol * puls} ml = {de(Fraction(vol * puls, 1000))} l.",
                "Schlagvolumen mal Puls, dann ml in l umrechnen (1000 ml = 1 l).")


# ================================================================ Deutsch

VERBS = [  # Infinitiv, Präteritum 3. Sg., Partizip II, Hilfsverb, Konjunktiv II 3. Sg. (stark) oder None
    ("gehen", "ging", "gegangen", "sein", "ginge"), ("kommen", "kam", "gekommen", "sein", "käme"),
    ("laufen", "lief", "gelaufen", "sein", "liefe"), ("fahren", "fuhr", "gefahren", "sein", "führe"),
    ("schwimmen", "schwamm", "geschwommen", "sein", "schwömme"), ("fliegen", "flog", "geflogen", "sein", "flöge"),
    ("springen", "sprang", "gesprungen", "sein", "spränge"), ("bleiben", "blieb", "geblieben", "sein", "bliebe"),
    ("schreiben", "schrieb", "geschrieben", "haben", "schriebe"), ("lesen", "las", "gelesen", "haben", "läse"),
    ("sehen", "sah", "gesehen", "haben", "sähe"), ("nehmen", "nahm", "genommen", "haben", "nähme"),
    ("geben", "gab", "gegeben", "haben", "gäbe"), ("finden", "fand", "gefunden", "haben", "fände"),
    ("singen", "sang", "gesungen", "haben", "sänge"), ("trinken", "trank", "getrunken", "haben", "tränke"),
    ("essen", "aß", "gegessen", "haben", "äße"), ("sprechen", "sprach", "gesprochen", "haben", "spräche"),
    ("helfen", "half", "geholfen", "haben", "hülfe"), ("denken", "dachte", "gedacht", "haben", None),
    ("bringen", "brachte", "gebracht", "haben", None), ("wissen", "wusste", "gewusst", "haben", "wüsste"),
    ("spielen", "spielte", "gespielt", "haben", None), ("lachen", "lachte", "gelacht", "haben", None),
    ("kaufen", "kaufte", "gekauft", "haben", None), ("arbeiten", "arbeitete", "gearbeitet", "haben", None),
    ("lernen", "lernte", "gelernt", "haben", None), ("malen", "malte", "gemalt", "haben", None),
    ("reisen", "reiste", "gereist", "sein", None), ("wandern", "wanderte", "gewandert", "sein", None),
    ("rufen", "rief", "gerufen", "haben", "riefe"), ("schlafen", "schlief", "geschlafen", "haben", "schliefe"),
    ("tragen", "trug", "getragen", "haben", "trüge"), ("ziehen", "zog", "gezogen", "haben", "zöge"),
    ("werfen", "warf", "geworfen", "haben", "würfe"), ("stehlen", "stahl", "gestohlen", "haben", "stähle"),
]
PERSONS = [("ich", "habe", "bin", "werde", "hatte", "war"), ("du", "hast", "bist", "wirst", "hattest", "warst"),
           ("er", "hat", "ist", "wird", "hatte", "war"), ("sie", "hat", "ist", "wird", "hatte", "war"),
           ("wir", "haben", "sind", "werden", "hatten", "waren"), ("ihr", "habt", "seid", "werdet", "hattet", "wart"),
           ("die Kinder", "haben", "sind", "werden", "hatten", "waren")]


@gen("deu.praeteritum", "deutsch", "Präteritum bilden")
def _deu_praet(rng):
    inf, praet, p2, aux, k2 = pick(rng, VERBS)
    who = pick(rng, ["sie", "er", "Mia", "Jonas"])
    return {"format": "short", "q": f"Bilde das Präteritum von „{inf}“ (3. Person Singular): gestern ___ {who}. "
                                    f"Schreibe nur die Verbform.",
            "answers": [praet], "exact": True, "strict": True,
            "explain": f"Leitformen: {inf} – {praet} – {p2}.", "hint": "Präteritum ist die einfache Vergangenheit (sie spielte, sie ging)."}


@gen("deu.zeitform", "deutsch", "Perfekt, Plusquamperfekt, Futur I")
def _deu_tense(rng):
    inf, praet, p2, aux, k2 = pick(rng, VERBS)
    pers, hab, bin, werde, hatte, war = pick(rng, PERSONS)
    tense = rng.choice(["Perfekt", "Plusquamperfekt", "Futur I"])
    if tense == "Perfekt":
        h, v = (hab if aux == "haben" else bin), p2
    elif tense == "Plusquamperfekt":
        h, v = (hatte if aux == "haben" else war), p2
    else:
        h, v = werde, inf
    cap = pers[0].upper() + pers[1:]
    return {"format": "cloze", "q": f"Bilde das {tense} von „{inf}“: {cap} ___ ___.",
            "gaps": [[h], [v]], "exact": True, "strict": True,
            "explain": f"{tense}: {cap} {h} {v}. " + ("Bei Verben der Bewegung oder Veränderung steht oft „sein“." if aux == "sein" and tense != "Futur I" else
                                                    "Futur I = „werden“ + Infinitiv." if tense == "Futur I" else ""),
            "hint": {"Perfekt": "haben/sein im Präsens + Partizip II", "Plusquamperfekt": "haben/sein im Präteritum + Partizip II",
                     "Futur I": "werden + Infinitiv"}[tense]}


@gen("deu.leitformen", "deutsch", "Leitformen")
def _deu_leit(rng):
    inf, praet, p2, aux, k2 = pick(rng, VERBS)
    return {"format": "cloze", "q": f"Ergänze die Leitformen: {inf} – ___ – ___",
            "gaps": [[praet], [p2]], "exact": True, "strict": True,
            "explain": f"{inf} – {praet} – {p2} ({'stark' if k2 else 'schwach'}es Verb).",
            "hint": "Infinitiv – Präteritum – Partizip II."}


@gen("deu.konjunktiv1", "deutsch", "Konjunktiv I in der indirekten Rede")
def _deu_k1(rng):
    inf, praet, p2, aux, k2 = pick(rng, VERBS)
    form = "sei" if inf == "sein" else ("wisse" if inf == "wissen" else inf[:-2] + "e" if inf.endswith("en") else inf[:-1] + "e")
    if inf.endswith("ern"):
        form = inf[:-1] + "e"  # wandere
    ich = "weiß" if inf == "wissen" else form
    who, pron = pick(rng, [("Der Trainer", "er"), ("Die Lehrerin", "sie"), ("Mein Freund", "er"), ("Die Ärztin", "sie")])
    obj = pick(rng, ["heute", "oft", "morgen", "gern"])
    return {"format": "short", "q": f"Setze in die indirekte Rede (Konjunktiv I): {who} sagt: „Ich {ich} {obj}.“ → "
                                    f"{who} sagt, {pron} ___ {obj}. Schreibe nur die Verbform.",
            "answers": [form], "exact": True, "strict": True,
            "explain": f"Konjunktiv I, 3. Person Singular: Verbstamm + e → {pron} {form}.",
            "hint": "Konjunktiv I: Stamm des Infinitivs + e (er gehe, er habe)."}


@gen("deu.konjunktiv2", "deutsch", "Konjunktiv II")
def _deu_k2(rng):
    inf, praet, p2, aux, k2 = pick(rng, [v for v in VERBS if v[4]])
    return {"format": "short", "q": f"Bilde den Konjunktiv II von „{inf}“: Wenn er Zeit hätte, ___ er mit. "
                                    f"Schreibe die einfache Form (ohne „würde“).",
            "answers": [k2], "exact": True, "strict": True,
            "explain": f"Konjunktiv II kommt vom Präteritum ({praet}), oft mit Umlaut und e: er {k2}. "
                       f"Ersatzform: er würde {inf}.",
            "hint": "Präteritum nehmen, Umlaut dazu (a → ä, o → ö, u → ü), e anhängen."}


ADJ = [("klein", "kleiner", "am kleinsten"), ("groß", "größer", "am größten"), ("alt", "älter", "am ältesten"),
       ("jung", "jünger", "am jüngsten"), ("gut", "besser", "am besten"), ("viel", "mehr", "am meisten"),
       ("hoch", "höher", "am höchsten"), ("nah", "näher", "am nächsten"), ("schnell", "schneller", "am schnellsten"),
       ("warm", "wärmer", "am wärmsten"), ("kalt", "kälter", "am kältesten"), ("dunkel", "dunkler", "am dunkelsten"),
       ("teuer", "teurer", "am teuersten"), ("klug", "klüger", "am klügsten"), ("kurz", "kürzer", "am kürzesten"),
       ("lang", "länger", "am längsten"), ("stark", "stärker", "am stärksten"), ("leise", "leiser", "am leisesten"),
       ("gern", "lieber", "am liebsten"), ("weit", "weiter", "am weitesten")]


@gen("deu.steigerung", "deutsch", "Adjektive steigern")
def _deu_adj(rng):
    pos, komp, sup = pick(rng, ADJ)
    return {"format": "cloze", "q": f"Steigere „{pos}“: {pos} – ___ – ___", "gaps": [[komp], [sup]], "exact": True,
            "strict": True, "explain": f"Positiv {pos}, Komparativ {komp}, Superlativ {sup}.",
            "hint": "Komparativ mit -er, Superlativ mit „am …sten“. Achte auf Umlaute und Ausnahmen."}


PASSIVE = [  # Täter (Dativ mit von), Objekt (Nominativ), Verb 3. Sg Präsens, Partizip II, Plural?
    ("Der Hausmeister", "vom Hausmeister", "die Heizung", "repariert", "repariert", False),
    ("Die Lehrerin", "von der Lehrerin", "die Hefte", "korrigiert", "korrigiert", True),
    ("Der Bäcker", "vom Bäcker", "das Brot", "backt", "gebacken", False),
    ("Die Feuerwehr", "von der Feuerwehr", "die Katze", "rettet", "gerettet", False),
    ("Der Koch", "vom Koch", "die Suppe", "kocht", "gekocht", False),
    ("Die Schüler", "von den Schülern", "das Klassenzimmer", "schmücken", "geschmückt", False),
    ("Der Gärtner", "vom Gärtner", "die Bäume", "schneidet", "geschnitten", True),
    ("Die Polizei", "von der Polizei", "der Dieb", "fasst", "gefasst", False),
    ("Der Postbote", "vom Postboten", "die Briefe", "bringt", "gebracht", True),
    ("Die Ärztin", "von der Ärztin", "der Patient", "untersucht", "untersucht", False),
    ("Mia", "von Mia", "das Fahrrad", "putzt", "geputzt", False),
    ("Der Trainer", "vom Trainer", "die Spieler", "lobt", "gelobt", True),
]


@gen("deu.passiv", "deutsch", "Aktiv in Passiv umformen")
def _deu_passive(rng):
    agent, von, obj, verb, p2, plural = pick(rng, PASSIVE)
    aux = "werden" if plural else "wird"
    art_acc = {"der ": "den "}.get(obj[:4], obj.split()[0] + " ")
    obj_acc = art_acc + obj.split(" ", 1)[1]
    o = obj[0].upper() + obj[1:]
    return {"format": "cloze", "q": f"Forme ins Passiv um: „{agent} {verb} {obj_acc}.“ → {o} ___ {von} ___.",
            "gaps": [[aux], [p2]], "exact": True, "strict": True,
            "explain": f"Vorgangspassiv Präsens: „werden“ + Partizip II. {o} {aux} {von} {p2}. "
                       f"Das Akkusativobjekt wird zum Subjekt, der Täter steht mit „von“.",
            "hint": "werden (passend zum neuen Subjekt) + Partizip II."}


NOUNS = [("der", "Hund", "er", "m"), ("die", "Katze", "sie", "f"), ("das", "Kind", "es", "n"), ("der", "Lehrer", "er", "m"),
         ("die", "Lehrerin", "sie", "f"), ("das", "Pferd", "es", "n"), ("der", "Vogel", "er", "m"), ("die", "Oma", "sie", "f"),
         ("das", "Mädchen", "es", "n"), ("der", "Junge", "er", "m")]
ADJS = ["kleine", "alte", "freche", "müde", "lustige", "neugierige"]
VERBS_S = [("findet", "den Ball", "einen Ball"), ("sucht", "den Schlüssel", "einen Schlüssel"),
           ("sieht", "den Vogel", "einen Vogel"), ("malt", "ein Bild", "ein Bild"), ("liest", "das Buch", "ein Buch")]
PLACES = ["im Garten", "am Morgen", "auf dem Hof", "hinter dem Haus", "in der Küche"]


@gen("deu.satzglieder", "deutsch", "Satzglieder bestimmen")
def _deu_sg(rng):
    art, noun, pron, g = pick(rng, NOUNS)
    adj = pick(rng, ADJS)
    verb, obj, _ = pick(rng, VERBS_S)
    place = pick(rng, PLACES)
    subj = f"{art.capitalize()} {adj} {noun}"
    sentence = f"{subj} {verb} {place} {obj}."
    parts = {"Subjekt": subj, "Prädikat": verb, "Akkusativobjekt": obj, "Adverbialbestimmung": place}
    ask = pick(rng, list(parts))
    right = parts[ask]
    return mc(f"Satz: „{sentence}“ Welches Satzglied ist das {ask}?", right, [v for k, v in parts.items() if k != ask],
              f"Subjekt (Wer?): {subj}; Prädikat: {verb}; Akkusativobjekt (Wen oder was?): {obj}; "
              f"Adverbialbestimmung (Wo oder wann?): {place}.",
              {"Subjekt": "Frage: Wer oder was?", "Prädikat": "Das Verb an zweiter Stelle.",
               "Akkusativobjekt": "Frage: Wen oder was?", "Adverbialbestimmung": "Frage: Wo? Wann? Wie?"}[ask])


@gen("deu.wortart", "deutsch", "Wortarten bestimmen")
def _deu_wa(rng):
    art, noun, pron, g = pick(rng, NOUNS)
    adj = pick(rng, ADJS)
    verb, obj, _ = pick(rng, VERBS_S)
    prep, rest = pick(rng, [("hinter", "dem Haus"), ("auf", "dem Hof"), ("in", "der Küche"), ("unter", "dem Tisch")])
    sentence = f"{art.capitalize()} {adj} {noun} {verb} {obj} {prep} {rest}."
    words = {"Artikel": art.capitalize(), "Adjektiv": adj, "Nomen": noun, "Verb": verb, "Präposition": prep}
    kind = pick(rng, list(words))
    return mc(f"Satz: „{sentence}“ Welche Wortart ist „{words[kind]}“?", kind, list(words),
              f"{words['Artikel']} = Artikel, {adj} = Adjektiv, {noun} = Nomen, {verb} = Verb, {prep} = Präposition.",
              "Nomen haben einen Artikel, Verben kann man beugen, Adjektive beschreiben Eigenschaften.")


@gen("deu.pronomen", "deutsch", "Personalpronomen einsetzen")
def _deu_pron(rng):
    art, noun, pron, g = pick(rng, NOUNS)
    verb = pick(rng, ["schläft", "lacht", "spielt", "wartet", "rennt"])
    return mc(f"Ersetze das Nomen durch ein Personalpronomen: „{art.capitalize()} {noun} {verb}.“ → „___ {verb}.“",
              pron.capitalize(), ["Er", "Sie", "Es", "Ihr"],
              f"„{art} {noun}“ ist {'männlich' if g == 'm' else 'weiblich' if g == 'f' else 'sächlich'}: {pron.capitalize()}. "
              f"Das Pronomen richtet sich nach dem grammatischen Geschlecht, nicht nach dem echten.",
              "der → er, die → sie, das → es.")


CLAUSES = [  # Hauptsatz, Konjunktion, Nebensatz
    ("Mia bleibt zu Hause", "weil", "sie krank ist"), ("Ich weiß", "dass", "du recht hast"),
    ("Wir gehen raus", "obwohl", "es regnet"), ("Er rief an", "als", "er angekommen war"),
    ("Du bekommst ein Eis", "wenn", "du aufräumst"), ("Sie lernt viel", "damit", "sie die Arbeit schafft"),
    ("Tom fragt", "ob", "wir mitkommen"), ("Ich warte", "bis", "der Bus kommt"),
    ("Das ist der Hund", "der", "immer bellt"), ("Lena freut sich", "weil", "die Ferien beginnen"),
]


@gen("deu.komma", "deutsch", "Komma zwischen Haupt- und Nebensatz")
def _deu_comma(rng):
    hs, kon, ns = pick(rng, CLAUSES)
    if rng.random() < 0.5:
        right = f"{hs}, {kon} {ns}."
        wrong = [f"{hs} {kon} {ns}.", f"{hs} {kon}, {ns}.", f"{hs}, {kon}, {ns}."]
    else:
        ns_first = kon.capitalize() + " " + ns
        verb, rest = hs.split(" ", 1)[1].split(" ", 1)[0], hs.split(" ", 1)
        subj, pred = rest[0], rest[1] if len(rest) > 1 else ""
        first_word, *more = pred.split(" ")
        main = f"{first_word} {subj.lower() if subj in ('Ich', 'Wir', 'Er', 'Sie', 'Du') else subj} {' '.join(more)}".strip()
        if kon in ("der", "ob", "dass"):  # Relativ- und ob-/dass-Sätze nicht nach vorn stellen
            right = f"{hs}, {kon} {ns}."
            wrong = [f"{hs} {kon} {ns}.", f"{hs} {kon}, {ns}.", f"{hs}, {kon}, {ns}."]
        else:
            right = f"{ns_first}, {main}."
            wrong = [f"{ns_first} {main}.", f"{kon.capitalize()}, {ns} {main}.", f"{ns_first}, {main.split(' ')[0]}, {' '.join(main.split(' ')[1:])}."]
    return mc("Welcher Satz ist richtig geschrieben?", right, wrong,
              f"Haupt- und Nebensatz werden durch ein Komma getrennt. Der Nebensatz beginnt mit „{kon}“, das Verb steht am Ende.",
              "Vor der Konjunktion (weil, dass, obwohl …) steht ein Komma, wenn der Nebensatz folgt.")


# ================================================================ Zuordnung zu den Katalogthemen

# ================================================================ Musik (0.1.53)
# Notenbilder aus tools/gen_schulstoff_bilder.py: noten_<v|b><Nr>[k|b], Nr 4 = unterste Linie, jede Nummer eine Tonstufe

TONES = "CDEFGAH"
STAFF_POS = {-2: "auf der ersten Hilfslinie unter dem System", -1: "direkt unter der untersten Linie",
             9: "direkt über der obersten Linie", 10: "auf der ersten Hilfslinie über dem System"}


def _staff_pos(step: int) -> str:
    if step in STAFF_POS:
        return STAFF_POS[step]
    n = step // 2 + 1
    return f"auf der {n}. Linie von unten" if step % 2 == 0 else f"im {n}. Zwischenraum von unten"


def _tone(clef: str, step: int) -> str:
    return TONES[(step + (2 if clef == "v" else 4)) % 7]


def _mus_note(rng, clef: str, name: str, anchor: str) -> dict:
    step = rng.randint(-2, 10)
    n = _tone(clef, step)
    q = f"Wie heißt diese Note im {name}?"
    explain, hint = f"Die Note liegt {_staff_pos(step)}. Im {name} ist das ein {n}.", f"{anchor} Zähle von dort weiter."
    if rng.random() < 0.5:
        t = {"format": "short", "q": q + " (nur der Buchstabe)", "answers": [n], "explain": explain, "hint": hint, "strict": True}
    else:
        t = mc(q, n, rng.sample([x for x in TONES if x != n], 3), explain, hint)
    return {**t, "image": f"noten_{clef}{step + 4:02d}"}


@gen("mus.note_violin", "musik", "Note im Violinschlüssel lesen")
def _mus_violin(rng):
    return _mus_note(rng, "v", "Violinschlüssel", "Das g' liegt auf der 2. Linie von unten.")


@gen("mus.note_bass", "musik", "Note im Bassschlüssel lesen")
def _mus_bass(rng):
    return _mus_note(rng, "b", "Bassschlüssel", "Das f liegt auf der 4. Linie von unten.")


SHARPS = {t: t.lower() + "is" for t in TONES}
FLATS = {"C": "ces", "D": "des", "E": "es", "F": "fes", "G": "ges", "A": "as", "H": "b"}


@gen("mus.note_vorzeichen", "musik", "Note mit Vorzeichen lesen")
def _mus_accidental(rng):
    step, acc = rng.randint(-2, 8), pick(rng, "kb")
    n = _tone("v", step)
    r = (SHARPS if acc == "k" else FLATS)[n]
    sign = "Das Kreuz erhöht den Ton um einen Halbton" if acc == "k" else "Das b erniedrigt den Ton um einen Halbton"
    extra = " Das erniedrigte H heißt im Deutschen B." if r == "b" else ""
    return {"format": "short", "q": "Wie heißt diese Note mit Vorzeichen im Violinschlüssel?", "answers": [r],
            "explain": f"Der Stammton ist {n}. {sign}: {r}.{extra}", "strict": True,
            "hint": "Bestimme erst den Stammton. Ein Kreuz (♯) erhöht, ein b (♭) erniedrigt.",
            "image": f"noten_v{step + 4:02d}{acc}"}


TOPICS = {
    "phy.dichte": "masse_dichte", "phy.dichte_masse": "masse_dichte", "phy.dichte_volumen": "masse_dichte",
    "phy.geschwindigkeit": "bewegung", "phy.weg": "bewegung", "phy.zeit": "bewegung", "phy.kmh_ms": "bewegung",
    "phy.gewichtskraft": "kraft", "phy.auflagedruck": "druck", "phy.ohm": "strom_spannung",
    "phy.wirkungsgrad": "energie", "phy.arbeit_leistung": "energie", "phy.waerme": "waerme",
    "phy.kelvin": "temperatur", "phy.reflexion": "licht", "phy.mittelwert": "protokoll", "phy.licht_laufzeit": "licht",
    "che.molare_masse": "stoffmenge", "che.stoffmenge": "stoffmenge", "che.masse": "stoffmenge",
    "che.massenanteil": "stoffmenge", "che.atombau": "atombau", "che.schalen": "atombau", "che.ionenformel": "salze",
    "che.ionenladung": "metalle", "che.ph": "saeuren", "che.massenerhaltung": "reaktion",
    "geo.massstab": "gradnetz", "geo.massstab_karte": "gradnetz", "geo.ortszeit": "gradnetz",
    "geo.halbkugel": "gradnetz", "geo.klimadiagramm": "klimadiagramme", "geo.hoehentemperatur": "klima",
    "geo.bevoelkerungsdichte": "bevoelkerung", "geo.wachstum": "bevoelkerung",
    "bio.vergroesserung": "mikroskop", "bio.beine": "insekten", "bio.bakterien": "bakterien_viren",
    "bio.energie": "ernaehrung", "bio.herz": "ernaehrung",
    "deu.praeteritum": "zeitformen", "deu.zeitform": "zeitformen", "deu.leitformen": "zeitformen",
    "deu.konjunktiv1": "konjunktiv", "deu.konjunktiv2": "konjunktiv", "deu.steigerung": "wortarten",
    "deu.passiv": "aktiv_passiv", "deu.satzglieder": "satzglieder", "deu.wortart": "wortarten",
    "deu.pronomen": "pronomen", "deu.komma": "komma",
    "mus.note_violin": "notennamen", "mus.note_bass": "notennamen", "mus.note_vorzeichen": "notennamen",
}


def pack_tasks(subject: str) -> list[dict]:
    """Die Generatoren eines Fachs als Paket-Aufgaben (Format gen); kommen beim Start mit in task_bank."""
    out = []
    for gid, g in GENS.items():
        if g["subject"] != subject:
            continue
        out.append({"id": "gen." + gid, "topic": TOPICS[gid], "format": "gen", "gen": gid,
                    "q": g["title"], "explain": "Aufgabe mit Zufallswerten: jedes Mal andere Zahlen bzw. Wörter."})
    return out


def example(gid: str) -> dict:
    """Ein festes Beispiel für die Elternansicht."""
    return generate(gid, random.Random(gid))
