"""Schriftliches Rechnen wie im Heft: Stellenraster plus vollständiger Rechenweg.

Ein Raster ist ein Dict ``{"v": 2, "cols": n, "rows": [...], "focus": [...], "reveal": k}``.
Jede Zeile hat ``cells`` (ein Zeichen pro Spalte, leer = frei) und ``at``
(pro Kästchen der Schritt, in dem die Ziffer geschrieben wird). Optional:
``kind`` ("carry" für kleine Überträge, "result" für das Ergebnis), ``line``
(Strich unter der Zeile: True für die ganze Breite oder [von, bis]) mit
``line_at``, und ``note`` (kurze Erklärung rechts daneben) mit ``note_at``.

``focus`` enthält pro Schritt die Kästchen ``[zeile, spalte]``, mit denen in
diesem Schritt gerechnet wird; das Frontend hebt sie farbig hervor. ``reveal``
ist der erste Schritt, der das Ergebnis verrät: vor dem letzten Versuch zeigt
die App den Rechenweg nur bis davor.

So entsteht das Raster beim Durchklicken Ziffer für Ziffer, genau in der
Reihenfolge, in der man im Heft rechnet.
"""

from __future__ import annotations

ORDINAL = ["erste", "zweite", "dritte", "vierte", "fünfte", "sechste"]
STELLEN = ["Einer", "Zehner", "Hunderter", "Tausender", "Zehntausender", "Hunderttausender",
           "Millionen", "Zehnmillionen"]


class _Builder:
    """Raster plus Rechenweg. Erst ``step()``, dann die Ziffern dieses Schritts mit ``put()``."""

    def __init__(self, cols: int):
        self.grid = {"v": 2, "cols": cols, "rows": [], "focus": []}
        self.steps: list[str] = []

    @property
    def k(self) -> int:
        return len(self.steps) - 1

    def row(self, **extra) -> int:
        cols = self.grid["cols"]
        self.grid["rows"].append({"cells": [""] * cols, "at": [None] * cols,
                                  **{k: v for k, v in extra.items() if v not in (None, False, "")}})
        return len(self.grid["rows"]) - 1

    def step(self, text: str, focus=()) -> int:
        self.steps.append(text)
        self.grid["focus"].append([list(x) for x in focus])
        return self.k

    def put(self, r: int, end: int, text: str) -> list[tuple[int, int]]:
        """Text rechtsbündig bis Spalte ``end`` in Zeile ``r`` schreiben (im aktuellen Schritt)."""
        row = self.grid["rows"][r]
        placed = []
        for i, ch in enumerate(reversed(text)):
            c = end - i
            if not 0 <= c < self.grid["cols"]:
                raise ValueError("Raster zu schmal")
            row["cells"][c] = ch
            row["at"][c] = max(self.k, 0)
            placed.append((r, c))
        return placed

    def note(self, r: int, text: str) -> None:
        self.grid["rows"][r].update(note=text, note_at=max(self.k, 0))

    def line(self, r: int, span=True) -> None:
        self.grid["rows"][r].update(line=span, line_at=max(self.k, 0))

    def done(self, reveal: int) -> tuple[dict, list[str]]:
        self.grid["reveal"] = reveal
        return self.grid, self.steps


def _cells(r: int, end: int, length: int) -> list[tuple[int, int]]:
    return [(r, c) for c in range(end - length + 1, end + 1)]


# ------------------------------------------------------------------ Malnehmen

