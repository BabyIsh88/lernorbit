"""Zeichnet die Bilder für die Themen aus dem Klassenbuch (0.1.53) nach mathewelt/frontend/bilder.

Aufruf: python tools/gen_schulstoff_bilder.py mathewelt/frontend/bilder

noten_*   eine Note im Notensystem: noten_<v|b><Nr>[k|b], v = Violinschlüssel, b = Bassschlüssel,
          Nr 04 = unterste Linie (jede Nummer ist eine Tonstufe), k = Kreuz, b am Ende = b-Vorzeichen
szene_*   einfache Szenen zum Beschreiben (Englisch, Describing pictures)
bio_*     Pantoffeltierchen und Euglena, antippbare Teile mit data-region
mbi_*     Ordnerbäume

Alles selbst gezeichnet, ohne Schriftzeichen aus Notenschriften. Kein <title> und keine Lösungen im Bild.
"""
import sys
from pathlib import Path

INK = "#20242c"


def svg(w, h, label, body, y0=0):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {w} {h}" role="img" aria-label="{label}">\n'
            f'<rect x="0" y="{y0}" width="{w}" height="{h}" rx="10" fill="#fff"/>\n{body}\n</svg>\n')


# ---------------------------------------------------------------- Noten

VIOLIN = ('<path d="M53 88 C43 85 42 70 54 69 C70 68 73 96 54 100 C32 103 25 80 40 63 C54 48 67 40 66 14 '
          'C65 0 55 2 51 18 C48 36 57 84 61 114 C63 130 46 134 42 122" fill="none" stroke="#20242c" stroke-width="4.5" '
          'stroke-linecap="round" stroke-linejoin="round"/><circle cx="46" cy="121" r="5.5" fill="#20242c"/>')
BASS = ('<path d="M36 41 C34 22 68 14 68 46 C68 72 50 88 30 98" fill="none" stroke="#20242c" stroke-width="5" '
        'stroke-linecap="round"/><circle cx="40" cy="42" r="7" fill="#20242c"/><circle cx="80" cy="30" r="4" fill="#20242c"/>'
        '<circle cx="80" cy="50" r="4" fill="#20242c"/>')
SHARP = '<path d="M-5 -17V19M5 -19V17M-10 -4L10 -9M-10 9L10 4" stroke="#20242c" stroke-width="3" fill="none"/>'
FLAT = '<path d="M-6 -28V11C4 6 9 -1 6 -6C3 -10 -3 -7 -6 -2" stroke="#20242c" stroke-width="3" fill="none" stroke-linejoin="round"/>'


def note(clef, step, acc=""):
    y = 100 - 10 * step
    b = [f'<path d="M20 {20 * i + 20}H240" stroke="{INK}" stroke-width="2"/>' for i in range(5)]
    b.append(VIOLIN if clef == "v" else BASS)
    ledger = list(range(-2, step - 1, -2)) + list(range(10, step + 1, 2))
    b += [f'<path d="M137 {100 - 10 * s}H183" stroke="{INK}" stroke-width="2"/>' for s in ledger]
    if acc:
        b.append(f'<g transform="translate(126 {y})">{SHARP if acc == "k" else FLAT}</g>')
    b.append(f'<ellipse cx="160" cy="{y}" rx="13" ry="9.5" transform="rotate(-20 160 {y})" fill="{INK}"/>')
    b.append(f'<path d="M172 {y - 3}V{y - 62}" stroke="{INK}" stroke-width="3"/>' if step < 4
             else f'<path d="M148 {y + 3}V{y + 62}" stroke="{INK}" stroke-width="3"/>')
    return svg(260, 220, "Notensystem mit einer Note", "\n".join(b), y0=-45)


def notes():
    out = {}
    for clef in "vb":
        for step in range(-4, 13):
            out[f"noten_{clef}{step + 4:02d}"] = note(clef, step)
    for step in range(-2, 9):
        for acc in "kb":
            out[f"noten_v{step + 4:02d}{acc}"] = note("v", step, acc)
    return out


