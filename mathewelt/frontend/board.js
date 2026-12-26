// 0.1.37: Ziehen und Setzen. Zeichnungen in der Aufgabe, in denen das Kind die Antwort direkt setzt:
// Zahlenstrahl (Punkt ziehen), Koordinatensystem (Punkte antippen) und Winkel (mit Geodreieck messen
// oder den zweiten Schenkel ziehen). Geprüft wird immer auf dem Server, hier wird nur gezeichnet.

import { h } from "./core.js";
import { scaleBoard } from "./waage.js";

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

const minus = (s) => String(s).replace(/-/g, "−");

// Position des Fingers in Zeichnungs-Koordinaten (viewBox)
function svgPoint(svg, e) {
  const p = svg.createSVGPoint();
  p.x = e.clientX; p.y = e.clientY;
  const m = svg.getScreenCTM();
  return m ? p.matrixTransform(m.inverse()) : { x: 0, y: 0 };
}

// Ziehen mit Finger, Stift oder Maus. onDown gibt true zurück, wenn es ein Ziehen beginnt.
function drag(svg, onDown, onMove, onUp = () => {}) {
  let active = false;
  svg.addEventListener("pointerdown", (e) => {
    if (onDown(svgPoint(svg, e), e) === false) return;
    active = true;
    e.preventDefault();
    try { svg.setPointerCapture(e.pointerId); } catch { /* ältere Browser */ }
  });
  svg.addEventListener("pointermove", (e) => { if (active) { e.preventDefault(); onMove(svgPoint(svg, e), e); } });
  const end = (e) => { if (active) { active = false; onUp(svgPoint(svg, e), e); } };
  svg.addEventListener("pointerup", end);
  svg.addEventListener("pointercancel", end);
}

// ---------------------------------------------------------------- Brüche ohne Rundungsfehler

const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
function frac(s) {
  const [n, d] = String(s).split("/").map(Number);
  return { n, d: d || 1 };
}
function fracAdd(a, b) {
  const n = a.n * b.d + b.n * a.d, d = a.d * b.d, g = gcd(n, d);
  return { n: n / g, d: d / g };
}
const fracVal = (f) => f.n / f.d;
const fracStr = (f) => (f.d === 1 ? String(f.n) : `${f.n}/${f.d}`);

function numLabel(v) {
  const r = Math.round(v * 1000) / 1000;
  return minus(String(r).replace(".", ","));
}

// ---------------------------------------------------------------- Zahlenstrahl

