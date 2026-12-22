// 0.1.54: Rechenweg Zeile für Zeile. Bei Termen und Gleichungen schreibt das Kind jede Umformung in eine eigene Zeile.
// Der Server prüft exakt und nennt die erste Zeile, die nicht mehr stimmt. Das zählt nicht als Versuch.

import { api, h, mathHTML, toast } from "./core.js";

const MAX_LINES = 12;
const memory = new Map(); // Aufgabe -> { open, lines, result }, bleibt beim Neuzeichnen der Seite erhalten

const pretty = (s) => String(s).replace(/-/g, "−").replace(/\*/g, "·");
const MARK = { ok: ["✓", "stimmt"], bad: ["✗", "stimmt nicht"], open: ["?", "zeigt „Antwort prüfen“"], after: ["", ""] };

/** Lösung aus einer Zeile wie „x = 3“ oder „3 = x“, sonst "". */
function rootOf(line) {
  const parts = line.split("|")[0].split("=").map((x) => x.trim());
  if (parts.length !== 2) return "";
  if (/^x$/i.test(parts[0])) return parts[1];
  return /^x$/i.test(parts[1]) ? parts[0] : "";
}

function resultBox(r) {
  const cls = { wrong: "bad", unreadable: "warn", empty: "warn", complete: "ok" }[r.status] || "info";
  return h("p", { class: `feedback ${cls} wl-msg` }, r.message);
}

/** Fertige Aufgabe oder Elternansicht: die abgegebenen Zeilen mit Häkchen bis zur ersten falschen. */
export function workView(work, start) {
  if (!work) return null;
  return h("div", { class: "wl-view" },
    h("ol", { class: "wl-list" },
      start ? h("li", { class: "wl-start" }, h("span", { class: "wl-no" }), h("span", { class: "wl-text", html: mathHTML(start) })) : null,
      work.lines.map((l, i) => h("li", { class: work.marks[i] }, h("span", { class: "wl-no" }, i + 1), h("span", { class: "wl-text" }, pretty(l)),
        h("span", { class: "wl-mark", title: MARK[work.marks[i]][1] }, MARK[work.marks[i]][0])))),
    work.bad !== null ? h("p", { class: "small" }, work.message) : null);
}

/**
 * Eingabe des Rechenwegs. setAnswer(text) übernimmt das Ergebnis ins Antwortfeld, answerInput ist dieses Feld.
 * Liefert { el, lines(), attachPad(pad) }.
 */
