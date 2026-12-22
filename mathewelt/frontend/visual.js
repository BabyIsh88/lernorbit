// Kleine SVG-Bilder: Bildhilfen zu Aufgaben und Abzeichen-Medaillen.

import { api, h } from "./core.js";

const NS = "http://www.w3.org/2000/svg";

function el(tag, attrs = {}, ...kids) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) if (v !== null && v !== undefined) e.setAttribute(k, v);
  for (const c of kids.flat()) if (c) e.append(c);
  return e;
}

function txt(x, y, s, attrs = {}) {
  const t = el("text", { x, y, "text-anchor": "middle", class: "vis-text", ...attrs });
  t.textContent = s;
  return t;
}

function svg(w, hgt, label) {
  return el("svg", { viewBox: `0 0 ${w} ${hgt}`, class: "vis", role: "img", "aria-label": label,
    style: `max-width:${Math.min(340, Math.round(w * 1.25))}px` });
}

const fracLabel = (s) => String(s).replace(/-/g, "−");

// --------------------------------------------------------------- Bildhilfen

function bars(v) {
  const list = (v.bars || []).slice(0, 3);
  const W = 300, BH = 34, GAP = 30;
  const s = svg(W + 20, list.length * (BH + GAP) + 4, "Bruchstreifen");
  list.forEach((b, i) => {
    const y = 4 + i * (BH + GAP);
    const d = Math.max(1, Math.min(60, b.d | 0));
    const n = Math.max(0, Math.min(d, b.n | 0));
    const pw = W / d;
    for (let k = 0; k < d; k++) {
      s.append(el("rect", { x: 10 + k * pw, y, width: pw, height: BH, class: k < n ? "vis-on" : "vis-off" }));
    }
    s.append(el("rect", { x: 10, y, width: W, height: BH, class: "vis-frame" }));
    s.append(txt(10 + W / 2, y + BH + 18, fracLabel(b.label || `${n}/${d}`)));
  });
  return s;
}

function pie(v) {
  const d = Math.max(1, Math.min(24, v.d | 0)), n = Math.max(0, Math.min(d, v.n | 0));
  const s = svg(180, 190, `Kreis mit ${d} Teilen, ${n} gefärbt`);
  const cx = 90, cy = 85, r = 75;
  if (d === 1) {
    s.append(el("circle", { cx, cy, r, class: n ? "vis-on" : "vis-off" }));
  } else {
    for (let k = 0; k < d; k++) {
      const a0 = -Math.PI / 2 + (2 * Math.PI * k) / d, a1 = -Math.PI / 2 + (2 * Math.PI * (k + 1)) / d;
      const large = a1 - a0 > Math.PI ? 1 : 0;
      const p = `M${cx},${cy} L${cx + r * Math.cos(a0)},${cy + r * Math.sin(a0)} A${r},${r} 0 ${large} 1 ${cx + r * Math.cos(a1)},${cy + r * Math.sin(a1)} Z`;
      s.append(el("path", { d: p, class: k < n ? "vis-on" : "vis-off" }));
    }
  }
  s.append(el("circle", { cx, cy, r, class: "vis-frame" }));
  s.append(txt(cx, 184, `${n}/${d}`));
  return s;
}

function dots(v) {
  const rows = Math.max(1, Math.min(12, v.rows | 0)), cols = Math.max(1, Math.min(12, v.cols | 0));
  const step = 22;
  const s = svg(cols * step + 16, rows * step + 34, `${rows} Reihen mit je ${cols} Punkten`);
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) s.append(el("circle", { cx: 8 + step / 2 + c * step, cy: 8 + step / 2 + r * step, r: 7, class: "vis-dot" }));
  }
  s.append(txt((cols * step + 16) / 2, rows * step + 28, `${rows} Reihen · ${cols} Punkte`));
  return s;
}

function niceStep(span, maxTicks) {
  for (const st of [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000]) if (span / st <= maxTicks) return st;
  return Math.ceil(span / maxTicks);
}

