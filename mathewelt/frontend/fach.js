// Fächer mit Aufgabenkatalog (alles außer Mathe): Fachseite des Kindes mit allen
// Aufgabenformaten, Aufgabenkatalog und Elternprüfung im Elternbereich.
// Ob eine Antwort stimmt, entscheidet der Server; das Tablet kennt die Lösung nicht.

import { api, comma, eltern, fmtDate, h, names, starRow, toast } from "./core.js";
import { SUBJECT_EMOJI } from "./lernwelt.js";
import { newBadgesCard } from "./visual.js";
import { reportButton } from "./melden.js";

const emoji = (id) => SUBJECT_EMOJI[id] || "📚";
const svgCache = {};

export async function loadSvg(name) {
  if (!svgCache[name]) {
    const r = await fetch(`static/bilder/${encodeURIComponent(name)}.svg`);
    svgCache[name] = r.ok ? await r.text() : "";
  }
  return svgCache[name];
}

// Bild oder Karte. Karten (karte_*) lassen sich vergrößern und verschieben. pick: Antippen erlaubt,
// selected: angetippte Stelle, correct: richtige Stelle (erst nach der Auflösung bekannt).
export function svgFigure(name, { pick = false, selected = null, correct = null, onPick = null } = {}) {
  const isMap = name.startsWith("karte_");
  const box = h("div", { class: "image-task" + (isMap ? " map" : "") }, "Bild wird geladen …");
  const wrap = h("div", { class: "image-wrap" + (isMap ? " map" : "") }, box);
  const mark = () => box.querySelectorAll("[data-region]").forEach((el) => {
    const r = el.dataset.region;
    el.classList.toggle("sel", correct === null && r === selected);
    el.classList.toggle("correct", correct !== null && r === correct);
    el.classList.toggle("wrong", correct !== null && selected !== null && selected !== correct && r === selected);
  });
  loadSvg(name).then((svg) => {
    box.innerHTML = svg || "Das Bild fehlt.";
    if (pick) {
      box.addEventListener("click", (e) => {
        const el = e.target.closest("[data-region]");
        if (!el) return;
        selected = el.dataset.region;
        mark();
        if (onPick) onPick(selected);
      });
    }
    mark();
  });
  if (!isMap) return wrap;

  let zoom = 1;
  const label = h("span", { class: "small muted" }, "100 %");
  const setZoom = (z) => {
    const cx = (wrap.scrollLeft + wrap.clientWidth / 2) / wrap.scrollWidth;
    const cy = (wrap.scrollTop + wrap.clientHeight / 2) / wrap.scrollHeight;
    zoom = Math.min(4, Math.max(1, z));
    box.style.width = `${zoom * 100}%`;
    label.textContent = `${Math.round(zoom * 100)} %`;
    minus.disabled = zoom <= 1;
    plus.disabled = zoom >= 4;
    wrap.scrollLeft = cx * wrap.scrollWidth - wrap.clientWidth / 2;
    wrap.scrollTop = cy * wrap.scrollHeight - wrap.clientHeight / 2;
  };
  const minus = h("button", { type: "button", class: "btn sm soft", disabled: true, "aria-label": "Karte verkleinern", onclick: () => setZoom(zoom / 1.5) }, "−");
  const plus = h("button", { type: "button", class: "btn sm soft", "aria-label": "Karte vergrößern", onclick: () => setZoom(zoom * 1.5) }, "+");
  return h("div", { class: "map-figure" }, wrap, h("div", { class: "zoom-tools" }, minus, label, plus));
}

// ---------------------------------------------------------------- Kind: Fachseite