def written_mult(a: int, b: int) -> tuple[dict, list[str]]:
    """Schriftliche Multiplikation (deutsche Schreibweise, mit der ersten Ziffer von b beginnen).

    Jede Ziffer jeder Teilzeile ist ein eigener Schritt mit Merkzahl, danach wird
    Spalte für Spalte addiert.
    """
    sa, sb = str(a), str(b)
    top = sa + "·" + sb
    cols = len(top)
    W = _Builder(cols)
    r_top = W.row()
    W.step(f"Schreibe die Aufgabe nebeneinander: {a} · {b}. Darunter ziehst du einen Strich.")
    W.put(r_top, cols - 1, top)
    W.line(r_top)
    a_cell = {k: (r_top, len(sa) - 1 - k) for k in range(len(sa))}  # k-te Ziffer von a von rechts
    multi = len(sb) > 1
    partial_rows = []
    partials = []
    for i, ch in enumerate(sb):
        d = int(ch)
        end = len(sa) + 1 + i  # Spalte dieser Ziffer von b: dort steht die letzte Ziffer der Teilzeile
        r = W.row(note=None)
        partial_rows.append(r)
        partials.append((end, a * d))
        name = ORDINAL[i] if i < len(ORDINAL) else f"{i + 1}."
        shift = "" if i == 0 else " Diese Zeile beginnt eine Stelle weiter rechts als die Zeile darüber."
        if multi:
            intro = f"Jetzt kommt die {name} Ziffer von {b}: die {d}. Du rechnest {a} · {d}, immer von rechts nach links."
        else:
            intro = f"Du rechnest {a} · {d}, immer von rechts nach links."
        W.step(f"{intro} Die erste Ziffer, die du ausrechnest, schreibst du genau unter die {d}.{shift}",
               focus=[(r_top, end)])
        if i == 0 or not multi:
            first_digit_step = W.k + 1
        carry = 0
        digits = [int(c) for c in reversed(sa)]
        for k, x in enumerate(digits):
            p = x * d + carry
            last = k == len(digits) - 1
            plus = f" Dazu die gemerkte {carry}: {x * d} + {carry} = {p}." if carry else ""
            stelle = STELLEN[k] if k < len(STELLEN) else f"{k + 1}. Stelle"
            if last:
                txt = f"   {stelle}: {d} · {x} = {x * d}.{plus} Das ist die letzte Ziffer, also schreibst du {p} hin."
                carry_new, w_ = 0, p
            else:
                carry_new, w_ = divmod(p, 10)
                keep = f" Schreibe {w_}, merke {carry_new}." if carry_new else f" Schreibe {w_}."
                txt = f"   {stelle}: {d} · {x} = {x * d}.{plus}{keep}"
            W.step(txt, focus=[a_cell[k], (r_top, end)])
            W.put(r, end - k, str(w_))
            carry = carry_new
        W.step(f"   Fertig mit der {d}: {a} · {d} = {a * d}.", focus=_cells(r, end, len(str(a * d))))
        W.note(r, f"{a} · {d}")
    if not multi:  # einstelliger Faktor: die Teilzeile ist schon das Ergebnis
        r = partial_rows[0]
        W.grid["rows"][r]["kind"] = "result"
        W.step(f"Ergebnis: {a} · {b} = {a * b}", focus=_cells(r, cols - 1, len(str(a * b))))
        W.note(r, f"{a} · {b} = {a * b}")
        return W.done(first_digit_step)

    # Spaltenweise addieren, Überträge klein in eine eigene Zeile
    col_digits: dict[int, list[tuple[int, int]]] = {c: [] for c in range(cols)}  # Spalte -> [(Zeile, Ziffer)]
    for r, (end, p) in zip(partial_rows, partials):
        for k, ch in enumerate(reversed(str(p))):
            col_digits[end - k].append((r, int(ch)))
    carries_needed = False
    carry = 0
    for c in range(cols - 1, -1, -1):
        s = sum(x for _, x in col_digits[c]) + carry
        more = any(col_digits[x] for x in range(c))
        carry = s // 10 if more else 0
        carries_needed |= bool(carry)
    r_carry = W.row(kind="carry") if carries_needed else None
    r_res = W.row(kind="result")
    W.step("Jetzt addierst du alle Zeilen. Ziehe einen Strich darunter und rechne Spalte für Spalte "
           "von rechts nach links. Überträge schreibst du klein in die Zeile über dem Ergebnis.",
           focus=[(r, c) for r in partial_rows for c in range(cols) if W.grid["rows"][r]["cells"][c]])
    W.line(r_carry if r_carry is not None else partial_rows[-1])
    if r_carry is not None:
        W.note(r_carry, "Übertrag")
    reveal = W.k + 1
    carry = 0
    for k, c in enumerate(range(cols - 1, -1, -1)):
        ds = col_digits[c]
        if not ds and not carry:
            continue
        s = sum(x for _, x in ds) + carry
        name = STELLEN[k] if k < len(STELLEN) else f"{k + 1}. Stelle von rechts"
        more = any(col_digits[x] for x in range(c))
        focus = [(r, c) for r, _ in ds] + ([(r_carry, c)] if carry and r_carry is not None else [])
        parts = " + ".join(str(x) for _, x in ds)
        if carry:
            parts = (parts + " + " if parts else "") + f"{carry} (Übertrag)"
        new_carry, w_ = divmod(s, 10)
        if len(ds) == 1 and not carry:
            W.step(f"   {name}: Hier steht nur die {ds[0][1]}. Schreibe {ds[0][1]}.", focus)
            W.put(r_res, c, str(s))
            new_carry = 0
        elif new_carry and more:
            W.step(f"   {name}: {parts} = {s}. Schreibe {w_}, die {new_carry} kommt als Übertrag in die nächste Spalte.", focus)
            W.put(r_res, c, str(w_))
            W.put(r_carry, c - 1, str(new_carry))
        else:
            W.step(f"   {name}: {parts} = {s}. Schreibe {s}.", focus)
            W.put(r_res, c, str(s))
            new_carry = 0
        carry = new_carry
    W.step(f"Ergebnis: {a} · {b} = {a * b}", focus=_cells(r_res, cols - 1, len(str(a * b))))
    W.note(r_res, "Summe")
    return W.done(reveal)