function numberline(v) {
  let lo = Number(v.min), hi = Number(v.max);
  if (!(hi > lo)) { lo = -10; hi = 10; }
  const W = 320, s = svg(W + 20, 86, `Zahlenstrahl von ${lo} bis ${hi}`);
  const X = (x) => 10 + ((x - lo) / (hi - lo)) * W;
  const y = 46;
  s.append(el("line", { x1: 4, y1: y, x2: W + 16, y2: y, class: "vis-axis" }));
  s.append(el("path", { d: `M${W + 16},${y} l-8,-5 v10 z`, class: "vis-arrow" }));
  const st = niceStep(hi - lo, 12);
  for (let x = Math.ceil(lo / st) * st; x <= hi; x += st) {
    s.append(el("line", { x1: X(x), y1: y - 6, x2: X(x), y2: y + 6, class: "vis-axis" }));
    s.append(txt(X(x), y + 22, String(x).replace("-", "−"), { class: "vis-text small" }));
  }
  if (lo < 0 && hi > 0 && 0 % st !== 0) s.append(el("line", { x1: X(0), y1: y - 9, x2: X(0), y2: y + 9, class: "vis-axis" }));
  for (const p of (v.points || []).slice(0, 4)) {
    const px = X(Number(p.x));
    s.append(el("circle", { cx: px, cy: y, r: 6, class: "vis-point" }));
    if (p.label) s.append(txt(px, y - 14, p.label, { class: "vis-text strong" }));
  }
  return s;
}

function coord(v) {
  let lo = Math.round(Number(v.min)), hi = Math.round(Number(v.max));
  if (!(hi > lo) || hi - lo > 24) { lo = -6; hi = 6; }
  const N = hi - lo, cell = Math.max(14, Math.min(28, Math.floor(280 / N)));
  const size = N * cell, pad = 18;
  const s = svg(size + 2 * pad, size + 2 * pad, `Koordinatensystem von ${lo} bis ${hi}`);
  const X = (x) => pad + (x - lo) * cell, Y = (y) => pad + (hi - y) * cell;
  for (let i = lo; i <= hi; i++) {
    s.append(el("line", { x1: X(i), y1: Y(lo), x2: X(i), y2: Y(hi), class: "vis-grid" }));
    s.append(el("line", { x1: X(lo), y1: Y(i), x2: X(hi), y2: Y(i), class: "vis-grid" }));
  }
  const ox = Math.min(hi, Math.max(lo, 0)), oy = Math.min(hi, Math.max(lo, 0));
  s.append(el("line", { x1: X(lo), y1: Y(oy), x2: X(hi), y2: Y(oy), class: "vis-axis" }));
  s.append(el("line", { x1: X(ox), y1: Y(lo), x2: X(ox), y2: Y(hi), class: "vis-axis" }));
  s.append(txt(X(hi) + 9, Y(oy) + 4, "x", { class: "vis-text small" }));
  s.append(txt(X(ox), Y(hi) - 6, "y", { class: "vis-text small" }));
  const st = niceStep(N, 8);
  for (let i = Math.ceil(lo / st) * st; i <= hi; i += st) {
    if (i === 0) continue;
    s.append(txt(X(i), Y(oy) + 13, String(i).replace("-", "−"), { class: "vis-text tiny" }));
    s.append(txt(X(ox) - 8, Y(i) + 3, String(i).replace("-", "−"), { class: "vis-text tiny" }));
  }
  for (const p of (v.points || []).slice(0, 6)) {
    s.append(el("circle", { cx: X(Number(p.x)), cy: Y(Number(p.y)), r: 5, class: "vis-point" }));
    if (p.label) s.append(txt(X(Number(p.x)) + 10, Y(Number(p.y)) - 7, p.label, { class: "vis-text strong", "text-anchor": "start" }));
  }
  return s;
}

const KINDS = { bars, pie, dots, numberline, coord };

