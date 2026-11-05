"""Vollständige Rechenwege für Brüche und gemischte Zahlen.

Die Bausteine liefern Schritte zum Durchklicken. Ein Schritt mit drei
Leerzeichen am Anfang ist ein Teilschritt und wird eingerückt angezeigt.
``Way`` merkt sich außerdem, ab welchem Schritt das Ergebnis zu sehen ist
(``reveal``), damit die App den Weg vor dem letzten Versuch nur bis davor zeigt.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from .numbers import fm, frac_markup, mixed_markup

SUB = "   "

_NAMES = {2: "Halbe", 3: "Drittel", 4: "Viertel", 5: "Fünftel", 6: "Sechstel", 7: "Siebtel", 8: "Achtel",
          9: "Neuntel", 10: "Zehntel", 11: "Elftel", 12: "Zwölftel", 13: "Dreizehntel", 14: "Vierzehntel",
          15: "Fünfzehntel", 16: "Sechzehntel", 17: "Siebzehntel", 18: "Achtzehntel", 19: "Neunzehntel",
          20: "Zwanzigstel", 24: "Vierundzwanzigstel", 25: "Fünfundzwanzigstel", 30: "Dreißigstel",
          40: "Vierzigstel", 50: "Fünfzigstel", 100: "Hundertstel", 1000: "Tausendstel"}


def fx(n: int, d: int) -> str:
    """Bruch-Markup ohne Kürzen (negatives Vorzeichen vor dem Bruch)."""
    return frac_markup(abs(n), d, n < 0)


def teile(d: int) -> str:
    """Name der Bruchteile: 4 -> Viertel. Unbekannte Nenner: „Teile“."""
    return _NAMES.get(d, "Teile")


def divisors(n: int) -> list[int]:
    n = abs(n)
    return [k for k in range(1, n + 1) if n % k == 0]


def lcm(a: int, b: int) -> int:
    return a * b // gcd(a, b)


class Way:
    """Rechenweg mit Merker, ab welchem Schritt das Ergebnis dasteht."""

    def __init__(self):
        self.steps: list[str] = []
        self.reveal: int | None = None

    def add(self, *texts: str) -> "Way":
        self.steps.extend(texts)
        return self

    def result_here(self) -> "Way":
        """Der nächste Schritt verrät das Ergebnis (nur der erste Aufruf zählt)."""
        if self.reveal is None:
            self.reveal = len(self.steps)
        return self

    def apply(self, task):
        task.steps = self.steps
        task.reveal = self.reveal
        return task

    # ---------------------------------------------------------- Bausteine

    def mixed_to_improper(self, w: int, n: int, d: int, title: bool = True) -> int:
        """Gemischte Zahl w n/d in einen unechten Bruch. Gibt den neuen Zähler zurück."""
        N = w * d + n
        m = mixed_markup(Fraction(N, d))
        if title:
            self.add(f"Wandle {m} in einen Bruch um:")
        self.add(f"{SUB}Ein Ganzes sind {fx(d, d)}. " + (f"{w} Ganze sind {w} · {d} = {w * d} {teile(d)}, also {fx(w * d, d)}." if w != 1 else f"Das sind {d} {teile(d)}."),
                 f"{SUB}Dazu kommen noch {fx(n, d)}: {w * d} + {n} = {N}. Der Nenner {d} bleibt.",
                 f"{SUB}Also ist {m} = {fx(N, d)}.")
        return N

    def improper_to_mixed(self, N: int, d: int, title: bool = True) -> None:
        """Unechter Bruch N/d (N > d) als gemischte Zahl."""
        w, r = divmod(N, d)
        if title:
            self.add(f"Wandle {fx(N, d)} in eine gemischte Zahl um:")
        self.add(f"{SUB}Wie viele Ganze stecken in {fx(N, d)}? Rechne {N} : {d} = {w} Rest {r}, "
                 f"denn {w} · {d} = {w * d} und {N} − {w * d} = {r}.")
        if r == 0:
            self.add(f"{SUB}Es bleibt kein Rest. Also ist {fx(N, d)} = {w}.")
            return
        self.add(f"{SUB}Die {w} sind die Ganzen. Der Rest {r} kommt in den Zähler, der Nenner {d} bleibt.",
                 f"{SUB}Also ist {fx(N, d)} = {mixed_markup(Fraction(N, d))}.")

    def reduce(self, n: int, d: int, must: bool = False) -> tuple[int, int]:
        """Vollständig kürzen mit Teilerlisten. Gibt (Zähler, Nenner) nach dem Kürzen zurück."""
        g = gcd(abs(n), d)
        if g == 1:
            if must:
                self.add(f"{fx(n, d)} lässt sich nicht kürzen: {abs(n)} und {d} haben außer 1 keinen gemeinsamen Teiler.")
            return n, d
        self.add(f"Kürze {fx(n, d)} so weit wie möglich:")
        if abs(n) <= 120 and d <= 120:
            tn, td = divisors(n), divisors(d)
            common = [x for x in tn if x in td]
            self.add(f"{SUB}Teiler von {abs(n)}: {', '.join(map(str, tn))}",
                     f"{SUB}Teiler von {d}: {', '.join(map(str, td))}",
                     f"{SUB}Gemeinsame Teiler: {', '.join(map(str, common))}. Der größte ist {g}.")
        else:
            # Große Zahlen: Schritt für Schritt mit kleinen Teilern kürzen
            a, b = abs(n), d
            while gcd(a, b) > 1:
                p = next(q for q in range(2, gcd(a, b) + 1) if a % q == 0 and b % q == 0)
                self.add(f"{SUB}Beide sind durch {p} teilbar: {a} : {p} = {a // p} und {b} : {p} = {b // p}. "
                         f"Also {fx(a, b)} = {fx(a // p, b // p)}.")
                a, b = a // p, b // p
            self.add(f"{SUB}Zusammen hast du durch {g} geteilt: {abs(n)} : {g} = {a} und {d} : {g} = {b}.",
                     f"{SUB}Also ist {fx(n, d)} = {fx(n // g, d // g) if d // g != 1 else str(n // g).replace('-', '−')}.")
            return n // g, d // g
        self.add(f"{SUB}Teile Zähler und Nenner durch {g}: {abs(n)} : {g} = {abs(n) // g} und {d} : {g} = {d // g}.",
                 f"{SUB}Also ist {fx(n, d)} = {fx(n // g, d // g) if d // g != 1 else str(n // g).replace('-', '−')}.")
        return n // g, d // g

    def common_denominator(self, d1: int, d2: int) -> int:
        """Kleinsten gemeinsamen Nenner über die Vielfachen des größeren Nenners finden."""
        m = lcm(d1, d2)
        big, small = max(d1, d2), min(d1, d2)
        if m == big:
            self.add(f"Gemeinsamer Nenner: {big} ist durch {small} teilbar ({big} : {small} = {big // small}). "
                     f"Der gemeinsame Nenner ist also {big}.")
            return m
        mult = [big * k for k in range(1, m // big + 1)]
        self.add("Suche einen gemeinsamen Nenner. Schreibe die Vielfachen des größeren Nenners auf, "
                 f"bis eins auch durch {small} teilbar ist:",
                 f"{SUB}Vielfache von {big}: {', '.join(map(str, mult))}",
                 f"{SUB}{m} : {small} = {m // small}, das geht auf. Der gemeinsame Nenner ist {m}.")
        return m

    def expand(self, n: int, d: int, m: int) -> int:
        """Bruch n/d auf den Nenner m erweitern. Gibt den neuen Zähler zurück."""
        k = m // d
        if k == 1:
            self.add(f"{SUB}{fx(n, d)} hat schon den Nenner {m} und bleibt so.")
            return n
        self.add(f"{SUB}{fx(n, d)}: {m} : {d} = {k}. Erweitere mit {k}: Zähler {n} · {k} = {n * k}, "
                 f"Nenner {d} · {k} = {m}. Also {fx(n, d)} = {fx(n * k, m)}.")
        return n * k

    def finish(self, n: int, d: int, mixed: bool = False) -> None:
        """Ergebnis kürzen und, wenn es größer als 1 ist, auch als gemischte Zahl schreiben."""
        n, d = self.reduce(n, d)
        res = Fraction(n, d)
        if d != 1 and n > d:
            self.improper_to_mixed(n, d, title=True)
        text = fm(res)
        if d != 1 and abs(n) > d:
            text = f"{mixed_markup(res)} = {fm(res)}" if mixed else f"{fm(res)} = {mixed_markup(res)}"
        self.add(f"Ergebnis: {text}")