export async function viewFach(root, subject) {
  const d = await api(`child/fach/${subject}`);
  const p = d.plan;
  const head = h("div", { class: "card center fach-head", style: `border-top-color:${p.color};--c:${p.color}` },
    h("h2", {}, `${emoji(subject)} ${p.name}`), starRow(d.stars.progress, d.stars.goal, true), h("div", { class: "small muted" }, d.stars.text));
  root.append(head);
  if (d.session) return runSession(root, d.session);

  const card = h("div", { class: "card" });
  if (!p.enabled) card.append(h("p", {}, `${p.name} kommt bald.`));
  else if (p.status === "frei") card.append(h("p", {}, "Heute ist lernfrei. Genieß den Tag!"));
  else if (!p.count) card.append(h("p", {}, `${p.name} steht heute nicht auf deinem Plan.`));
  else {
    card.append(h("h2", {}, "Deine Aufgaben für heute"),
      h("p", {}, `${p.count} Aufgaben. Bei jeder Aufgabe hast du zwei Versuche, nach dem ersten gibt es einen Tipp.`),
      h("button", { class: "btn big", onclick: async (e) => {
        e.target.disabled = true;
        try { const s = await api(`child/fach/${subject}/start`, { method: "POST" }); root.innerHTML = ""; root.append(head); runSession(root, s); }
        catch (err) { toast(err.message); e.target.disabled = false; }
      } }, "Los geht's"));
  }
  root.append(card, h("a", { class: "btn soft", href: "#/start" }, "Zur Startseite"));
}

function runSession(root, s) {
  const area = h("div");
  root.append(area);
  let feedback = null; // letzte Rückmeldung zur aktuellen Aufgabe
  render();

  function render() {
    area.innerHTML = "";
    if (s.status === "completed") return area.append(resultCard(s));
    if (s.status === "review") {
      return area.append(h("div", { class: "card center" }, h("h2", {}, "Alles bearbeitet!"),
        h("p", {}, `${eltern("nom", true)} schauen sich eine Antwort noch an. Danach siehst du dein Ergebnis.`),
        h("a", { class: "btn", href: "#/start" }, "Zur Startseite")));
    }
    const shown = feedback ? s.tasks.find((t) => t.id === feedback.taskId) : s.tasks.find((t) => !t.done);
    if (!shown) return;
    area.append(h("div", { class: "progress", "aria-hidden": "true" },
      s.tasks.map((t) => h("span", { class: t.done ? (t.final_correct || t.review === "pending" ? "ok" : "bad") : "" }))));
    area.append(taskCard(shown));
  }

  function taskCard(t) {
    const pl = t.payload;
    const card = h("div", { class: "card task-card" },
      h("div", { class: "row small muted" }, `Aufgabe ${t.idx + 1} von ${s.total}`,
        t.fehlerheft ? h("span", { class: "badge review", title: "Diese Aufgabe war vor Kurzem knifflig. Sie kommt noch ein paarmal wieder, bis sie sitzt." }, "Aus deinem Fehlerheft") : null),
      pl.text ? h("div", { class: "lesetext" }, pl.text) : null,
      h("h2", { class: "task-q" }, pl.format === "cloze" ? "Fülle die Lücken." : pl.q),
      pl.image && pl.format !== "image" ? svgFigure(pl.image) : null);
    const fb = feedback && feedback.taskId === t.id ? feedback : null;
    const locked = t.done || (fb && fb.wait);
    const input = renderInput(pl, t, locked);
    card.append(input.el);

    if (fb) card.append(feedbackBox(t, fb));
    else if (t.hint) card.append(h("div", { class: "banner info small" }, "Tipp: ", t.hint));

    const actions = h("div", { class: "actions learn-actions" });
    if (!t.done) {
      actions.append(h("button", { class: "btn big", onclick: async (e) => {
        const ans = input.value();
        if (ans === undefined) return toast(input.missing || "Bitte wähle zuerst eine Antwort.");
        e.target.disabled = true;
        try {
          const r = await api(`child/fach/task/${t.id}/answer`, { method: "POST", body: { answer: ans } });
          s = r.session;
          feedback = { taskId: t.id, ...r.result, wait: true };
          render();
        } catch (err) { toast(err.message); e.target.disabled = false; }
      } }, t.format === "free" ? "Abgeben" : "Antwort prüfen"));
    } else {
      actions.append(h("button", { class: "btn ok big", onclick: () => { feedback = null; render(); window.scrollTo(0, 0); } },
        s.tasks.every((x) => x.done) ? "Zum Ergebnis" : "Nächste Aufgabe", h("span", { class: "ico", "aria-hidden": "true" }, "→")));
    }
    if (!t.done && !fb) {
      actions.append(h("button", { class: "btn ghost sm nt-btn", onclick: async () => {
        if (!confirm(`Hattet ihr das wirklich noch nicht im Unterricht? Dann bekommst du eine andere Aufgabe. ${eltern("nom", true)} sehen, welches Thema das war.`)) return;
        try {
          s = await api(`child/fach/task/${t.id}/not_taught`, { method: "POST" });
          feedback = null; toast("Alles klar, hier kommt eine andere Aufgabe."); render();
        } catch (err) { toast(err.message); }
      } }, "Hatten wir noch nicht"));
    }
    if (fb && !t.done) {
      // falsch, zweiter Versuch: Eingabe wieder freigeben
      actions.innerHTML = "";
      actions.append(h("button", { class: "btn big", onclick: () => { feedback = null; render(); } }, "Nochmal versuchen"));
    }
    actions.append(reportButton("fach", t.id));   // 0.1.54
    card.append(actions);
    return card;
  }

  function feedbackBox(t, fb) {
    if (fb.review) return h("div", { class: "banner info" }, `Danke! ${eltern("nom", true)} lesen deine Antwort und bewerten sie.`);
    if (fb.correct) {
      return h("div", { class: "banner ok" }, fb.typo ? "Richtig! Achte noch auf die Schreibweise." : "Richtig!",
        t.explain ? h("div", { class: "small", style: { fontWeight: 400, marginTop: "6px" } }, t.explain) : null);
    }
    if (!t.done) return h("div", { class: "banner reward" }, "Noch nicht ganz.", h("div", { class: "small", style: { fontWeight: 400 } }, "Tipp: ", t.hint || "Lies die Frage noch einmal genau."));
    return h("div", { class: "banner bad" }, "Diesmal leider nicht richtig.",
      h("div", { class: "small", style: { fontWeight: 400, marginTop: "6px" } }, h("strong", {}, "Lösung: "), t.solution || ""),
      t.explain ? h("div", { class: "small", style: { fontWeight: 400, marginTop: "6px" } }, t.explain) : null);
  }
}

