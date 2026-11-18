// Erzeugt die Karten für Geografie in mathewelt/frontend/bilder/ (karte_*.svg).
//
// Grundlage: Natural Earth (gemeinfrei) über das npm-Paket world-atlas, Ländernamen und Regionen aus
// world-countries (ODbL). Die fertigen SVG-Dateien liegen im Repository, das Skript braucht man nur, wenn
// eine Karte neu gebaut werden soll:
//
//   mkdir /tmp/karten && cd /tmp/karten && npm i d3-geo@3.1.1 topojson-client@3.1.0 world-atlas@2.0.2 \
//       world-countries@5.1.0 polygon-clipping@0.15.7
//   NODE_PATH=/tmp/karten/node_modules node tools/gen_karten.mjs mathewelt/frontend/bilder
//
// Jede antippbare Fläche ist ein Element mit data-region. Namen stehen NICHT in der Karte (keine <title>),
// sonst könnte man sie beim Antippen ablesen. Die Bereichsnamen stehen in tools/gen_geografie.py.

import { createRequire } from "node:module";
import { writeFileSync } from "node:fs";
import { join } from "node:path";

const require = createRequire(import.meta.url);
const d3 = require("d3-geo");
const topojson = require("topojson-client");
const pc = require("polygon-clipping");
const countries = require("world-countries");

const OUT = process.argv[2] || "mathewelt/frontend/bilder";
const W110 = require("world-atlas/countries-110m.json");
const W50 = require("world-atlas/countries-50m.json");

const WATER = "#cfe8f7", LAND = "#e9e4d8", BORDER = "#ffffff", MUTED = "#d9d4c8";
const byNum = new Map(countries.filter((c) => c.ccn3).map((c) => [c.ccn3, c]));
const NAME_FIX = { Kosovo: "XK", "N. Cyprus": "CY", Somaliland: "SO" };
const byA2 = new Map(countries.map((c) => [c.cca2, c]));

function features(topo) {
  const list = topojson.feature(topo, topo.objects.countries).features.map((f) => {
    const meta = byNum.get(f.id) || byA2.get(NAME_FIX[f.properties.name]);
    return { geo: f.geometry, a2: meta ? meta.cca2.toLowerCase() : null, meta, name: f.properties.name };
  });
  // Die Krim gehört völkerrechtlich zur Ukraine (so auch in deutschen Schulatlanten).
  const ru = list.find((c) => c.a2 === "ru"), ua = list.find((c) => c.a2 === "ua");
  if (ru && ua && ru.geo.type === "MultiPolygon") {
    const isCrimea = (poly) => {
      const xs = poly[0].map((p) => p[0]), ys = poly[0].map((p) => p[1]);
      const cx = (Math.min(...xs) + Math.max(...xs)) / 2, cy = (Math.min(...ys) + Math.max(...ys)) / 2;
      return cx > 32 && cx < 37 && cy > 44 && cy < 46.3;
    };
    const crimea = ru.geo.coordinates.filter(isCrimea);
    if (crimea.length) {
      ru.geo = { type: "MultiPolygon", coordinates: ru.geo.coordinates.filter((p) => !isCrimea(p)) };
      const uaPolys = ua.geo.type === "Polygon" ? [ua.geo.coordinates] : ua.geo.coordinates;
      ua.geo = { type: "MultiPolygon", coordinates: pc.union(...uaPolys.map((p) => [p]), ...crimea.map((p) => [p])) };
    }
  }
  return list;
}

