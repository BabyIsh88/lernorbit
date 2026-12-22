"""Rechenweg Zeile für Zeile prüfen (0.1.54): Terme umformen und lineare Gleichungen lösen.

Das Kind schreibt jede Umformung in eine eigene Zeile. Geprüft wird exakt, ohne Stichprobe und ohne KI:
  term      jede Zeile muss denselben Wert haben wie der Term aus der Aufgabe (gleiches Polynom)
  equation  jede Zeile muss eine lineare Gleichung mit derselben Lösung sein wie die Gleichung aus der Aufgabe

Gemeldet wird nur die erste Zeile, die nicht mehr stimmt; alles danach baut darauf auf.
Eine Zeile, die schon das fertige Ergebnis ist (``x = 3`` oder ein ganz zusammengefasster Term), wird vor dem
ersten Versuch nicht bewertet, sonst ließe sich das Ergebnis ohne Versuch ausprobieren.
"""

from __future__ import annotations

import re
from fractions import Fraction

from .algebra import Poly, p_add, p_const, p_degree, p_is_const, p_neg, normalize_term, parse_term, poly_text
from .numbers import parse_number

F = Fraction
MAX_LINES = 12
MAX_CHARS = 80
MAX_POWER = 4

_RE_FRAC = re.compile(r"\{\{f:(\d+)/(\d+)\}\}")
_RE_MIXED = re.compile(r"\{\{m:(\d+) (\d+)/(\d+)\}\}")


def _plain(markup: str) -> str:
    """Schreibweise der Aufgabe in lesbaren Text: {{f:13/2}} -> (13/2)."""
    s = _RE_MIXED.sub(r"(\1+\2/\3)", markup)
    return _RE_FRAC.sub(r"(\1/\2)", s)


def for_term(start: str) -> dict:
    """Angabe für ``Task.lines``: Term umformen."""
    if parse_term(_plain(start)) is None:
        raise ValueError(f"Starterm nicht lesbar: {start}")
    return {"kind": "term", "start": start}


def for_equation(start: str) -> dict:
    """Angabe für ``Task.lines``: lineare Gleichung mit genau einer Lösung."""
    eq = _equation(_plain(start))
    if isinstance(eq, str) or _root(eq) is None:
        raise ValueError(f"Startgleichung nicht lesbar: {start}")
    return {"kind": "equation", "start": start}


def variables(spec: dict) -> list[str]:
    """Buchstaben, die das Tastenfeld braucht."""
    return sorted(set(re.findall(r"[a-z]", _plain(spec["start"]))))


def clean_lines(lines) -> list[str]:
    """Eingereichte Zeilen: nur Text, leere Zeilen weg, begrenzte Länge und Anzahl."""
    if not isinstance(lines, (list, tuple)):
        return []
    out = [x.strip() for x in lines[:MAX_LINES * 2] if isinstance(x, str)]
    return [x[:MAX_CHARS] for x in out if x][:MAX_LINES]


# ---------------------------------------------------------------- Einlesen

def _side(text: str) -> Poly | None:
    p = parse_term(text)
    if p is not None:
        return p.poly
    n = parse_number(text)  # gemischte Zahl wie 3 1/2
    return p_const(n.value) if n else None


def _unusable(text: str, allowed: list[str]) -> str | None:
    """Fremde Buchstaben und hohe Hochzahlen vor dem Rechnen abweisen (Ausmultiplizieren kann sonst ewig dauern)."""
    s = normalize_term(text)
    foreign = sorted(set(re.findall(r"[a-z]", s)) - set(allowed))
    if foreign:
        return f"Der Buchstabe {foreign[0]} kommt in der Aufgabe nicht vor."
    if any(int(n[:3]) > MAX_POWER for n in re.findall(r"\^\s*(\d+)", s)):
        return "Die Hochzahl ist zu groß."
    return None


