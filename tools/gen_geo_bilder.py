"""Erzeugt die gezeichneten Bilder für Geografie in mathewelt/frontend/bilder/:
Klimadiagramme (klima_<ort>.svg), Bevölkerungsdiagramme, Schalenbau der Erde, Plattengrenzen und den
Gesteinskreislauf. Die Karten (karte_*.svg) kommen aus tools/gen_karten.mjs.

Aufruf: python tools/gen_geo_bilder.py mathewelt/frontend/bilder

Klimawerte sind gerundete langjährige Mittelwerte (Temperatur in °C, Niederschlag in mm je Monat).
Bereiche zum Antippen tragen data-region und keine Namen (kein <title>), damit nichts verraten wird.
"""
import sys
from pathlib import Path

FONT = 'font-family="sans-serif"'

KLIMA = {
    # Name, Land, Höhe, Temperatur Jan–Dez, Niederschlag Jan–Dez
    "erfurt": ("Erfurt", "Deutschland", 316,
               [-0.4, 0.4, 3.9, 7.9, 12.6, 15.7, 17.7, 17.4, 13.6, 9.0, 4.1, 0.9],
               [32, 30, 40, 42, 59, 72, 57, 58, 43, 32, 39, 40]),
    "manaus": ("Manaus", "Brasilien", 72,
               [26.1, 26.0, 26.1, 26.2, 26.4, 26.6, 26.8, 27.5, 27.9, 27.7, 27.3, 26.7],
               [264, 290, 316, 306, 240, 116, 85, 61, 82, 118, 175, 229]),
    "kairo": ("Kairo", "Ägypten", 74,
              [14.0, 15.2, 17.6, 21.2, 24.6, 27.0, 27.6, 27.6, 26.1, 23.7, 19.4, 15.6],
              [5, 4, 4, 1, 0, 0, 0, 0, 0, 1, 3, 6]),
    "jakutsk": ("Jakutsk", "Russland", 98,
                [-38.6, -33.8, -20.1, -4.8, 7.5, 16.4, 19.5, 15.2, 6.1, -7.8, -27.0, -37.6],
                [10, 8, 8, 10, 21, 36, 41, 38, 25, 19, 15, 10]),
    "brest": ("Brest", "Frankreich", 94,
              [6.7, 6.8, 8.2, 9.5, 12.2, 14.6, 16.4, 16.6, 15.1, 12.6, 9.4, 7.4],
              [125, 99, 87, 72, 71, 52, 57, 60, 72, 105, 114, 128]),
    "mumbai": ("Mumbai", "Indien", 11,
               [24.4, 25.2, 27.0, 28.7, 30.1, 29.0, 27.6, 27.3, 27.7, 28.7, 27.6, 25.6],
               [1, 1, 0, 1, 15, 520, 840, 580, 330, 75, 10, 2]),
    "kano": ("Kano", "Nigeria", 476,
             [21.6, 24.1, 28.1, 31.0, 30.6, 28.4, 26.4, 25.6, 26.8, 27.4, 25.1, 22.4],
             [0, 0, 2, 9, 55, 113, 207, 281, 123, 13, 0, 0]),
    "moskau": ("Moskau", "Russland", 156,
               [-6.5, -6.7, -1.0, 6.7, 13.2, 17.0, 19.2, 17.0, 11.3, 5.6, -1.2, -5.2],
               [52, 41, 35, 37, 49, 80, 85, 82, 68, 71, 55, 52]),
}

MONTHS = "JFMAMJJASOND"


def jahresmittel(temps):
    return round(sum(temps) / 12, 1)