// Nachbarländer bekommen verschiedene Farben (gierige Färbung über die Nachbarschaft in den 1:50-Mio.-Daten)
const PALETTE = ["#f3c58b", "#a9d39e", "#f2a7a0", "#9fc9e8", "#f6dd7c", "#d7b0e0", "#8fc9b5", "#f5b5c8", "#c9d68b"];
const COLOR = (() => {
  const geoms = W50.objects.countries.geometries;
  const nb = topojson.neighbors(geoms);
  const keyOf = (g) => { const m = byNum.get(g.id) || byA2.get(NAME_FIX[g.properties.name]); return m ? m.cca2 : g.properties.name; };
  const keys = geoms.map(keyOf);
  const adj = new Map();
  geoms.forEach((g, i) => nb[i].forEach((j) => {
    if (keys[i] === keys[j]) return;
    (adj.get(keys[i]) || adj.set(keys[i], new Set()).get(keys[i])).add(keys[j]);
  }));
  adj.set("UA", new Set([...(adj.get("UA") || []), "RU"]));
  const order = [...new Set(keys)].sort((a, b) => (adj.get(b)?.size || 0) - (adj.get(a)?.size || 0));
  const col = new Map();
  for (const k of order) {
    const used = new Set([...(adj.get(k) || [])].map((n) => col.get(n)));
    let c = 0;
    while (used.has(c)) c++;
    col.set(k, c);
  }
  return (a2) => PALETTE[(col.get(a2.toUpperCase()) || 0) % PALETTE.length];
})();

function polys(geo) {
  if (!geo) return [];
  return fixAntimeridian(geo.type === "Polygon" ? [geo.coordinates] : geo.coordinates);
}

// Ringe, die über die Datumsgrenze (180°) laufen, an der Datumsgrenze teilen. Sonst zeichnet die Karte
// Querstriche über die ganze Welt (Russland, Fidschi). Ringe um den Pol (Antarktis) bleiben, wie sie sind.
const WORLD_BOX = [[[-180, -90], [180, -90], [180, 90], [-180, 90], [-180, -90]]];
function fixAntimeridian(multi) {
  const out = [];
  for (const poly of multi) {
    const outer = poly[0];
    let jump = false;
    for (let i = 1; i < outer.length; i++) if (Math.abs(outer[i][0] - outer[i - 1][0]) > 180) jump = true;
    if (!jump) { out.push(poly); continue; }
    const unwrap = (ring) => {
      const r = [[...ring[0]]];
      for (let i = 1; i < ring.length; i++) {
        let lon = ring[i][0];
        while (lon - r[i - 1][0] > 180) lon -= 360;
        while (lon - r[i - 1][0] < -180) lon += 360;
        r.push([lon, ring[i][1]]);
      }
      return r;
    };
    const u = poly.map(unwrap);
    if (Math.abs(u[0][u[0].length - 1][0] - u[0][0][0]) > 1) { out.push(poly); continue; }   // Polring
    for (const shift of [0, 360, -360]) {
      const moved = u.map((ring) => ring.map(([x, y]) => [x + shift, y]));
      out.push(...pc.intersection([moved], WORLD_BOX));
    }
  }
  return out;
}

const r1 = (n) => Math.round(n * 10) / 10;

function pathOf(multi, proj) {
  let d = "";
  for (const poly of multi) {
    for (const ring of poly) {
      const pts = densify(ring).map((p) => proj(p)).filter(Boolean);
      if (pts.length < 3) continue;
      // doppelte Punkte nach dem Runden weglassen
      let last = null, s = "";
      for (const [x, y] of pts) {
        const k = `${r1(x)} ${r1(y)}`;
        if (k === last) continue;
        s += (s ? "L" : "M") + k;
        last = k;
      }
      d += s + "Z";
    }
  }
  return d;
}

function densify(ring, step = 1) {
  const out = [];
  for (let i = 0; i < ring.length - 1; i++) {
    const [a, b] = [ring[i], ring[i + 1]];
    const n = Math.max(1, Math.ceil(Math.max(Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1])) / step));
    for (let k = 0; k < n; k++) out.push([a[0] + ((b[0] - a[0]) * k) / n, a[1] + ((b[1] - a[1]) * k) / n]);
  }
  out.push(ring[ring.length - 1]);
  return out;
}