# ---------------------------------------------------------------- Ordnerbäume

def tree(label, root):
    """root = (Name, [Kinder]); Kinder sind Ordner (Tupel) oder Dateinamen (str)."""
    rows = []

    def walk(node, depth, parent):
        folder = isinstance(node, tuple)
        rows.append((node[0] if folder else node, depth, parent, folder))
        me = len(rows) - 1
        for c in node[1] if folder else []:
            walk(c, depth + 1, me)

    walk(root, 0, None)
    b = []
    for i, (name, d, par, folder) in enumerate(rows):
        x, y = 24 + d * 46, 26 + i * 34
        if par is not None:
            px, py = 24 + (d - 1) * 46 + 14, 26 + par * 34 + 13
            b.append(f'<path d="M{px} {py}V{y}H{x - 4}" fill="none" stroke="#8a93a6" stroke-width="2"/>')
        if folder:
            b.append(f'<path d="M{x} {y - 11}h11l4 4h13v18h-28z" fill="#f5b942" stroke="#b9831a" stroke-width="1.5"/>')
        else:
            b.append(f'<path d="M{x + 4} {y - 12}h13l6 6v18h-19z" fill="#eef3ff" stroke="#6b7ea8" stroke-width="1.5"/>')
        b.append(f'<text x="{x + 36}" y="{y + 6}" font-family="sans-serif" font-size="17" fill="{INK}">{name}</text>')
    return svg(400, 34 * len(rows) + 20, label, "\n".join(b))


def folders():
    return {
        "mbi_ordner_schule": tree("Ordnerbaum", ("Schule", [("Deutsch", ["aufsatz.docx"]), ("Mathe", ["uebung.pdf", "formeln.xlsx"]),
                                                            ("Musik", ["lied.mp3", "referat.docx"])])),
        "mbi_ordner_fotos": tree("Ordnerbaum", ("Bilder", [("Ferien", [("Ostsee", ["strand.jpg", "hafen.jpg"]), ("Harz", ["wald.jpg"])]),
                                                           ("Geburtstag", ["torte.jpg"])])),
    }


# ---------------------------------------------------------------- Einzeller

