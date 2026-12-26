// 0.1.55: Gleichungswaage. Auf den Schalen liegen Pakete (jedes wiegt x) und Kugeln (jede wiegt 1).
// Das Kind nimmt auf einer Seite etwas weg, die Waage kippt, und es stellt das Gleichgewicht wieder her, indem es
// auf der anderen Seite dasselbe wegnimmt. Am Ende teilt es beide Seiten. Darunter steht jeder Schritt als Gleichung.
// Die Waage ist nur das Werkzeug: Geprüft wird auf dem Server die eingetragene Zahl.

import { h } from "./core.js";

const NS = "http://www.w3.org/2000/svg";
const STORE = "mathewelt-waage-";
const MAX_LINES = 12;             // wie rechenweg.py
const SIDES = ["left", "right"];
const SIDE = { left: "links", right: "rechts" };
const other = (s) => (s === "left" ? "right" : "left");
const thing = (kind, k) => (kind === "x" ? (k === 1 ? "1 Paket" : `${k} Pakete`) : k === 1 ? "1 Kugel" : `${k} Kugeln`);

function el(tag, attrs = {}, ...kids) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  for (const c of kids) e.append(c);
  return e;
}

// ---------------------------------------------------------------- Zustand

function sideText({ x, n }) {
  const xs = x === 0 ? "" : x === 1 ? "x" : `${x}x`;
  return xs && n ? `${xs} + ${n}` : xs || String(n);
}
const eqText = (s, sign = "=") => `${sideText(s.left)} ${sign} ${sideText(s.right)}`;

// open: einseitig Weggenommenes { side, kind, k }; log: bisherige Gleichungen mit dem Schritt danach
const fresh = (b) => ({ left: { ...b.left }, right: { ...b.right }, open: null, log: [], undo: [] });

// Der Stand bleibt auf diesem Gerät gespeichert, auch nach dem Neuladen (wie die Markierungen)
function load(task) {
  try {
    const m = JSON.parse(localStorage.getItem(STORE + task.id) || "null");
    if (m && m.start === task.lines.start) return m.state;
  } catch { /* privater Modus */ }
  return fresh(task.board);
}
function save(task, state) {
  try { localStorage.setItem(STORE + task.id, JSON.stringify({ start: task.lines.start, state })); } catch { /* nur bis zum Neuladen */ }
}
function forget(task) {
  try { localStorage.removeItem(STORE + task.id); } catch { /* nichts gespeichert */ }
}

/** Zeilen für den Rechenweg: jede neue Gleichung, dahinter der nächste Schritt („3x = 6 | : 3“). */
function linesOf(s) {
  const all = [...s.log.map((l) => `${l.eq} | ${l.op}`), ...(s.open ? [] : [eqText(s)])];
  return all.slice(1).slice(-MAX_LINES);
}

function addStep(s, eq, kind, k) {
  const last = s.log[s.log.length - 1];
  if (last && last.kind === kind && kind !== "div") last.k += k;   // − 1 und − 1 wird − 2
  else s.log.push({ eq, kind, k });
  const l = s.log[s.log.length - 1];
  l.op = kind === "div" ? `: ${l.k}` : `− ${kind === "x" ? sideText({ x: l.k, n: 0 }) : l.k}`;
}

function snapshot(s) {
  const { undo, ...rest } = s;
  undo.push(structuredClone(rest));
  if (undo.length > 60) undo.shift();
}

/** Nimmt k Stück weg. Liefert eine Meldung, wenn das gerade nicht geht, sonst "". */
function take(s, side, kind, k) {
  const o = s.open;
  if (o && o.kind !== kind) return `Erst ausgleichen: ${needText(o)}`;
  if (o && o.side !== side && k > o.k) return `Das ist zu viel. ${needText(o)}`;
  if (s[side][kind] < k) return `So viel liegt ${SIDE[side]} nicht mehr.`;
  const before = o ? o.eq : eqText(s);
  snapshot(s);
  s[side][kind] -= k;
  if (!o) s.open = { side, kind, k, total: k, eq: before };
  else if (o.side === side) { o.k += k; o.total += k; }
  else {
    o.k -= k;
    if (!o.k) { addStep(s, o.eq, kind, o.total); s.open = null; }
  }
  return "";
}