function numberline(b, state, onChange, done, solution) {
  const lo = frac(b.min), step = frac(b.step);
  const span = fracVal(frac(b.max)) - fracVal(lo);
  const N = Math.round(span / fracVal(step));
  const labels = fracVal(frac(b.labels || "1"));
  const W = 640, P = 30, Y = 70;
  const X = (k) => P + (k * (W - 2 * P)) / N;
  const svg = el("svg", { viewBox: `0 0 ${W} 120`, class: "board board-line", role: "img",
    "aria-label": `Zahlenstrahl von ${numLabel(fracVal(lo))} bis ${numLabel(fracVal(frac(b.max)))}` });
  svg.append(el("rect", { x: 0, y: 0, width: W, height: 120, class: "board-hit" }));
  svg.append(el("line", { x1: P - 18, y1: Y, x2: W - 8, y2: Y, class: "vis-axis" }));
  svg.append(el("path", { d: `M${W - 6},${Y} l-10,-6 v12 z`, class: "vis-arrow" }));
  for (let k = 0; k <= N; k++) {
    const v = fracVal(lo) + k * fracVal(step);
    const q = v / labels, big = Math.abs(q - Math.round(q)) < 1e-9;
    svg.append(el("line", { x1: X(k), y1: Y - (big ? 12 : 7), x2: X(k), y2: Y + (big ? 12 : 7), class: big ? "vis-axis" : "board-tick" }));
    if (big) svg.append(txt(X(k), Y + 34, numLabel(v), { class: "vis-text board-num" }));
  }
  const ghost = solution ? el("g", { class: "board-sol" },
    el("circle", { cx: X(solution.tick), cy: Y, r: 11 }), txt(X(solution.tick), Y - 22, "richtig", { class: "vis-text board-sol-text" })) : null;
  if (ghost) svg.append(ghost);
  const mark = el("g", { class: "board-marker" + (done ? " fixed" : "") });
  const dot = el("circle", { cx: 0, cy: Y, r: 12 });
  const lab = txt(0, Y - 22, b.label || "P", { class: "vis-text board-label" });
  mark.append(dot, lab);
  svg.append(mark);
  const show = () => {
    const on = state.tick !== null && state.tick !== undefined;
    mark.style.display = on ? "" : "none";
    if (on) { dot.setAttribute("cx", X(state.tick)); lab.setAttribute("x", X(state.tick)); }
  };
  const emit = () => {
    show();
    if (state.tick === null || state.tick === undefined) { onChange(null); return; }
    const x = fracAdd(lo, { n: step.n * state.tick, d: step.d });
    onChange({ tick: state.tick, x: fracStr(x) });
  };
  const toTick = (p) => Math.max(0, Math.min(N, Math.round(((p.x - P) / (W - 2 * P)) * N)));
  if (!done) {
    drag(svg, (p) => { state.tick = toTick(p); emit(); }, (p) => { const t = toTick(p); if (t !== state.tick) { state.tick = t; emit(); } });
  }
  show();
  const wrap = h("div", { class: "board-wrap" }, svg);
  if (!done) {
    const nudge = (d) => { state.tick = Math.max(0, Math.min(N, (state.tick ?? Math.round(N / 2)) + d)); emit(); };
    wrap.append(h("div", { class: "board-tools" },
      h("span", { class: "small muted" }, "Tippe auf den Zahlenstrahl oder zieh den Punkt."),
      h("span", { class: "spacer" }),
      h("button", { type: "button", class: "btn soft sm", "aria-label": "Punkt einen Teilstrich nach links", onclick: () => nudge(-1) }, "◀"),
      h("button", { type: "button", class: "btn soft sm", "aria-label": "Punkt einen Teilstrich nach rechts", onclick: () => nudge(1) }, "▶")));
  }
  if (state.tick !== null && state.tick !== undefined) emit();
  return wrap;
}

// ---------------------------------------------------------------- Koordinatensystem