def cells():
    from math import cos, pi, sin, tau
    cil = []
    for i in range(72):
        a = tau * i / 72
        x, y = 200 + 160 * cos(a), 130 + 72 * sin(a)
        cil.append(f"M{x:.0f} {y:.0f}L{200 + 176 * cos(a + .05):.0f} {130 + 90 * sin(a + .05):.0f}")
    star = lambda cx, cy: ('<g data-region="pulsierend" stroke="#2f7fb8" stroke-width="4" stroke-linecap="round">'   # noqa: E731
                           + f'<circle cx="{cx}" cy="{cy}" r="24" fill="#eaf5fc" stroke="none"/>'
                           + "".join(f'<path d="M{cx + 11 * cos(k * pi / 4):.0f} {cy + 11 * sin(k * pi / 4):.0f}'
                                     f'L{cx + 21 * cos(k * pi / 4):.0f} {cy + 21 * sin(k * pi / 4):.0f}"/>' for k in range(8))
                           + f'<circle cx="{cx}" cy="{cy}" r="9" fill="#bfe3f7" stroke-width="2"/></g>')
    food = lambda cx, cy: (f'<g data-region="nahrungsvakuole"><circle cx="{cx}" cy="{cy}" r="16" fill="#f7e3b0" stroke="#b58a2a" stroke-width="2"/>'   # noqa: E731
                           f'<g fill="#7a5a12"><circle cx="{cx - 5}" cy="{cy - 4}" r="3"/><circle cx="{cx + 5}" cy="{cy - 2}" r="3"/>'
                           f'<circle cx="{cx - 1}" cy="{cy + 6}" r="3"/></g></g>')
    para = "\n".join([
        f'<path data-region="wimpern" d="{"".join(cil)}" stroke="#5b7f52" stroke-width="3" fill="none" stroke-linecap="round"/>',
        f'<path data-region="wimpern" d="{"".join(cil)}" stroke="transparent" stroke-width="18" fill="none" pointer-events="stroke"/>',
        '<ellipse cx="200" cy="130" rx="160" ry="72" fill="#dff0d6" stroke="#5b7f52" stroke-width="4"/>',
        '<path data-region="mundfeld" d="M150 201 C165 168 190 150 222 146 C216 168 214 186 226 201 Z" fill="#f4c7c0" stroke="#b5665a" stroke-width="3"/>',
        '<ellipse data-region="grosskern" cx="222" cy="104" rx="38" ry="21" fill="#8a6fc0" stroke="#5d4691" stroke-width="2"/>',
        '<circle data-region="kleinkern" cx="172" cy="116" r="11" fill="#c0392b" stroke="#7d2219" stroke-width="2"/>',
        star(96, 120), star(312, 122), food(130, 164), food(272, 164), food(142, 86)])
    eug = "\n".join([
        '<path data-region="geissel" d="M62 128 C44 96 34 150 18 118 C12 104 20 92 12 78" fill="none" stroke="#3f6b35" stroke-width="5" stroke-linecap="round"/>',
        '<path data-region="geissel" d="M62 128 C44 96 34 150 18 118 C12 104 20 92 12 78" fill="none" stroke="transparent" stroke-width="28" pointer-events="stroke"/>',
        '<path d="M60 130 C80 70 190 62 280 92 C330 108 360 126 390 132 C356 140 330 156 280 170 C190 196 80 190 60 130Z" fill="#e4f4d8" stroke="#3f6b35" stroke-width="4"/>',
        '<g data-region="chloroplast" fill="#4ca64c" stroke="#2c6e2c" stroke-width="2">'
        + "".join(f'<ellipse cx="{x}" cy="{y}" rx="19" ry="10" transform="rotate({r} {x} {y})"/>' for x, y, r in
                  ((130, 104, -20), (180, 92, 5), (232, 98, 10), (140, 158, 20), (190, 168, 0), (180, 130, 0), (300, 116, 15), (306, 148, -12))) + "</g>",
        '<circle data-region="zellkern" cx="246" cy="138" r="22" fill="#8a6fc0" stroke="#5d4691" stroke-width="2"/>',
        '<ellipse data-region="augenfleck" cx="88" cy="116" rx="9" ry="8" fill="#e03a2f" stroke="#8e1d15" stroke-width="2"/>'])
    return {"bio_pantoffeltierchen": svg(400, 260, "Pantoffeltierchen unter dem Mikroskop, schematisch", para),
            "bio_euglena": svg(400, 260, "Euglena unter dem Mikroskop, schematisch", eug)}


# ---------------------------------------------------------------- Szenen (Englisch)

def person(x, y, shirt, legs="#3b4a6b", hair="#5a3a22", arms="", s=1.0, legs_d="M-6 34V62M6 34V62", long=False):
    back = f'<path d="M-13 -14Q-17 4 -15 14H15Q17 4 13 -14Z" fill="{hair}"/>' if long else ""
    return (f'<g transform="translate({x} {y}) scale({s})">{back}<path d="{legs_d}" stroke="{legs}" stroke-width="9" stroke-linecap="round" fill="none"/>'
            f'<rect x="-13" y="0" width="26" height="38" rx="9" fill="{shirt}"/>'
            f'<path d="{arms or "M-11 8L-20 28M11 8L20 28"}" stroke="{shirt}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            f'<circle cx="0" cy="-13" r="12" fill="#f2c9a5"/><path d="M-12 -14A12 12 0 0 1 12 -14Q0 -20 -12 -14Z" fill="{hair}"/>'
            f'<circle cx="-4" cy="-12" r="1.4" fill="{INK}"/><circle cx="4" cy="-12" r="1.4" fill="{INK}"/>'
            f'<path d="M-4 -7Q0 -3 4 -7" stroke="{INK}" stroke-width="1.5" fill="none"/></g>')