function divide(s, k) {
  if (s.open) return `Erst ausgleichen: ${needText(s.open)}`;
  for (const side of SIDES) for (const kind of ["x", "n"]) {
    if (s[side][kind] % k) return `Das geht nicht auf: ${thing(kind, s[side][kind])} ${SIDE[side]} ${s[side][kind] === 1 ? "lässt" : "lassen"} sich nicht in ${k} gleiche Teile teilen.`;
  }
  const eq = eqText(s);
  snapshot(s);
  for (const side of SIDES) for (const kind of ["x", "n"]) s[side][kind] /= k;
  addStep(s, eq, "div", k);
  return "";
}

const needText = (o) => `Nimm ${SIDE[other(o.side)]} auch ${thing(o.kind, o.k)} weg.`;

/** Liegt ein einzelnes Paket allein auf einer Schale und gegenüber nur Kugeln? */
const solved = (s) => !s.open && SIDES.some((a) => s[a].x === 1 && s[a].n === 0 && s[other(a)].x === 0);

// ---------------------------------------------------------------- Zeichnung

const W = 640, H = 300, PAN = 226, HALF = 144, CX = { left: 160, right: 480 }, TILT = 13;
const BOX = 42, BALL = 24;

function pan(side, s, weight) {
  const { x, n } = s[side];
  const g = el("g", { class: "scale-pan" });
  g.append(el("path", { d: `M${CX[side] - HALF},${PAN} h${HALF * 2} q-8,20 -34,20 h-${HALF * 2 - 68} q-26,0 -34,-20 z`, class: "scale-plate" }));
  // Pakete und Kugeln nebeneinander, zusammen mittig auf der Schale
  const bc = Math.min(x, 3), nc = n > 25 ? 6 : Math.min(n, 5);
  const wide = bc * BOX + nc * BALL + (x && n ? 10 : 0);
  let left = CX[side] - wide / 2;
  const group = (kind, w, rows, size, label) => {
    const a = el("g", { class: `scale-items ${kind}`, "data-side": side, "data-kind": kind });
    a.append(el("rect", { x: left - 4, y: PAN - Math.max(rows * size, 48) - 4, width: w + 8, height: Math.max(rows * size, 48) + 4, class: "board-hit" }));
    const t = document.createElementNS(NS, "title");
    t.textContent = label;
    a.append(t);
    g.append(a);
    return a;
  };
  if (x) {
    const a = group("x", bc * BOX, Math.ceil(x / 3), BOX, thing("x", x));
    for (let i = 0; i < x; i++) {
      const bx = left + (i % 3) * BOX + 2, by = PAN - (Math.floor(i / 3) + 1) * BOX + 2;
      a.append(el("rect", { x: bx, y: by, width: BOX - 4, height: BOX - 3, rx: 7, class: "scale-box" }));
      const t = el("text", { x: bx + (BOX - 4) / 2, y: by + 27, "text-anchor": "middle", class: "scale-box-text" });
      t.textContent = weight ?? "x";
      a.append(t);
    }
    left += bc * BOX + 10;
  }
  if (n) {
    const a = group("n", nc * BALL, Math.ceil(n / nc), BALL, thing("n", n));
    for (let i = 0; i < n; i++) {
      a.append(el("circle", { cx: left + (i % nc) * BALL + BALL / 2, cy: PAN - Math.floor(i / nc) * BALL - BALL / 2, r: BALL / 2 - 2, class: "scale-ball" }));
    }
  }
  return g;
}

// Oben nur so viel Platz wie der höchste Stapel am Anfang braucht (bleibt gleich, damit nichts springt)
function topOf(b) {
  const high = Math.max(...SIDES.map((k) => Math.max(Math.ceil(b[k].x / 3) * BOX, Math.ceil(b[k].n / (b[k].n > 25 ? 6 : 5)) * BALL)));
  return PAN - high - TILT - 14;
}

function drawing(s, weight, board) {
  const top = topOf(board);
  const svg = el("svg", { viewBox: `0 ${top} ${W} ${H - top}`, class: "board board-scale", role: "img",
    "aria-label": `Waage, ${s.open ? "nicht im Gleichgewicht" : "im Gleichgewicht"}. Links ${sideText(s.left)}, rechts ${sideText(s.right)}` });
  // Die Seite, auf der etwas fehlt, ist leichter und geht nach oben
  const tilt = !s.open ? 0 : s.open.side === "left" ? -TILT : TILT;
  const beam = el("g", { class: "scale-beam" });
  beam.append(el("line", { x1: CX.left, y1: PAN + 32 + tilt, x2: CX.right, y2: PAN + 32 - tilt }));
  svg.append(el("path", { d: `M${W / 2},${PAN + 26} l26,42 h-52 z`, class: "scale-foot" }), beam);
  for (const side of SIDES) {
    const dy = side === "left" ? tilt : -tilt;
    const g = pan(side, s, weight);
    g.append(el("line", { x1: CX[side], y1: PAN + 18, x2: CX[side], y2: PAN + 32, class: "scale-post" }));
    g.setAttribute("transform", `translate(0 ${dy})`);
    svg.append(g);
  }
  return svg;
}

