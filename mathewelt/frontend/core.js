// Gemeinsame Hilfsfunktionen: DOM, API, Mathe-Darstellung.

export function h(tag, attrs = {}, ...children) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v === null || v === undefined || v === false) continue;
    if (k === "class") el.className = v;
    else if (k === "html") el.innerHTML = v;
    else if (k.startsWith("on") && typeof v === "function") el.addEventListener(k.slice(2), v);
    else if (k === "style" && typeof v === "object") Object.assign(el.style, v);
    else if (v === true) el.setAttribute(k, "");
    else el.setAttribute(k, v);
  }
  for (const c of children.flat(Infinity)) {
    if (c === null || c === undefined || c === false) continue;
    el.append(c instanceof Node ? c : document.createTextNode(String(c)));
  }
  return el;
}

// Namen kommen von Home Assistant (angemeldetes Konto). Nichts ist fest eingetragen.
export const names = { me: "", child: "", reward: "Belohnungstag", eltern: "" };
// „deine Eltern“ in der passenden Form oder das eingestellte Wort (z. B. „Mama oder Papa“).
// fall: "nom" | "akk" | "dat" | "gen"; cap = großer Anfangsbuchstabe am Satzanfang.
export function eltern(fall = "nom", cap = false) {
  const w = names.eltern || { nom: "deine Eltern", akk: "deine Eltern", dat: "deinen Eltern", gen: "deiner Eltern" }[fall];
  return cap ? w.charAt(0).toUpperCase() + w.slice(1) : w;
}
// Anrede mit Komma, z. B. ", Mia" oder leer, wenn kein Name bekannt ist.
export const comma = (n) => (n ? `, ${n}` : "");
// Genitiv: Mia -> Mias, Max -> Max’
export const gen = (n) => (n ? n + (/[sßxz]$/i.test(n) ? "’" : "s") : "");
// Kind im Elternbereich: Name oder "Dein Kind"
export const kid = (cap = true) => names.child || (cap ? "Dein Kind" : "dein Kind");

export class ApiError extends Error {
  constructor(message, status) { super(message); this.status = status; }
}

export async function api(path, { method = "GET", body, raw } = {}) {
  const opts = { method, headers: {}, credentials: "same-origin" };
  if (body instanceof FormData) opts.body = body;
  else if (body !== undefined) { opts.body = JSON.stringify(body); opts.headers["Content-Type"] = "application/json"; }
  const res = await fetch("api/" + path, opts);
  if (raw) return res;
  let data = null;
  try { data = await res.json(); } catch { /* leer */ }
  if (!res.ok) throw new ApiError((data && data.detail) || "Da ist etwas schiefgelaufen.", res.status);
  return data;
}

export function toast(msg, ms = 2800) {
  const t = h("div", { class: "toast", role: "status" }, msg);
  document.body.append(t);
  setTimeout(() => t.remove(), ms);
}

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

/** Wandelt Aufgaben-Markup ({{f:3/4}}, {{m:1 1/2}}, {{^:2}}) in HTML um. */
export function mathHTML(text) {
  if (text === null || text === undefined) return "";
  let s = esc(text);
  s = s.replace(/\{\{m:(\d+) (\d+)\/(\d+)\}\}/g, (_, w, n, d) =>
    `<span class="mixed">${w}<span class="frac"><span>${n}</span><span>${d}</span></span></span>`);
  s = s.replace(/\{\{f:(\d+)\/(\d+)\}\}/g, (_, n, d) => `<span class="frac"><span>${n}</span><span>${d}</span></span>`);
  s = s.replace(/\{\{\^:([^}]*)\}\}/g, (_, e) => `<sup>${e}</sup>`);  // Hochzahl: 2{{^:x}} -> 2ˣ
  // Vorzeichen, Klammern und Satzzeichen bleiben beim Bruch (kein „?“ allein in der nächsten Zeile)
  s = s.replace(/([−(]*)(<span class="(?:mixed|frac)">(?:[^<]|<span>[^<]*<\/span>|<span class="frac">(?:<span>[^<]*<\/span>)+<\/span>)*?<\/span>)([)?.!,;:]*)/g,
    (all, pre, f, post) => (pre || post ? `<span class="nowrap">${pre}${f}${post}</span>` : all));
  return s;
}