export function workLines(task, { probe = false, setAnswer, answerInput }) {
  const spec = task.lines;
  const eq = spec.kind === "equation";
  let mem = memory.get(task.id);
  if (!mem) {
    mem = { open: !!task.work, lines: task.work ? task.work.lines.map(pretty) : [""], result: null };
    memory.set(task.id, mem);
  }
  // Direkt nach „Antwort prüfen“: der Server hat den mitgeschickten Rechenweg gleich mit geprüft
  if (task.work && task.work.n === task.attempts && mem.seen !== task.attempts) { mem.result = task.work; mem.seen = task.attempts; }

  let target = null;   // Feld, in das die Tasten schreiben
  let mainPad = null;
  const list = h("ol", { class: "wl-list" });
  const msg = h("div", { "aria-live": "polite" });
  const filled = () => mem.lines.map((x) => x.trim()).filter(Boolean);

  function draw(focus = null) {
    list.replaceChildren(h("li", { class: "wl-start" }, h("span", { class: "wl-no" }), h("span", { class: "wl-text", html: mathHTML(spec.start) })));
    let n = -1; // Nummer unter den ausgefüllten Zeilen, so zählt auch der Server
    mem.lines.forEach((line, i) => {
      if (line.trim()) n += 1;
      const mark = mem.result && line.trim() ? mem.result.marks[n] : null;
      const inp = h("input", { type: "text", class: "wl-input", inputmode: "none", autocomplete: "off", autocapitalize: "off", spellcheck: "false", maxlength: 80,
        "aria-label": `Zeile ${i + 1}`, placeholder: i === mem.lines.length - 1 ? (eq ? "nächste Zeile, z. B. 3x = 12" : "nächste Zeile") : "",
        onfocus: () => { target = inp; },
        oninput: () => {
          mem.lines[i] = inp.value;
          if (mem.result) { mem.result = null; list.querySelectorAll("li").forEach((li) => li.classList.remove("ok", "bad", "open")); list.querySelectorAll(".wl-mark").forEach((m) => { m.textContent = ""; }); msg.replaceChildren(); }
          if (eq && i === mem.lines.length - 1) { const x = rootOf(inp.value); if (x) setAnswer(x); }
        },
        onkeydown: (e) => {
          if (e.key === "Enter") { e.preventDefault(); newLine(i); }
          else if (e.key === "Backspace" && !inp.value && mem.lines.length > 1) { e.preventDefault(); removeLine(i); }
        } });
      inp.value = line;
      list.append(h("li", { class: mark || "" }, h("span", { class: "wl-no" }, i + 1), inp,
        h("span", { class: "wl-mark", title: mark ? MARK[mark][1] : "" }, mark ? MARK[mark][0] : "")));
      if (focus === i) { target = inp; setTimeout(() => inp.focus({ preventScroll: true }), 0); }
    });
    msg.replaceChildren(...(mem.result ? [resultBox(mem.result)] : []));
  }

  function newLine(i) {
    if (!mem.lines[i].trim()) return;
    if (mem.lines[i + 1] !== undefined && !mem.lines[i + 1].trim()) { draw(i + 1); return; }
    if (mem.lines.length >= MAX_LINES) { toast(`Mehr als ${MAX_LINES} Zeilen gehen nicht.`); return; }
    mem.lines.splice(i + 1, 0, "");
    draw(i + 1);
  }
  function removeLine(i) {
    mem.lines.splice(i, 1);
    draw(Math.max(0, i - 1));
  }

  function press(k) {
    const inputs = [...list.querySelectorAll("input")];
    if (!target || !target.isConnected) target = inputs[inputs.length - 1];
    const at = inputs.indexOf(target); // −1: das Antwortfeld ist gewählt
    if (k === "↵") { newLine(at < 0 ? inputs.length - 1 : at); return; }
    target.focus({ preventScroll: true });
    const v = target.value, a = target.selectionStart ?? v.length, b = target.selectionEnd ?? a;
    if (k === "◀" || k === "▶") { const p = Math.max(0, Math.min(v.length, k === "◀" ? a - 1 : b + 1)); target.setSelectionRange(p, p); return; }
    if (k === "⌫" && !v && at >= 0 && mem.lines.length > 1) { removeLine(at); return; }
    const from = k === "⌫" && a === b ? Math.max(0, a - 1) : a;
    const ins = k === "⌫" ? "" : k;
    target.value = v.slice(0, from) + ins + v.slice(b);
    target.setSelectionRange(from + ins.length, from + ins.length);
    target.dispatchEvent(new Event("input", { bubbles: true }));
  }

  async function check() {
    try {
      const r = await api(`child/task/${task.id}/lines`, { method: "POST", body: { lines: filled() } });
      mem.result = r;
      if (r.final && r.status !== "wrong") setAnswer(r.final);
      draw();
    } catch (err) { toast(err.message); }
  }

  // sechs Spalten: links der Ziffernblock, rechts die Zeichen
  const [v1, ...more] = spec.vars;
  const keys = ["7", "8", "9", "+", "−", "⌫", "4", "5", "6", "·", eq ? ":" : "²", "/", "1", "2", "3", "(", ")", ...(eq ? ["="] : [v1]),
    "0", ",", ...(eq ? [v1, "|"] : []), ...more, "◀", "▶"];
  const names = { "⌫": "löschen", "−": "minus", "+": "plus", "·": "mal", ":": "geteilt durch", "²": "hoch zwei", "/": "Bruchstrich", ",": "Komma", "=": "gleich", "|": "Strich für die Umformung",
    "◀": "nach links", "▶": "nach rechts", "(": "Klammer auf", ")": "Klammer zu" };
  const pad = h("div", { class: "keypad wl-keys", "aria-label": "Tasten für den Rechenweg" },
    keys.map((k) => key(k, k)), key("↵", "Neue Zeile", "wl-enter"));
  function key(k, label, cls = "") {
    return h("button", { type: "button", class: `${/[0-9]/.test(k) ? "" : "op"} ${cls}`.trim(), "aria-label": names[k] || label,
      onpointerdown: (e) => e.preventDefault(), onmousedown: (e) => e.preventDefault(), onclick: () => press(k) }, label);
  }

  const body = h("div", { class: "card" },
    h("p", { class: "small muted", style: { marginTop: 0 } }, eq
      ? "Schreib nach jedem Schritt die neue Gleichung in eine Zeile. Hinter den Strich | darfst du notieren, was du rechnest, z. B. 3x = 12 | : 3."
      : "Schreib nach jedem Schritt den neuen Term in eine Zeile."),
    list, msg, pad,
    h("div", { class: "actions" },
      probe ? null : h("button", { type: "button", class: "btn sm", onclick: check }, "Rechenweg prüfen"),
      h("button", { type: "button", class: "btn soft sm", onclick: () => {
        const last = filled().pop();
        const text = !last ? "" : eq ? rootOf(last) : last.split("=").pop().trim();
        if (!text) { toast(eq ? "In der letzten Zeile muss x = … stehen." : "Schreib zuerst eine Zeile."); return; }
        setAnswer(text);
        answerInput.scrollIntoView({ behavior: "smooth", block: "center" });
      } }, "Letzte Zeile als Antwort"),
      h("button", { type: "button", class: "btn ghost sm", onclick: () => { mem.lines = [""]; mem.result = null; draw(0); } }, "Alles löschen")));
  const toggle = h("button", { type: "button", class: "btn soft sm", onclick: () => { mem.open = !mem.open; show(true); } });
  answerInput.addEventListener("focus", () => { target = answerInput; });
  function show(focus = false) {
    body.hidden = !mem.open;
    if (mainPad) mainPad.hidden = mem.open; // ein Tastenfeld reicht, es schreibt auch ins Antwortfeld
    toggle.textContent = mem.open ? "Rechenweg zuklappen" : "Rechenweg Zeile für Zeile";
    if (mem.open && focus) draw(mem.lines.length - 1);
  }
  draw();
  show();
  return { el: h("div", { class: "selfgrid worklines" }, toggle, body), lines: () => (mem.open ? filled() : []),
    attachPad: (p) => { mainPad = p; show(); } };
}