function svg(w, h, label, body) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" role="img" aria-label="${label}">\n` +
    `<rect width="${w}" height="${h}" fill="${WATER}"/>\n${body}</svg>\n`;
}

function save(name, content) {
  writeFileSync(join(OUT, `${name}.svg`), content);
  console.log(name, Math.round(content.length / 1024), "KB");
}

// ------------------------------------------------------------------ Weltkarte: Kontinente

const W = 1000, H = 520;
const world = d3.geoNaturalEarth1().fitExtent([[46, 24], [W - 10, H - 8]], { type: "Sphere" });
const wproj = (p) => world(p);

function continentOf(c) {
  if (!c.meta) return null;
  const a2 = c.meta.cca2;
  if (["TR", "KZ", "GE", "AZ", "AM", "CY"].includes(a2)) return "asien";
  const r = c.meta.region, s = c.meta.subregion || "";
  if (r === "Europe") return "europa";
  if (r === "Africa") return "afrika";
  if (r === "Asia") return "asien";
  if (r === "Oceania") return "australien";
  if (r === "Antarctic") return "antarktis";
  if (r === "Americas") return s === "South America" ? "suedamerika" : "nordamerika";
  return null;
}

function continents() {
  const groups = {};
  for (const c of features(W110)) {
    if (c.name === "Fr. S. Antarctic Lands") continue;
    let k = continentOf(c);
    if (c.name === "Antarctica") k = "antarktis";
    if (!k) continue;
    const ps = polys(c.geo);
    if (c.a2 === "ru") {
      // Russland am Ural (etwa 60° O) teilen: Westen Europa, Osten Asien
      const west = pc.intersection(ps, [[[-10, 30], [60, 30], [60, 85], [-10, 85], [-10, 30]]]);
      const east = pc.difference(ps, [[[-10, 30], [60, 30], [60, 85], [-10, 85], [-10, 30]]]);
      (groups.europa ||= []).push(...west);
      (groups.asien ||= []).push(...east);
      continue;
    }
    for (const p of ps) {
      // Überseegebiete (z. B. Französisch-Guayana) zählen zu dem Kontinent, auf dem sie liegen
      const lon = p[0][0][0], lat = p[0][0][1];
      let kk = k;
      if (k === "europa" && lon < -30) kk = lat < 13 ? "suedamerika" : "nordamerika";
      (groups[kk] ||= []).push(p);
    }
  }
  const out = {};
  for (const [k, ps] of Object.entries(groups)) out[k] = k === "antarktis" ? ps : pc.union(...ps.map((p) => [p]));
  return out;
}

const CONT_COLORS = { europa: "#f3c58b", asien: "#f2a7a0", afrika: "#f6dd7c", nordamerika: "#a9d39e",
  suedamerika: "#8fc9b5", australien: "#d7b0e0", antarktis: "#f4f6f8" };

function landLayer(interactive) {
  const cont = continents();
  if (!interactive) {
    cont.europa = pc.union(cont.europa, cont.asien);
    delete cont.asien;
  }
  let body = "";
  for (const [k, ps] of Object.entries(cont)) {
    const attr = interactive ? ` data-region="${k}"` : "";
    const fill = interactive ? CONT_COLORS[k] : LAND;
    body += `<path${attr} fill="${fill}" stroke="#8a8170" stroke-width=".6" d="${pathOf(ps, wproj)}"/>\n`;
  }
  return body;
}

save("karte_kontinente", svg(W, H, "Weltkarte mit Kontinenten", landLayer(true)));

// ------------------------------------------------------------------ Weltkarte: Ozeane