def _equation(text: str) -> tuple[Poly, Poly] | str:
    """(linke, rechte Seite) oder eine Erklärung, was an der Zeile nicht lesbar ist."""
    text = text.split("|")[0]  # „3x = 9 | : 3“: die notierte Umformung zählt nicht mit
    parts = text.split("=")
    if len(parts) == 1:
        return "Hier fehlt das Gleichheitszeichen."
    if len(parts) > 2:
        return "Schreib nur ein Gleichheitszeichen in eine Zeile."
    left, right = _side(parts[0]), _side(parts[1])
    if left is None or right is None:
        return "Das kann ich nicht lesen. Schreib zum Beispiel 3x + 4 = 10."
    for poly in (left, right):
        if p_degree(poly) > 1:
            return "Hier steht x mit einer Hochzahl. Für diese Gleichung brauchst du das nicht."
    return left, right


def _root(eq: tuple[Poly, Poly]) -> Fraction | None:
    """Lösung der linearen Gleichung; None, wenn x wegfällt."""
    d = p_add(eq[0], p_neg(eq[1]))
    a = d.get((("x", 1),), F(0))
    return -d.get((), F(0)) / a if a else None


def _equation_final(eq: tuple[Poly, Poly], text: str) -> str | None:
    """Text der Lösung, wenn die Zeile „x = Zahl“ heißt (auch „Zahl = x“)."""
    parts = [p.strip() for p in text.split("|")[0].split("=")]
    for a, b in ((0, 1), (1, 0)):
        if parts[a].lower() == "x" and p_is_const(eq[b]) and (parse_number(parts[b]) or parse_term(parts[b])):
            return parts[b]
    return None


# ---------------------------------------------------------------- Hinweise zur ersten falschen Zeile

def _signed(p: Poly) -> str:
    t = poly_text(p)
    return f"− {t[1:]}" if t.startswith("−") else f"+ {t}"


def _factor(old: Poly, new: Poly) -> Fraction | None:
    """k mit new = k · old (k ungleich 0 und 1), sonst None."""
    if not old or set(old) != set(new):
        return None
    ks = {new[m] / old[m] for m in old}
    k = ks.pop()
    return k if not ks and k != 1 else None


def _times(k: Fraction) -> str:
    from .numbers import plain
    if abs(k) < 1 and k.numerator in (1, -1):
        return f"durch {plain(F(k.denominator) * k.numerator)} geteilt"
    return f"mit {plain(k)} malgenommen"


def _hint_equation(prev: tuple[Poly, Poly], cur: tuple[Poly, Poly]) -> str:
    if _root(cur) is None:
        return "Hier ist das x verschwunden. Prüfe, was du auf beiden Seiten gerechnet hast."
    dl, dr = p_add(cur[0], p_neg(prev[0])), p_add(cur[1], p_neg(prev[1]))
    if not dl or not dr:
        same, other = ("Links", "rechts") if not dl else ("Rechts", "links")
        return (f"{same} hat sich nichts geändert, {other} aber schon. Schau {other} noch einmal hin: "
                "Vorzeichen, Klammer, Zusammenfassen? Oder fehlt der Schritt auf der anderen Seite?")
    kl, kr = _factor(prev[0], cur[0]), _factor(prev[1], cur[1])
    if kl is not None and not p_is_const(prev[0]):
        return f"Links hast du {_times(kl)}. Rechts musst du genau dasselbe rechnen, und zwar mit jedem Glied."
    if kr is not None and not p_is_const(prev[1]):
        return f"Rechts hast du {_times(kr)}. Links musst du genau dasselbe rechnen, und zwar mit jedem Glied."
    if len(dl) == 1 and len(dr) == 1:
        return (f"Links hast du {_signed(dl)} gerechnet, rechts aber {_signed(dr)}. "
                "Auf beiden Seiten muss dasselbe passieren.")
    return "Vergleiche mit der Zeile davor: Hast du auf beiden Seiten dasselbe gerechnet?"


def _kind_of(mono) -> str:
    return f"{poly_text({mono: F(1)})}-Glied" if mono else "die Zahl ohne Buchstaben"