function resultCard(s) {
  const r = s.result || {};
  const card = h("div", { class: "card summary-card" + (r.success ? " win" : "") },
    h("h2", {}, r.success ? `Geschafft${comma(names.me)}!` : "Fertig für heute"),
    h("p", { class: "kpi" }, `${r.final_correct} von ${r.total} richtig (${r.pct} %)`),
    h("p", {}, r.success ? (r.star ? `Dein ${s.subject_name}-Stern für heute ist da!` : "Super gemacht!")
      : `Für einen Stern brauchst du ${r.needed_pct} %. Morgen klappt es bestimmt!`));
  const list = h("div", { class: "result-list" });
  for (const t of s.tasks) {
    const ok = t.review ? t.review === "ok" : t.final_correct;
    list.append(h("details", { class: "errtype" },
      h("summary", {}, ok ? "✓ " : "✗ ", t.payload.q.length > 80 ? t.payload.q.slice(0, 80) + " …" : t.payload.q),
      t.solution ? h("p", { class: "small" }, h("strong", {}, "Lösung: "), t.solution) : null,
      t.explain ? h("p", { class: "small muted" }, t.explain) : null,
      t.review_note ? h("p", { class: "small" }, h("strong", {}, names.eltern ? `Hinweis von ${names.eltern}: ` : "Hinweis deiner Eltern: "), t.review_note) : null));
  }
  card.append(list, h("a", { class: "btn", href: "#/start" }, "Zur Startseite"));
  const nb = newBadgesCard(r.badges_new, true);
  return nb ? h("div", {}, nb, card) : card;
}