const OCEANS = {
  nordpolarmeer: [[[-180, 66], [180, 66], [180, 90], [-180, 90], [-180, 66]]],
  suedpolarmeer: [[[-180, -90], [180, -90], [180, -60], [-180, -60], [-180, -90]]],
  indischer_ozean: [[[20, -60], [20, -35], [32, 30], [45, 33], [60, 30], [80, 30], [95, 28], [98, 16], [99, 10],
    [104, 1], [110, -7], [125, -9], [132, -12], [140, -30], [147, -43], [147, -60], [20, -60]]],
  pazifik: [
    [[-180, 66], [-100, 66], [-100, 49], [-105, 30], [-100, 20], [-95, 17], [-90, 16], [-85.5, 12], [-79.5, 9],
      [-77, 7], [-75, -5], [-68, -20], [-67, -55], [-67, -60], [-180, -60], [-180, 66]],
    [[180, 66], [100, 66], [115, 40], [110, 20], [105, 10], [104, 1], [110, -7], [125, -9], [132, -12], [140, -30],
      [147, -43], [147, -60], [180, -60], [180, 66]],
  ],
  atlantik: [[[-100, 66], [42, 66], [42, 41], [37, 37], [33, 31], [25, 30], [20, -35], [20, -60], [-67, -60],
    [-67, -55], [-68, -20], [-75, -5], [-77, 7], [-79.5, 9], [-85.5, 12], [-90, 16], [-95, 17], [-100, 20],
    [-105, 30], [-100, 49], [-100, 66]]],
};
const OCEAN_COLORS = { nordpolarmeer: "#d8eefb", suedpolarmeer: "#d8eefb", indischer_ozean: "#bfe0f3",
  pazifik: "#b3d9f0", atlantik: "#c6e4f6" };

{
  let body = "";
  for (const [k, rings] of Object.entries(OCEANS)) {
    const multi = rings.map((r) => [densify(r)]);
    body += `<path data-region="${k}" fill="${OCEAN_COLORS[k]}" stroke="#9cc6e0" stroke-width=".8" d="${pathOf(multi, wproj)}"/>\n`;
  }
  body += `<g pointer-events="none">${landLayer(false)}</g>\n`;
  save("karte_ozeane", svg(W, H, "Weltkarte mit Ozeanen", body));
}

// ------------------------------------------------------------------ Weltkarte: Gradnetz-Linien und Zonen

function lineAt(lat) {
  const pts = [];
  for (let lon = -180; lon <= 180; lon += 2) pts.push(world([lon, lat]));
  return "M" + pts.map(([x, y]) => `${r1(x)} ${r1(y)}`).join("L");
}
function meridian(lon) {
  const pts = [];
  for (let lat = -90; lat <= 90; lat += 2) pts.push(world([lon, lat]));
  return "M" + pts.map(([x, y]) => `${r1(x)} ${r1(y)}`).join("L");
}
const sphere = d3.geoPath(world)({ type: "Sphere" });
const graticule = d3.geoPath(world)(d3.geoGraticule().step([30, 30])());
const LAND_MUTED = landLayer(false);
const baseWorld = `<path d="${sphere}" fill="${WATER}" stroke="#9cc6e0"/>\n` +
  `<g pointer-events="none">${LAND_MUTED}</g>\n` +
  `<path d="${graticule}" fill="none" stroke="#7aa3bf" stroke-width=".5" stroke-dasharray="3 3" pointer-events="none"/>\n`;

{
  const LINES = { aequator: ["lat", 0, "#c0392b"], wendekreis_nord: ["lat", 23.44, "#e67e22"],
    wendekreis_sued: ["lat", -23.44, "#e67e22"], polarkreis_nord: ["lat", 66.56, "#2980b9"],
    polarkreis_sued: ["lat", -66.56, "#2980b9"], nullmeridian: ["lon", 0, "#27ae60"] };
  let body = baseWorld;
  for (const [k, [t, v, col]] of Object.entries(LINES)) {
    const d = t === "lat" ? lineAt(v) : meridian(v);
    body += `<g data-region="${k}" stroke="${col}"><path d="${d}" fill="none" stroke-width="2.5"/>` +
      `<path d="${d}" fill="none" stroke="transparent" stroke-width="22" pointer-events="stroke"/></g>\n`;
  }
  save("karte_linien", svg(W, H, "Weltkarte mit Gradnetz und besonderen Breitenkreisen", body));
}