function coord(b, state, onChange, done, solution) {
  const lo = Math.round(b.min), hi = Math.round(b.max), N = hi - lo;
  const S = 440, P = 26, cell = (S - 2 * P) / N;
  const X = (x) => P + (x - lo) * cell, Y = (y) => P + (hi - y) * cell;
  const svg = el("svg", { viewBox: `0 0 ${S} ${S}`, class: "board board-coord", role: "img", "aria-label": `Koordinatensystem von ${lo} bis ${hi}` });
  svg.append(el("rect", { x: 0, y: 0, width: S, height: S, class: "board-hit" }));
  for (let i = lo; i <= hi; i++) {
    svg.append(el("line", { x1: X(i), y1: Y(lo), x2: X(i), y2: Y(hi), class: "vis-grid" }));
    svg.append(el("line", { x1: X(lo), y1: Y(i), x2: X(hi), y2: Y(i), class: "vis-grid" }));
  }
  svg.append(el("line", { x1: X(lo), y1: Y(0), x2: X(hi), y2: Y(0), class: "vis-axis" }));
  svg.append(el("line", { x1: X(0), y1: Y(lo), x2: X(0), y2: Y(hi), class: "vis-axis" }));
  svg.append(txt(X(hi) + 12, Y(0) + 5, "x", { class: "vis-text small" }));
  svg.append(txt(X(0) + 12, Y(hi) - 8, "y", { class: "vis-text small" }));
  const every = N > 14 ? 2 : 1;
  for (let i = lo; i <= hi; i++) {
    if (i === 0 || i % every) continue;
    svg.append(txt(X(i), Y(0) + 16, minus(i), { class: "vis-text tiny" }));
    svg.append(txt(X(0) - 10, Y(i) + 4, minus(i), { class: "vis-text tiny" }));
  }
  svg.append(txt(X(0) - 9, Y(0) + 15, "0", { class: "vis-text tiny" }));
  const given = Object.fromEntries((b.points || []).map((p) => [p.label, p]));
  for (const [a, c] of b.lines || []) {
    if (given[a] && given[c]) svg.append(el("line", { x1: X(given[a].x), y1: Y(given[a].y), x2: X(given[c].x), y2: Y(given[c].y), class: "board-fig" }));
  }
  for (const p of b.points || []) {
    svg.append(el("circle", { cx: X(p.x), cy: Y(p.y), r: 6, class: "board-given" }));
    svg.append(txt(X(p.x) + 11, Y(p.y) - 9, p.label, { class: "vis-text board-given-text", "text-anchor": "start" }));
  }
  if (solution) {
    const sp = solution.points;
    for (const [a, c] of b.place_lines || []) {
      if (sp[a] && sp[c]) svg.append(el("line", { x1: X(sp[a][0]), y1: Y(sp[a][1]), x2: X(sp[c][0]), y2: Y(sp[c][1]), class: "board-sol-line" }));
    }
    for (const [k, [x, y]] of Object.entries(sp)) {
      svg.append(el("circle", { cx: X(x), cy: Y(y), r: 11, class: "board-sol" }));
      svg.append(txt(X(x) - 12, Y(y) + 22, k, { class: "vis-text board-sol-text", "text-anchor": "end" }));
    }
  }
  const layer = el("g", {});
  svg.append(layer);
  const place = b.place || [];
  state.points = state.points || {};
  state.sel = state.sel || place.find((k) => !state.points[k]) || place[0];
  const chips = h("div", { class: "board-chips" });
  const draw = () => {
    layer.innerHTML = "";
    const pts = state.points;
    for (const [a, c] of b.place_lines || []) {
      if (pts[a] && pts[c]) layer.append(el("line", { x1: X(pts[a][0]), y1: Y(pts[a][1]), x2: X(pts[c][0]), y2: Y(pts[c][1]), class: "board-fig placed" }));
    }
    for (const k of place) {
      if (!pts[k]) continue;
      const [x, y] = pts[k];
      layer.append(el("circle", { cx: X(x), cy: Y(y), r: k === state.sel && !done ? 10 : 8, class: "board-placed" + (k === state.sel && !done ? " sel" : "") }));
      layer.append(txt(X(x) + 12, Y(y) - 10, k, { class: "vis-text board-label", "text-anchor": "start" }));
    }
    chips.innerHTML = "";
    if (place.length > 1 && !done) {
      chips.append(h("span", { class: "small muted" }, "Setzen:"));
      for (const k of place) {
        chips.append(h("button", { type: "button", class: "chip" + (k === state.sel ? " sel" : "") + (pts[k] ? " set" : ""),
          onclick: () => { state.sel = k; draw(); } }, pts[k] ? `${k} ✓` : k));
      }
    }
  };
  const emit = () => {
    draw();
    const any = place.some((k) => state.points[k]);
    onChange(any ? { points: Object.fromEntries(place.filter((k) => state.points[k]).map((k) => [k, state.points[k]])) } : null);
  };
  const snap = (p) => [Math.max(lo, Math.min(hi, Math.round((p.x - P) / cell + lo))), Math.max(lo, Math.min(hi, Math.round(hi - (p.y - P) / cell)))];
  if (!done) {
    let moving = null;
    drag(svg, (p) => {
      const g = snap(p);
      const hit = place.find((k) => state.points[k] && state.points[k][0] === g[0] && state.points[k][1] === g[1]);
      moving = hit || state.sel;
      state.sel = moving;
      state.points[moving] = g;
      emit();
    }, (p) => {
      const g = snap(p);
      const cur = state.points[moving];
      if (!cur || cur[0] !== g[0] || cur[1] !== g[1]) { state.points[moving] = g; emit(); }
    }, () => {
      // nach dem Setzen zum nächsten freien Punkt weiter
      const nxt = place.find((k) => !state.points[k]);
      if (nxt) { state.sel = nxt; draw(); }
      moving = null;
    });
  }
  draw();
  const wrap = h("div", { class: "board-wrap" }, svg, chips);
  if (!done) {
    wrap.append(h("div", { class: "board-tools" },
      h("span", { class: "small muted" }, place.length > 1 ? "Tippe auf einen Gitterpunkt. Danach kommt der nächste Punkt dran." : "Tippe auf einen Gitterpunkt. Du kannst den Punkt verschieben."),
      h("span", { class: "spacer" }),
      h("button", { type: "button", class: "btn ghost sm", onclick: () => { state.points = {}; state.sel = place[0]; emit(); } }, "Neu setzen")));
  }
  if (place.some((k) => state.points[k])) emit();
  return wrap;
}