def klimadiagramm(key):
    """Klimadiagramm nach Walter und Lieth: 10 °C entsprechen 20 mm, über 100 mm ist der Maßstab 1:10."""
    name, land, hoehe, T, P = KLIMA[key]
    tmin = min(-10, (int(min(T)) // 10 - (1 if min(T) < 0 else 0)) * 10)
    if max(P) <= 100:
        tmax = max(30, -(-max(P) // 20) * 10, -(-int(max(T)) // 10) * 10)
    else:
        tmax = 50 + 10 * ((max(P) - 100 + 199) // 200)
    w, h = 460, 400
    left, right, top, bottom = 60, 400, 70, 360
    unit = (bottom - top) / (tmax - tmin)            # Pixel je °C

    def y_t(t):
        return bottom - (t - tmin) * unit

    def y_p(p):
        u = p / 2 if p <= 100 else 50 + (p - 100) / 20
        return y_t(u)

    colw = (right - left) / 12
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Klimadiagramm {name}">',
           f'<rect width="{w}" height="{h}" fill="#fff"/>',
           f'<text x="{w/2}" y="24" text-anchor="middle" font-size="17" font-weight="700" {FONT}>{name}, {land} ({hoehe} m)</text>',
           f'<text x="{w/2}" y="46" text-anchor="middle" font-size="14" {FONT} fill="#444">'
           f'Jahresmittel {str(jahresmittel(T)).replace(".", ",")} °C · Jahresniederschlag {sum(P)} mm</text>']
    # Gitter und Achsen
    for t in range(tmin, tmax + 1, 10):
        y = y_t(t)
        out.append(f'<line x1="{left}" x2="{right}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e3e3e3"/>')
        if t <= max(30, max(T) + 10):
            out.append(f'<text x="{left-6}" y="{y+4:.1f}" text-anchor="end" font-size="12" fill="#c0392b" {FONT}>{t}</text>')
        if t >= 0:
            mm = t * 2 if t <= 50 else 100 + (t - 50) * 20
            out.append(f'<text x="{right+6}" y="{y+4:.1f}" font-size="12" fill="#1f5fa8" {FONT}>{mm}</text>')
    out.append(f'<text x="{left-6}" y="{top-10}" text-anchor="end" font-size="12" fill="#c0392b" {FONT}>°C</text>')
    out.append(f'<text x="{right+6}" y="{top-10}" font-size="12" fill="#1f5fa8" {FONT}>mm</text>')
    if max(P) > 100:
        y = y_t(50)
        out.append(f'<line x1="{left}" x2="{right}" y1="{y:.1f}" y2="{y:.1f}" stroke="#1f5fa8" stroke-dasharray="4 3"/>')
    # Niederschlag als Säulen
    for i, p in enumerate(P):
        if p <= 0:
            continue
        x = left + i * colw + 4
        y0, y1 = y_t(0), y_p(p)
        out.append(f'<rect x="{x:.1f}" y="{y1:.1f}" width="{colw-8:.1f}" height="{y0-y1:.1f}" fill="#4a90d9" opacity=".85"/>')
    # Temperatur als Linie
    pts = " ".join(f"{left + (i + .5) * colw:.1f},{y_t(t):.1f}" for i, t in enumerate(T))
    out.append(f'<polyline points="{pts}" fill="none" stroke="#c0392b" stroke-width="3" stroke-linejoin="round"/>')
    for i, t in enumerate(T):
        out.append(f'<circle cx="{left + (i + .5) * colw:.1f}" cy="{y_t(t):.1f}" r="3" fill="#c0392b"/>')
    out.append(f'<line x1="{left}" x2="{right}" y1="{y_t(0):.1f}" y2="{y_t(0):.1f}" stroke="#555"/>')
    out.append(f'<line x1="{left}" x2="{left}" y1="{top}" y2="{bottom}" stroke="#555"/>')
    out.append(f'<line x1="{right}" x2="{right}" y1="{top}" y2="{bottom}" stroke="#555"/>')
    for i, m in enumerate(MONTHS):
        out.append(f'<text x="{left + (i + .5) * colw:.1f}" y="{bottom+18}" text-anchor="middle" font-size="13" {FONT}>{m}</text>')
    out.append('</svg>')
    return "\n".join(out)


def bevoelkerung():
    """Drei Grundformen nebeneinander: A Pyramide, B Glocke, C Urne. Antippbar als Bereich a, b, c."""
    groups = 17

    def pyramide(i):
        return 11 * (0.82 ** i)

    def glocke(i):
        return 6.2 if i < 11 else 6.2 * (0.72 ** (i - 10))

    def urne(i):
        base = [3.6, 3.8, 4.0, 4.3, 5.0, 5.6, 6.0, 6.4, 7.0, 7.4, 7.6, 7.3, 6.6, 5.8, 4.8, 3.6, 2.6]
        return base[i]

    w, h = 900, 424
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Drei Bevölkerungsdiagramme A, B und C">',
           f'<rect width="{w}" height="{h}" fill="#fff"/>']
    for k, (key, fn) in enumerate((("a", pyramide), ("b", glocke), ("c", urne))):
        cx = 150 + k * 300
        top, bar = 60, 17
        out.append(f'<g data-region="{key}" class="panel">')
        out.append(f'<rect class="frame" x="{cx-140}" y="20" width="280" height="370" rx="14" fill="#fafafa" stroke="#ddd"/>')
        out.append(f'<text x="{cx}" y="46" text-anchor="middle" font-size="22" font-weight="700" {FONT}>{key.upper()}</text>')
        for i in range(groups):
            y = top + (groups - 1 - i) * bar + 10
            v = fn(i) * 11
            out.append(f'<rect x="{cx - 2 - v:.1f}" y="{y}" width="{v:.1f}" height="{bar-3}" fill="#5b8fd1"/>')
            out.append(f'<rect x="{cx + 2}" y="{y}" width="{v:.1f}" height="{bar-3}" fill="#e2879a"/>')
        out.append(f'<line x1="{cx}" x2="{cx}" y1="{top+6}" y2="{top + groups*bar + 10}" stroke="#666"/>')
        out.append(f'<text x="{cx-70}" y="{top + groups*bar + 30}" text-anchor="middle" font-size="12" fill="#5b8fd1" {FONT}>Männer</text>')
        out.append(f'<text x="{cx+70}" y="{top + groups*bar + 30}" text-anchor="middle" font-size="12" fill="#c0607a" {FONT}>Frauen</text>')
        out.append('</g>')
    out.append(f'<text x="{w/2}" y="414" text-anchor="middle" font-size="13" fill="#666" {FONT}>'
               'Jedes Diagramm zeigt die Altersgruppen: unten die Kinder, oben die alten Menschen.</text>')
    out.append('</svg>')
    return "\n".join(out)


def schalenbau():
    """Schnitt durch die Erde (Viertel): Kruste, Mantel, äußerer Kern, innerer Kern."""
    w, h = 520, 440
    cx, cy, R = 60, 400, 380
    rings = [("erdkruste", R, "#8d6e4c"), ("erdmantel", R - 14, "#e98c3a"),
             ("aeusserer_kern", R * 0.55, "#f2c94c"), ("innerer_kern", R * 0.19, "#f7f0c6")]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Schnitt durch die Erde">',
           f'<rect width="{w}" height="{h}" fill="#eaf4fb"/>']
    for key, r, col in rings:
        out.append(f'<path data-region="{key}" d="M{cx} {cy} L{cx} {cy-r:.1f} A{r:.1f} {r:.1f} 0 0 1 {cx+r:.1f} {cy} Z" '
                   f'fill="{col}" stroke="#5a4632" stroke-width="1.5"/>')
    # Kruste ist dünn: breitere unsichtbare Tippfläche
    out.append(f'<path data-region="erdkruste" d="M{cx} {cy-R+7} A{R-7} {R-7} 0 0 1 {cx+R-7} {cy}" fill="none" '
               f'stroke="transparent" stroke-width="26" pointer-events="stroke"/>')
    for i, (key, r, _) in enumerate(rings):
        n = i + 1
        rr = (r + (rings[i + 1][1] if i + 1 < len(rings) else 0)) / 2 if key != "erdkruste" else r + 18
        x, y = cx + rr * 0.72, cy - rr * 0.69
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="#fff" stroke="#333" pointer-events="none"/>'
                   f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-size="15" font-weight="700" {FONT} pointer-events="none">{n}</text>')
    out.append('</svg>')
    return "\n".join(out)


def plattengrenzen():
    """Drei Plattengrenzen im Schema: A auseinander, B aufeinander zu (Abtauchen), C aneinander vorbei."""
    w, h = 900, 320

    def arrow(x1, y1, x2, y2, col="#c0392b"):
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="5" marker-end="url(#pfeil)"/>')

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Drei Arten von Plattengrenzen A, B und C">',
           '<defs><marker id="pfeil" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
           '<path d="M0 0L10 5L0 10z" fill="#c0392b"/></marker></defs>',
           f'<rect width="{w}" height="{h}" fill="#fff"/>']
    # A: auseinander (Seitenansicht, Magma steigt auf)
    out.append('<g data-region="a" class="panel"><rect class="frame" x="10" y="10" width="280" height="300" rx="14" fill="#f7fbff" stroke="#ddd"/>'
               f'<text x="150" y="40" text-anchor="middle" font-size="22" font-weight="700" {FONT}>A</text>'
               '<rect x="30" y="150" width="110" height="40" fill="#9c7a54"/><rect x="160" y="150" width="110" height="40" fill="#9c7a54"/>'
               '<path d="M140 290 Q150 220 140 170 L160 170 Q150 220 160 290 Z" fill="#e8562a"/>'
               '<rect x="30" y="190" width="240" height="100" fill="#f0a35e" opacity=".55"/>'
               + arrow(110, 120, 50, 120) + arrow(190, 120, 250, 120) + '</g>')
    # B: aufeinander zu, eine Platte taucht ab
    out.append('<g data-region="b" class="panel"><rect class="frame" x="310" y="10" width="280" height="300" rx="14" fill="#f7fbff" stroke="#ddd"/>'
               f'<text x="450" y="40" text-anchor="middle" font-size="22" font-weight="700" {FONT}>B</text>'
               '<path d="M330 150 L450 150 L540 260 L520 275 L440 190 L330 190 Z" fill="#6f8fb0"/>'
               '<path d="M450 150 L470 115 L490 140 L570 140 L570 190 L460 190 Z" fill="#9c7a54"/>'
               '<path d="M468 117 L478 100 L486 117 Z" fill="#e8562a"/>'
               + arrow(350, 120, 410, 120) + arrow(560, 110, 510, 110) + '</g>')
    # C: aneinander vorbei (Draufsicht)
    out.append('<g data-region="c" class="panel"><rect class="frame" x="610" y="10" width="280" height="300" rx="14" fill="#f7fbff" stroke="#ddd"/>'
               f'<text x="750" y="40" text-anchor="middle" font-size="22" font-weight="700" {FONT}>C</text>'
               '<rect x="640" y="70" width="105" height="220" fill="#9c7a54"/><rect x="755" y="70" width="105" height="220" fill="#b39168"/>'
               '<line x1="750" y1="65" x2="750" y2="295" stroke="#333" stroke-width="3" stroke-dasharray="8 5"/>'
               + arrow(692, 250, 692, 120) + arrow(808, 120, 808, 250) + '</g>')
    out.append('</svg>')
    return "\n".join(out)


def gesteinskreislauf():
    """Gesteinskreislauf mit vier nummerierten Feldern; die Pfeile sind mit den Vorgängen beschriftet."""
    w, h = 760, 520
    boxes = {"magma": (290, 400), "magmatisch": (60, 230), "sediment": (290, 40), "metamorph": (520, 230)}
    nums = {"magma": 1, "magmatisch": 2, "sediment": 3, "metamorph": 4}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Gesteinskreislauf mit vier Feldern">',
           '<defs><marker id="sp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
           '<path d="M0 0L10 5L0 10z" fill="#555"/></marker></defs>',
           f'<rect width="{w}" height="{h}" fill="#fff"/>']

    def arr(x1, y1, x2, y2, text, tx, ty):
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#555" stroke-width="3" marker-end="url(#sp)"/>'
                f'<text x="{tx}" y="{ty}" text-anchor="middle" font-size="14" {FONT} fill="#333">{text}</text>')

    out.append(arr(300, 410, 210, 300, "Abkühlung, Erstarrung", 170, 380))
    out.append(arr(180, 220, 290, 110, "Verwitterung, Abtragung,", 150, 140))
    out.append('<text x="150" y="158" text-anchor="middle" font-size="14" font-family="sans-serif" fill="#333">Ablagerung</text>')
    out.append(arr(470, 110, 580, 220, "Druck und Hitze", 610, 150))
    out.append(arr(590, 300, 470, 410, "Aufschmelzen", 610, 390))
    out.append(arr(240, 265, 515, 265, "Druck und Hitze", 380, 255))
    for key, (x, y) in boxes.items():
        out.append(f'<g data-region="{key}" class="panel"><rect class="frame" x="{x}" y="{y}" width="180" height="80" rx="16" fill="#f6efe2" stroke="#9c7a54" stroke-width="2"/>'
                   f'<text x="{x+90}" y="{y+52}" text-anchor="middle" font-size="32" font-weight="700" {FONT} fill="#6b4f2f">{nums[key]}</text></g>')
    out.append('</svg>')
    return "\n".join(out)


def main(out_dir):
    out = Path(out_dir)
    files = {f"klima_{k}": klimadiagramm(k) for k in KLIMA}
    files.update({"bevoelkerung_formen": bevoelkerung(), "erde_schalen": schalenbau(),
                  "plattengrenzen": plattengrenzen(), "gesteinskreislauf": gesteinskreislauf()})
    for name, content in files.items():
        (out / f"{name}.svg").write_text(content + "\n", encoding="utf-8")
        print(name, len(content) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mathewelt/frontend/bilder")