// Eingabe je Format. value() liefert undefined, solange nichts gewählt ist.
function renderInput(pl, t, locked) {
  const prev = t.answer;
  switch (pl.format) {
    case "mc": {
      let sel = typeof prev === "number" ? prev : null;
      const btns = pl.options.map((o, i) => h("button", { class: "choice" + (sel === i ? " on" : ""), disabled: locked,
        onclick: () => { sel = i; btns.forEach((b, j) => b.classList.toggle("on", j === i)); } }, o));
      return { el: h("div", { class: "choices" }, btns), value: () => (sel === null ? undefined : sel) };
    }
    case "multi": {
      const sel = new Set(Array.isArray(prev) ? prev : []);
      const btns = pl.options.map((o, i) => h("button", { class: "choice" + (sel.has(i) ? " on" : ""), disabled: locked,
        onclick: (e) => { sel.has(i) ? sel.delete(i) : sel.add(i); e.currentTarget.classList.toggle("on"); } }, o));
      return { el: h("div", {}, h("p", { class: "small muted" }, `Wähle alle richtigen Antworten (${pl.hint_count}).`), h("div", { class: "choices" }, btns)),
        value: () => (sel.size ? [...sel] : undefined) };
    }
    case "tf": {
      let sel = typeof prev === "boolean" ? prev : null;
      const mk = (v, label) => h("button", { class: "choice big-choice" + (sel === v ? " on" : ""), disabled: locked,
        onclick: () => { sel = v; wrap.querySelectorAll(".choice").forEach((b) => b.classList.toggle("on", b.dataset.v === String(v))); }, "data-v": String(v) }, label);
      const wrap = h("div", { class: "choices two" }, mk(true, "✓ richtig"), mk(false, "✗ falsch"));
      return { el: wrap, value: () => (sel === null ? undefined : sel) };
    }
    case "short": {
      const inp = h("input", { type: "text", class: "answer-text", autocomplete: "off", autocapitalize: "off", spellcheck: "false",
        value: typeof prev === "string" ? prev : "", disabled: locked, placeholder: "Deine Antwort" });
      setTimeout(() => !locked && inp.focus(), 50);
      return { el: inp, value: () => (inp.value.trim() ? inp.value.trim() : undefined), missing: "Bitte schreib eine Antwort." };
    }
    case "cloze": {
      const parts = pl.q.split("___");
      const inputs = [];
      const line = h("p", { class: "cloze" });
      parts.forEach((txt, i) => {
        line.append(txt);
        if (i < parts.length - 1) {
          const inp = h("input", { type: "text", class: "gap", autocomplete: "off", autocapitalize: "off", spellcheck: "false",
            value: Array.isArray(prev) ? prev[i] || "" : "", disabled: locked });
          inputs.push(inp);
          line.append(inp);
        }
      });
      return { el: line, value: () => (inputs.every((x) => x.value.trim()) ? inputs.map((x) => x.value.trim()) : undefined),
        missing: "Bitte fülle alle Lücken aus." };
    }
    case "match": {
      const sels = pl.lefts.map((l, i) => h("select", { disabled: locked },
        h("option", { value: "" }, "bitte wählen"),
        pl.rights.map((r, j) => h("option", { value: j, selected: prev && String(prev[i]) === String(j) }, r))));
      const tbl = h("div", { class: "match" }, pl.lefts.map((l, i) => h("div", { class: "match-row" }, h("strong", {}, l), sels[i])));
      return { el: tbl, value: () => (sels.every((x) => x.value !== "") ? Object.fromEntries(sels.map((x, i) => [String(i), Number(x.value)])) : undefined),
        missing: "Bitte ordne alles zu." };
    }
    case "order": {
      let seq = Array.isArray(prev) ? prev.slice() : pl.items.map((_, i) => i);
      const list = h("ol", { class: "order-list" });
      const draw = () => {
        list.innerHTML = "";
        seq.forEach((idx, pos) => list.append(h("li", {}, h("span", {}, pl.items[idx]),
          h("span", { class: "order-btns" },
            h("button", { class: "btn sm soft", disabled: locked || pos === 0, "aria-label": "nach oben", onclick: () => { [seq[pos - 1], seq[pos]] = [seq[pos], seq[pos - 1]]; draw(); } }, "↑"),
            h("button", { class: "btn sm soft", disabled: locked || pos === seq.length - 1, "aria-label": "nach unten", onclick: () => { [seq[pos + 1], seq[pos]] = [seq[pos], seq[pos + 1]]; draw(); } }, "↓")))));
      };
      draw();
      return { el: h("div", {}, h("p", { class: "small muted" }, "Bring die Schritte mit den Pfeilen in die richtige Reihenfolge."), list), value: () => seq };
    }
    case "image": {
      let sel = typeof prev === "string" ? prev : null;
      const fig = svgFigure(pl.image, { pick: !locked, selected: sel, correct: t.solution_region ?? null, onPick: (r) => { sel = r; } });
      const help = pl.image.startsWith("karte_") ? "Tippe auf die richtige Stelle. Mit + und − vergrößerst du die Karte." : "Tippe auf die richtige Stelle.";
      return { el: h("div", {}, fig, h("p", { class: "small muted center" }, help)), value: () => (sel === null ? undefined : sel),
        missing: "Bitte tippe zuerst auf das Bild." };
    }
    case "free": {
      const ta = h("textarea", { rows: 5, class: "answer-free", disabled: locked, placeholder: "Schreib hier deine Antwort." });
      ta.value = typeof prev === "string" ? prev : "";
      return { el: ta, value: () => (ta.value.trim().length >= 3 ? ta.value.trim() : undefined), missing: "Bitte schreib eine Antwort." };
    }
    default:
      return { el: h("p", {}, "Unbekanntes Aufgabenformat."), value: () => undefined };
  }
}