// ---------------------------------------------------------------- Winkel und Geodreieck

const RAD = Math.PI / 180;
const W_A = 440, H_A = 360, CX = 220, CY = 185, ARM = 160;
// Richtung in Grad (mathematisch, gegen den Uhrzeigersinn) -> Punkt in der Zeichnung
const pol = (cx, cy, deg, r) => [cx + r * Math.cos(deg * RAD), cy - r * Math.sin(deg * RAD)];
const norm = (d) => ((d % 360) + 360) % 360;

function arcPath(cx, cy, r, from, to) {
  // Bogen gegen den Uhrzeigersinn von from nach to
  const sweep = norm(to - from);
  const [x1, y1] = pol(cx, cy, from, r), [x2, y2] = pol(cx, cy, from + sweep, r);
  return `M${x1},${y1} A${r},${r} 0 ${sweep > 180 ? 1 : 0} 0 ${x2},${y2}`;
}

// Geodreieck: lange Kante mit Mittelpunkt (0), Halbkreis-Skala in beide Richtungen 0–180°.
const G_HALF = 172, G_R = 142;
function geodreieck() {
  const g = el("g", { class: "geo" });
  g.append(el("path", { d: `M${-G_HALF},0 L${G_HALF},0 L0,${-G_HALF} Z`, class: "geo-body" }));
  for (let a = 0; a <= 180; a++) {
    const len = a % 10 === 0 ? 13 : a % 5 === 0 ? 9 : 5;
    const [x1, y1] = pol(0, 0, a, G_R), [x2, y2] = pol(0, 0, a, G_R - len);
    g.append(el("line", { x1, y1, x2, y2, class: "geo-tick" }));
    if (a % 10 === 0 && a > 0 && a < 180) {
      const [ox, oy] = pol(0, 0, a, G_R - 22), [ix, iy] = pol(0, 0, a, G_R - 40);
      g.append(txt(ox, oy + 4, String(a), { class: "geo-num", transform: `rotate(${90 - a} ${ox} ${oy})` }));
      g.append(txt(ix, iy + 3, String(180 - a), { class: "geo-num inner", transform: `rotate(${90 - a} ${ix} ${iy})` }));
    }
  }
  for (let x = -160; x <= 160; x += 10) g.append(el("line", { x1: x, y1: 0, x2: x, y2: x % 50 === 0 ? -8 : -5, class: "geo-tick" }));
  g.append(el("line", { x1: 0, y1: 0, x2: 0, y2: -16, class: "geo-zero" }));
  g.append(el("circle", { cx: 0, cy: 0, r: 3, class: "geo-zero-dot" }));
  g.append(txt(0, 14, "0", { class: "geo-num" }));
  const knob = el("g", { class: "geo-knob" }, el("circle", { cx: 0, cy: -G_HALF + 20, r: 15 }),
    txt(0, -G_HALF + 25, "↻", { class: "geo-knob-text" }));
  g.append(knob);
  return { g, knob };
}

function insideTriangle(px, py) {
  // in Geodreieck-Koordinaten (y nach unten, Spitze bei -G_HALF)
  return py <= 2 && py >= -G_HALF && Math.abs(px) <= G_HALF + py;
}

