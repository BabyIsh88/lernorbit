"""Zeichnet die Bilder für Physik in mathewelt/frontend/bilder/ (phy_*.svg).

Aufruf: python tools/gen_physik_bilder.py mathewelt/frontend/bilder

Antippbare Teile tragen data-region, Felder mit Rahmen class="panel" und ihr Rahmen class="frame".
Keine <title> und keine Beschriftung, die die Lösung verrät.
"""
import math
import random
import sys
from pathlib import Path

FONT = 'font-family="sans-serif"'


def svg(w, h, label, body, bg="#fff"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">\n'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>\n{body}\n</svg>\n')


def panel(key, x, y, w, h, letter=None, inner=""):
    lab = (f'<text x="{x + w / 2}" y="{y + 30}" text-anchor="middle" font-size="22" font-weight="700" {FONT} '
           f'stroke="none">{letter}</text>') if letter else ""
    return (f'<g data-region="{key}" class="panel"><rect class="frame" x="{x}" y="{y}" width="{w}" height="{h}" rx="14" '
            f'fill="#f7fbff" stroke="#ddd" stroke-width="2"/>{lab}{inner}</g>')


ARROW = ('<defs><marker id="pf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
         '<path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>')


# ------------------------------------------------------------------ Elektrik

def sym(kind, cx, cy):
    """Schaltzeichen nach DIN, waagerecht, Mitte bei (cx, cy), Anschlussdrähte bis ±60."""
    s = 'stroke="#222" stroke-width="3" fill="none"'
    wire = lambda a, b: f'<line x1="{cx + a}" y1="{cy}" x2="{cx + b}" y2="{cy}" {s}/>'
    if kind == "lampe":
        r = 18
        d = r / math.sqrt(2)
        return (wire(-60, -r) + wire(r, 60) + f'<circle cx="{cx}" cy="{cy}" r="{r}" {s}/>'
                f'<line x1="{cx - d:.1f}" y1="{cy - d:.1f}" x2="{cx + d:.1f}" y2="{cy + d:.1f}" {s}/>'
                f'<line x1="{cx - d:.1f}" y1="{cy + d:.1f}" x2="{cx + d:.1f}" y2="{cy - d:.1f}" {s}/>')
    if kind == "batterie":
        return (wire(-60, -6) + wire(6, 60) + f'<line x1="{cx - 6}" y1="{cy - 22}" x2="{cx - 6}" y2="{cy + 22}" {s}/>'
                f'<line x1="{cx + 6}" y1="{cy - 11}" x2="{cx + 6}" y2="{cy + 11}" stroke="#222" stroke-width="7"/>')
    if kind == "schalter":
        return (wire(-60, -22) + wire(22, 60) + f'<circle cx="{cx - 22}" cy="{cy}" r="3" fill="#222"/>'
                f'<line x1="{cx - 22}" y1="{cy}" x2="{cx + 20}" y2="{cy - 22}" {s}/>')
    if kind == "widerstand":
        return wire(-60, -26) + wire(26, 60) + f'<rect x="{cx - 26}" y="{cy - 10}" width="52" height="20" {s}/>'
    if kind in ("amperemeter", "voltmeter", "motor"):
        letter = {"amperemeter": "A", "voltmeter": "V", "motor": "M"}[kind]
        return (wire(-60, -18) + wire(18, 60) + f'<circle cx="{cx}" cy="{cy}" r="18" {s}/>'
                f'<text x="{cx}" y="{cy + 7}" text-anchor="middle" font-size="20" font-weight="700" {FONT}>{letter}</text>')
    if kind == "diode":
        return (wire(-60, -12) + wire(12, 60) + f'<path d="M{cx - 12} {cy - 14} L{cx + 12} {cy} L{cx - 12} {cy + 14} Z" {s}/>'
                f'<line x1="{cx + 12}" y1="{cy - 14}" x2="{cx + 12}" y2="{cy + 14}" {s}/>')
    raise ValueError(kind)


def schaltzeichen():
    kinds = ["lampe", "batterie", "schalter", "widerstand", "amperemeter", "voltmeter", "motor", "diode"]
    order = ["schalter", "voltmeter", "lampe", "diode", "widerstand", "motor", "batterie", "amperemeter"]
    assert sorted(order) == sorted(kinds)
    body = []
    for i, k in enumerate(order):
        x, y = 20 + (i % 4) * 190, 20 + (i // 4) * 150
        body.append(panel(k, x, y, 170, 130, None, sym(k, x + 85, y + 65)))
    return svg(800, 320, "Acht Schaltzeichen", "\n".join(body))


def schaltungen():
    s = 'stroke="#222" stroke-width="3" fill="none"'
    # A: Reihenschaltung zweier Lampen
    a = (f'<path d="M135 280 L60 280 L60 110 L75 110" {s}/><path d="M255 280 L330 280 L330 110 L315 110" {s}/>'
         + sym("batterie", 195, 280) + sym("lampe", 135, 110) + sym("lampe", 255, 110))
    # B: Parallelschaltung zweier Lampen
    b = (f'<path d="M460 280 L460 90 L710 90 L710 280" {s}/>' + sym("batterie", 585, 280)
         + f'<path d="M460 280 L525 280" {s}/><path d="M645 280 L710 280" {s}/>'
         + f'<path d="M460 190 L525 190" {s}/><path d="M645 190 L710 190" {s}/>'
         + sym("lampe", 585, 90) + sym("lampe", 585, 190))
    body = [panel("reihe", 20, 20, 360, 300, "A", a), panel("parallel", 420, 20, 360, 300, "B", b)]
    return svg(800, 340, "Zwei Schaltungen A und B", "\n".join(body))


# ------------------------------------------------------------------ Optik

def schatten():
    """Zwei Lampen, ein Gegenstand, Schirm mit Kern- und Halbschatten."""
    W, H = 660, 420
    body = [ARROW]
    l1, l2 = (90, 150), (90, 270)
    sx = 540                               # Schirm

    def hit(l, p):
        t = (sx - l[0]) / (p[0] - l[0])
        return l[1] + (p[1] - l[1]) * t

    # Schattengrenzen auf dem Schirm
    a1, b1 = hit(l1, (330, 160)), hit(l1, (330, 260))       # Schatten von Lampe 1
    a2, b2 = hit(l2, (330, 160)), hit(l2, (330, 260))       # Schatten von Lampe 2
    top, bottom = min(a1, a2), max(b1, b2)
    k_top, k_bot = max(a1, a2), min(b1, b2)
    body.append(f'<rect x="{sx}" y="40" width="22" height="340" fill="#fffbe6" stroke="#999"/>')
    body.append(f'<g data-region="halbschatten" fill="#b9b9b9"><rect x="{sx}" y="{top:.1f}" width="22" height="{k_top - top:.1f}"/>'
                f'<rect x="{sx}" y="{k_bot:.1f}" width="22" height="{bottom - k_bot:.1f}"/></g>')
    body.append(f'<rect data-region="kernschatten" x="{sx}" y="{k_top:.1f}" width="22" height="{k_bot - k_top:.1f}" fill="#444"/>')
    for l in (l1, l2):
        for p, yy in (((330, 160), None), ((330, 260), None)):
            body.append(f'<line x1="{l[0]}" y1="{l[1]}" x2="{sx}" y2="{hit(l, p):.1f}" stroke="#f0b400" stroke-width="1.5" stroke-dasharray="6 4" pointer-events="none"/>')
        body.append(f'<circle cx="{l[0]}" cy="{l[1]}" r="18" fill="#ffd84d" stroke="#c99a00" stroke-width="2" pointer-events="none"/>')
    body.append(f'<rect x="322" y="160" width="16" height="100" fill="#5a4632" pointer-events="none"/>')
    body.append(f'<rect data-region="hell" x="{sx}" y="40" width="22" height="{top - 40:.1f}" fill="transparent"/>')
    body.append(f'<rect data-region="hell" x="{sx}" y="{bottom:.1f}" width="22" height="{380 - bottom:.1f}" fill="transparent"/>')
    # breitere Tippflächen rechts neben dem Schirm
    body.append(f'<rect data-region="kernschatten" x="{sx + 22}" y="{k_top:.1f}" width="60" height="{k_bot - k_top:.1f}" fill="transparent"/>')
    body.append(f'<g data-region="halbschatten" fill="transparent"><rect x="{sx + 22}" y="{top:.1f}" width="60" height="{k_top - top:.1f}"/>'
                f'<rect x="{sx + 22}" y="{k_bot:.1f}" width="60" height="{bottom - k_bot:.1f}"/></g>')
    return svg(W, H, "Zwei Lampen, ein Gegenstand und ein Schirm mit Schatten", "\n".join(body), "#eef3f8")


def reflexion():
    W, H = 600, 380
    cx, cy = 300, 320
    a = math.radians(35)
    L = 230
    sx, sy = cx - L * math.sin(a), cy - L * math.cos(a)
    ex, ey = cx + L * math.sin(a), cy - L * math.cos(a)
    body = [ARROW,
            f'<rect x="60" y="{cy}" width="480" height="18" fill="#cfd8e3" stroke="#7f8fa3"/>',
            '<g stroke="#7f8fa3" stroke-width="2">' + "".join(f'<line x1="{x}" y1="{cy + 18}" x2="{x - 12}" y2="{cy + 32}"/>' for x in range(80, 541, 20)) + '</g>',
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="60" stroke="#555" stroke-width="2" stroke-dasharray="8 6"/>',
            f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{cx}" y2="{cy}" stroke="#e0a800" stroke-width="4" marker-end="url(#pf)"/>',
            f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#e0a800" stroke-width="4" marker-end="url(#pf)"/>',
            f'<path d="M{cx} {cy - 70} A70 70 0 0 0 {cx - 70 * math.sin(a):.1f} {cy - 70 * math.cos(a):.1f}" fill="none" stroke="#c0392b" stroke-width="2.5"/>',
            f'<text x="{cx - 52}" y="{cy - 82}" font-size="20" fill="#c0392b" {FONT}>35°</text>',
            f'<path d="M{cx} {cy - 70} A70 70 0 0 1 {cx + 70 * math.sin(a):.1f} {cy - 70 * math.cos(a):.1f}" fill="none" stroke="#1f5fa8" stroke-width="2.5"/>',
            f'<text x="{cx + 22}" y="{cy - 82}" font-size="20" fill="#1f5fa8" {FONT}>?</text>',
            f'<text x="{cx + 8}" y="72" font-size="15" fill="#555" {FONT}>Lot</text>',
            f'<text x="70" y="{cy - 8}" font-size="15" fill="#555" {FONT}>Spiegel</text>']
    return svg(W, H, "Lichtstrahl trifft auf einen Spiegel", "\n".join(body))


def linsen():
    def lens(cx, cy, convex, col="#9fd3f0"):
        h, b = 110, 22
        if convex:
            d = f"M{cx} {cy - h} Q{cx + b * 2} {cy} {cx} {cy + h} Q{cx - b * 2} {cy} {cx} {cy - h} Z"
        else:
            d = (f"M{cx - b} {cy - h} L{cx + b} {cy - h} Q{cx + 2} {cy} {cx + b} {cy + h} L{cx - b} {cy + h} "
                 f"Q{cx - 2} {cy} {cx - b} {cy - h} Z")
        return f'<path d="{d}" fill="{col}" fill-opacity=".8" stroke="#2c6e99" stroke-width="2.5"/>'

    def rays(cx, cy, convex):
        out = []
        for dy in (-60, 0, 60):
            out.append(f'<line x1="{cx - 150}" y1="{cy + dy}" x2="{cx}" y2="{cy + dy}" stroke="#e0a800" stroke-width="3"/>')
            if convex:
                fx = cx + 110
                ex = cx + 160
                ey = cy + dy + (cy - (cy + dy)) * (ex - cx) / (fx - cx)
            else:
                ex = cx + 150
                ey = cy + dy + dy * (ex - cx) / 110
            out.append(f'<line x1="{cx}" y1="{cy + dy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#e0a800" stroke-width="3" marker-end="url(#pf)"/>')
        return "".join(out)

    body = [ARROW,
            panel("sammellinse", 20, 20, 370, 300, "A", lens(205, 175, True) + rays(205, 175, True)),
            panel("zerstreuungslinse", 410, 20, 370, 300, "B", lens(595, 175, False) + rays(595, 175, False))]
    return svg(800, 340, "Zwei Linsen A und B mit Lichtstrahlen", "\n".join(body))


def brennpunkt():
    W, H = 760, 360
    cx, cy, f = 300, 180, 200
    body = [ARROW, f'<line x1="20" y1="{cy}" x2="740" y2="{cy}" stroke="#555" stroke-width="1.5" stroke-dasharray="10 6"/>',
            f'<path d="M{cx} {cy - 130} Q{cx + 46} {cy} {cx} {cy + 130} Q{cx - 46} {cy} {cx} {cy - 130} Z" fill="#9fd3f0" fill-opacity=".8" stroke="#2c6e99" stroke-width="2.5"/>']
    for dy in (-90, -45, 45, 90):
        body.append(f'<line x1="40" y1="{cy + dy}" x2="{cx}" y2="{cy + dy}" stroke="#e0a800" stroke-width="3"/>')
        ex = cx + f + 160
        ey = cy + dy - dy * (ex - cx) / f
        body.append(f'<line x1="{cx}" y1="{cy + dy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#e0a800" stroke-width="3"/>')
    pts = {"p1": (cx, cy), "p2": (cx + f, cy), "p3": (cx + f + 130, cy), "p4": (cx - 140, cy)}
    nums = {"p4": 1, "p1": 2, "p2": 3, "p3": 4}
    for k, (x, y) in pts.items():
        body.append(f'<g data-region="{k}" stroke="#c0392b"><circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke-width="3"/>'
                    f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-size="17" font-weight="700" fill="#c0392b" stroke="none" {FONT}>{nums[k]}</text></g>')
    return svg(W, H, "Sammellinse mit parallelen Lichtstrahlen und vier Punkten", "\n".join(body))


# ------------------------------------------------------------------ Astronomie

def moon(cx, cy, r, phase):
    """phase: neu, zunehmend (rechts hell), voll, abnehmend (links hell)."""
    dark, light = "#3b4252", "#f4f1d0"
    if phase == "neu":
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{dark}" stroke="#666"/>'
    if phase == "voll":
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{light}" stroke="#bbb"/>'
    sweep = 1 if phase == "zunehmend" else 0
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{dark}" stroke="#666"/>'
            f'<path d="M{cx} {cy - r} A{r} {r} 0 0 {sweep} {cx} {cy + r} Z" fill="{light}"/>')


def mondphasen():
    order = [("voll", "a"), ("abnehmend", "b"), ("neu", "c"), ("zunehmend", "d")]
    body = []
    for i, (ph, key) in enumerate(order):
        x = 20 + i * 195
        body.append(panel(ph, x, 20, 175, 220, key.upper(), moon(x + 87, 145, 60, ph)))
    return svg(800, 260, "Vier Ansichten des Mondes A bis D", "\n".join(body), "#1d2333")


def mondbahn():
    W, H = 760, 460
    ex, ey, r = 470, 230, 150
    body = [ARROW,
            '<circle cx="-60" cy="230" r="170" fill="#ffcf3f"/>',
            '<g stroke="#ffcf3f" stroke-width="3" opacity=".7">' + "".join(
                f'<line x1="140" y1="{y}" x2="220" y2="{y}" marker-end="url(#pf)"/>' for y in (130, 230, 330)) + '</g>',
            f'<circle cx="{ex}" cy="{ey}" r="{r}" fill="none" stroke="#8a93a8" stroke-dasharray="6 6"/>',
            f'<circle cx="{ex}" cy="{ey}" r="38" fill="#3d7bd9"/>',
            f'<path d="M{ex} {ey - 38} A38 38 0 0 1 {ex} {ey + 38} Z" fill="#1b2f55"/>']
    pos = {"pos1": (ex - r, ey), "pos2": (ex, ey - r), "pos3": (ex + r, ey), "pos4": (ex, ey + r)}
    for i, (k, (x, y)) in enumerate(pos.items(), 1):
        body.append(f'<g data-region="{k}"><circle cx="{x}" cy="{y}" r="30" fill="transparent"/>'
                    f'<circle cx="{x}" cy="{y}" r="18" fill="#d8d8d8"/><path d="M{x} {y - 18} A18 18 0 0 1 {x} {y + 18} Z" fill="#555"/>'
                    f'<text x="{x + (0 if k in ("pos2", "pos4") else 0)}" y="{y + (-30 if k != "pos4" else 46)}" text-anchor="middle" '
                    f'font-size="18" font-weight="700" fill="#fff" {FONT}>{i}</text></g>')
    body.append(f'<text x="20" y="440" font-size="15" fill="#ccd" {FONT}>Sonnenlicht von links · Blick von oben auf den Nordpol der Erde</text>')
    return svg(W, H, "Erde und vier Positionen des Mondes", "\n".join(body), "#141a2a")


def finsternis():
    def scene(x0, order):
        out = []
        out.append(f'<circle cx="{x0 + 50}" cy="170" r="40" fill="#ffcf3f"/>')
        if order == "sonnenfinsternis":       # Sonne – Mond – Erde
            out.append(f'<circle cx="{x0 + 190}" cy="170" r="12" fill="#bbb"/>')
            out.append(f'<circle cx="{x0 + 300}" cy="170" r="34" fill="#3d7bd9"/>')
            out.append(f'<path d="M{x0 + 190} 158 L{x0 + 300} 162 L{x0 + 300} 178 L{x0 + 190} 182 Z" fill="#000" opacity=".55"/>')
        else:                                 # Sonne – Erde – Mond
            out.append(f'<circle cx="{x0 + 190}" cy="170" r="34" fill="#3d7bd9"/>')
            out.append(f'<path d="M{x0 + 190} 136 L{x0 + 310} 150 L{x0 + 310} 190 L{x0 + 190} 204 Z" fill="#000" opacity=".45"/>')
            out.append(f'<circle cx="{x0 + 300}" cy="170" r="12" fill="#8a4b38"/>')
        return "".join(out)

    body = [panel("sonnenfinsternis", 20, 20, 360, 280, "A", scene(30, "sonnenfinsternis")),
            panel("mondfinsternis", 420, 20, 360, 280, "B", scene(430, "mondfinsternis"))]
    body.append(f'<text x="400" y="330" text-anchor="middle" font-size="14" fill="#555" {FONT}>Nicht maßstabsgerecht. Links ist immer die Sonne.</text>')
    return svg(800, 345, "Sonne, Erde und Mond in zwei Stellungen A und B", "\n".join(body))


PLANETS = [  # Kennung, Radius im Bild, Farbe, Ring
    ("merkur", 7, "#9e9e9e", False), ("venus", 12, "#e8c27a", False), ("erde", 12.5, "#3d7bd9", False),
    ("mars", 9, "#c4522f", False), ("jupiter", 38, "#d6a76c", False), ("saturn", 32, "#e5cf8f", True),
    ("uranus", 20, "#9fe3e8", False), ("neptun", 19, "#4b6fd6", False)]


def sonnensystem():
    W, H = 900, 260
    body = ['<circle cx="-150" cy="130" r="210" fill="#ffcf3f"/>']
    x = 90
    for key, r, col, ring in PLANETS:
        x += r + 22
        g = f'<g data-region="{key}"><circle cx="{x}" cy="130" r="{max(r, 22) + 6}" fill="transparent"/>'
        g += f'<circle cx="{x}" cy="130" r="{r}" fill="{col}"/>'
        if key == "jupiter":
            g += "".join(f'<ellipse cx="{x}" cy="{130 + dy}" rx="{math.sqrt(r * r - dy * dy) - 2:.1f}" ry="2.5" fill="#b07f4a" opacity=".7"/>' for dy in (-16, -5, 7, 19))
        if ring:
            g += f'<ellipse cx="{x}" cy="130" rx="{r * 1.9}" ry="{r * .45}" fill="none" stroke="#c8b27a" stroke-width="5"/>'
        g += "</g>"
        body.append(g)
        x += r + (34 if ring else 18)
    defs = ""
    body.append(f'<text x="{W - 12}" y="{H - 12}" text-anchor="end" font-size="13" fill="#99a" {FONT}>Größen ungefähr, Abstände nicht maßstabsgerecht</text>')
    return svg(W, H, "Die Sonne und acht Planeten", defs + "\n".join(body), "#141a2a")


# ------------------------------------------------------------------ Wärme

def teilchen():
    rnd = random.Random(7)

    def particles(x0, y0, kind):
        out = []
        if kind == "fest":
            for i in range(6):
                for j in range(6):
                    out.append((x0 + 50 + i * 26, y0 + 70 + j * 26))
        elif kind == "fluessig":
            for i in range(30):
                out.append((x0 + 45 + (i % 6) * 27 + rnd.uniform(-5, 5), y0 + 120 + (i // 6) * 25 + rnd.uniform(-4, 4)))
        else:
            for i in range(10):
                out.append((x0 + 40 + rnd.uniform(0, 150), y0 + 60 + rnd.uniform(0, 180)))
        res = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#4a90d9"/>' for x, y in out)
        if kind == "gas":
            res += "".join(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + rnd.uniform(-30, 30):.1f}" y2="{y + rnd.uniform(-30, 30):.1f}" '
                           f'stroke="#4a90d9" stroke-width="2" marker-end="url(#pf)"/>' for x, y in out)
        return res

    body = [ARROW]
    for i, (k, letter) in enumerate((("gasfoermig", "A"), ("fest", "B"), ("fluessig", "C"))):
        x = 20 + i * 260
        body.append(panel(k, x, 20, 240, 290, letter,
                          f'<rect x="{x + 25}" y="60" width="190" height="230" fill="none" stroke="#999" stroke-width="2"/>' + particles(x, 40, k)))
    return svg(800, 330, "Teilchen in drei Gefäßen A, B und C", "\n".join(body))


def erwaermung():
    """Temperatur-Zeit-Diagramm beim Erwärmen von Eis bis Wasserdampf."""
    W, H = 760, 420
    left, right, top, bottom = 80, 720, 40, 360
    tmin, tmax = -30, 130

    def y(t):
        return bottom - (t - tmin) / (tmax - tmin) * (bottom - top)

    segs = [("eis", (left, -20), (170, 0)), ("schmelzen", (170, 0), (300, 0)), ("wasser", (300, 0), (470, 100)),
            ("sieden", (470, 100), (650, 100)), ("dampf", (650, 100), (710, 120))]
    body = [f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#333" stroke-width="2"/>',
            f'<line x1="{left}" y1="{bottom}" x2="{right + 10}" y2="{bottom}" stroke="#333" stroke-width="2"/>',
            f'<text x="{right}" y="{bottom + 30}" text-anchor="end" font-size="15" {FONT}>zugeführte Wärme →</text>',
            f'<text x="{left - 10}" y="{top - 14}" font-size="15" {FONT}>Temperatur in °C</text>']
    for t in (-20, 0, 20, 40, 60, 80, 100, 120):
        body.append(f'<line x1="{left}" x2="{right}" y1="{y(t):.1f}" y2="{y(t):.1f}" stroke="#eee"/>'
                    f'<text x="{left - 8}" y="{y(t) + 5:.1f}" text-anchor="end" font-size="13" {FONT}>{t}</text>')
    for i, (k, (x1, t1), (x2, t2)) in enumerate(segs, 1):
        body.append(f'<g data-region="{k}" stroke="#c0392b"><line x1="{x1}" y1="{y(t1):.1f}" x2="{x2}" y2="{y(t2):.1f}" stroke-width="5"/>'
                    f'<line x1="{x1}" y1="{y(t1):.1f}" x2="{x2}" y2="{y(t2):.1f}" stroke="transparent" stroke-width="34" pointer-events="stroke"/>'
                    f'<circle cx="{(x1 + x2) / 2}" cy="{(y(t1) + y(t2)) / 2 - 26:.1f}" r="14" fill="#fff" stroke-width="2"/>'
                    f'<text x="{(x1 + x2) / 2}" y="{(y(t1) + y(t2)) / 2 - 20:.1f}" text-anchor="middle" font-size="15" font-weight="700" '
                    f'fill="#c0392b" stroke="none" {FONT}>{i}</text></g>')
    return svg(W, H, "Temperaturverlauf beim Erwärmen mit fünf Abschnitten", "\n".join(body))


# ------------------------------------------------------------------ Magnetismus

def stabmagnet():
    W, H = 760, 420
    cx, cy = 380, 210
    body = []
    for k in range(1, 5):
        a = 60 + k * 32
        body.append(f'<path d="M{cx - 100} {cy - 4} C{cx - 100 - a} {cy - 40 - a * 1.1} {cx + 100 + a} {cy - 40 - a * 1.1} {cx + 100} {cy - 4}" '
                    f'fill="none" stroke="#8a93a8" stroke-width="2"/>')
        body.append(f'<path d="M{cx - 100} {cy + 4} C{cx - 100 - a} {cy + 40 + a * 1.1} {cx + 100 + a} {cy + 40 + a * 1.1} {cx + 100} {cy + 4}" '
                    f'fill="none" stroke="#8a93a8" stroke-width="2"/>')
    body.append(f'<line x1="{cx - 300}" y1="{cy}" x2="{cx - 100}" y2="{cy}" stroke="#8a93a8" stroke-width="2"/>'
                f'<line x1="{cx + 100}" y1="{cy}" x2="{cx + 300}" y2="{cy}" stroke="#8a93a8" stroke-width="2"/>')
    body.append(f'<rect x="{cx - 100}" y="{cy - 22}" width="100" height="44" fill="#d94040"/>'
                f'<rect x="{cx}" y="{cy - 22}" width="100" height="44" fill="#3aa35a"/>'
                f'<text x="{cx - 50}" y="{cy + 9}" text-anchor="middle" font-size="26" font-weight="700" fill="#fff" {FONT}>N</text>'
                f'<text x="{cx + 50}" y="{cy + 9}" text-anchor="middle" font-size="26" font-weight="700" fill="#fff" {FONT}>S</text>')
    pts = {"nah": (cx - 125, cy - 24), "weit": (cx, cy - 180), "mitte": (cx, cy - 60), "rand": (cx + 330, cy - 160)}
    for i, (k, (x, y)) in enumerate(pts.items(), 1):
        body.append(f'<g data-region="{k}" stroke="#1f5fa8"><circle cx="{x}" cy="{y}" r="16" fill="#fff" stroke-width="3"/>'
                    f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-size="17" font-weight="700" fill="#1f5fa8" stroke="none" {FONT}>{"ABCD"[i - 1]}</text></g>')
    return svg(W, H, "Stabmagnet mit Feldlinien und vier Punkten A bis D", "\n".join(body))


def main(out_dir):
    out = Path(out_dir)
    files = {"phy_schaltzeichen": schaltzeichen(), "phy_schaltungen": schaltungen(), "phy_schatten": schatten(),
             "phy_reflexion": reflexion(), "phy_linsen": linsen(), "phy_brennpunkt": brennpunkt(),
             "phy_mondphasen": mondphasen(), "phy_mondbahn": mondbahn(), "phy_finsternis": finsternis(),
             "phy_sonnensystem": sonnensystem(), "phy_teilchen": teilchen(), "phy_erwaermung": erwaermung(),
             "phy_stabmagnet": stabmagnet()}
    for name, content in files.items():
        (out / f"{name}.svg").write_text(content, encoding="utf-8")
        print(name, len(content) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/frontend/bilder")