export function visualSVG(v) {
  if (!v || !KINDS[v.kind]) return null;
  try { return KINDS[v.kind](v); } catch { return null; }
}

// --------------------------------------------------------------- Abzeichen

// Symbole auf 0..40 gezeichnet, Mitte 20/20.
const ICONS = {
  star: "M20 6l4.1 8.4 9.2 1.3-6.7 6.5 1.6 9.2L20 27l-8.2 4.4 1.6-9.2-6.7-6.5 9.2-1.3z",
  stars: "M14 8l2.6 5.3 5.8.8-4.2 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.2-4.1 5.8-.8zM28 18l2 4 4.4.6-3.2 3.1.8 4.4-4-2.1-4 2.1.8-4.4-3.2-3.1 4.4-.6z",
  moon: "M24 7a13 13 0 1 0 9 22A11 11 0 0 1 24 7z",
  flame: "M20 5c2 6 9 9 9 17a9 9 0 0 1-18 0c0-4 2-6 4-8 0 3 1 5 3 5-1-5 0-10 2-14z",
  rocket: "M20 5c5 4 7 10 6 17l3 5-4 1-1-3h-8l-1 3-4-1 3-5c-1-7 1-13 6-17zM20 13a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17 30h6l-3 6z",
  calendar: "M8 11h24v21H8zM8 11v6h24v-6M14 7v6M26 7v6M13 22h4v4h-4zM19 22h4v4h-4z",
  check: "M9 21l7 7 15-16",
  trophy: "M13 8h14v8a7 7 0 0 1-14 0zM13 10H8a5 5 0 0 0 5 7M27 10h5a5 5 0 0 1-5 7M20 23v5M14 32h12l-2-4h-8z",
  magnifier: "M17 8a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM24 24l8 8",
  book: "M8 10c4-2 8-2 12 1 4-3 8-3 12-1v20c-4-2-8-2-12 1-4-3-8-3-12-1zM20 11v20",
  pencil: "M27 7l6 6-17 17H10v-6zM24 10l6 6",
  mountain: "M5 32l11-18 6 9 4-5 9 14zM16 14l3 5-3-1-3 1z",
  bolt: "M23 5L11 22h8l-2 13 12-17h-8z",
  gift: "M8 15h24v6H8zM10 21h20v12H10zM20 15v18M20 15c-3-6-9-6-8-2 1 2 5 2 8 2zM20 15c3-6 9-6 8-2-1 2-5 2-8 2z",
  pie: "M20 8a12 12 0 1 0 12 12H20zM23 5v12h12A12 12 0 0 0 23 5z",
  times: "M12 12l16 16M28 12L12 28",
  divide: "M10 20h20M20 11a2 2 0 1 0 0 .1M20 29a2 2 0 1 0 0 .1",
  plusminus: "M20 8v14M13 15h14M13 30h14",
  scale: "M20 7v25M12 32h16M8 13h24M8 13l-4 9h8zM32 13l-4 9h8zM4 22a4 3 0 0 0 8 0M28 22a4 3 0 0 0 8 0",
  letter: "M10 31l8-22h4l8 22M13 23h14",
  grid: "M9 9h22v22H9zM9 16h22M9 24h22M16 9v22M24 9v22",
  percent: "M29 9L11 31M13 9a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM27 23a4 4 0 1 0 0 8 4 4 0 0 0 0-8z",
  square: "M10 10h20v20H10zM10 10l20 20",
  clock: "M20 8a12 12 0 1 0 0 24 12 12 0 0 0 0-24zM20 13v8l5 3",
  target: "M20 8a12 12 0 1 0 0 24 12 12 0 0 0 0-24zM20 13a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM20 18a2 2 0 1 0 0 4 2 2 0 0 0 0-4z",
  crown: "M8 28l-2-16 8 7 6-10 6 10 8-7-2 16zM9 32h22",
  heart: "M20 32S7 24 7 15a6.5 6.5 0 0 1 13-1 6.5 6.5 0 0 1 13 1c0 9-13 17-13 17z",
  planet: "M20 11a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM5 25c3 3 27-5 30-11 1-3-4-3-8-2",
  compass: "M20 7a13 13 0 1 0 0 26 13 13 0 0 0 0-26zM25 15l-3 7-7 3 3-7z",
  globe: "M20 7a13 13 0 1 0 0 26 13 13 0 0 0 0-26zM7 20h26M20 7c-5 4-5 22 0 26M20 7c5 4 5 22 0 26",
  flask: "M16 7h8M17 7v9l-8 14a2 2 0 0 0 2 3h18a2 2 0 0 0 2-3l-8-14V7M12 26h16",
  atom: "M20 18a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM20 8c-4 0-4 24 0 24s4-24 0-24zM9 14c2-3.5 22 8.5 20 12s-22-8.5-20-12zM9 26c-2-3.5 18-15.5 20-12s-18 15.5-20 12z",
  leaf: "M9 31C9 17 17 9 32 8c0 15-8 23-21 23zM9 31l13-13",
  sun: "M20 14a6 6 0 1 0 0 12 6 6 0 0 0 0-12zM20 5v5M20 30v5M5 20h5M30 20h5M9.5 9.5l3.5 3.5M27 27l3.5 3.5M9.5 30.5l3.5-3.5M27 13l3.5-3.5",
  infinity: "M20 20c-3-4-5-6-8-6a6 6 0 0 0 0 12c3 0 5-2 8-6s5-6 8-6a6 6 0 0 1 0 12c-3 0-5-2-8-6z",
  brain: "M20 9c-2-3-8-2-8 2-4 0-5 5-3 7-3 2-2 7 2 7 0 4 6 6 9 3zM20 9c2-3 8-2 8 2 4 0 5 5 3 7 3 2 2 7-2 7 0 4-6 6-9 3zM20 9v19",
  medal: "M20 12a10 10 0 1 0 0 20 10 10 0 0 0 0-20zM20 16l1.8 3.7 4 .6-2.9 2.8.7 4L20 25.2l-3.6 1.9.7-4-2.9-2.8 4-.6z",
};
const FILLED = new Set(["star", "stars", "moon", "flame", "rocket", "bolt", "crown", "heart"]);