function angleBoard(b, state, onChange, done, solution, drawMode) {
  const svg = el("svg", { viewBox: `0 0 ${W_A} ${H_A}`, class: "board board-angle" + (done ? " done" : ""), role: "img",
    "aria-label": drawMode ? "Winkel zeichnen mit Geodreieck" : "Winkel messen mit Geodreieck" });
  svg.append(el("rect", { x: 0, y: 0, width: W_A, height: H_A, class: "board-hit" }));
  const rot = Number(b.rot || 0);
  const arms = el("g", {});
  svg.append(arms);
  const [fx, fy] = pol(CX, CY, rot, ARM);
  arms.append(el("line", { x1: CX, y1: CY, x2: fx, y2: fy, class: "angle-arm" }));
  let freeLine = null, arcEl = null, knob = null, sAway = rot + 180;
  if (!drawMode) {
    const deg = Number(b.deg), second = rot + (b.flip ? -deg : deg);
    const [sx, sy] = pol(CX, CY, second, ARM);
    arms.append(el("line", { x1: CX, y1: CY, x2: sx, y2: sy, class: "angle-arm" }));
    const [from, to] = b.flip ? [second, rot] : [rot, second];
    arms.append(el("path", { d: arcPath(CX, CY, 34, from, to), class: "angle-arc" }));
    const [lx, ly] = pol(CX, CY, from + norm(to - from) / 2, 52);
    sAway = from + norm(to - from) / 2 + 180;
    arms.append(txt(lx, ly + 5, "α", { class: "vis-text angle-alpha" }));
  } else {
    freeLine = el("line", { x1: CX, y1: CY, x2: fx, y2: fy, class: "angle-arm free" });
    arcEl = el("path", { d: "", class: "angle-arc" });
    arms.append(freeLine, arcEl);
    if (solution) {
      const side = state.dir !== undefined && norm(state.dir - rot) > 180 ? -1 : 1;
      const [qx, qy] = pol(CX, CY, rot + side * solution.deg, ARM);
      arms.append(el("line", { x1: CX, y1: CY, x2: qx, y2: qy, class: "angle-arm sol" }));
    }
  }
  svg.append(el("circle", { cx: CX, cy: CY, r: 4, class: "angle-vertex" }));
  const sDir = drawMode ? rot + 225 : sAway;   // „S“ auf die Seite, wo kein Schenkel ist
  const [sx0, sy0] = pol(CX, CY, sDir, 20);
  svg.append(txt(sx0, sy0 + 6, "S", { class: "vis-text angle-s" }));

  // Geodreieck
  const tool = b.tool || "free";
  const geo = state.geo || (tool === "fixed" ? { x: CX, y: CY, r: b.flip ? rot + 180 : rot }
    : tool === "vertex" ? { x: CX, y: CY, r: 0 } : { x: CX, y: H_A - 6, r: 0 });
  state.geo = geo;
  const { g, knob: gk } = geodreieck();
  const place = () => g.setAttribute("transform", `translate(${geo.x} ${geo.y}) rotate(${-geo.r})`);
  place();
  svg.append(g);

  if (drawMode) {
    knob = el("g", { class: "angle-knob" + (done ? " fixed" : "") }, el("circle", { r: 15 }));
    svg.append(knob);
  }
  const setFree = () => {
    if (!drawMode) return;
    // Noch nichts gezogen: Knopf wartet etwas neben dem ersten Schenkel, der zweite Schenkel fehlt noch
    const dir = state.deg ? state.dir : rot + 35;
    const [x2, y2] = pol(CX, CY, dir, ARM);
    freeLine.setAttribute("x2", x2); freeLine.setAttribute("y2", y2);
    freeLine.style.display = state.deg ? "" : "none";
    knob.setAttribute("transform", `translate(${x2} ${y2})`);
    const d = norm(dir - rot), ccw = d <= 180;
    arcEl.setAttribute("d", state.deg ? (ccw ? arcPath(CX, CY, 34, rot, dir) : arcPath(CX, CY, 34, dir, rot)) : "");
  };
  const emit = () => {
    setFree();
    if (drawMode) onChange(state.deg ? { deg: state.deg } : null);
  };
  setFree();

  if (!done) {
    let mode = null, grab = null;
    const armTo = (p) => {
      const dir = Math.atan2(-(p.y - CY), p.x - CX) / RAD;
      const d = Math.round(norm(dir - rot));
      state.dir = rot + d;
      state.deg = d <= 180 ? d : 360 - d;
      emit();
    };
    const toGeo = (p) => {
      // Fingerposition in Geodreieck-Koordinaten
      const dx = p.x - geo.x, dy = p.y - geo.y, c = Math.cos(geo.r * RAD), s = Math.sin(geo.r * RAD);
      return { x: dx * c - dy * s, y: dx * s + dy * c };
    };
    drag(svg, (p) => {
      const q = toGeo(p);
      if (drawMode) {
        const [kx, ky] = pol(CX, CY, state.deg ? state.dir : rot + 35, ARM);
        if (Math.hypot(p.x - kx, p.y - ky) < 26) { mode = "arm"; return true; }
      }
      if (Math.hypot(q.x, q.y + G_HALF - 20) < 24) { mode = "turn"; return true; }
      if (insideTriangle(q.x, q.y)) { mode = "move"; grab = { dx: p.x - geo.x, dy: p.y - geo.y }; return true; }
      if (drawMode) { mode = "arm"; armTo(p); return true; }
      return false;
    }, (p) => {
      if (mode === "move") {
        geo.x = p.x - grab.dx; geo.y = p.y - grab.dy;
        if (Math.hypot(geo.x - CX, geo.y - CY) < 9) { geo.x = CX; geo.y = CY; }  // rastet am Scheitel ein
        place();
      } else if (mode === "turn") {
        let r = Math.atan2(-(p.y - geo.y), p.x - geo.x) / RAD - 90;
        for (const a of [rot, rot + 180]) if (Math.abs(norm(r - a + 180) - 180) < 2) r = a;   // rastet am Schenkel ein
        geo.r = norm(Math.round(r * 2) / 2);
        place();
      } else if (mode === "arm") {
        armTo(p);
      }
    }, () => { mode = null; });
  }

  const wrap = h("div", { class: "board-wrap" }, svg);
  if (!done) {
    const turn = (d) => { geo.r = norm(geo.r + d); place(); };
    wrap.append(h("div", { class: "board-tools" },
      h("span", { class: "small muted" }, drawMode ? "Zieh den runden Knopf. Das Geodreieck verschiebst du am Rand, drehen am ↻." : "Verschieb das Geodreieck, drehen am ↻ oder mit den Knöpfen."),
      h("span", { class: "spacer" }),
      h("button", { type: "button", class: "btn soft sm", "aria-label": "Geodreieck 1 Grad nach links drehen", onclick: () => turn(1) }, "⟲"),
      h("button", { type: "button", class: "btn soft sm", "aria-label": "Geodreieck 1 Grad nach rechts drehen", onclick: () => turn(-1) }, "⟳"),
      h("button", { type: "button", class: "btn ghost sm", onclick: () => {
        Object.assign(geo, tool === "fixed" ? { x: CX, y: CY, r: b.flip ? rot + 180 : rot } : tool === "vertex" ? { x: CX, y: CY, r: 0 } : { x: CX, y: H_A - 6, r: 0 });
        place();
      } }, "Geodreieck zurück")));
  }
  if (drawMode && state.deg) emit();
  return wrap;
}

