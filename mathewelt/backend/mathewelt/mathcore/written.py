"""Schriftliches Rechnen wie im Heft: Stellenraster plus ausführlicher Rechenweg.

Ein Raster ist ein Dict ``{"cols": n, "rows": [...]}``. Jede Zeile hat
``cells`` (ein Zeichen pro Spalte, leer = frei), optional ``kind``
("carry" für kleine Überträge, "result" für das Ergebnis), ``line``
(Strich unter der Zeile: True für die ganze Breite oder [von, bis]) und
``note`` (kurze Erklärung rechts daneben). Das Frontend zeichnet daraus
Kästchen wie im Rechenheft.
"""

from __future__ import annotations


def _num(n: int) -> str:
    return str(n)


def _grid(cols: int) -> dict:
    return {"cols": cols, "rows": []}


def _row(grid: dict, placements: list[tuple[int, str]], **extra) -> dict:
    """placements: (letzte Spalte, Text) – Text endet rechtsbündig in dieser Spalte."""
    cells = [""] * grid["cols"]
    for end, text in placements:
        for i, ch in enumerate(reversed(text)):
            if not 0 <= end - i < len(cells):
                raise ValueError("Raster zu schmal")
            cells[end - i] = ch
    row = {"cells": cells, **{k: v for k, v in extra.items() if v not in (None, False, "")}}
    grid["rows"].append(row)
    return row


def _mult_one_digit(a: int, d: int) -> list[str]:
    """Kleine Schritte für a · d (eine Ziffer), von rechts nach links mit Merkzahl."""
    out = []
    carry = 0
    digits = [int(c) for c in str(a)]
    for i, x in enumerate(reversed(digits)):
        p = x * d + carry
        last = i == len(digits) - 1
        txt = f"{d} · {x} = {x * d}" + (f", plus gemerkte {carry} = {p}" if carry else "")
        if last:
            out.append(f"{txt}. Schreibe {p}.")
        else:
            carry, w = divmod(p, 10)
            out.append(f"{txt}. Schreibe {w}" + (f", merke {carry}." if carry else "."))
    return out


class _Steps:
    """Rechenweg mit Fortschritt: zu jedem Schritt merken, wie viel vom Raster schon zu sehen ist."""

    def __init__(self, grid: dict):
        self.grid = grid
        self.items: list[str] = []
        self.q = None  # Anzahl schon sichtbarer Ergebnisziffern (nur beim Teilen)
        grid["upto"] = []

    def add(self, text: str) -> None:
        self.items.append(text)
        self.grid["upto"].append([len(self.grid["rows"]), self.q])


def written_mult(a: int, b: int) -> tuple[dict, list[str]]:
    """Schriftliche Multiplikation (deutsche Schreibweise, mit der ersten Ziffer von b beginnen)."""
    sa, sb = str(a), str(b)
    top = sa + "·" + sb
    cols = len(top)
    g = _grid(cols)
    st = _Steps(g)
    _row(g, [(cols - 1, top)], line=True)
    st.add(f"Schreibe die Aufgabe nebeneinander: {a} · {b}. Darunter kommt ein Strich.")
    partials = []
    names = ["Erste", "Zweite", "Dritte", "Vierte"]
    for i, ch in enumerate(sb):
        d = int(ch)
        end = len(sa) + 1 + i  # Spalte dieser Ziffer von b
        p = a * d
        partials.append((end, p))
        where = "unter der " + ch + (" (eine Stelle weiter rechts als die Zeile darüber)" if i else "")
        st.add(f"{names[i] if i < 4 else str(i + 1) + '.'} Ziffer von {b} ist {d}. Rechne {a} · {d} von rechts nach links:")
        for x in _mult_one_digit(a, d):
            st.add("   " + x)
        _row(g, [(end, _num(p))], note=f"{a} · {d}")
        st.add(f"   Ergebnis {p}. Die letzte Ziffer steht genau {where}.")
    if len(partials) == 1:  # einstelliger Faktor: die Teilzeile ist schon das Ergebnis
        g["rows"][-1].update(kind="result", note=f"{a} · {b} = {a * b}")
        st.add(f"Ergebnis: {a * b}")
        return g, st.items
    # Spaltenweise addieren, Überträge klein darunter
    col_digits = {c: [] for c in range(cols)}
    for end, p in partials:
        for k, ch in enumerate(reversed(str(p))):
            col_digits[end - k].append(int(ch))
    carry = 0
    carries = {}
    add_steps = []
    stellen = ["Einer", "Zehner", "Hunderter", "Tausender", "Zehntausender", "Hunderttausender", "Millionen"]
    for k, c in enumerate(range(cols - 1, -1, -1)):
        ds = col_digits[c]
        if not ds and not carry:
            continue
        s = sum(ds) + carry
        parts = " + ".join(str(x) for x in ds) + (f" + {carry} (Übertrag)" if carry else "")
        new_carry, w = divmod(s, 10)
        name = stellen[k] if k < len(stellen) else f"{k + 1}. Stelle von rechts"
        more = any(col_digits[x] for x in range(c))
        if len(ds) == 1 and not carry:
            add_steps.append(f"   {name}: Hier steht nur die {ds[0]}. Schreibe {ds[0]}.")
        elif new_carry and more:
            add_steps.append(f"   {name}: {parts} = {s}. Schreibe {w}, Übertrag {new_carry}.")
            carries[c - 1] = str(new_carry)
        else:
            add_steps.append(f"   {name}: {parts} = {s}. Schreibe {s if not more else w}.")
            if new_carry and not more:
                new_carry = 0
        carry = new_carry
    if carries:
        _row(g, [(c, v) for c, v in carries.items()], kind="carry", note="Übertrag", line=True)
    else:
        g["rows"][-1]["line"] = True
    st.add("Jetzt addierst du die Zeilen Spalte für Spalte von rechts nach links. Überträge schreibst du klein darunter:")
    for x in add_steps:
        st.add(x)
    _row(g, [(cols - 1, _num(a * b))], kind="result", note="Summe")
    st.add(f"Ergebnis: {a * b}")
    return g, st.items


