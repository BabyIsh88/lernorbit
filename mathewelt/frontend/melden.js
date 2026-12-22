// 0.1.54: „Aufgabe stimmt nicht“. Das Kind meldet eine Aufgabe, die Eltern schauen sie unter „Heute“ an.

import { api, eltern, fmtDate, h, kid, mathHTML, toast } from "./core.js";
import { copyText } from "./lernwelt.js";
import { btn } from "./parent.js";

const REASONS = [
  ["richtig", "Meine Antwort müsste richtig sein"],
  ["unklar", "Ich verstehe nicht, was gemeint ist"],
  ["bild", "Am Bild oder Text stimmt etwas nicht"],
  ["anders", "Etwas anderes"],
];

/** Fenster zum Melden. area: "mathe" oder "fach". */
export function openReport(area, taskId) {
  let reason = null;
  const before = document.activeElement;
  const close = () => { back.remove(); document.removeEventListener("keydown", onKey); before?.focus?.({ preventScroll: true }); };
  const onKey = (e) => { if (e.key === "Escape") close(); };
  const send = h("button", { type: "button", class: "btn big", disabled: true, onclick: async () => {
    send.disabled = true;
    try {
      await api(`child/melden/${area}/${taskId}`, { method: "POST", body: { reason, note: note.value } });
      close();
      toast(`Danke! ${eltern("nom", true)} schauen sich die Aufgabe an.`);
    } catch (err) { toast(err.message); send.disabled = false; }
  } }, "Melden");
  const choices = REASONS.map(([id, label]) => h("button", { type: "button", class: "choice", "aria-pressed": "false", onclick: (e) => {
    reason = id;
    choices.forEach((c) => { c.classList.toggle("on", c === e.currentTarget); c.setAttribute("aria-pressed", String(c === e.currentTarget)); });
    send.disabled = false;
  } }, label));
  const note = h("input", { type: "text", maxlength: 300, class: "answer-text", placeholder: "Was ist dir aufgefallen? (freiwillig)", "aria-label": "Was ist dir aufgefallen?" });
  const back = h("div", { class: "popup-backdrop", onclick: (e) => { if (e.target === back) close(); } },
    h("div", { class: "popup card report-popup", role: "dialog", "aria-modal": "true", "aria-label": "Aufgabe melden" },
      h("h2", {}, "Was stimmt nicht?"),
      h("div", { class: "choices" }, choices), note,
      h("p", { class: "small muted" }, "Die Aufgabe zählt erst einmal ganz normal weiter."),
      send, h("button", { type: "button", class: "btn ghost", onclick: close }, "Abbrechen")));
  document.addEventListener("keydown", onKey);
  document.body.append(back);
  choices[0].focus();
}

export const reportButton = (area, taskId, label = "Aufgabe stimmt nicht?") =>
  h("button", { type: "button", class: "btn ghost sm report-btn", onclick: () => openReport(area, taskId) }, label);

// ---------------------------------------------------------------- Eltern

const plain = (s) => String(s || "").replace(/\{\{[fm^]:([^}]*)\}\}/g, "$1");
const asText = (r) => [`Lernorbit: gemeldete Aufgabe (${r.subject_name}, ${r.topic})`, `Kennung: ${r.source}`, `Aufgabe: ${plain(r.prompt)}`,
  `Lösung laut App: ${plain(r.solution)}`, `Antwort: ${r.given || "keine"}`, `Grund: ${r.reason_text}${r.note ? `, ${r.note}` : ""}`].join("\n");

export async function pMeldungen(root) {
  draw(await api("parent/meldungen"));

  function draw(d) {
    root.innerHTML = "";
    const head = h("div", { class: "card" }, h("h2", {}, "Gemeldete Aufgaben"),
      h("p", { class: "small muted" }, `Hier landet, was ${kid(false)} mit „Aufgabe stimmt nicht?“ meldet. Rechne kurz nach und entscheide. An Ergebnis und Sternen ändert das nichts. Hat ein Fehler in der App einen Stern gekostet, kannst du ihn unter `,
        h("a", { href: "#/eltern/sterne" }, "Sterne & Belohnungen"), " mit Begründung nachtragen."));
    if (!d.open.length) head.append(h("p", {}, "Gerade ist nichts gemeldet."));
    root.append(head);
    d.open.forEach((r) => root.append(card(r)));
    if (d.done.length) {
      root.append(h("div", { class: "card" }, h("details", {}, h("summary", {}, `Erledigt (${d.done.length})`),
        d.done.map((r) => h("div", { class: "nt-row" }, h("div", {},
          h("div", { class: "small muted" }, `${r.subject_name} · ${r.topic} · ${fmtDate(r.created_at, true)}`), text(r.prompt),
          h("span", { class: `badge ${r.status === "ok" ? "ok" : "bad"}` }, r.status === "ok" ? "Aufgabe stimmt" : "Fehler bestätigt"),
          r.locked ? h("span", { class: "badge" }, "gesperrt") : null))))));
    }
  }

  function text(s) { return h("div", { class: "report-text", html: mathHTML(s) }); }

  function card(r) {
    const done = (body) => async () => { const d = await api(`parent/meldungen/${r.id}`, { method: "POST", body }); setTimeout(() => draw(d), 700); return "Erledigt"; };
    const el = h("div", { class: "card" },
      h("h2", {}, r.reason_text),
      h("div", { class: "small muted" }, `${r.subject_name} · ${r.topic} · ${fmtDate(r.created_at, true)}`),
      r.note ? h("blockquote", { class: "answer-quote" }, r.note) : null,
      text(r.prompt),
      h("p", {}, h("strong", {}, "Lösung laut App: "), h("span", { html: mathHTML(r.solution) }), h("br"),
        h("strong", {}, `Antwort von ${kid(false)}: `), r.given || "noch keine"),
      h("div", { class: "actions" },
        btn("Aufgabe stimmt", done({ faulty: false }), { kind: "ok", done: "Erledigt" }),
        btn(r.can_lock ? "Fehler, Aufgabe sperren" : "Fehler bestätigen", done({ faulty: true, lock: r.can_lock }), { done: "Erledigt" }),
        h("button", { type: "button", class: "btn sm soft", onclick: () => copyText(asText(r), el) }, "Meldung kopieren")),
      h("p", { class: "small muted" }, r.can_lock ? "Gesperrte Aufgaben werden nicht mehr gestellt. Aufheben kannst du das im Aufgabenkatalog des Fachs."
        : "Mathe-Aufgaben entstehen jedes Mal neu, deshalb lässt sich keine einzelne sperren. Bei einem Fehler kannst du das Unterthema unter Mathe-Themen ausschalten, bis er behoben ist."));
    return el;
  }
}