const COLORS = { gold: "#e0a100", violet: "#7b55e8", orange: "#ec7a12", red: "#d9434e", green: "#22a06b",
  blue: "#2f7fd8", teal: "#139a9a", pink: "#e0559a", gray: "#8a84a0" };

export function badgeSVG(b, size = 64) {
  const earned = b.earned !== false;
  const color = earned ? (COLORS[b.color] || b.color || COLORS.violet) : "#a7a1b8";
  const s = el("svg", { viewBox: "0 0 64 72", width: size, height: size * 72 / 64, class: "badge-svg" + (earned ? "" : " locked"), role: "img", "aria-label": b.name || "Abzeichen" });
  // Bänder
  s.append(el("path", { d: "M20 46l-6 22 9-4 5 7 4-16z", fill: earned ? shade(color, -25) : "#c9c4d6" }));
  s.append(el("path", { d: "M44 46l6 22-9-4-5 7-4-16z", fill: earned ? shade(color, -40) : "#bdb8cb" }));
  // Medaille
  s.append(el("circle", { cx: 32, cy: 30, r: 26, fill: color }));
  s.append(el("circle", { cx: 32, cy: 30, r: 21, fill: "none", stroke: "rgba(255,255,255,.55)", "stroke-width": 2, "stroke-dasharray": earned ? "none" : "3 3" }));
  const d = ICONS[b.icon] || ICONS.medal;
  const g = el("g", { transform: "translate(12 10)" });
  g.append(el("path", FILLED.has(b.icon)
    ? { d, fill: "#fff", stroke: "#fff", "stroke-width": 1.5, "stroke-linejoin": "round" }
    : { d, fill: "none", stroke: "#fff", "stroke-width": 3, "stroke-linecap": "round", "stroke-linejoin": "round" }));
  s.append(g);
  if (!earned) {
    const lock = el("g", { transform: "translate(44 42)" });
    lock.append(el("circle", { cx: 8, cy: 8, r: 10, fill: "#6f6886" }));
    lock.append(el("rect", { x: 3.5, y: 7, width: 9, height: 7, rx: 1.5, fill: "#fff" }));
    lock.append(el("path", { d: "M5.5 7V5a2.5 2.5 0 0 1 5 0v2", fill: "none", stroke: "#fff", "stroke-width": 1.8 }));
    s.append(lock);
  }
  return s;
}

