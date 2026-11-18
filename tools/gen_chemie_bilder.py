"""Zeichnet die Bilder für Chemie in mathewelt/frontend/bilder/ (chem_*.svg).

Aufruf: python tools/gen_chemie_bilder.py mathewelt/frontend/bilder

Antippbare Teile tragen data-region, Felder mit Rahmen class="panel" und ihr Rahmen class="frame".
Keine <title> und keine Beschriftung, die die Lösung verrät (Geräte, Verfahren und Stoffe stehen nicht im Bild).
"""
import math
import sys
from pathlib import Path

FONT = 'font-family="sans-serif"'
S = 'stroke="#222" stroke-width="3" fill="none" stroke-linejoin="round"'
GLASS = 'stroke="#222" stroke-width="3" fill="#eef6ff" stroke-linejoin="round"'
LIQ = 'fill="#7fb6f0" stroke="none"'


def svg(w, h, label, body, bg="#fff"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">\n'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>\n{body}\n</svg>\n')


def panel(key, x, y, w, h, letter=None, inner=""):
    lab = (f'<text x="{x + 22}" y="{y + 32}" text-anchor="middle" font-size="22" font-weight="700" {FONT} '
           f'stroke="none">{letter}</text>') if letter else ""
    return (f'<g data-region="{key}" class="panel"><rect class="frame" x="{x}" y="{y}" width="{w}" height="{h}" rx="14" '
            f'fill="#f7fbff" stroke="#ddd" stroke-width="2"/>{lab}{inner}</g>')


def text(x, y, t, size=18, anchor="middle", weight="400", fill="#222"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'{FONT}>{t}</text>')


# ------------------------------------------------------------------ Laborgeräte

def geraet(kind, cx, by):
    """Gerät mit Mitte cx und Boden bei by."""
    if kind == "reagenzglas":
        return (f'<path d="M{cx - 14} {by - 150} L{cx - 14} {by - 14} A14 14 0 0 0 {cx + 14} {by - 14} L{cx + 14} {by - 150}" {GLASS}/>'
                f'<path d="M{cx - 12} {by - 60} L{cx - 12} {by - 14} A12 12 0 0 0 {cx + 12} {by - 14} L{cx + 12} {by - 60} Z" {LIQ}/>')
    if kind == "becherglas":
        return (f'<path d="M{cx - 52} {by - 120} L{cx - 45} {by - 112} L{cx - 45} {by} L{cx + 45} {by} L{cx + 45} {by - 120}" {GLASS}/>'
                f'<rect x="{cx - 43}" y="{by - 55}" width="86" height="53" {LIQ}/>'
                + "".join(f'<line x1="{cx + 25}" y1="{by - 20 - i * 22}" x2="{cx + 43}" y2="{by - 20 - i * 22}" stroke="#222" stroke-width="2"/>'
                          for i in range(4)))
    if kind == "erlenmeyer":
        return (f'<path d="M{cx - 14} {by - 150} L{cx - 14} {by - 95} L{cx - 55} {by} L{cx + 55} {by} L{cx + 14} {by - 95} L{cx + 14} {by - 150}" {GLASS}/>'
                f'<path d="M{cx - 36} {by - 45} L{cx - 53} {by - 2} L{cx + 53} {by - 2} L{cx + 36} {by - 45} Z" {LIQ}/>')
    if kind == "messzylinder":
        ticks = "".join(f'<line x1="{cx - 16}" y1="{by - 30 - i * 14}" x2="{cx + (2 if i % 2 else 10)}" y2="{by - 30 - i * 14}" '
                        f'stroke="#222" stroke-width="2"/>' for i in range(10))
        return (f'<path d="M{cx - 40} {by} L{cx + 40} {by} L{cx + 40} {by - 8} L{cx + 16} {by - 8} L{cx + 16} {by - 165} '
                f'L{cx - 22} {by - 165} L{cx - 16} {by - 158} L{cx - 16} {by - 8} L{cx - 40} {by - 8} Z" {GLASS}/>'
                f'<rect x="{cx - 14}" y="{by - 90}" width="28" height="81" {LIQ}/>{ticks}')
    if kind == "trichter":
        return (f'<path d="M{cx - 55} {by - 150} L{cx + 55} {by - 150} L{cx + 8} {by - 80} L{cx + 8} {by - 10} L{cx - 8} {by} '
                f'L{cx - 8} {by - 80} Z" {GLASS}/>')
    if kind == "schale":
        return (f'<path d="M{cx - 70} {by - 70} C{cx - 62} {by - 5} {cx + 62} {by - 5} {cx + 70} {by - 70} Z" '
                f'stroke="#222" stroke-width="3" fill="#fafafa" stroke-linejoin="round"/>'
                f'<path d="M{cx - 70} {by - 70} L{cx - 84} {by - 76}" {S}/>'
                f'<rect x="{cx - 26}" y="{by - 22}" width="52" height="10" rx="3" fill="#fafafa" stroke="#222" stroke-width="3"/>')
    if kind == "rundkolben":
        return (f'<path d="M{cx - 12} {by - 160} L{cx - 12} {by - 105} A50 50 0 1 0 {cx + 12} {by - 105} L{cx + 12} {by - 160}" {GLASS}/>'
                f'<path d="M{cx - 47} {by - 40} A50 50 0 0 0 {cx + 47} {by - 40} Z" {LIQ}/>')
    if kind == "brenner":
        return (f'<rect x="{cx - 45}" y="{by - 14}" width="90" height="14" rx="4" fill="#9aa3b5" stroke="#222" stroke-width="3"/>'
                f'<rect x="{cx - 10}" y="{by - 130}" width="20" height="116" fill="#c7ccd6" stroke="#222" stroke-width="3"/>'
                f'<rect x="{cx - 14}" y="{by - 50}" width="28" height="14" fill="#9aa3b5" stroke="#222" stroke-width="2"/>'
                f'<path d="M{cx} {by - 132} C{cx - 22} {by - 160} {cx - 8} {by - 190} {cx} {by - 205} '
                f'C{cx + 8} {by - 190} {cx + 22} {by - 160} {cx} {by - 132} Z" fill="#6fa8ff" opacity="0.8"/>')
    raise ValueError(kind)


def geraete():
    order = ["messzylinder", "trichter", "erlenmeyer", "reagenzglas", "brenner", "becherglas", "rundkolben", "schale"]
    body = []
    for i, k in enumerate(order):
        x, y = 20 + (i % 4) * 190, 20 + (i // 4) * 240
        body.append(panel(k, x, y, 170, 220, None, geraet(k, x + 85, y + 200)))
    return svg(800, 500, "Acht Laborgeräte", "\n".join(body))


# ------------------------------------------------------------------ Gasbrenner

def gasbrenner():
    cx, by = 300, 520
    b = [f'<rect x="{cx - 90}" y="{by - 24}" width="180" height="24" rx="6" fill="#9aa3b5" stroke="#222" stroke-width="3"/>',
         f'<rect x="{cx - 18}" y="{by - 300}" width="36" height="276" fill="#c7ccd6" stroke="#222" stroke-width="3"/>',
         # Luftregulierung (Hülse mit Loch)
         f'<rect x="{cx - 26}" y="{by - 110}" width="52" height="40" rx="4" fill="#9aa3b5" stroke="#222" stroke-width="3"/>',
         f'<circle cx="{cx}" cy="{by - 90}" r="9" fill="#222"/>',
         # Gasanschluss mit Schlauch
         f'<path d="M{cx + 18} {by - 50} L{cx + 120} {by - 50}" stroke="#222" stroke-width="16" stroke-linecap="round"/>',
         f'<path d="M{cx + 18} {by - 50} L{cx + 120} {by - 50}" stroke="#e8b04a" stroke-width="10" stroke-linecap="round"/>',
         # rauschende Flamme: äußerer Mantel und innerer Kegel
         f'<path d="M{cx} {by - 302} C{cx - 55} {by - 360} {cx - 25} {by - 450} {cx} {by - 500} '
         f'C{cx + 25} {by - 450} {cx + 55} {by - 360} {cx} {by - 302} Z" fill="#a9c8ff" stroke="#4a7fd6" stroke-width="2"/>',
         f'<path d="M{cx} {by - 302} C{cx - 24} {by - 330} {cx - 12} {by - 370} {cx} {by - 392} '
         f'C{cx + 12} {by - 370} {cx + 24} {by - 330} {cx} {by - 302} Z" fill="#3e6fe0"/>']
    pts = {"spitze": (cx, by - 398, "1"), "kern": (cx, by - 335, "2"), "rohr": (cx, by - 200, "3"),
           "luft": (cx, by - 90, "4"), "gas": (cx + 105, by - 50, "5")}
    for k, (x, y, n) in pts.items():
        lx = 480
        ly = y if k != "gas" else y + 35
        b.append(f'<g data-region="{k}"><line x1="{x}" y1="{y}" x2="{lx - 22}" y2="{ly}" stroke="#1f5fa8" stroke-width="2"/>'
                 f'<circle cx="{x}" cy="{y}" r="7" fill="#1f5fa8"/>'
                 f'<circle cx="{lx}" cy="{ly}" r="22" fill="#fff" stroke="#1f5fa8" stroke-width="3"/>'
                 f'{text(lx, ly + 7, n, 20, weight="700", fill="#1f5fa8")}</g>')
    return svg(600, 540, "Gasbrenner mit rauschender Flamme und fünf nummerierten Stellen", "\n".join(b))


# ------------------------------------------------------------------ Trennverfahren

def trennen():
    def filtrieren(x, y):
        cx = x + 120
        return (f'<path d="M{cx - 60} {y + 60} L{cx + 60} {y + 60} L{cx + 8} {y + 140} L{cx + 8} {y + 190} L{cx - 8} {y + 200} '
                f'L{cx - 8} {y + 140} Z" {GLASS}/>'
                f'<path d="M{cx - 50} {y + 66} L{cx + 50} {y + 66} L{cx} {y + 128} Z" fill="#fff" stroke="#999" stroke-width="2"/>'
                f'<path d="M{cx - 30} {y + 80} L{cx + 30} {y + 80} L{cx} {y + 116} Z" fill="#b08a5a"/>'
                + f'<path d="M{cx - 55} {y + 205} L{cx - 50} {y + 210} L{cx - 50} {y + 290} L{cx + 50} {y + 290} L{cx + 50} {y + 205}" {GLASS}/>'
                f'<rect x="{cx - 48}" y="{y + 255}" width="96" height="33" {LIQ}/>'
                f'<line x1="{cx}" y1="{y + 205}" x2="{cx}" y2="{y + 252}" stroke="#7fb6f0" stroke-width="3" stroke-dasharray="6 6"/>')

    def dekantieren(x, y):
        # schräg gehaltenes Becherglas: die klare Flüssigkeit läuft ab, der Bodensatz bleibt im Glas
        px, py, ang = x + 95, y + 170, 40
        inner = (f'M{px - 45} {py - 110} L{px - 45} {py} L{px + 45} {py} L{px + 45} {py - 110} Z')
        tr = f'rotate({ang} {px} {py})'
        cid = "dek"
        return (f'<defs><clipPath id="{cid}"><path d="{inner}" transform="{tr}"/></clipPath></defs>'
                f'<path d="{inner}" transform="{tr}" fill="#eef6ff"/>'
                f'<g clip-path="url(#{cid})"><rect x="{x}" y="{py - 70}" width="240" height="200" fill="#7fb6f0"/></g>'
                f'<g transform="{tr}"><rect x="{px - 45}" y="{py - 16}" width="90" height="16" fill="#b08a5a"/>'
                f'<path d="M{px - 45} {py - 110} L{px - 45} {py} L{px + 45} {py} L{px + 45} {py - 110} L{px + 52} {py - 118}" {S}/></g>'
                f'<path d="M{x + 192} {y + 116} Q{x + 200} {y + 150} {x + 192} {y + 238}" stroke="#7fb6f0" stroke-width="5" fill="none"/>'
                f'<path d="M{x + 145} {y + 225} L{x + 150} {y + 230} L{x + 150} {y + 292} L{x + 225} {y + 292} L{x + 225} {y + 225}" {GLASS}/>'
                f'<rect x="{x + 152}" y="{y + 262}" width="71" height="28" {LIQ}/>')

    def eindampfen(x, y):
        cx = x + 120
        return (f'<path d="M{cx - 70} {y + 140} Q{cx} {y + 210} {cx + 70} {y + 140}" stroke="#222" stroke-width="3" fill="#fafafa"/>'
                + "".join(f'<rect x="{cx - 30 + i * 14}" y="{y + 160 + (i % 2) * 4}" width="9" height="9" fill="#fff" stroke="#888"/>'
                          for i in range(5))
                + "".join(f'<path d="M{cx - 30 + i * 30} {y + 120} q-10 -20 0 -40 q10 -20 0 -40" stroke="#aab" stroke-width="3" fill="none"/>'
                          for i in range(3))
                + f'<line x1="{cx - 60}" y1="{y + 200}" x2="{cx - 80}" y2="{y + 290}" {S}/>'
                f'<line x1="{cx + 60}" y1="{y + 200}" x2="{cx + 80}" y2="{y + 290}" {S}/>'
                f'<line x1="{cx - 75}" y1="{y + 196}" x2="{cx + 75}" y2="{y + 196}" stroke="#222" stroke-width="5"/>'
                f'<path d="M{cx} {y + 205} C{cx - 14} {y + 225} {cx - 6} {y + 245} {cx} {y + 255} '
                f'C{cx + 6} {y + 245} {cx + 14} {y + 225} {cx} {y + 205} Z" fill="#6fa8ff"/>'
                f'<rect x="{cx - 8}" y="{y + 255}" width="16" height="35" fill="#c7ccd6" stroke="#222" stroke-width="2"/>')

    def destillieren(x, y):
        return (f'<path d="M{x + 58} {y + 100} L{x + 58} {y + 150} A40 40 0 1 0 {x + 78} {y + 150} L{x + 78} {y + 100}" {GLASS}/>'
                f'<path d="M{x + 31} {y + 205} A40 40 0 0 0 {x + 105} {y + 205} Z" {LIQ}/>'
                f'<path d="M{x + 78} {y + 112} L{x + 200} {y + 170}" stroke="#222" stroke-width="12" stroke-linecap="round"/>'
                f'<path d="M{x + 78} {y + 112} L{x + 200} {y + 170}" stroke="#eef6ff" stroke-width="6" stroke-linecap="round"/>'
                f'<path d="M{x + 100} {y + 110} L{x + 190} {y + 153}" stroke="#7fd0d9" stroke-width="22" opacity="0.6"/>'
                f'<path d="M{x + 192} {y + 175} L{x + 192} {y + 220}" stroke="#7fb6f0" stroke-width="3" stroke-dasharray="5 5"/>'
                f'<path d="M{x + 170} {y + 215} L{x + 170} {y + 290} L{x + 215} {y + 290} L{x + 215} {y + 215}" {GLASS}/>'
                f'<rect x="{x + 172}" y="{y + 270}" width="41" height="18" {LIQ}/>'
                f'<path d="M{x + 68} {y + 252} C{x + 58} {y + 266} {x + 62} {y + 280} {x + 68} {y + 290} '
                f'C{x + 74} {y + 285} {x + 80} {y + 268} {x + 68} {y + 250} Z" fill="#6fa8ff"/>'
                f'<rect x="{x + 61}" y="{y + 290}" width="14" height="14" fill="#c7ccd6" stroke="#222" stroke-width="2"/>')

    body = [panel("filtrieren", 20, 20, 240, 310, "A", filtrieren(20, 20)),
            panel("eindampfen", 280, 20, 240, 310, "B", eindampfen(280, 20)),
            panel("destillieren", 540, 20, 240, 310, "C", destillieren(540, 20)),
            panel("dekantieren", 800, 20, 240, 310, "D", dekantieren(800, 20))]
    return svg(1060, 350, "Vier Verfahren zum Trennen von Stoffgemischen, A bis D", "\n".join(body))


# ------------------------------------------------------------------ Schalenmodell

def atom(cx, cy, z, shells):
    out = [f'<circle cx="{cx}" cy="{cy}" r="20" fill="#f2a33a" stroke="#222" stroke-width="2"/>',
           text(cx, cy + 6, f"{z}+", 15, weight="700")]
    for i, n in enumerate(shells):
        r = 42 + i * 26
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#8a93a8" stroke-width="2"/>')
        for j in range(n):
            a = -math.pi / 2 + j * 2 * math.pi / n
            out.append(f'<circle cx="{cx + r * math.cos(a):.1f}" cy="{cy + r * math.sin(a):.1f}" r="7" fill="#1f5fa8"/>')
    return "".join(out)


ATOME = {"natrium": (11, [2, 8, 1]), "sauerstoff": (8, [2, 6]), "neon": (10, [2, 8]), "chlor": (17, [2, 8, 7])}


def schalen():
    body = []
    for i, (k, (z, sh)) in enumerate(ATOME.items()):
        x = 20 + i * 250
        body.append(panel(k, x, 20, 230, 260, "ABCD"[i], atom(x + 115, 160, z, sh)))
    return svg(1020, 300, "Vier Atome im Schalenmodell, A bis D", "\n".join(body))


# ------------------------------------------------------------------ Periodensystem (erste 20 Elemente)

PSE = [("H", 1, 1, 1), ("He", 2, 1, 8), ("Li", 3, 2, 1), ("Be", 4, 2, 2), ("B", 5, 2, 3), ("C", 6, 2, 4), ("N", 7, 2, 5),
       ("O", 8, 2, 6), ("F", 9, 2, 7), ("Ne", 10, 2, 8), ("Na", 11, 3, 1), ("Mg", 12, 3, 2), ("Al", 13, 3, 3),
       ("Si", 14, 3, 4), ("P", 15, 3, 5), ("S", 16, 3, 6), ("Cl", 17, 3, 7), ("Ar", 18, 3, 8), ("K", 19, 4, 1),
       ("Ca", 20, 4, 2)]


def pse():
    w, h, x0, y0 = 92, 92, 70, 60
    b = []
    for g in range(1, 9):
        b.append(text(x0 + (g - 1) * w + w / 2, y0 - 16, ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"][g - 1], 18, weight="700",
                      fill="#555"))
    for p in range(1, 5):
        b.append(text(x0 - 30, y0 + (p - 1) * h + h / 2 + 7, str(p), 18, weight="700", fill="#555"))
    for sym, z, p, g in PSE:
        x, y = x0 + (g - 1) * w, y0 + (p - 1) * h
        b.append(f'<g data-region="{sym.lower()}" class="panel"><rect class="frame" x="{x + 3}" y="{y + 3}" width="{w - 6}" '
                 f'height="{h - 6}" rx="8" fill="#f7fbff" stroke="#bbb" stroke-width="2"/>'
                 f'{text(x + 14, y + 24, z, 14, anchor="start", fill="#555")}{text(x + w / 2, y + 64, sym, 30, weight="700")}</g>')
    return svg(x0 + 8 * w + 20, y0 + 4 * h + 20, "Ausschnitt aus dem Periodensystem mit den ersten 20 Elementen", "\n".join(b))


# ------------------------------------------------------------------ pH-Skala

PH_FARBEN = ["#d7191c", "#e8392a", "#f0632f", "#f59235", "#f8c03c", "#f3e33f", "#c9e04a", "#5fb848",
             "#2fa58a", "#2a8fb8", "#2a6bc0", "#3a4fb5", "#4b3aa8", "#5a2c96", "#5b1f80"]
PH_BEREICHE = {"stark_sauer": (0, 3), "schwach_sauer": (4, 6), "neutral": (7, 7), "schwach_basisch": (8, 10),
               "stark_basisch": (11, 14)}


def ph():
    w, x0, y0, gap = 56, 30, 30, 14
    b = []
    for i, (k, (a, e)) in enumerate(PH_BEREICHE.items()):
        xa = x0 + a * w + i * gap
        cells = "".join(f'<rect x="{xa + (v - a) * w}" y="{y0}" width="{w}" height="90" fill="{PH_FARBEN[v]}"/>'
                        + text(xa + (v - a) * w + w / 2, y0 + 120, v, 20, weight="700") for v in range(a, e + 1))
        b.append(f'<g data-region="{k}" class="panel"><rect class="frame" x="{xa - 5}" y="{y0 - 5}" width="{(e - a + 1) * w + 10}" '
                 f'height="138" rx="6" fill="#fff" stroke="#ddd" stroke-width="2"/>{cells}</g>')
    return svg(x0 * 2 + 15 * w + 4 * gap, 180, "pH-Skala von 0 bis 14 mit den Farben des Universalindikators", "\n".join(b))


# ------------------------------------------------------------------ Energiediagramme

def energiediagramme():
    def diagram(x, y, exo):
        ax = f'<path d="M{x + 50} {y + 270} L{x + 50} {y + 60} M{x + 50} {y + 270} L{x + 330} {y + 270}" stroke="#222" stroke-width="2.5" fill="none" marker-end="url(#pf)"/>'
        e1, e2 = (y + 190, y + 240) if exo else (y + 230, y + 170)
        top = y + 100
        curve = (f'<path d="M{x + 60} {e1} L{x + 110} {e1} C{x + 160} {e1} {x + 160} {top} {x + 195} {top} '
                 f'C{x + 230} {top} {x + 230} {e2} {x + 280} {e2} L{x + 320} {e2}" stroke="#d94040" stroke-width="4" fill="none"/>')
        labels = (text(x + 30, y + 70, "E", 20, weight="700") + text(x + 62, e1 - 10, "Ausgangsstoffe", 14, anchor="start")
                  + text(x + 300, e2 - 10, "Produkte", 14) + text(x + 300, y + 295, "Reaktionsverlauf", 14, anchor="end"))
        return ax + curve + labels
    body = [ARROW, panel("exotherm", 20, 20, 360, 320, "A", diagram(20, 20, True)),
            panel("endotherm", 400, 20, 360, 320, "B", diagram(400, 20, False))]
    return svg(780, 360, "Zwei Energiediagramme A und B", "\n".join(body))


ARROW = ('<defs><marker id="pf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
         '<path d="M0 0L10 5L0 10z" fill="#222"/></marker></defs>')


def main(out_dir):
    out = Path(out_dir)
    files = {"chem_geraete": geraete(), "chem_brenner": gasbrenner(), "chem_trennen": trennen(), "chem_schalen": schalen(),
             "chem_pse": pse(), "chem_ph": ph(), "chem_energie": energiediagramme()}
    for name, content in files.items():
        (out / f"{name}.svg").write_text(content, encoding="utf-8")
        print(name, len(content) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/frontend/bilder")