{
  // Beleuchtungszonen als Breitenbänder
  const BANDS = { polar_nord: [66.56, 90, "#cfe3ff"], gemaessigt_nord: [23.44, 66.56, "#d7f0c6"],
    tropen: [-23.44, 23.44, "#ffd9a8"], gemaessigt_sued: [-66.56, -23.44, "#d7f0c6"],
    polar_sued: [-90, -66.56, "#cfe3ff"] };
  let body = `<path d="${sphere}" fill="${WATER}"/>\n`;
  for (const [k, [a, b, col]] of Object.entries(BANDS)) {
    const ring = densify([[-180, a], [180, a], [180, b], [-180, b], [-180, a]], 2);
    body += `<path data-region="${k}" fill="${col}" fill-opacity=".85" stroke="#8a8170" stroke-width=".6" d="${pathOf([[ring]], wproj)}"/>\n`;
  }
  body += `<g pointer-events="none" opacity=".55">${LAND_MUTED}</g>\n`;
  save("karte_zonen", svg(W, H, "Weltkarte mit Beleuchtungszonen", body));
}

{
  // Punkte A bis F im Gradnetz (Beschriftung der Linien am Rand)
  const PTS = { a: [0, 0], b: [30, 60], c: [-60, -30], d: [90, 30], e: [-120, 30], f: [150, -30] };
  let body = baseWorld;
  for (let lat = -60; lat <= 60; lat += 30) {
    const [x, y] = world([-180, lat]);
    const lab = lat === 0 ? "0°" : `${Math.abs(lat)}° ${lat > 0 ? "N" : "S"}`;
    body += `<text x="${r1(x - 4)}" y="${r1(y + 4)}" font-size="13" text-anchor="end" fill="#35556b" font-family="sans-serif">${lab}</text>\n`;
  }
  for (let lon = -150; lon <= 150; lon += 30) {
    const [x] = world([lon, 0]);
    const [, ytop] = world([lon, 90]);
    const lab = lon === 0 ? "0°" : `${Math.abs(lon)}° ${lon > 0 ? "O" : "W"}`;
    body += `<text x="${r1(x)}" y="${r1(Math.max(ytop - 2, 14))}" font-size="12" text-anchor="middle" fill="#35556b" font-family="sans-serif">${lab}</text>\n`;
  }
  for (const [k, p] of Object.entries(PTS)) {
    const [x, y] = world(p);
    body += `<g data-region="${k}" stroke="#c0392b"><circle cx="${r1(x)}" cy="${r1(y)}" r="16" fill="#fff" stroke-width="3"/>` +
      `<text x="${r1(x)}" y="${r1(y + 6)}" font-size="17" font-weight="700" text-anchor="middle" fill="#c0392b" stroke="none" font-family="sans-serif">${k.toUpperCase()}</text></g>\n`;
  }
  save("karte_punkte", svg(W, H, "Weltkarte mit Gradnetz und Punkten A bis F", body));
}

// ------------------------------------------------------------------ Ausschnitte mit Staaten

function regionMap(name, label, { center, rotate, parallels, box, regions, size: [w, h], fitTo }) {
  const proj = d3.geoConicConformal().rotate(rotate).center(center).parallels(parallels);
  const fit = { type: "MultiPoint", coordinates: densify(fitTo) };
  proj.fitExtent([[6, 6], [w - 6, h - 6]], fit);
  const clip = [densify(box)];
  let interactive = "", muted = "";
  for (const c of features(W50)) {
    if (!c.geo) continue;
    let ps;
    try { ps = pc.intersection(polys(c.geo), [clip]); } catch { continue; }
    if (!ps.length) continue;
    const d = pathOf(ps, (p) => proj(p));
    if (!d) continue;
    if (c.a2 && regions(c)) {
      interactive += `<path data-region="${c.a2}" fill="${COLOR(c.a2)}" stroke="${BORDER}" stroke-width=".9" d="${d}"/>\n`;
    } else {
      muted += `<path fill="${MUTED}" stroke="${BORDER}" stroke-width=".7" d="${d}"/>\n`;
    }
  }
  save(name, svg(w, h, label, `<g pointer-events="none">${muted}</g>\n${interactive}`));
}


