// Textmarker für Sachaufgaben: Kinder markieren Zahlen, wichtige Angaben und die Frage.
// Tippen markiert ein Wort, Wischen über eine Zeile markiert mehrere Wörter. Die Markierungen
// bleiben auf diesem Gerät gespeichert (pro Aufgabe), auch nach dem Neuladen der Seite.
import { h, mathHTML } from "./core.js";

const COLORS = [
  { id: "y", label: "Gelb", tip: "Zahlen und Angaben" },
  { id: "g", label: "Grün", tip: "Die Frage" },
  { id: "b", label: "Blau", tip: "Sonst wichtig" },
];
const STORE = "mathewelt-marks-";

// Wörter und Rechen-Markup ({{f:3/4}}, {{m:1 1/2}}) bleiben zusammen
export function promptTokens(text) {
  return String(text || "").match(/(?:[^\s{]|\{\{[^}]*\}\}|\{(?!\{))+/g) || [];
}

/** Lohnt sich der Marker? Bei Sachaufgaben und allen längeren Texten. */
export function wantsMarker(task) {
  return /sach/i.test(task.subtopic_id || "") || promptTokens(task.prompt).length >= 12;
}

function load(id) {
  try { return JSON.parse(localStorage.getItem(STORE + id) || "{}") || {}; } catch { return {}; }
}
function save(id, marks) {
  try {
    if (Object.keys(marks).length) localStorage.setItem(STORE + id, JSON.stringify(marks));
    else localStorage.removeItem(STORE + id);
  } catch { /* privater Modus: Markierungen gelten nur bis zum Neuladen */ }
}

/** Aufgabentext mit Marker-Leiste. Gibt ein Element zurück, das den bisherigen Aufgabentext ersetzt. */
export function markablePrompt(task, cls) {
  const marks = load(task.id);
  let color = "y";
  const text = h("div", { class: cls + " markable", "aria-label": "Aufgabentext zum Markieren" });
  const words = promptTokens(task.prompt).map((tok, i) => {
    const w = h("span", { class: "mk-w", html: mathHTML(tok) });
    w.dataset.i = i;
    if (marks[i]) w.classList.add("mk-" + marks[i]);
    return w;
  });
  const gaps = [];
  words.forEach((w, i) => {
    text.append(w);
    if (i < words.length - 1) { const g = h("span", { class: "mk-sp" }, " "); gaps.push(g); text.append(g); }
  });
  // Leerzeichen zwischen zwei gleich markierten Wörtern mitfärben, damit ein durchgehender Strich entsteht
  const fillGaps = () => gaps.forEach((g, i) => {
    const a = marks[i], b = marks[i + 1];
    COLORS.forEach((x) => g.classList.toggle("mk-" + x.id, !!a && a === b && a === x.id));
  });
  fillGaps();

  const setMark = (w, c) => {
    const i = w.dataset.i;
    COLORS.forEach((x) => w.classList.remove("mk-" + x.id));
    if (c) { marks[i] = c; w.classList.add("mk-" + c); } else delete marks[i];
    fillGaps();
  };

  // Ein Strich (Finger oder Stift): beim ersten Wort entscheiden, ob gemalt oder radiert wird
  let stroke = null;
  const wordAt = (e) => {
    const el = document.elementFromPoint(e.clientX, e.clientY);
    const w = el && el.closest ? el.closest(".mk-w") : null;
    return w && text.contains(w) ? w : null;
  };
  const paint = (w) => {
    if (!w || stroke.done.has(w)) return;
    stroke.done.add(w);
    setMark(w, stroke.erase ? null : color);
  };
  text.addEventListener("pointerdown", (e) => {
    const w = wordAt(e);
    if (!w) return;
    const cur = marks[w.dataset.i];
    stroke = { erase: color === "x" || cur === color, done: new Set() };
    paint(w);
    try { text.setPointerCapture(e.pointerId); } catch { /* ältere Browser */ }
    e.preventDefault();
  });
  text.addEventListener("pointermove", (e) => { if (stroke) paint(wordAt(e)); });
  const end = () => { if (stroke) { stroke = null; save(task.id, marks); } };
  text.addEventListener("pointerup", end);
  text.addEventListener("pointercancel", end);

  const btns = [];
  const pick = (id) => {
    color = id;
    btns.forEach((b) => b.classList.toggle("sel", b.dataset.c === id));
  };
  for (const c of COLORS) {
    const b = h("button", { type: "button", class: `mk-btn mk-${c.id}`, title: c.tip, "aria-label": `${c.label} markieren: ${c.tip}`, onclick: () => pick(c.id) },
      h("span", { class: "mk-dot" }), c.label);
    b.dataset.c = c.id;
    btns.push(b);
  }
  const eraser = h("button", { type: "button", class: "mk-btn", "aria-label": "Radierer", onclick: () => pick("x") }, "Radierer");
  eraser.dataset.c = "x";
  btns.push(eraser);
  const clear = h("button", {
    type: "button", class: "mk-btn", "aria-label": "Alle Markierungen löschen",
    onclick: () => { words.forEach((w) => setMark(w, null)); save(task.id, marks); },
  }, "Alles weg");
  pick("y");

  const bar = h("div", { class: "mk-bar", role: "toolbar", "aria-label": "Textmarker" },
    h("span", { class: "mk-title" }, "Textmarker"), ...btns, clear);
  const tip = h("p", { class: "small muted mk-tip" },
    "Tippe auf ein Wort oder wische darüber. Gelb für Zahlen und Angaben, Grün für die Frage.");
  return h("div", { class: "mk-wrap" }, bar, text, tip);
}