# ------------------------------------------------------------------ Teilen

def written_div(n: int, d: int) -> tuple[dict, list[str]]:
    """Schriftliche Division wie im Heft (geht auf oder mit Rest).

    Jede Runde hat vier Schritte: Teilen, Malnehmen, Abziehen, Herunterholen.
    """
    sn, sd = str(n), str(d)
    q, r_final = divmod(n, d)
    sq = str(q)
    off = 1  # Spalte 0 für das Minuszeichen
    top = sn + ":" + sd + "="
    cols = off + len(top) + len(sq)
    W = _Builder(cols)
    r_top = W.row()
    qcols = list(range(cols - len(sq), cols))
    dcells = [(r_top, off + len(sn) + 1 + i) for i in range(len(sd))]
    W.step(f"Schreibe die Aufgabe hin: {n} : {d} = … Das Ergebnis schreibst du hinter das Gleichheitszeichen. "
           "Beim Teilen rechnest du von links nach rechts.")
    W.put(r_top, off + len(top) - 1, top)
    # Startzahl: so viele Ziffern, bis der Teiler hineinpasst
    j = 0
    cur = int(sn[0])
    while cur < d and j < len(sn) - 1:
        j += 1
        cur = cur * 10 + int(sn[j])
    if cur < d:
        W.step(f"{d} passt nicht in {n}. Ergebnis 0 Rest {n}.")
        W.put(r_top, cols - 1, "0")
        return W.done(W.k)
    first = [(r_top, off + i) for i in range(j + 1)]
    if j > 0:
        W.step(f"{d} passt nicht in {sn[:j]}, weil {sn[:j]} kleiner als {d} ist. "
               f"Nimm deshalb die ersten {j + 1} Ziffern zusammen: {cur}.", focus=first + dcells)
    else:
        W.step(f"Beginne mit der ersten Ziffer: {cur}. Passt {d} hinein? Ja, denn {cur} ist nicht kleiner als {d}.",
               focus=first + dcells)
    cur_cells = first
    qi = 0
    reveal = None
    while True:
        qd = cur // d
        sub = qd * d
        rem = cur - sub
        end = off + j
        last_round = j == len(sn) - 1
        # 1. Teilen
        tries = []
        if qd > 0:
            tries.append(f"{qd} · {d} = {sub}")
        tries.append(f"{qd + 1} · {d} = {(qd + 1) * d} wäre zu viel")
        if last_round:
            reveal = W.k + 1
        W.step(f"Teilen: Wie oft passt {d} in {cur}? {qd}-mal ({', '.join(tries)}). "
               + (f"Schreibe {qd} ins Ergebnis hinter das Gleichheitszeichen." if qi == 0 else f"Schreibe {qd} ins Ergebnis, rechts neben die Ziffern davor."), focus=cur_cells + dcells)
        W.put(r_top, qcols[qi], str(qd))
        q_cell = (r_top, qcols[qi])
        qi += 1
        # 2. Malnehmen
        r_sub = W.row()
        W.step(f"   Malnehmen: {qd} · {d} = {sub}. Schreibe {sub} unter die {cur}, rechtsbündig.",
               focus=[q_cell] + dcells)
        sub_cells = W.put(r_sub, end, str(sub))
        W.put(r_sub, end - len(str(sub)), "−")
        W.note(r_sub, f"{qd} · {d} = {sub}")
        # 3. Abziehen
        r_rem = W.row(kind="result" if last_round else None)
        W.step(f"   Abziehen: Ziehe einen Strich. {cur} − {sub} = {rem}. Schreibe {rem} darunter."
               + (f" Der Rest {rem} ist kleiner als {d}, das passt." if rem else ""),
               focus=cur_cells + sub_cells)
        W.line(r_sub, [end - len(str(cur)), end])
        rem_cells = W.put(r_rem, end, str(rem))
        if last_round:
            W.note(r_rem, "Rest")
            W.step(f"   Es gibt keine Ziffer mehr zum Herunterholen. Der Rest ist {rem}.", focus=rem_cells)
            W.step(f"Ergebnis: {n} : {d} = {q}" + (f" Rest {r_final}" if r_final else ". Rest 0, die Aufgabe geht auf."),
                   focus=[(r_top, c) for c in qcols])
            break
        # 4. Herunterholen
        j += 1
        nxt = int(sn[j])
        new = rem * 10 + nxt
        also = f" Das ist {new}." if rem else f" Vorne steht eine 0, also hast du jetzt {new}."
        W.step(f"   Herunterholen: Hole die nächste Ziffer {nxt} herunter und schreibe sie neben die {rem}.{also}",
               focus=[(r_top, off + j)])
        W.put(r_rem, off + j, str(nxt))
        W.note(r_rem, f"{nxt} heruntergeholt")
        cur = new
        cur_cells = rem_cells + [(r_rem, off + j)]
        if not rem:
            cur_cells = [(r_rem, off + j)]
    return W.done(reveal)