// Zwergstaaten und Inselgebiete sind auf der Karte zu klein zum Antippen
const TINY = new Set(["fo", "sj", "ax", "gg", "je", "im", "gi", "va", "sm", "mc", "ad", "li", "mt"]);
regionMap("karte_europa", "Karte von Europa mit Staaten", {
  rotate: [-12, 0], center: [0, 53], parallels: [40, 65], size: [900, 820],
  box: [[-30, 30], [60, 30], [60, 75], [-30, 75], [-30, 30]],
  fitTo: [[-11, 35], [35, 35], [42, 47], [32, 71], [5, 71], [-11, 58], [-11, 35]],
  regions: (c) => c.meta.region === "Europe" && !TINY.has(c.a2),
});
regionMap("karte_afrika", "Karte von Afrika mit Staaten", {
  rotate: [-18, 0], center: [0, 2], parallels: [-20, 20], size: [820, 880],
  box: [[-30, -40], [60, -40], [60, 40], [-30, 40], [-30, -40]],
  fitTo: [[-18, -35], [52, -35], [52, 37], [-18, 37], [-18, -35]],
  regions: (c) => c.meta.region === "Africa",
});
regionMap("karte_suedamerika", "Karte von Mittel- und Südamerika mit Staaten", {
  rotate: [70, 0], center: [0, -10], parallels: [-30, 10], size: [760, 900],
  box: [[-120, -60], [-30, -60], [-30, 33], [-120, 33], [-120, -60]],
  fitTo: [[-118, -56], [-34, -56], [-34, 32], [-118, 32], [-118, -56]],
  regions: (c) => c.meta.region === "Americas" && c.a2 !== "us",
});
regionMap("karte_suedostasien", "Karte von Süd- und Südostasien mit Staaten", {
  rotate: [-105, 0], center: [0, 12], parallels: [0, 25], size: [900, 720],
  box: [[60, -15], [150, -15], [150, 40], [60, 40], [60, -15]],
  fitTo: [[66, -11], [142, -11], [142, 36], [66, 36], [66, -11]],
  regions: (c) => ["Southern Asia", "South-Eastern Asia", "Eastern Asia"].includes(c.meta.subregion),
});

// ------------------------------------------------------------------ Namen der antippbaren Staaten

// heute übliche deutsche Namen, wo world-countries ältere oder kurze Formen nutzt
const NAME_DE = { sz: "Eswatini", md: "Moldau", cd: "Demokratische Republik Kongo", cg: "Republik Kongo",
  ci: "Elfenbeinküste", gb: "Vereinigtes Königreich", sh: "St. Helena", tl: "Osttimor" };

{
  const names = {};
  for (const f of ["karte_europa", "karte_afrika", "karte_suedamerika", "karte_suedostasien"]) {
    const txt = require("node:fs").readFileSync(join(OUT, `${f}.svg`), "utf8");
    const keys = [...new Set([...txt.matchAll(/data-region="([a-z]+)"/g)].map((m) => m[1]))];
    names[f] = Object.fromEntries(keys.sort().map((k) => [k, NAME_DE[k] || byA2.get(k.toUpperCase()).translations.deu.common]));
  }
  const target = join(OUT, "..", "..", "..", "tools", "karten_regionen.json");
  writeFileSync(process.argv[3] || target, JSON.stringify(names, null, 1) + "\n");
}