function shade(hex, pct) {
  const m = /^#?([0-9a-f]{6})$/i.exec(hex);
  if (!m) return hex;
  const n = parseInt(m[1], 16);
  const f = (c) => Math.max(0, Math.min(255, Math.round(c + (pct / 100) * 255)));
  return "#" + [f(n >> 16), f((n >> 8) & 255), f(n & 255)].map((c) => c.toString(16).padStart(2, "0")).join("");
}

// Karte „Neues Abzeichen!“. Mit markSeen merkt sich die App, dass es gezeigt wurde.
export function newBadgesCard(list, markSeen = true) {
  if (!list || !list.length) return null;
  if (markSeen) api("child/badges/seen", { method: "POST" }).catch(() => {});
  const one = list.length === 1;
  return h("div", { class: "card" },
    h("h2", { style: { marginTop: 0 } }, one ? "Neues Abzeichen!" : `${list.length} neue Abzeichen!`),
    list.map((b) => h("div", { class: "badge-new", style: { margin: "8px 0" } }, badgeSVG({ ...b, earned: true }, 56),
      h("div", {}, h("strong", {}, b.name), h("div", { class: "small muted" }, b.how)))),
    h("a", { class: "small", href: "#/sterne" }, "Alle Abzeichen ansehen"));
}

// 0.1.29: Neue Abzeichen als kurzes Fenster über der Seite, damit die Startseite oben frei bleibt.
export function newBadgesPopup(list, markSeen = true) {
  if (!list || !list.length || document.querySelector(".popup-backdrop")) return;
  if (markSeen) api("child/badges/seen", { method: "POST" }).catch(() => {});
  const one = list.length === 1;
  const close = () => { back.remove(); document.removeEventListener("keydown", onKey); };
  const onKey = (e) => { if (e.key === "Escape") close(); };
  const ok = h("button", { class: "btn big", onclick: close }, "Super, weiter!");
  const back = h("div", { class: "popup-backdrop", onclick: (e) => { if (e.target === back) close(); } },
    h("div", { class: "popup card", role: "dialog", "aria-modal": "true", "aria-label": one ? "Neues Abzeichen" : "Neue Abzeichen" },
      h("div", { class: "popup-burst", "aria-hidden": "true" }, "🎉"),
      h("h2", {}, one ? "Neues Abzeichen!" : `${list.length} neue Abzeichen!`),
      h("div", { class: "popup-list" }, list.slice(0, 4).map((b) => h("div", { class: "badge-new" }, badgeSVG({ ...b, earned: true }, 56),
        h("div", {}, h("strong", {}, b.name), h("div", { class: "small muted" }, b.how))))),
      list.length > 4 ? h("p", { class: "small muted" }, `… und ${list.length - 4} weitere`) : null,
      ok,
      h("a", { class: "small", href: "#/sterne", onclick: close }, "Alle Abzeichen ansehen")));
  document.addEventListener("keydown", onKey);
  document.body.append(back);
  setTimeout(() => ok.focus(), 50);
}

export function badgeGrid(list) {
  return h("div", { class: "badge-grid" }, list.map((b) => h("div", { class: "badge-item" + (b.earned ? "" : " locked") },
    badgeSVG(b, 60), h("div", { class: "bname" }, b.name), h("div", { class: "bhow" }, b.how))));
}