// ---------------------------------------------------------------- Eltern: Aufgabenkatalog

const FORMAT = { mc: "Auswahl", multi: "Mehrfachauswahl", tf: "richtig/falsch", short: "Kurzantwort", cloze: "Lückentext",
  match: "Zuordnung", order: "Reihenfolge", image: "Bild antippen", free: "freie Antwort (Elternprüfung)" };

export async function pKatalog(root, subject) {
  let d = await api(`parent/katalog/${subject}`);
  draw();

  function draw() {
    root.innerHTML = "";
    root.append(h("div", { class: "card" },
      h("div", { class: "row" }, h("h2", { style: { margin: 0 } }, `${emoji(subject)} Aufgabenkatalog ${d.name}`), h("span", { class: "spacer" }),
        h("a", { class: "btn sm soft", href: "#/eltern/faecher" }, "← Fächer & Lernplan")),
      h("p", { class: "small muted" }, "Schalte die Themen ein, die schon im Unterricht dran waren. Nur Aufgaben aus eingeschalteten Themen werden gestellt. Einzelne Aufgaben kannst du sperren. Danach das Fach unter „Fächer & Lernplan“ einschalten und im Lernplan Aufgaben eintragen."),
      h("p", {}, h("strong", {}, `${d.available} Aufgaben freigegeben`), d.enabled ? " · Fach ist eingeschaltet" : " · Fach ist noch aus")));
    for (const t of d.topics) {
      const on = h("input", { type: "checkbox", checked: t.enabled, onchange: async (e) => {
        if (e.target.checked && t.sensitive && !confirm(`${t.name}\n\n${t.note}\n\nJetzt einschalten?`)) { e.target.checked = false; return; }
        try { d = await api(`parent/katalog/${subject}/topics/${t.id}`, { method: "PUT", body: { enabled: e.target.checked } }); draw(); }
        catch (err) { toast(err.message); e.target.checked = !e.target.checked; }
      } });
      const det = h("details", { class: "errtype" }, h("summary", {}, (() => { const g = t.tasks.filter((x) => x.gen).length; return `${t.tasks.length - g} Aufgaben` + (g ? ` + ${g} Zufallsaufgabe${g > 1 ? "n" : ""}` : "") + " ansehen"; })()),
        t.tasks.map((x) => taskRow(x)));
      root.append(h("div", { class: "card topic" + (t.enabled ? "" : " off") },
        h("div", { class: "row" }, h("label", { class: "row", style: { gap: "8px" } }, on, h("strong", {}, t.name)),
          t.sensitive ? h("span", { class: "badge warn" }, "sensibel") : null,
          t.paused ? h("span", { class: "badge warn", title: "Als „Hatten wir noch nicht“ gemeldet. Kommt erst wieder, wenn du es freigibst." }, "pausiert") : null,
          t.later ? h("span", { class: "badge", title: "Thema einer höheren Klasse. Es kommt erst dran, wenn die Klasse unter Einstellungen passt." }, `ab Klasse ${String(t.grade).split("/")[0]}`) : null,
          t.paused ? h("button", { class: "btn sm soft", onclick: async () => {
            try { await api(`parent/katalog/${subject}/topics/${t.id}/reactivate`, { method: "POST" }); d = await api(`parent/katalog/${subject}`); toast(`${t.name} ist wieder aktiv`); draw(); } catch (err) { toast(err.message); }
          } }, "Wieder freigeben") : null,
          h("span", { class: "spacer" }),
          h("span", { class: "small muted" }, t.answered ? `${t.answered} beantwortet, ${Math.round(100 * t.first_correct / t.answered)} % gleich richtig` : `Klasse ${t.grade}`)),
        t.note ? h("p", { class: "small muted" }, t.note) : null, det));
    }
  }

  function taskRow(x) {
    const lock = h("input", { type: "checkbox", checked: x.locked, onchange: async (e) => {
      try { d = await api(`parent/katalog/task/${x.id}`, { method: "PUT", body: { locked: e.target.checked } }); toast(e.target.checked ? "Aufgabe gesperrt" : "Aufgabe freigegeben"); }
      catch (err) { toast(err.message); e.target.checked = !e.target.checked; }
    } });
    return h("div", { class: "kat-task" + (x.locked ? " off" : "") },
      h("div", { class: "row small muted" }, h("span", {}, FORMAT[x.format] || x.format),
        x.gen ? h("span", { class: "badge ok", title: "Jedes Mal andere Zahlen bzw. Wörter. Unten steht ein Beispiel." }, "Zufallsaufgabe: " + x.gen.title) : null,
        h("span", { class: "spacer" }), h("label", {}, lock, " sperren")),
      x.text ? h("div", { class: "lesetext small" }, x.text) : null,
      h("div", {}, x.gen ? "Beispiel: " + x.q : x.q),
      x.options ? h("div", { class: "small muted" }, "Auswahl: ", x.options.join(" · ")) : null,
      h("div", { class: "small" }, h("strong", {}, x.format === "free" ? "Musterlösung: " : "Lösung: "), x.solution),
      x.image ? imageDetails(x) : null,
      x.hint ? h("div", { class: "small muted" }, "Tipp: ", x.hint) : null,
      x.explain ? h("div", { class: "small muted" }, "Erklärung: ", x.explain) : null);
  }
}