def _hint_term(want: Poly, got: Poly) -> str:
    bad = [m for m in {**want, **got} if want.get(m, F(0)) != got.get(m, F(0))]
    if len(bad) == 1:
        m = bad[0]
        name = _kind_of(m)
        name = f"das {name}" if m else name
        if want.get(m) and got.get(m) == -want[m]:
            return f"Schau auf {name}: Da stimmt das Vorzeichen nicht."
        return f"Schau auf {name}. Der Rest passt noch."
    return "Vergleiche mit der Zeile davor: Vorzeichen, Klammern und gleichartige Glieder."


# ---------------------------------------------------------------- Prüfen

def _is_final_term(parsed, form: str) -> bool:
    """Sieht die Zeile schon aus wie ein fertiges Ergebnis (egal ob richtig)?"""
    if form == "factored":
        return parsed.factored
    return not parsed.has_paren and parsed.summands == max(1, len(parsed.poly))


def check_lines(spec: dict, form: str, lines: list[str], judge_final: bool) -> dict:
    """Prüft die Zeilen von oben nach unten.

    Rückgabe: ``status`` (empty | unreadable | wrong | ok | final_open | complete), ``bad`` (Index der ersten Zeile,
    die nicht stimmt), ``marks`` je Zeile (ok | bad | open | after), ``message`` und ``final`` (Ergebnis zum Übernehmen).
    ``judge_final``: auch fertige Ergebnisse bewerten (erst nach dem ersten eigenen Versuch).
    """
    marks = ["after"] * len(lines)
    out = {"status": "empty", "bad": None, "marks": marks, "message": "Schreib zuerst eine Zeile.", "final": None}
    if not lines:
        return out
    equation = spec["kind"] == "equation"
    start = _plain(spec["start"])
    want = _equation(start) if equation else parse_term(start).poly
    root = _root(want) if equation else None
    prev = want
    allowed = variables(spec)

    def stop(i: int, status: str, text: str) -> dict:
        marks[i] = "bad"
        head = f"Zeile {i + 1} kann ich nicht prüfen." if status == "unreadable" else f"In Zeile {i + 1} stimmt etwas nicht mehr."
        return {**out, "status": status, "bad": i, "message": f"{head} {text}"}

    final_open = False
    for i, line in enumerate(lines):
        final = None
        bad_input = _unusable(line.split("|")[0], allowed)
        if bad_input:
            return stop(i, "unreadable", bad_input)
        if equation:
            cur = _equation(line)
            if isinstance(cur, str):
                return stop(i, "unreadable", cur)
            final = _equation_final(cur, line)
            right = _root(cur) == root
            hint = None if right else _hint_equation(prev, cur)
        else:
            cur, right, hint = prev, True, None
            parts = [p for p in line.split("=") if p.strip()] or [""]  # „= 7x + 5“ oder „4x + 3x = 7x“
            for part in parts:
                p = parse_term(part)
                if p is None:
                    return stop(i, "unreadable", "Schreib einen Term, zum Beispiel 3x + 4.")
                cur = p.poly
                final = part.strip() if part is parts[-1] and _is_final_term(p, form) else None
                if cur != want and right and not (final is not None and not judge_final):
                    right, hint = False, _hint_term(want, cur)
        out["final"] = final
        if final is not None and not judge_final and (equation or right):
            marks[i] = "open"
            final_open = True
            prev = cur
            continue
        if not right:
            return stop(i, "wrong", hint)
        marks[i] = "ok"
        prev = cur
    if final_open:
        n = marks.count("ok")
        return {**out, "status": "final_open", "message":
                ("Dein Rechenweg stimmt bis hierher. " if n else "") +
                "Ob das Ergebnis stimmt, siehst du mit „Antwort prüfen“."}
    if out["final"] is not None:
        return {**out, "status": "complete", "message": "Alle Zeilen stimmen!"}
    return {**out, "status": "ok", "message": "Bis hierher stimmt alles. Rechne weiter!"}