export function math(text, cls = "") {
  return h("span", { class: cls, html: mathHTML(text) });
}

/** Schriftliche Rechnung als Kästchenraster wie im Rechenheft.
 *  Neues Raster (v: 2): ``step`` ist der aktuelle Schritt. Es erscheinen nur Ziffern bis zu diesem
 *  Schritt; neu geschriebene Ziffern und die Ziffern, mit denen gerade gerechnet wird, sind farbig.
 *  Älteres Raster: ``rowsVisible``/``qVisible`` wie bisher (zeilenweise). */
export function writtenGrid(w, rowsVisible = null, qVisible = null, step = null) {
  if (!w || !w.rows) return null;
  const tbl = document.createElement("table");
  tbl.className = "written";
  const v2 = w.v === 2;
  const k = step == null ? Infinity : step;
  const focus = new Set(v2 && step != null ? (w.focus[step] || []).map(([r, c]) => `${r}:${c}`) : []);
  const hidden = new Set(qVisible == null ? [] : (w.qcols || []).slice(qVisible));
  w.rows.forEach((r, ri) => {
    const tr = document.createElement("tr");
    if (r.kind) tr.className = r.kind;
    const show = v2 || rowsVisible == null || ri < rowsVisible;
    if (!show) tr.classList.add("later");
    const lineOn = !v2 || (r.line_at ?? 0) <= k;
    r.cells.forEach((c, i) => {
      const td = document.createElement("td");
      let vis = show && !(ri === 0 && hidden.has(i));
      if (v2) vis = r.at[i] != null && r.at[i] <= k;
      td.textContent = vis ? (c === "-" ? "−" : c) : "";
      if (v2 && vis && step != null && r.at[i] === step) td.classList.add("new");
      if (focus.has(`${ri}:${i}`)) td.classList.add("focus");
      const ln = lineOn && (r.line === true || (Array.isArray(r.line) && i >= r.line[0] && i <= r.line[1]));
      if (ln) td.classList.add("ul");
      tr.append(td);
    });
    const note = document.createElement("td");
    note.className = "note";
    const noteOn = v2 ? (r.note_at ?? 0) <= k : show;
    note.textContent = noteOn ? r.note || "" : "";
    tr.append(note);
    tbl.append(tr);
  });
  return tbl;
}

/** Vorschau eines Terms: 3x^2-2*x -> 3x² − 2·x */
export function termPreviewHTML(text) {
  return esc(String(text || ""))
    .replace(/\^(\d+)/g, "<sup>$1</sup>").replace(/\*/g, "·").replace(/-/g, "−");
}

/** Vorschau der Eingabe: "1 1/2" -> gemischte Zahl, "3/4" -> Bruch. */
export function inputPreviewHTML(text) {
  const t = String(text || "").trim().replace(/-/g, "−");
  let m = t.match(/^(−?)\s*(\d+)\s+(\d+)\s*\/\s*(\d*)$/);
  if (m) return `${m[1]}${m[2]}<span class="frac"><span>${m[3]}</span><span>${m[4] || "&nbsp;"}</span></span>`;
  m = t.match(/^(−?)\s*(\d+)\s*\/\s*(\d*)$/);
  if (m) return `${m[1]}<span class="frac"><span>${m[2]}</span><span>${m[3] || "&nbsp;"}</span></span>`;
  return esc(t);
}

export function starSVG(on) {
  const ns = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(ns, "svg");
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("aria-hidden", "true");
  const p = document.createElementNS(ns, "path");
  p.setAttribute("d", "M12 2.6l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.5l-5.9 3.1 1.2-6.5L2.5 9.5l6.6-.9z");
  p.setAttribute("class", on ? "star-on" : "star-off");
  p.setAttribute("stroke-linejoin", "round");
  svg.append(p);
  return svg;
}