def grid_text(grid: dict) -> list[str]:
    """Textform des Rasters (für Tests und zur Kontrolle)."""
    return ["".join(c or " " for c in r["cells"]).rstrip() for r in grid["rows"]]


def grid_upto(grid: dict, k: int) -> dict:
    """Raster so, wie es nach Schritt ``k`` aussieht (spätere Ziffern, Striche und Notizen leer)."""
    rows = []
    for r in grid["rows"]:
        r = dict(r)
        r["cells"] = [c if a is not None and a <= k else "" for c, a in zip(r["cells"], r["at"])]
        if r.get("note_at", 0) > k:
            r.pop("note", None)
        if r.get("line_at", 0) > k:
            r.pop("line", None)
        rows.append(r)
    return {**grid, "rows": rows, "focus": grid["focus"][:k + 1]}


# ------------------------------------------------------------------ Selbst ins Raster schreiben (0.6.7)

def blank_grid(grid: dict) -> dict:
    """Leeres Rechenkästchen-Raster zum Selbstrechnen: nur die Aufgabe steht schon da.

    Alle anderen Kästchen sind frei beschreibbar (wie im Heft), es wird nichts verraten:
    keine Striche, keine Notizen, keine Ergebnisstellen.
    """
    rows = []
    for r in grid["rows"]:
        given = [c if a == 0 else "" for c, a in zip(r["cells"], r["at"])]
        rows.append({"cells": given, "edit": [a != 0 for a in r["at"]], "kind": r.get("kind", "")})
    head = "".join(grid["rows"][0]["cells"])
    return {"cols": grid["cols"], "rows": rows, "dir": "ltr" if ":" in head else "rtl"}


def _step_label(text: str) -> str:
    """„   Abziehen: 12 − 10 = 2 …“ -> „Abziehen“, „   Zehner: …“ -> „Zehner“."""
    head = text.strip().split(":", 1)[0]
    return head if ":" in text and len(head) <= 14 and " " not in head else ""


def check_grid(grid: dict, steps: list[str], filled: dict[tuple[int, int], str]) -> dict:
    """Selbst geschriebene Ziffern mit dem Raster vergleichen.

    Gemeldet wird nur das erste falsche Kästchen in Rechenreihenfolge (sonst wäre es ein
    Ratespiel um einzelne Ziffern). Überträge darf man weglassen; Minuszeichen sind egal.
    """
    wrong, extra, need, ok = [], [], 0, 0
    for (r, c), v in filled.items():
        if not (0 <= r < len(grid["rows"]) and 0 <= c < grid["cols"]) or not v:
            continue
        row = grid["rows"][r]
        want, at = row["cells"][c], row["at"][c]
        if at == 0:
            continue  # gehört zur Aufgabe
        if at is None or not want.isdigit():
            if at is None:
                extra.append((r, c))
            continue
        if v != want:
            wrong.append((at, r, c))
    for r, row in enumerate(grid["rows"]):
        if row.get("kind") == "carry":
            continue
        for c, (want, at) in enumerate(zip(row["cells"], row["at"])):
            if at and want.isdigit():
                need += 1
                ok += filled.get((r, c)) == want
    if wrong:
        at, r, c = min(wrong)
        label = _step_label(steps[at]) if at < len(steps) else ""
        where = {"Einer": "bei den Einern", "Zehner": "bei den Zehnern", "Hunderter": "bei den Hundertern",
                 "Tausender": "bei den Tausendern", "Malnehmen": "beim Malnehmen", "Abziehen": "beim Abziehen",
                 "Teilen": "beim Teilen", "Herunterholen": "beim Herunterholen"}.get(label, "")
        msg = "Das markierte Kästchen stimmt noch nicht." + (f" Schau {where} noch einmal genau hin." if where else
                                                             " Rechne diesen Schritt noch einmal.")
        return {"status": "wrong", "cells": [[r, c]], "message": msg, "ok": ok, "need": need}
    if extra:
        r, c = min(extra)
        return {"status": "misplaced", "cells": [[r, c]], "ok": ok, "need": need,
                "message": "In dieses Kästchen gehört keine Ziffer. Achte darauf, dass die Stellen genau untereinander stehen."}
    if need and ok == need:
        return {"status": "complete", "cells": [], "ok": ok, "need": need,
                "message": "Alles richtig gerechnet! Trag dein Ergebnis jetzt unten ein."}
    return {"status": "ok_so_far", "cells": [], "ok": ok, "need": need,
            "message": "Bis hierhin stimmt alles. Rechne weiter." if ok else "Fang an zu rechnen: Tippe ein Kästchen an."}
