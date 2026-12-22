// 0.1.54: Arbeitsblatt zum Ausdrucken. Aufgaben und Lösungen kommen vom Server, gedruckt wird über den Browser.

import { api, h, mathHTML, names } from "./core.js";
import { loadSvg, svgFigure } from "./fach.js";
import { btn, field } from "./parent.js";

const LETTER = "abcdefghijklmnopqrstuvwxyz";
const line = (cls = "") => h("span", { class: `sheet-line ${cls}`.trim() });

export async function pArbeitsblatt(root) {
  const { subjects, max } = await api("parent/arbeitsblatt");
  const opts = (list, label) => list.map((x) => h("option", { value: x.id }, label ? label(x) : x.name));
  const topicOpts = (list) => {
    const group = (title, part) => part.length ? h("optgroup", { label: title }, opts(part, (t) => t.grade ? `${t.name} (Klasse ${t.grade})` : t.name)) : null;
    return [group("Eingeschaltet", list.filter((t) => t.active)), group("Weitere Themen", list.filter((t) => !t.active))].filter(Boolean);
  };
  const subject = h("select", { onchange: () => fillTopics() }, opts(subjects.filter((s) => s.enabled)), opts(subjects.filter((s) => !s.enabled), (s) => `${s.name} (ausgeschaltet)`));
  const topic = h("select", { onchange: () => fillSubs() });
  const sub = h("select", {});
  const level = h("select", {}, [[1, "leicht"], [2, "mittel"], [3, "schwer"]].map(([v, t]) => h("option", { value: v, selected: v === 2 }, t)));
  const count = h("input", { type: "number", min: 1, max, value: 10 });
  const squares = h("input", { type: "checkbox", checked: true });
  const steps = h("input", { type: "checkbox" });
  const subField = field("Unterthema", sub), levelField = field("Schwierigkeit", level);
  const squaresField = h("label", { class: "eb-check" }, squares, " Kästchen zum Rechnen unter jeder Aufgabe");
  const stepsField = h("label", { class: "eb-check" }, steps, " Rechenwege bzw. Erklärungen auf die Lösungsseite");
  const cur = () => subjects.find((s) => s.id === subject.value);

  function fillTopics() {
    topic.replaceChildren(...topicOpts(cur().topics));
    const math = subject.value === "mathe";
    [subField, levelField, squaresField].forEach((f) => { f.hidden = !math; });
    fillSubs();
  }
  function fillSubs() {
    const t = cur().topics.find((x) => x.id === topic.value);
    sub.replaceChildren(h("option", { value: "" }, "alle gemischt"), ...opts((t && t.subtopics) || []));
  }

  const out = h("div", {});
  const print = h("button", { type: "button", class: "btn sm ok", hidden: true, onclick: () => window.print() }, "Drucken");
  const make = btn("Arbeitsblatt erstellen", async () => {
    const d = await api("parent/arbeitsblatt", { method: "POST", body: { subject: subject.value, topic: topic.value,
      subtopic: subject.value === "mathe" ? sub.value || null : null, level: Number(level.value), count: Number(count.value) } });
    await Promise.all(d.tasks.filter((t) => t.image).map((t) => loadSvg(t.image))); // Bilder müssen vor dem Drucken da sein
    out.replaceChildren(sheet(d, { squares: squares.checked, steps: steps.checked }));
    print.hidden = false;
    return d.tasks.length < d.asked ? `Zu diesem Thema gibt es nur ${d.tasks.length} verschiedene Aufgaben` : "Arbeitsblatt ist fertig";
  }, { done: "Erstellt" });

  root.append(h("div", { class: "card no-print" }, h("h2", {}, "Arbeitsblatt drucken"),
    h("p", { class: "small muted" }, "Aufgaben zum Üben auf Papier, mit Lösungsseite. Das Blatt zählt nicht für Sterne oder Lernstand und wird nicht gespeichert. Jedes Mal entstehen andere Aufgaben."),
    h("div", { class: "eb-grid2" }, field("Fach", subject), field("Thema", topic), subField, levelField, field("Anzahl der Aufgaben", count, `1 bis ${max}`)),
    squaresField, stepsField,
    h("div", { class: "actions" }, make, print),
    h("p", { class: "small muted" }, "Am besten druckst du am Computer im Browser. Im Druckfenster kannst du auch „Als PDF speichern“ wählen. In der Home-Assistant-App auf dem Handy öffnet sich das Druckfenster oft nicht.")), out);
  fillTopics();
}

