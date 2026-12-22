// Planen → Kalender (0.1.52): Monatsansicht, ein Tipp auf den Tag öffnet lernfrei, Umfang und Themen.
// Ersetzt den früheren Mathe-Wochenplan; dessen Adresse #/eltern/wochenplan führt weiter hierher.

import { KIND, WD, addDays, api, fmtDate, h, localToday, longDate, mondayOf, toast } from "./core.js";
import { btn, field, lehrstoffCard, needsTable } from "./parent.js";

const MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];
const SIZES = [10, 15, 20, 25, 30];
/** Inhalt ersetzen; anders als replaceChildren dürfen Listen und null dabei sein. */
const fill = (el, ...kids) => el.replaceChildren(...h("div", {}, ...kids).childNodes);
const isoWeekday = (iso) => (new Date(`${iso}T12:00:00`).getDay() + 6) % 7;
const shiftMonth = (first, n) => { const d = new Date(`${first}T12:00:00`); d.setMonth(d.getMonth() + n); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-01`; };

export async function pCalendar(root, startDay) {
  const today = localToday();
  const valid = /^\d{4}-\d{2}-\d{2}$/.test(startDay || "");
  let sel = valid ? startDay : today;
  let month = `${sel.slice(0, 7)}-01`;
  const [cfg, lw, lehrstoff] = await Promise.all([api("parent/config"), api("parent/lernwelt"), api("parent/lehrstoff")]);
  const active = cfg.catalog.filter((t) => !t.archived && t.supported && cfg.config.topics[t.id]?.status === "active");
  const topicName = Object.fromEntries(cfg.catalog.map((t) => [t.id, t.name]));
  const subName = Object.fromEntries(cfg.catalog.flatMap((t) => t.subtopics.map((s) => [s.id, s.name])));
  let data = null;                 // Tage, Pläne, freie Tage und Ergebnisse des sichtbaren Monats
  const previews = {};             // Vorschau je Woche, erst beim Antippen geladen

  const grid = h("div", { class: "card cal-card" });
  const panel = h("div", { class: "card cal-panel", "aria-live": "polite" });
  root.append(h("div", { class: "cal-layout" }, grid, panel));

  const load = async () => {
    const start = mondayOf(month), end = addDays(mondayOf(addDays(shiftMonth(month, 1), -1)), 6);
    const [p, done] = await Promise.all([api(`parent/plans?start=${start}&end=${end}`), api(`parent/days?start=${start}&end=${end}`)]);
    data = { start, end, days: p.days, plans: p.plans, free: Object.fromEntries(p.free.map((f) => [f.day, f])),
      done: Object.fromEntries(done.filter((x) => x.kind === "daily" || x.kind === "friday").map((x) => [x.day, x])) };
  };
  const refresh = async () => { for (const k of Object.keys(previews)) delete previews[k]; await load(); drawGrid(); await drawPanel(); };

  /** Kurzer Stand eines Tages: Klasse, Zeichen und Wort (auch für Vorlesehilfen). */
  function state(d) {
    if (d.weekday > 4) return ["we", "", "Wochenende, lernfrei"];
    const s = data.done[d.day];
    if (d.kind === null) return ["free", "☀", data.free[d.day]?.reason || "lernfrei"];
    if (s) {
      if (s.status === "open") return ["open", "…", "in Arbeit"];
      return s.result?.success ? ["star", "★", "Stern"] : ["done", "✓", "bearbeitet, kein Stern"];
    }
    if (d.day < today) return ["miss", "", "nicht geübt"];
    return d.weekday === 4 ? ["test", "", "Kontrolle"] : ["plan", "", "Training"];
  }

  function drawGrid() {
    const m = Number(month.slice(5, 7)) - 1;
    const move = (n) => async () => { month = shiftMonth(month, n); await load(); drawGrid(); };
    grid.replaceChildren(
      h("div", { class: "cal-head" },
        h("button", { class: "btn ghost sm", type: "button", "aria-label": "Voriger Monat", onclick: move(-1) }, "←"),
        h("h2", {}, `${MONTHS[m]} ${month.slice(0, 4)}`),
        h("button", { class: "btn ghost sm", type: "button", "aria-label": "Nächster Monat", onclick: move(1) }, "→")),
      h("div", { class: "cal-grid" }, WD.map((w) => h("span", { class: "cal-wd", "aria-hidden": "true" }, w)),
        data.days.map((d) => {
          const [cls, mark, word] = state(d);
          const own = data.plans[d.day] && d.kind !== null;
          const out = d.day.slice(0, 7) !== month.slice(0, 7);
          return h("button", { type: "button", class: `cal-day ${cls}${d.day === today ? " today" : ""}${d.day === sel ? " on" : ""}${out ? " out" : ""}`,
            "aria-pressed": d.day === sel ? "true" : "false", "aria-label": `${longDate(d.day)}: ${word}${own ? ", eigener Plan" : ""}`,
            onclick: () => pick(d.day) },
            h("span", { class: "cal-n" }, String(Number(d.day.slice(8)))),
            h("span", { class: "cal-mark" }, mark),
            h("span", { class: "cal-word" }, cls === "we" || cls === "miss" || cls === "star" || cls === "done" ? "" : word),
            own ? h("span", { class: "cal-own", "aria-hidden": "true" }) : null);
        })),
      h("div", { class: "cal-legend small muted" }, h("span", {}, "★ Stern"), h("span", {}, "✓ ohne Stern"), h("span", {}, "☀ lernfrei"),
        h("span", {}, h("i", { class: "cal-own" }), " eigener Plan")));
  }

  async function pick(day) {
    sel = day;
    if (day < data.start || day > data.end) { month = `${day.slice(0, 7)}-01`; await load(); }
    drawGrid();
    await drawPanel();
    if (window.matchMedia("(max-width: 899px)").matches) panel.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  const listTopics = (topics, subs) => [
    h("div", {}, Object.entries(topics || {}).filter(([, n]) => n).map(([k, n]) => `${topicName[k] || k} ${n}`).join(" · ")),
    h("details", { class: "eb-help" }, h("summary", {}, "Unterthemen"), Object.entries(subs || {}).map(([tid, x]) => {
      const row = Object.entries(x).filter(([, n]) => n);
      return row.length ? h("div", { class: "small muted" }, h("strong", {}, `${topicName[tid] || tid}: `), row.map(([sid, n]) => `${subName[sid] || sid} ${n}`).join(", ")) : null;
    }))];

  /** Lernfrei eintragen (auch mehrere Tage am Stück) oder aufheben. */
  function freeBox(d, started) {
    const free = data.free[d.day];
    if (free && free.source !== "manual") return h("p", { class: "small muted" }, "Kommt aus Home Assistant (Ferien- oder Arbeitstag-Sensor).");
    if (free) {
      return h("div", { class: "actions" }, btn("Wieder zum Lerntag machen", async () => {
        await api(`parent/free/${d.day}`, { method: "PUT", body: { free: false } });
        setTimeout(refresh, 700); return `${fmtDate(d.day)} ist wieder ein Lerntag`;
      }, { kind: "soft", done: "Lerntag" }));
    }
    const reason = h("input", { type: "text", placeholder: "z. B. krank, Ausflug", maxlength: 60 });
    const until = h("input", { type: "date", value: d.day, min: d.day, max: addDays(d.day, 60) });
    return h("details", { class: "cal-sec" }, h("summary", {}, started ? "Trotzdem lernfrei machen" : "Lernfrei machen"),
      started ? h("p", { class: "small muted" }, "Das angefangene Training wird dann nicht weitergeführt und zählt nicht als ausgefallen.") : null,
      h("div", { class: "eb-grid2" }, field("Grund", reason), field("Bis einschließlich", until)),
      h("div", { class: "actions" }, btn("Lernfrei eintragen", async () => {
        const end = until.value || d.day;
        if (end < d.day || end > addDays(d.day, 60)) { toast("Das Ende muss nach dem Anfang liegen, höchstens 60 Tage."); return false; }
        let n = 0;
        for (let x = d.day; x <= end; x = addDays(x, 1)) {
          if (isoWeekday(x) > 4) continue;
          await api(`parent/free/${x}`, { method: "PUT", body: { free: true, reason: reason.value.trim() || "lernfrei" } });
          n += 1;
        }
        setTimeout(refresh, 700); return n === 1 ? "Der Tag ist lernfrei" : `${n} Tage sind lernfrei`;
      }, { done: "Eingetragen" })));
  }

  /** Umfang und Themen für einen Tag Mo–Do. */
  function planBox(d) {
    const plan = data.plans[d.day];
    const weights = { ...(plan?.weights || {}) }, counts = { ...(plan?.counts || {}) };
    const chosen = () => active.filter((t) => Number(weights[t.id]) > 0 || Number(counts[t.id]) > 0);
    const size = h("select", {}, h("option", { value: "" }, "automatisch nach Lernstand"),
      [...new Set([...SIZES, ...(plan?.total ? [plan.total] : [])])].sort((a, b) => a - b).map((n) => h("option", { value: n, selected: plan?.total === n }, `${n} Aufgaben`)));
    const detail = h("div", {}), hint = h("p", { class: "small muted" });
    const drawDetail = () => {
      const on = chosen();
      hint.textContent = on.length ? "Nur diese Themen kommen an dem Tag dran." : "Nichts gewählt: Lernorbit mischt nach Lernstand.";
      detail.replaceChildren(on.length ? h("details", { class: "eb-help", open: Object.values(counts).some(Number) }, h("summary", {}, "Anteile genauer festlegen"),
        h("p", { class: "small muted" }, "Gewicht = Anteil im Vergleich zu den anderen. Eine feste Anzahl geht vor."),
        on.map((t) => h("div", { class: "eb-planrow" }, h("strong", {}, t.name),
          h("label", { class: "inline small" }, "Gewicht ", h("input", { type: "number", min: 0, step: 5, value: weights[t.id] ?? 0, onchange: (e) => { weights[t.id] = Number(e.target.value) || 0; } })),
          h("label", { class: "inline small" }, "oder fest ", h("input", { type: "number", min: 0, max: 40, value: counts[t.id] ?? "", placeholder: "–", onchange: (e) => { counts[t.id] = Number(e.target.value) || 0; } }))))) : "");
    };
    drawDetail();
    // Tage dieser Woche, die der Plan mit überschreiben darf: kommende Lerntage Mo–Do ohne begonnenes Training
    const others = data.days.filter((x) => x.weekday < 4 && x.day > d.day && x.day <= addDays(mondayOf(d.day), 3) && x.kind && !data.done[x.day]);
    const week = h("input", { type: "checkbox" });
    const save = async () => {
      const w = Object.fromEntries(Object.entries(weights).filter(([, v]) => Number(v) > 0));
      const c = Object.fromEntries(Object.entries(counts).filter(([, v]) => Number(v) > 0));
      const total = size.value ? Number(size.value) : null;
      const body = Object.keys(w).length || Object.keys(c).length || total ? { weights: w, counts: c, total } : null;
      const days = [d.day, ...(week.checked ? others.map((x) => x.day) : [])];
      for (const x of days) await api(`parent/plans/${x}`, { method: "PUT", body: { plan: body } });
      setTimeout(refresh, 900);
      return !body ? "Automatik gilt" : days.length > 1 ? `Plan für ${days.length} Tage gespeichert` : "Plan gespeichert";
    };
    return h("details", { class: "cal-sec", open: !!plan }, h("summary", {}, "Umfang und Themen ändern"),
      field("Umfang", size),
      h("div", { class: "eb-label" }, "Themen"), hint,
      h("div", { class: "eb-checks" }, active.map((t) => h("label", { class: "eb-checkchip" },
        h("input", { type: "checkbox", checked: Number(weights[t.id]) > 0 || Number(counts[t.id]) > 0, onchange: (e) => {
          if (e.target.checked) weights[t.id] = 50; else { delete weights[t.id]; delete counts[t.id]; }
          drawDetail();
        } }), t.name))),
      detail,
      others.length ? h("label", { class: "eb-check small" }, week, h("span", {}, `Auch für ${others.map((x) => WD[x.weekday]).join(", ")} übernehmen`)) : null,
      h("div", { class: "actions" }, btn("Speichern", save),
        plan ? btn("Zurück zur Automatik", async () => {
          await api(`parent/plans/${d.day}`, { method: "PUT", body: { plan: null } }); setTimeout(refresh, 900); return "Automatik gilt wieder";
        }, { kind: "ghost", done: "Entfernt" }) : null));
  }

  /** Freiwillige Fächer an diesem Wochentag laut Lernplan (auch vorgemerkte Pläne). */
  function extraLine(d) {
    const names = lw.subjects.filter((s) => s.enabled && !s.fixed).filter((s) => {
      const next = lw.pending.filter((x) => x.subject === s.id && x.valid_from <= d.day).sort((a, b) => (a.valid_from < b.valid_from ? -1 : 1)).pop();
      return (next ? next.plan : s.plan)[d.weekday]?.count;
    }).map((s) => s.name);
    return h("p", { class: "small" }, h("strong", {}, "Freiwillige Fächer: "), names.length ? names.join(", ") : "keine", " · ", h("a", { href: "#/eltern/faecher" }, "ändern"));
  }

  async function drawPanel() {
    const day = sel;
    const d = data.days.find((x) => x.day === day);
    if (!d) return;
    const s = data.done[day], free = data.free[day];
    const head = h("h2", {}, longDate(day).replace(/\.\d{4}$/, "."));
    if (d.weekday > 4) {
      fill(panel, head, h("p", {}, "Wochenende: immer lernfrei, keine neuen Aufgaben."));
      return;
    }
    if (d.kind === null) {
      fill(panel, head, h("p", {}, h("span", { class: "badge warn" }, "lernfrei"), ` ${free?.reason || d.label || ""}`), freeBox(d, false));
      return;
    }
    if (s) {
      const r = s.result || {};
      fill(panel, head, h("div", { class: "row" }, h("span", { class: "badge brand" }, KIND[s.kind]),
        s.status === "open" ? h("span", { class: "badge" }, `${s.done} von ${s.total} bearbeitet`)
          : h("span", { class: "badge " + (r.success ? "ok" : "warn") }, r.success ? "Stern" : "kein Stern")),
        s.status === "open" ? null : h("p", {}, `${s.first_correct} von ${s.total} gleich richtig, am Ende ${s.final_correct}.`),
        h("div", { class: "small" }, listTopics(s.plan?.topics, s.plan?.subtopics)),
        h("div", { class: "actions" }, h("a", { class: "btn sm soft", href: `#/eltern/serie/${s.id}` }, "Alle Aufgaben ansehen")),
        s.status === "open" ? freeBox(d, true) : null);
      return;
    }
    if (day < today) { fill(panel, head, h("p", { class: "muted" }, "An diesem Tag wurde nicht geübt."), freeBox(d, false)); return; }
    const pre = h("div", { class: "plan-preview" }, h("span", { class: "muted" }, "Lade Vorschau …"));
    fill(panel, head, pre, extraLine(d), d.weekday === 4
      ? h("p", { class: "small" }, "Welche Themen in die Kontrolle kommen, stellst du unter ", h("a", { href: "#/eltern/themen" }, "Mathe-Themen"), " ein.")
      : planBox(d), freeBox(d, false));
    const mon = mondayOf(day);
    try {
      const w = previews[mon] ||= await api(`parent/plans/preview?start=${mon}`);
      if (sel !== day || !panel.contains(pre)) return;
      const p = w.days.find((x) => x.day === day);
      if (!p || !p.topics) { fill(pre, h("span", { class: "err" }, p?.error || "Keine Vorschau möglich.")); return; }
      fill(pre, h("strong", {}, d.weekday === 4 ? `Lernzielkontrolle mit ${p.total} Aufgaben` : `Mathe: ${p.total} Aufgaben`),
        h("span", { class: "small muted" }, data.plans[day] ? " nach deinem Plan" : " voraussichtlich"),
        listTopics(p.topics, p.subtopics),
        h("details", { class: "eb-help" }, h("summary", {}, "Warum so?"), h("ul", { class: "small" }, p.explain.map((x) => h("li", {}, x)))));
    } catch (err) { fill(pre, h("span", { class: "err" }, err.message)); }
  }

  await load();
  drawGrid();
  await drawPanel();

  root.append(lehrstoffCard({ ...lehrstoff, auto: cfg.lehrstoff_auto }));
  const needs = h("details", { class: "card", ontoggle: async (e) => {
    if (!e.target.open || e.target !== needs || needs.dataset.loaded) return;
    needs.dataset.loaded = "1";
    const mon = mondayOf(today);
    try { const w = previews[mon] ||= await api(`parent/plans/preview?start=${mon}`); const t = needsTable(w.needs); if (t.tagName === "DETAILS") t.open = true; needs.append(t); }
    catch (err) { needs.append(h("p", { class: "err" }, err.message)); }
  } }, h("summary", {}, h("strong", {}, "Wo besteht Übungsbedarf?"), h("span", { class: "small muted" }, " Grundlage für den automatischen Plan")));
  root.append(needs);
}