def scenes():
    sun = '<circle cx="{0}" cy="{1}" r="20" fill="#ffd23f"/>'
    park = "\n".join([
        '<rect width="400" height="300" rx="10" fill="#bfe4fb"/>',
        '<path d="M0 150L70 70L125 130L190 55L265 135L325 85L400 150V180H0Z" fill="#8fa3bd"/>'
        '<path d="M190 55L172 78L188 74L198 82L209 76Z M70 70L55 87L70 84L82 90L85 86Z" fill="#fff"/>',
        '<rect y="150" width="400" height="150" fill="#8ccb6b"/>', sun.format(352, 40),
        '<rect x="42" y="120" width="20" height="90" fill="#8a5a33"/><circle cx="52" cy="90" r="42" fill="#3f8f46"/>'
        '<circle cx="24" cy="112" r="26" fill="#3f8f46"/><circle cx="82" cy="112" r="26" fill="#3f8f46"/>',
        # Mädchen mit Drachen in der Mitte
        '<path d="M212 160Q232 110 258 58" stroke="#666" stroke-width="1.5" fill="none"/>'
        '<path d="M258 20L276 42L258 66L240 42Z" fill="#e94f8a" stroke="#a02a5a" stroke-width="2"/><path d="M258 66q8 8 0 16q-8 8 0 16" stroke="#a02a5a" stroke-width="2" fill="none"/>',
        person(192, 152, "#f2a33c", hair="#8a4a1f", arms="M-11 8L-20 26M11 8L20 8", long=True),
        # Bank mit lesendem Mann
        '<g stroke="#7a4b25" stroke-width="7" stroke-linecap="round"><path d="M290 196H388M290 178H388M298 200V228M380 200V228"/></g>',
        person(338, 158, "#4a7fc1", legs="#444", hair="#bbb", arms="M-11 8L-14 22M11 8L14 22", legs_d="M-6 36L-8 44L-8 66M6 36L8 44L8 66"),
        '<path d="M314 172L338 178L362 172V196L338 202L314 196Z" fill="#fff" stroke="#777" stroke-width="1.5"/>'
        '<path d="M319 180l14 3M319 186l14 3M343 183l14 -3M343 189l14 -3" stroke="#999" stroke-width="1.5"/>',
        # Hund mit Ball im Vordergrund
        '<g fill="#a8682f"><ellipse cx="150" cy="256" rx="34" ry="16"/><circle cx="190" cy="238" r="15"/>'
        '<path d="M126 262v24h9v-20zM168 262v24h9v-24z"/><path d="M118 250Q100 240 104 226l7 2q0 10 14 14z"/></g>'
        '<path d="M180 228q-10 4 -7 22q10 0 12 -14z" fill="#6f4119"/><circle cx="195" cy="234" r="2" fill="#20242c"/><circle cx="205" cy="240" r="3.5" fill="#20242c"/>'
        '<circle cx="238" cy="272" r="15" fill="#e0322b"/><path d="M226 266q12 8 24 0" stroke="#fff" stroke-width="2" fill="none"/>'])
    beach = "\n".join([
        '<rect width="400" height="300" rx="10" fill="#c4e9fb"/>', sun.format(56, 42),
        '<rect y="105" width="400" height="75" fill="#3f9fd0"/><path d="M0 176Q50 166 100 176T200 176T300 176T400 176V300H0Z" fill="#f3dc9c"/>',
        '<path d="M242 118h64l-12 18h-40z" fill="#b5472f"/><path d="M272 50V116" stroke="#6b4a2f" stroke-width="4"/><path d="M276 52L308 108H276ZM268 62L242 108H268Z" fill="#fff" stroke="#c9d3dc"/>',
        # Schirm und Handtuch links
        '<path d="M40 236L118 236L134 256L52 256Z" fill="#e94f8a"/><path d="M58 243l66 0" stroke="#fff" stroke-width="3"/>'
        '<path d="M86 150V244" stroke="#8a6a45" stroke-width="5"/><path d="M26 162A60 52 0 0 1 146 162Z" fill="#2f7fd0"/>'
        '<path d="M66 162Q70 122 86 111Q102 122 106 162Z" fill="#fff"/>',
        # Junge baut Sandburg rechts
        '<g fill="#d9b35c" stroke="#a98332" stroke-width="2"><path d="M284 236V206h9v7h7v-7h10v7h7v-7h9v30z"/><path d="M276 238h58l6 14h-70z"/></g><path d="M305 206v-18l14 6l-14 6" fill="#e0322b" stroke="#7d2219" stroke-width="1.5"/>',
        person(362, 190, "#38a169", legs="#1f4e79", arms="M-11 10L-30 24M11 10L-6 30", legs_d="M-6 36L-16 46L4 50M6 36L10 48L-4 54"),
        # Krebs im Vordergrund
        '<g stroke="#a92a1c" stroke-width="4" fill="none" stroke-linecap="round"><path d="M178 270l-16 6M180 277l-14 10M222 270l16 6M220 277l14 10M182 262l-14 -12M218 262l14 -12"/></g>'
        '<ellipse cx="200" cy="270" rx="25" ry="15" fill="#e2513d"/><circle cx="165" cy="246" r="8" fill="#e2513d"/><circle cx="235" cy="246" r="8" fill="#e2513d"/>'
        '<path d="M192 256v-9M208 256v-9" stroke="#a92a1c" stroke-width="3"/><circle cx="192" cy="245" r="3" fill="#20242c"/><circle cx="208" cy="245" r="3" fill="#20242c"/>'])
    room = "\n".join([
        '<rect width="400" height="300" rx="10" fill="#f6e7cf"/><rect y="205" width="400" height="95" fill="#c99a66"/>',
        # Fenster mit Regen
        '<rect x="160" y="40" width="90" height="100" fill="#8fa6b8" stroke="#fff" stroke-width="8"/><path d="M205 40V140M160 90H250" stroke="#fff" stroke-width="5"/>'
        '<path d="' + "".join(f"M{x} {y}l-4 11" for x, y in ((176, 50), (194, 60), (218, 50), (238, 62), (178, 72), (222, 72), (176, 100), (194, 112), (218, 100), (238, 112), (182, 120), (226, 122))) + '" stroke="#e8f6ff" stroke-width="3" stroke-linecap="round"/>',
        # Bett mit schlafender Katze
        '<rect x="14" y="135" width="12" height="105" fill="#7a4b25"/><rect x="14" y="185" width="135" height="34" rx="6" fill="#5b8bd9"/><rect x="28" y="172" width="38" height="20" rx="8" fill="#fff" stroke="#ccd"/>'
        '<rect x="140" y="180" width="10" height="60" fill="#7a4b25"/><rect x="14" y="216" width="135" height="8" fill="#7a4b25"/>',
        '<g><path d="M130 178q14 -4 8 -16" stroke="#444" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="108" cy="174" rx="27" ry="13" fill="#555"/><circle cx="84" cy="170" r="11" fill="#555"/>'
        '<path d="M75 164l2 -12l8 7zM86 160l7 -9l2 12z" fill="#555"/><path d="M77 170q3 3 6 0M86 170q3 3 6 0" stroke="#fff" stroke-width="1.6" fill="none"/></g>',
        # Schreibtisch mit Laptop und Lampe
        '<rect x="270" y="172" width="118" height="10" fill="#8a5a33"/><path d="M278 182V244M380 182V244" stroke="#8a5a33" stroke-width="8"/>'
        '<path d="M290 136h46v30h-46z" fill="#3a4152"/><path d="M294 140h38v22h-38z" fill="#9fd0f5"/><path d="M284 172l6 -6h46l6 6z" fill="#7b8496"/>'
        '<path d="M372 172V140L358 124" stroke="#444" stroke-width="4" fill="none"/><path d="M346 134l14 -18l12 10z" fill="#f2a33c"/><rect x="360" y="167" width="24" height="5" fill="#444"/>',
        # Skateboard vorne
        '<path d="M160 262q6 8 16 8h70q10 0 16 -8" stroke="#e0322b" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="182" cy="281" r="7" fill="#333"/><circle cx="240" cy="281" r="7" fill="#333"/>'])
    windows = "".join(f'<rect x="{x}" y="{y}" width="9" height="12"/>' for bx, top, n in ((12, 34, 3), (82, 14, 3), (152, 40, 4), (242, 20, 3), (322, 44, 3))
                      for x in range(bx + 8, bx + 8 + n * 18, 18) for y in range(top + 10, 130, 24))
    street = "\n".join([
        '<rect width="400" height="300" rx="10" fill="#d5dde6"/>',
        '<g fill="#7c8aa3"><rect x="12" y="34" width="62" height="136"/><rect x="152" y="40" width="82" height="130"/><rect x="322" y="44" width="66" height="126"/></g>'
        '<g fill="#93a0b5"><rect x="82" y="14" width="62" height="156"/><rect x="242" y="20" width="62" height="150"/></g>',
        f'<g fill="#f6e9a8">{windows}</g>',
        '<rect y="170" width="400" height="20" fill="#b9b2a6"/><rect y="190" width="400" height="110" fill="#5d626d"/><path d="M0 238H400" stroke="#fff" stroke-width="4" stroke-dasharray="26 20"/>',
        '<rect x="110" y="118" width="160" height="92" rx="10" fill="#d92f2f"/><g fill="#cfe8f8"><rect x="122" y="130" width="28" height="30"/><rect x="156" y="130" width="28" height="30"/><rect x="190" y="130" width="28" height="30"/><rect x="226" y="130" width="34" height="42"/></g>'
        '<circle cx="146" cy="212" r="15" fill="#222"/><circle cx="236" cy="212" r="15" fill="#222"/><circle cx="146" cy="212" r="6" fill="#bbb"/><circle cx="236" cy="212" r="6" fill="#bbb"/><rect x="262" y="188" width="9" height="8" fill="#ffe27a"/>',
        '<path d="M300 116V196" stroke="#333" stroke-width="5"/><rect x="288" y="70" width="24" height="54" rx="5" fill="#2b2f38"/><circle cx="300" cy="81" r="6" fill="#5b2a2a"/><circle cx="300" cy="97" r="6" fill="#5b4f2a"/><circle cx="300" cy="113" r="7" fill="#2ee06a"/>',
        '<path d="M356 158V116" stroke="#444" stroke-width="3"/><path d="M322 122A34 30 0 0 1 390 122Q382 116 373 122Q364 116 356 122Q348 116 339 122Q330 116 322 122Z" fill="#2f9e5b"/>',
        person(344, 146, "#7a4fc0", hair="#c98a2b", arms="M-11 8L-18 28M11 8L12 14", s=.95, long=True),
        person(82, 212, "#f2a33c", legs="#2f5fa8", arms="M-11 8L-30 4M11 8L30 12", legs_d="M-6 34L-14 58M6 34L16 58"),
        '<path d="M50 272q5 6 12 6h42q8 0 12 -6" stroke="#38a169" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="66" cy="286" r="5" fill="#111"/><circle cx="102" cy="286" r="5" fill="#111"/>'])
    return {"szene_park": svg(400, 300, "Szene im Park", park), "szene_strand": svg(400, 300, "Szene am Strand", beach),
            "szene_zimmer": svg(400, 300, "Szene in einem Zimmer", room), "szene_strasse": svg(400, 300, "Szene auf einer Straße", street)}


def main(out):
    out = Path(out)
    pics = {**notes(), **folders(), **cells(), **scenes()}
    for name, s in pics.items():
        (out / f"{name}.svg").write_text(s, encoding="utf-8")
    print(len(pics), "Bilder")


if __name__ == "__main__":
    main(sys.argv[1])