export function starRow(progress, goal = 5, small = false) {
  const row = h("div", { class: "stars" + (small ? " small" : ""), role: "img", "aria-label": `${progress} von ${goal} Sternen` });
  for (let i = 0; i < goal; i++) {
    const st = starSVG(i < progress);
    if (i < progress) { st.classList.add("on"); st.style.setProperty("--i", i); } // erscheinen nacheinander
    row.append(st);
  }
  return row;
}

export const WD = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"];
export const WDL = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"];
export const KIND = { daily: "Tagestraining", friday: "Lernzielkontrolle", placement: "Einstufungstest", extra: "Zusatzübung" };
/** Art einer Serie für Überschriften; Probearbeiten sind Zusatzübungen mit eigenem Modus. */
export const kindLabel = (s) => s.mode === "probe" ? `Probearbeit${s.probe_topic ? " " + s.probe_topic : ""}`
  : s.mode === "ferien" ? "Ferien-Fitness" : KIND[s.kind] || "Übung";

export function fmtDate(iso, withYear = false) {
  const [y, m, d] = iso.slice(0, 10).split("-").map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d));
  const wd = WD[(dt.getUTCDay() + 6) % 7];
  return `${wd} ${String(d).padStart(2, "0")}.${String(m).padStart(2, "0")}.${withYear ? y : ""}`;
}

export function addDays(iso, n) {
  const [y, m, d] = iso.split("-").map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d + n));
  return dt.toISOString().slice(0, 10);
}

export function mondayOf(iso) {
  const [y, m, d] = iso.split("-").map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d));
  return addDays(iso, -((dt.getUTCDay() + 6) % 7));
}

export function pct(a, b) { return b ? Math.round((a / b) * 100) : 0; }

/** Heutiges Datum in Ortszeit als JJJJ-MM-TT (toISOString wäre UTC und kurz nach Mitternacht noch gestern). */
export function localToday() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

/** "2026-11-06" -> "Freitag, 06.11.2026" */
export function longDate(iso) {
  const [y, m, d] = iso.slice(0, 10).split("-").map(Number);
  const wd = WDL[(new Date(Date.UTC(y, m - 1, d)).getUTCDay() + 6) % 7];
  return `${wd}, ${String(d).padStart(2, "0")}.${String(m).padStart(2, "0")}.${y}`;
}

/** Wochenziele mit Fortschrittsbalken (gleiche Karte wie beim Kind). */
function goalRow(x) {
  return h("div", { class: "goal" + (x.done ? " done" : "") },
    h("div", { class: "goal-head" }, h("span", {}, x.done ? "✓ " : "", x.title), h("span", { class: "small muted" }, `${x.value}/${x.target}`)),
    h("div", { class: "goal-bar", role: "progressbar", "aria-valuemin": 0, "aria-valuemax": x.target, "aria-valuenow": x.value },
      h("span", { style: { width: `${Math.round(x.value / x.target * 100)}%` } })));
}

export function goalsCard(g, title) {
  // 0.1.31: Ziele der freiwilligen Fächer sind Bonusziele und zählen nicht für „alle geschafft“
  const main = g.goals.filter((x) => !x.bonus);
  const bonus = g.goals.filter((x) => x.bonus);
  return h("div", { class: "card" }, h("h2", {}, title),
    h("p", { class: "small muted" }, g.all_done ? "Alle Ziele dieser Woche geschafft!" : `${g.done} von ${g.total} geschafft. Die Ziele gelten bis Sonntag.`),
    h("div", { class: "goals" }, main.map(goalRow)),
    bonus.length ? h("h3", { class: "goals-bonus" }, "Bonus: freiwillige Fächer") : null,
    bonus.length ? h("p", { class: "small muted" }, "Freiwillig. Jedes geschaffte Bonusziel ist ein Extra, für „alle geschafft“ brauchst du sie nicht.") : null,
    bonus.length ? h("div", { class: "goals" }, bonus.map(goalRow)) : null);
}