// ---------------------------------------------------------------- Einstieg

export function scaleBoard(task, onChange, done, solution) {
  if (done) {   // fertige Aufgabe: die Waage vom Anfang, jetzt mit dem Gewicht auf den Paketen
    forget(task);
    return h("div", { class: "board-wrap" }, drawing(fresh(task.board), solution ? String(solution.x) : null, task.board),
      solution ? h("p", { class: "small muted" }, `Jedes Paket wiegt ${solution.x}, die Waage bleibt im Gleichgewicht.`) : null);
  }
  let state = load(task);
  const wrap = h("div", { class: "board-wrap scale" });
  const view = h("div", {});
  const eqs = h("ol", { class: "scale-eqs", "aria-label": "Deine Schritte" });
  const msg = h("p", { class: "scale-msg", "aria-live": "polite" });
  const tools = h("div", { class: "scale-tools" });
  wrap.append(view, msg, tools, eqs);

  const act = (fn) => {
    const problem = fn();
    save(task, state);
    draw(problem);
  };
  const button = (label, name, disabled, fn) => h("button", { type: "button", class: "btn soft sm", "aria-label": name, disabled, onclick: () => act(fn) }, label);

  function draw(problem = "") {
    const s = state;
    const svg = drawing(s, null, task.board);
    svg.addEventListener("click", (e) => {
      const g = e.target.closest?.(".scale-items");
      if (g) act(() => take(state, g.dataset.side, g.dataset.kind, 1));
    });
    view.replaceChildren(svg);

    msg.className = "scale-msg" + (problem ? " warn" : s.open ? " open" : solved(s) ? " ok" : "");
    msg.textContent = problem || (s.open ? `Die Waage kippt! ${needText(s.open)}`
      : solved(s) ? "Geschafft, das Paket liegt allein. Trag unten ein, wie schwer es ist."
        : s.log.length ? "Im Gleichgewicht. Was kommt als Nächstes weg?"
          : "Jedes Paket wiegt x, jede Kugel wiegt 1. Tippe an, was du wegnehmen willst.");

    const col = (side) => h("div", { class: "scale-side" },
      h("span", { class: "small muted" }, side === "left" ? "Links weg" : "Rechts weg"),
      h("div", { class: "scale-btns" },
        button("− x", `${SIDE[side]} 1 Paket wegnehmen`, s[side].x < 1, () => take(state, side, "x", 1)),
        button("− 1", `${SIDE[side]} 1 Kugel wegnehmen`, s[side].n < 1, () => take(state, side, "n", 1)),
        button("− 5", `${SIDE[side]} 5 Kugeln wegnehmen`, s[side].n < 5, () => take(state, side, "n", 5))));
    tools.replaceChildren(col("left"), col("right"),
      h("div", { class: "scale-side all" },
        h("span", { class: "small muted" }, "Beide Seiten teilen"),
        h("div", { class: "scale-btns" }, [2, 3, 4, 5].map((k) => button(`: ${k}`, `beide Seiten durch ${k} teilen`, false, () => divide(state, k))),
          h("span", { class: "spacer" }),
          button("Schritt zurück", "Schritt zurück", !s.undo.length, () => { const undo = state.undo; state = { ...undo.pop(), undo }; return ""; }),
          button("Von vorn", "Waage von vorn beginnen", !s.undo.length, () => { state = fresh(task.board); return ""; }))));

    eqs.replaceChildren(...s.log.map((l) => h("li", {}, h("span", {}, l.eq), h("span", { class: "scale-op" }, `| ${l.op}`))),
      s.open ? h("li", { class: "now off" }, h("span", {}, eqText(s, "≠"))) : h("li", { class: "now" }, h("span", {}, eqText(s))));
    onChange({ lines: linesOf(s) });
  }
  draw();
  return wrap;
}