def written_div(n: int, d: int) -> tuple[dict, list[str]]:
    """Schriftliche Division wie im Heft (geht auf oder mit Rest)."""
    sn, sd = str(n), str(d)
    q, r_final = divmod(n, d)
    sq = str(q)
    off = 1  # Spalte 0 für das Minuszeichen
    top = sn + ":" + sd + "=" + sq
    cols = off + len(top)
    g = _grid(cols)
    g["qcols"] = list(range(cols - len(sq), cols))  # Ergebnisziffern, die nach und nach erscheinen
    st = _Steps(g)
    st.q = 0
    _row(g, [(off + len(top) - 1, top)])
    st.add(f"Schreibe {n} : {d} = und rechne von links nach rechts.")
    # Startzahl: so viele Ziffern, bis der Teiler hineinpasst
    j = 0
    cur = int(sn[0])
    while cur < d and j < len(sn) - 1:
        j += 1
        cur = cur * 10 + int(sn[j])
    if cur < d:
        st.q = len(sq)
        st.add(f"{d} passt nicht in {n}. Ergebnis 0 Rest {n}.")
        return g, st.items
    st.add(f"{d} passt nicht in {sn[:j]}. Nimm deshalb die ersten {j + 1} Ziffern: {cur}."
           if j > 0 else f"Beginne mit der ersten Ziffer: {cur}.")
    while True:
        qd = cur // d
        sub = qd * d
        rem = cur - sub
        end = off + j
        start = end - len(str(sub)) + 1
        _row(g, [(end, str(sub)), (start - 1, "−")], note=f"{qd} · {d} = {sub}", line=[start - 1, end])
        st.q += 1
        too_much = f", {qd + 1} · {d} = {(qd + 1) * d} wäre zu viel" if (qd + 1) * d > cur else ""
        st.add(f"Wie oft passt {d} in {cur}? {qd}-mal, denn {qd} · {d} = {sub}{too_much}. "
               f"Schreibe {qd} ins Ergebnis und {sub} darunter.")
        if j == len(sn) - 1:
            _row(g, [(end, str(rem))], kind="result", note="Rest")
            st.add(f"Ziehe ab: {cur} − {sub} = {rem}. Es gibt keine Ziffer mehr zum Herunterholen.")
            st.add(f"Ergebnis: {q}" + (f" Rest {r_final}" if r_final else ", Rest 0, die Aufgabe geht auf."))
            break
        j += 1
        nxt = int(sn[j])
        new = rem * 10 + nxt
        _row(g, [(off + j, str(new) if rem else str(nxt))], note=f"Rest {rem}, {nxt} herunterholen")
        st.add(f"Ziehe ab: {cur} − {sub} = {rem}. Hole die nächste Ziffer {nxt} herunter: {new}.")
        cur = new
    return g, st.items


def grid_text(grid: dict) -> list[str]:
    """Textform des Rasters (für Tests und zur Kontrolle)."""
    return ["".join(c or " " for c in r["cells"]).rstrip() for r in grid["rows"]]