// ---------------------------------------------------------------- Einstieg

// state: wird vom Aufrufer gehalten (bleibt beim Neuzeichnen erhalten). initial: letzte Antwort nach einem Fehler.
export function boardView(task, state, onChange, initial = null) {
  const b = task.board;
  if (!b) return null;
  const done = task.status === "done";
  const sol = task.board_solution || null;
  if (initial && !state.init) {
    state.init = true;
    if (initial.tick !== undefined) state.tick = Number(initial.tick);
    if (initial.points) state.points = structuredClone(initial.points);
    if (initial.deg) { state.deg = Number(initial.deg); state.dir = Number(b.rot || 0) + state.deg; }
  }
  try {
    if (b.kind === "numberline") return numberline(b, state, onChange, done, sol);
    if (b.kind === "coord") return coord(b, state, onChange, done, sol);
    if (b.kind === "scale") return scaleBoard(task, onChange, done, sol);
    if (b.kind === "angle") return angleBoard(b, state, onChange, done, sol, false);
    if (b.kind === "angle_draw") return angleBoard(b, state, onChange, done, sol, true);
  } catch (err) { console.error(err); }
  return null;
}

// Antwort für die Eltern lesbar machen
export function boardAnswerText(a) {
  if (!a) return "";
  if (a.tick !== undefined) return `Punkt bei ${minus(a.x ?? "?")}`;
  if (a.points) return Object.entries(a.points).map(([k, [x, y]]) => `${k}(${minus(x)} | ${minus(y)})`).join(", ");
  if (a.deg !== undefined) return `${a.deg}°`;
  return "";
}