function sheet(d, opt) {
  const kind = [d.subject_name, d.level_name].filter(Boolean).join(" · ");
  const short = d.subject === "mathe" && d.tasks.every((t) => t.prompt.length <= 60 && !t.written);
  return h("div", { class: "sheet" },
    h("section", {},
      h("header", { class: "sheet-head" }, h("div", {}, h("h1", {}, d.title), h("div", {}, kind)),
        h("div", { class: "sheet-meta" }, h("div", {}, "Name: ", names.child || line()), h("div", {}, "Datum: ", line()), h("div", {}, "Richtig: ", line("mini"), ` von ${d.tasks.length}`))),
      h("ol", { class: "sheet-tasks" + (short ? " two" : "") }, d.tasks.map((t) => h("li", {}, t.kind === "mathe" ? mathTask(t, opt.squares) : fachTask(t))))),
    h("section", { class: "sheet-solutions" },
      h("header", { class: "sheet-head" }, h("div", {}, h("h1", {}, `Lösungen: ${d.title}`), h("div", {}, kind))),
      h("ol", { class: "sheet-sol" + (opt.steps ? "" : " two") }, d.tasks.map((t) => h("li", {},
        h("strong", t.kind === "mathe" ? { html: mathHTML(t.solution) } : {}, t.kind === "mathe" ? null : t.solution),
        opt.steps && t.steps ? h("div", { class: "sheet-steps" }, t.steps.map((s) => h("div", { html: mathHTML(s) }))) : null,
        opt.steps && t.explain ? h("div", { class: "sheet-steps" }, t.explain) : null)))));
}

function mathTask(t, squares) {
  const answer = t.input === "remainder" ? ["Ergebnis: ", line("mini"), " Rest: ", line("mini")]
    : t.input === "compare" ? ["Zeichen (<, = oder >): ", line("mini")]
    : ["Ergebnis: ", line(), t.unit ? ` ${t.unit}` : ""];
  return [h("div", { class: "sheet-q", html: mathHTML(t.prompt) }),
    squares ? h("div", { class: "sheet-grid" + (t.written ? " tall" : "") }) : null,
    h("div", { class: "sheet-a" }, answer)];
}

function fachTask(t) {
  const out = [t.text ? h("div", { class: "sheet-text" }, t.text) : null];
  if (t.format === "cloze") {
    const parts = t.q.split("___");
    out.push(h("div", { class: "sheet-q cloze" }, parts.flatMap((p, i) => i < parts.length - 1 ? [p, line()] : [p])));
  } else out.push(h("div", { class: "sheet-q" }, t.q));
  if (t.image) out.push(h("div", { class: "sheet-img" }, svgFigure(t.image)));
  switch (t.format) {
    case "mc": case "multi":
      if (t.format === "multi") out.push(h("div", { class: "sheet-note" }, `${t.hint_count} Antworten sind richtig.`));
      out.push(h("div", { class: "sheet-choices" }, t.options.map((o, i) => h("div", {}, h("span", { class: "sheet-box" }), `${LETTER[i]}) ${o}`))));
      break;
    case "tf": out.push(h("div", { class: "sheet-choices inline" }, ["richtig", "falsch"].map((o) => h("div", {}, h("span", { class: "sheet-box" }), o)))); break;
    case "match":
      out.push(h("div", { class: "sheet-match" },
        h("div", {}, t.lefts.map((l, i) => h("div", {}, line("mini"), ` ${i + 1}. ${l}`))),
        h("div", {}, t.rights.map((r, i) => h("div", {}, `${LETTER[i]}) ${r}`)))), h("div", { class: "sheet-note" }, "Schreib den passenden Buchstaben auf die Linie."));
      break;
    case "order":
      out.push(h("div", { class: "sheet-choices" }, t.items.map((x) => h("div", {}, h("span", { class: "sheet-box wide" }), x))), h("div", { class: "sheet-note" }, "Nummeriere in der richtigen Reihenfolge."));
      break;
    case "image": out.push(h("div", { class: "sheet-note" }, "Kreuze die richtige Stelle im Bild an.")); break;
    case "free": out.push(line("full"), line("full"), line("full"), line("full")); break;
    case "cloze": break;
    default: out.push(line("full"));
  }
  return out.filter(Boolean);
}