function imageDetails(x) {
  const det = h("details", { class: "kat-image" }, h("summary", { class: "small" }, x.region ? "Bild mit Lösung ansehen" : "Bild ansehen"));
  det.addEventListener("toggle", () => {
    if (det.open && det.children.length === 1) det.append(svgFigure(x.image, { correct: x.region || null }));
  });
  return det;
}

// ---------------------------------------------------------------- Eltern: Elternprüfung

export async function pReviews(root) {
  const d = await api("parent/reviews");
  draw(d.pending);

  function draw(list) {
    root.innerHTML = "";
    const card = h("div", { class: "card" }, h("h2", {}, "Elternprüfung"),
      h("p", { class: "small muted" }, "Freie Antworten bewertest du selbst. Der Stern für den Tag kommt erst, wenn alle Antworten der Serie bewertet sind."));
    if (!list.length) card.append(h("p", {}, "Keine offenen Antworten."));
    root.append(card);
    for (const r of list) {
      const note = h("input", { type: "text", placeholder: "Hinweis für das Kind (optional)", style: { flex: 1 } });
      const send = async (ok) => {
        try { const nd = await api(`parent/reviews/${r.id}`, { method: "POST", body: { ok, note: note.value } }); toast("Bewertet"); draw(nd.pending); }
        catch (err) { toast(err.message); }
      };
      root.append(h("div", { class: "card" },
        h("div", { class: "small muted" }, `${emoji(r.subject)} ${r.subject_name} · ${fmtDate(r.day, true)}`),
        h("p", {}, h("strong", {}, r.q)),
        h("blockquote", { class: "answer-quote" }, r.answer),
        h("p", { class: "small" }, h("strong", {}, "Musterlösung: "), r.model),
        r.criteria.length ? h("ul", { class: "small muted" }, r.criteria.map((c) => h("li", {}, c))) : null,
        h("div", { class: "row" }, note,
          h("button", { class: "btn sm ok", onclick: () => send(true) }, "Richtig"),
          h("button", { class: "btn sm soft", onclick: () => send(false) }, "Noch nicht richtig"))));
    }
  }
}