// 0.1.52: „Meine Abzeichen“ kurz: verdiente (neueste zuerst) und die drei nächsten, der Rest auf Wunsch
export function badgesCard(d) {
  const got = d.badges.filter((b) => b.earned).sort((a, b) => (a.earned_at < b.earned_at ? 1 : -1));
  const next = d.next || [];
  const codes = new Set(next.map((b) => b.code));
  const rest = d.badges.filter((b) => !b.earned && !codes.has(b.code));
  const card = h("div", { class: "card" }, h("h2", {}, "Meine Abzeichen"));
  if (next.length) {
    card.append(h("h3", {}, "Das schaffst du als Nächstes"), h("div", { class: "badge-next" }, next.map((b) =>
      h("div", { class: "badge-new" }, badgeSVG(b, 48), h("div", { class: "bn-text" }, h("strong", {}, b.name), h("div", { class: "small muted" }, b.how),
        h("div", { class: "row small" }, h("div", { class: "meter" }, h("i", { style: { width: `${Math.round(b.have / b.goal * 100)}%` } })), h("span", {}, `${b.have} von ${b.goal}`)))))));
  }
  card.append(h("h3", {}, got.length ? `Schon verdient (${got.length})` : "Schon verdient"),
    got.length ? badgeGrid(got) : h("p", { class: "muted" }, "Noch keins. Das erste gibt es für deinen ersten Stern."));
  if (rest.length) card.append(h("details", { class: "errtype" }, h("summary", {}, `Alle weiteren ansehen (${rest.length})`), badgeGrid(rest)));
  return card;
}

// 0.1.35: Wochenrückblick ab Freitag nach der Kontrolle und am Wochenende – nur Ermutigung, keine Noten.
export const DAY_MARK = { stern: ["★", "Stern"], geschafft: ["✓", "geschafft"], ausgefallen: ["–", "ausgefallen"],
  offen: ["·", "offen"], frei: ["☀", "frei"] };

export function reviewCard(r) {
  const card = h("div", { class: "card review-week" }, h("h2", {}, "Meine Woche"), h("p", { class: "review-head" }, r.headline));
  card.append(h("div", { class: "review-days" }, r.days.map((d) => {
    const [mark, word] = DAY_MARK[d.status] || ["·", d.status];
    return h("div", { class: `rday ${d.status}`, title: word }, h("span", { class: "rmark", "aria-hidden": "true" }, mark),
      h("span", { class: "rlabel" }, d.label), h("span", { class: "sr-only" }, word));
  })));
  const facts = [`${r.tasks} Aufgaben gelöst`];
  if (r.rate !== null && r.rate !== undefined) facts.push(`${r.rate} % gleich beim ersten Mal richtig`);
  if (r.stars_total) facts.push(`${r.stars_total} Stern${r.stars_total === 1 ? "" : "e"} gesammelt`);
  card.append(h("p", { class: "small" }, facts.join(" · ")));
  if (r.friday) {
    const f = r.friday;
    card.append(h("p", {}, `Lernzielkontrolle: ${f.first} von ${f.total} gleich richtig` +
      (f.final > f.first ? `, nach dem Verbessern ${f.final}` : "") + (f.star ? ". Stern verdient!" : ".")));
  }
  const list = (title, items, cls) => items.length ? [h("h3", {}, title), h("ul", { class: `review-list ${cls}` }, items.map((x) => h("li", {}, x)))] : [];
  card.append(...list("Besser geworden", r.better.map((b) => `${b.name}: von ${b.from} % auf ${b.to} %`), "better"));
  card.append(...list("Klappt schon richtig gut", r.strong, "strong"));
  card.append(...list("Das üben wir nächste Woche weiter", r.next, "next"));
  if (r.badges.length) {
    card.append(h("h3", {}, "Neue Abzeichen"), h("div", { class: "review-badges" },
      r.badges.map((b) => h("div", { class: "rbadge" }, badgeSVG(b, 44), h("span", { class: "small" }, b.name)))));
  }
  return card;
}
