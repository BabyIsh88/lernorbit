// Lernorbit-Rahmen: Startseite mit Tagesplan und Fachkacheln, Meine Sterne je Fach,
// Fächer und Lernplan im Elternbereich. Die Regeln prüft der Server.
import { icon } from "./icons.js";
import { carryCard, extrasCard, ferienCard } from "./child.js";

import { api, comma, eltern, fmtDate, goalsCard, h, names, starRow, toast } from "./core.js";
import { DAY_MARK, badgesCard, newBadgesPopup, reviewCard } from "./visual.js";

export const SUBJECT_EMOJI = { mathe: "🧮", deutsch: "📖", geografie: "🌍", chemie: "⚗️", physik: "⚡", biologie: "🌿",
  englisch: "🇬🇧", spanisch: "🇪🇸", geschichte: "🏰", ethik: "⚖️", musik: "🎵", mbi: "💻",
  franzoesisch: "🇫🇷", latein: "🏛️", russisch: "🇷🇺", italienisch: "🇮🇹", sozialkunde: "🗳️", wirtschaft_recht: "💼",
  informatik: "⌨️", mnt: "🔬" };
const emoji = (id) => SUBJECT_EMOJI[id] || "📚";
const openSubjects = new Set(); // aufgeklappte Fächer bleiben nach dem Speichern offen
let showRest = false;
let planView = "jetzt"; // Lernplan-Tabelle: "jetzt" oder "naechste" (vorgemerkter Plan)

const STATUS = {
  offen: ["noch offen", "warn"], in_arbeit: ["angefangen", "warn"], einstufung: ["Einstufung", "warn"],
  geschafft: ["geschafft", "ok"], bearbeitet: ["bearbeitet", "ok"], frei: ["frei", ""],
  nicht_dran: ["heute nicht dran", ""], bald: ["kommt bald", ""], aus: ["aus", ""], pruefung: ["wird geprüft", "review"],
};

function statusBadge(st) {
  const [label, cls] = STATUS[st] || [st, ""];
  return h("span", { class: "badge " + cls }, label);
}

function greeting() {
  const hr = new Date().getHours();
  return hr < 5 ? "Hallo" : hr < 11 ? "Guten Morgen" : hr < 17 ? "Hallo" : hr < 22 ? "Guten Abend" : "Hallo";
}

// Glückwunsch für jedes Fach, in dem eine Belohnung bereitliegt
export function rewardBanners(subjects) {
  return subjects.filter((s) => (s.open_rewards || []).length).map((s) => {
    const approved = s.open_rewards.filter((r) => r.status === "approved");
    const waiting = s.open_rewards.filter((r) => r.status === "earned");
    return h("div", { class: "banner reward" },
      `${emoji(s.subject)} Super gemacht${comma(names.me)}! 5 Sterne in ${s.subject_name}: Du hast dir einen ${names.reward} verdient!`,
      approved.length
        ? h("div", { class: "small" }, `Dein ${names.reward}: ` + approved.map((r) => fmtDate(r.reward_day, true)).join(", "))
        : null,
      waiting.map((r) => wishBox(r)));
  });
}

// 0.1.36: Das Kind wünscht sich einen Samstag oder Sonntag; festlegen und einlösen bleibt bei den Eltern
export function wishBox(r) {
  const box = h("div", { class: "wish" });
  const draw = (wish, open) => {
    box.replaceChildren();
    if (wish && !open) {
      box.append(h("div", { class: "small" }, `Dein Wunsch: ${fmtDate(wish)} · ${eltern("nom", true)} entscheiden.`),
        h("button", { class: "btn ghost sm wish-change", type: "button", onclick: () => draw(wish, true) }, "Anderen Tag wünschen"));
      return;
    }
    box.append(h("div", { class: "small" }, `Welcher Tag wäre dir am liebsten? ${eltern("nom", true)} entscheiden dann.`),
      h("div", { class: "wish-days" }, (r.wish_options || []).map((day) => h("button", {
        class: "btn sm wish-day" + (day === wish ? " on" : ""), type: "button",
        onclick: async (e) => {
          e.currentTarget.disabled = true;
          try {
            await api(`child/rewards/${r.id}/wish`, { method: "POST", body: { day } });
            r.wish_day = day; toast(`Gewünscht: ${fmtDate(day)}`); draw(day, false);
          } catch (err) { toast(err.message); e.currentTarget.disabled = false; }
        } }, fmtDate(day)))));
  };
  draw(r.wish_day, false);
  return box;
}

// 0.1.36: Wochenstreifen Mo–Fr in der Begrüßung, dazu wie weit es noch bis zur Belohnung ist
function weekStrip(w) {
  const left = w.reward_ready ? `${names.reward} verdient! 🎉`
    : `Noch ${w.missing} ${w.missing === 1 ? "Stern" : "Sterne"} bis zum ${names.reward}`;
  return h("div", { class: "week-strip" },
    h("div", { class: "ws-days" }, w.days.map((d) => {
      const [mark, word] = d.today && d.status === "offen" ? ["●", "heute"] : DAY_MARK[d.status] || ["·", d.status];
      return h("div", { class: `ws-day ${d.status}${d.today ? " today" : ""}`, title: word },
        h("span", { class: "ws-mark", "aria-hidden": "true" }, mark), h("span", { class: "ws-label" }, d.today ? "heute" : d.label),
        h("span", { class: "sr-only" }, `${d.label}: ${word}`));
    })),
    h("div", { class: "ws-goal" }, w.reward_ready ? null : starRow(w.progress, w.goal, true), h("span", {}, left)));
}

// ---------------------------------------------------------------- Kind: Startseite

export async function viewLernwelt(root) {
  const d = await api("child/lernwelt");
  const p = d.plan;
  const stars = Object.fromEntries(d.subjects.map((s) => [s.subject, s]));
  for (const b of rewardBanners(d.subjects)) root.append(b);
  newBadgesPopup(d.badges_unseen, true);

  // 0.1.29: Oben steht nur Mathe (Pflicht) mit einem großen Knopf, die freiwilligen Fächer darunter klein.
  const isDone = (i) => ["geschafft", "bearbeitet", "pruefung"].includes(i.status);
  const math = p.planned.find((i) => i.subject === "mathe");
  const extras = p.planned.filter((i) => i.subject !== "mathe");
  let line;
  if (p.free) line = p.free_reason === "weekend" ? "Erhol dich gut. Deine Sterne bleiben dir erhalten." : `Heute ist lernfrei: ${p.free_label}.`;
  else if (p.done) line = `${p.weekday}: Alles für heute geschafft. Super!`;
  else if (math && isDone(math)) line = extras.some((i) => !isDone(i))
    ? `${p.weekday}: Mathe ist geschafft! Wenn du magst, sammelst du unten noch Extra-Sterne.`
    : `${p.weekday}: Mathe ist geschafft. Super!`;
  else line = `${p.weekday}: Heute ist Mathe dran.`;
  root.append(h("div", { class: "hero" }, h("h2", {}, p.free && p.free_reason === "weekend"
    ? `Schönes Wochenende${comma(names.me)}! Du hast heute lernfrei!` : `${greeting()}${comma(names.me)}!`), h("p", {}, line),
    d.woche ? weekStrip(d.woche) : null));

  if (d.mathe.carry) root.append(carryCard(d.mathe.carry));
  if (p.free && d.ferien) { const fc = ferienCard(d.ferien); if (fc) root.append(fc); }   // 0.1.37: Ferien-Fitness
  if (math) root.append(mathCard(math));
  if (extras.length) {
    const card = h("div", { class: "card extra-card" }, h("h3", {}, "⭐ Extra-Sterne sammeln"),
      h("p", { class: "small muted" }, "Freiwillig. Für jedes Fach, das du schaffst, gibt es einen Extra-Stern."));
    for (const i of extras) {
      card.append(h("div", { class: "row plan-row" + (isDone(i) ? " is-done" : "") },
        h("span", { class: "subject-dot", style: { background: i.color } }),
        h("strong", {}, `${emoji(i.subject)} ${i.name}`),
        h("span", { class: "muted small" }, `${i.count} Aufgaben`),
        h("span", { class: "spacer" }), statusBadge(i.status),
        h("a", { class: "btn sm soft", href: `#/fach/${i.subject}` },
          isDone(i) ? "Ansehen" : i.status === "in_arbeit" ? "Weitermachen" : "Starten")));
    }
    root.append(card);
  }

  extrasCard(root, d.mathe);

  // 0.1.52: nur eingeschaltete Fächer. Mathe steht schon groß oben, die Sterne dazu im Wochenstreifen.
  const tiles = h("div", { class: "subject-tiles" });
  for (const i of p.items.filter((x) => x.enabled && !(x.subject === "mathe" && math && d.woche))) {
    const s = stars[i.subject] || { progress: 0, goal: 5, text: "" };
    const inner = [
      h("div", { class: "tile-head" }, h("span", { class: "tile-ico", "aria-hidden": "true", html: icon(i.subject) }), h("strong", {}, i.name)),
      starRow(s.progress, s.goal, true),
      h("div", { class: "small muted" }, s.text),
      h("div", { class: "tile-foot" }, i.count && !p.free
        ? [statusBadge(i.status), i.required ? h("span", { class: "badge review" }, "Pflicht") : null]
        : statusBadge(i.status)),
    ];
    tiles.append(h("a", { class: "subject-tile", style: `border-top-color:${i.color};--c:${i.color}`,
      href: i.subject === "mathe" ? "#/sterne" : `#/fach/${i.subject}` }, inner));
  }
  if (d.rueckblick) root.append(reviewCard(d.rueckblick));   // 0.1.35: ab Freitag nach der Kontrolle
  if (tiles.childElementCount) root.append(h("h2", { class: "section-title" }, "Meine Fächer"), tiles);
  if (d.goals && d.goals.total) root.append(goalsCard(d.goals, "Meine Wochenziele"));
}

// Große Mathe-Karte: was heute dran ist, wie lange es etwa dauert, ein Knopf direkt in die Aufgaben.
function mathCard(i) {
  const done = ["geschafft", "bearbeitet", "pruefung"].includes(i.status);
  const started = i.status === "in_arbeit" && i.total;
  const total = i.total || i.count;
  let sub;
  if (i.status === "einstufung") sub = "Kurzer Einstufungstest mit 12 Aufgaben, ohne Note.";
  else if (done) sub = i.status === "geschafft" ? "Geschafft! Dein Stern für heute ist da. ⭐" : "Fertig gerechnet. Mit der Nachbearbeitung im Ergebnis kannst du den Stern vielleicht noch holen.";
  else if (started) sub = `${i.done} von ${i.total} Aufgaben geschafft. Weiter so!`;
  else sub = [`${total} Aufgaben`, i.minutes ? `etwa ${i.minutes} Minuten` : null,
    `Stern ab ${Math.ceil(total * 0.8)} richtigen`].filter(Boolean).join(" · ");
  const go = async (e) => {
    if (i.session_id) { location.hash = `#/lernen/${i.session_id}`; return; }
    e.currentTarget.disabled = true;
    try { const v = await api("child/start", { method: "POST" }); location.hash = `#/lernen/${v.id}`; }
    catch (err) { toast(err.message); e.currentTarget.disabled = false; }
  };
  const label = done ? "Ergebnis ansehen" : started ? "Weitermachen" : i.status === "einstufung" ? "Einstufung starten" : "Los geht's";
  return h("div", { class: "card math-cta" + (done ? " is-done" : ""), style: `--c:${i.color}` },
    h("div", { class: "math-cta-head" },
      h("span", { class: "math-cta-ico", "aria-hidden": "true", html: icon(done ? "fertig" : "mathe") }),
      h("div", {}, h("div", { class: "small muted" }, `Mathe · ${i.label || "heute"}`), h("h2", {}, done ? "Mathe ist geschafft" : "Mathe für heute"))),
    h("p", { class: "math-cta-sub" }, sub),
    started ? h("div", { class: "progress", role: "progressbar", "aria-valuemin": 0, "aria-valuemax": i.total, "aria-valuenow": i.done },
      Array.from({ length: i.total }, (_, k) => h("span", { class: k < i.done ? "ok" : "" }))) : null,
    h("button", { class: "btn big math-cta-btn" + (done ? " soft" : ""), onclick: go }, label, done ? null : h("span", { class: "ico", "aria-hidden": "true" }, "→")));
}

// ---------------------------------------------------------------- Kind: Meine Sterne

const REASON = { daily: "Lerntag", friday: "Lernzielkontrolle", redeem: "Eingelöst", correction: "Korrektur" };

export async function viewStarsAll(root) {
  const d = await api("child/stars/all");
  for (const b of rewardBanners(d.subjects)) root.append(b);
  root.append(h("div", { class: "card" }, h("h2", {}, "Meine Sterne"),
    h("p", { class: "muted" }, `Jedes Fach hat sein eigenes Sternenkonto. Pro Fach gibt es höchstens einen Stern am Tag. Bei 5 Sternen im selben Fach bekommst du einen ${names.reward}.`)));
  // 0.1.52: ausgeschaltete Fächer nur, wenn dort schon Sterne oder Belohnungen liegen
  for (const s of d.subjects.filter((x) => x.enabled || x.balance || (x.open_rewards || []).length || x.redeemed.length)) {
    const card = h("div", { class: "card subject-stars" + (s.enabled ? "" : " off"), style: `border-left-color:${s.color};--c:${s.color}` },
      h("div", { class: "row" }, h("span", { class: "tile-ico", "aria-hidden": "true", html: icon(s.subject) }), h("h3", { style: { margin: 0 } }, s.subject_name),
        h("span", { class: "spacer" }), h("span", { class: "muted small" }, `${s.balance} Stern${s.balance === 1 ? "" : "e"}${s.enabled ? "" : " · zurzeit aus"}`)),
      starRow(s.progress, s.goal, true),
      h("div", {}, s.text));
    const open = s.open_rewards || [];
    for (const r of open) {
      card.append(h("div", { class: "row small" }, "🎮 ",
        r.status === "approved" ? `${names.reward} am ${fmtDate(r.reward_day, true)}` : `Verdient! Wartet auf ${eltern("akk")}.`,
        h("span", { class: "badge " + (r.status === "approved" ? "ok" : "warn") }, r.status === "approved" ? "geplant" : "verdient")));
    }
    if (s.redeemed.length) card.append(h("div", { class: "small muted" }, `Schon eingelöst: ${s.redeemed.length}`));
    if (s.history && s.history.length) {
      card.append(h("details", { class: "errtype" }, h("summary", {}, "Verlauf"),
        h("table", {}, h("tbody", {}, s.history.map((x) => h("tr", {},
          h("td", { class: "nowrap" }, fmtDate(x.day, true)), h("td", {}, x.delta > 0 ? `+${x.delta}` : String(x.delta)),
          h("td", {}, REASON[x.reason] || x.reason)))))));
    }
    root.append(card);
  }
  try {
    const b = await api("child/badges");
    root.append(badgesCard(b));
    if (b.badges.some((x) => x.earned && !x.seen)) api("child/badges/seen", { method: "POST" }).catch(() => {});
  } catch { /* Abzeichen sind nur Zugabe */ }
}

// ---------------------------------------------------------------- Eltern: Heute je Fach

export function todayCard(p) {
  const card = h("div", { class: "card" }, h("h2", {}, `Heute je Fach (${p.weekday})`));
  if (p.free) card.append(h("p", { class: "muted" }, `Lernfrei: ${p.free_label}.`));
  // 0.1.48 (Fabi): nur Fächer, die heute drankommen (ausgeschaltete und „heute nicht dran“ ausblenden)
  const items = p.items.filter((i) => i.enabled && i.count && !["nicht_dran", "aus", "bald", "frei"].includes(i.status));
  if (!items.length && !p.free) card.append(h("p", { class: "muted" }, "Heute kommt kein Fach dran."));
  if (items.length) card.append(h("table", {}, h("tbody", {}, items.map((i) => h("tr", {},
    h("td", {}, h("span", { class: "subject-dot", style: { background: i.color } }), ` ${i.name}`),
    h("td", {}, i.enabled && i.count ? `${i.count} Aufgaben${i.required ? ", Pflicht" : ", freiwillig"}` : "–"),
    h("td", {}, statusBadge(i.status)))))));
  return card;
}

// ---------------------------------------------------------------- Eltern: Fächer und Lernplan

export async function pSubjects(root) {
  const d = await api("parent/lernwelt");
  render(d);

  function render(v) {
    root.innerHTML = "";
    if (v.reviews) {
      root.append(h("div", { class: "banner info" }, `${v.reviews} freie Antwort${v.reviews === 1 ? "" : "en"} warten auf deine Bewertung. `,
        h("a", { class: "btn sm", href: "#/eltern/pruefen" }, "Jetzt prüfen")));
    }
    const kb = h("div", { class: "card" });
    root.append(kb);
    klassenbuchCard(kb);

    // Fächer (0.1.52: eine Zeile je Fach mit Schalter, Einzelheiten erst beim Antippen)
    const change = async (id, body, msg) => {
      try { const nv = await api(`parent/subjects/${id}`, { method: "PUT", body }); toast(msg); render(nv); }
      catch (err) { toast(err.message); render(v); }
    };
    const subjectRow = (s) => {
      const free = `${s.available} ${s.available === 1 ? "Aufgabe" : "Aufgaben"} freigegeben`;
      const state = s.fixed ? "immer an, Pflicht" : !s.has_catalog ? "noch keine Aufgaben"
        : !s.available ? "aus · noch kein Thema freigegeben" : s.enabled ? free : `aus · ${free}`;
      const sw = s.fixed ? null : h("input", { type: "checkbox", role: "switch", class: "eb-switch", checked: s.enabled, disabled: !s.available && !s.enabled,
        "aria-label": `${s.name} eingeschaltet`, title: s.available || s.enabled ? "" : "Erst im Aufgabenkatalog Themen freigeben",
        onchange: (e) => { e.target.disabled = true; change(s.id, { enabled: e.target.checked }, `${s.name} ist ${e.target.checked ? "an" : "aus"}`); } });
      const color = h("input", { type: "color", value: s.color });
      const pctIn = h("input", { type: "number", min: 50, max: 100, value: s.rules.success_pct ?? 80, style: { width: "5em" } });
      const retry = h("input", { type: "checkbox", checked: s.rules.retry_counts !== false });
      const more = h("details", { class: "eb-subject-more", open: openSubjects.has(s.id), ontoggle: (e) => { openSubjects[e.target.open ? "add" : "delete"](s.id); } },
        h("summary", {}, h("span", { class: "subject-dot", style: { background: s.color } }),
          h("span", { class: "eb-subject-name" }, h("strong", {}, `${emoji(s.id)} ${s.name}`), h("span", { class: "small muted" }, state))),
        h("div", { class: "eb-subject-body" },
          h("div", { class: "row" },
            s.has_catalog ? h("a", { class: "btn sm soft", href: `#/eltern/katalog/${s.id}` }, "Aufgabenkatalog") : null,
            s.id === "mathe" ? h("a", { class: "btn sm soft", href: "#/eltern/themen" }, "Mathe-Themen") : null,
            s.id === "mathe" ? h("a", { class: "btn sm soft", href: "#/eltern/kalender" }, "Kalender") : null),
          s.fixed ? h("p", { class: "small muted" }, "Montag bis Donnerstag wählt Lernorbit die Zahl nach Lernstand (meist 30 bis 45 Minuten, Stern ab 80 % richtig), freitags Lernzielkontrolle mit 20 (Stern ab 16).") : null,
          h("div", { class: "row small" },
            s.fixed ? null : h("label", {}, "Stern ab ", pctIn, " % richtig"),
            s.fixed ? null : h("label", {}, retry, " Nachbearbeitung zählt"),
            h("label", {}, "Farbe ", color),
            h("button", { class: "btn sm soft", type: "button", onclick: () => change(s.id, s.fixed ? { color: color.value }
              : { color: color.value, success_pct: Number(pctIn.value), retry_counts: retry.checked }, "Gespeichert") }, "Speichern"))));
      return h("div", { class: "eb-subject" }, more, sw);
    };
    const active = v.subjects.filter((s) => s.enabled), rest = v.subjects.filter((s) => !s.enabled);
    root.append(h("div", { class: "card" }, h("h2", {}, "Fächer"),
      h("p", { class: "small muted" }, "Tippe auf ein Fach für Aufgabenkatalog, Sternregel und Farbe."),
      active.map(subjectRow),
      rest.length ? h("details", { class: "eb-subject-rest", open: showRest, ontoggle: (e) => { if (e.target.classList.contains("eb-subject-rest")) showRest = e.target.open; } },
        h("summary", {}, `Weitere Fächer (${rest.length})`), rest.map(subjectRow)) : null,
      (v.hidden_by_grade || []).length ? h("p", { class: "small muted" }, `Nicht in dieser Klassenstufe: ${v.hidden_by_grade.join(", ")}. Die Klasse stellst du unter Einstellungen ein.`) : null));

    // Lernplan: jetzt gültig oder (wenn vorgemerkt) der Plan ab dem nächsten Stichtag
    const nextDay = v.pending.length ? v.pending.map((x) => x.valid_from).sort().slice(-1)[0] : null;
    if (!nextDay) planView = "jetzt";
    const planOf = (s) => {
      if (planView !== "naechste" || s.fixed) return s.plan;
      const p = v.pending.filter((x) => x.subject === s.id && x.valid_from <= nextDay).sort((x, y) => (x.valid_from < y.valid_from ? -1 : 1));
      return p.length ? p[p.length - 1].plan : s.plan;
    };
    const grid = {};
    const head = h("tr", {}, h("th", {}, "Fach"), v.weekdays.map((w) => h("th", {}, w.slice(0, 2))));
    // 0.1.52: nur eingeschaltete Fächer; die Pläne der anderen bleiben gespeichert
    const rows = active.map((s) => {
      const plan = planOf(s);
      grid[s.id] = plan.map((d) => ({ ...d }));
      const autoLine = s.fixed && s.auto && s.auto.auto
        ? h("div", { class: "small muted" }, `Mo–Do zurzeit ${s.auto.count} Aufgaben (etwa ${s.auto.minutes} Min.): ${s.auto.reason}${s.auto.rate != null ? ` (${s.auto.rate} % richtig)` : ""}`
          + ((s.auto.recent || []).length ? `. Zuletzt gebraucht: ${s.auto.recent.slice(0, 5).reverse().map((r) => `${r.minutes} Min.`).join(", ")}` : ""))
        : !s.fixed && v.auto_count && s.auto
        ? h("div", { class: "small muted" }, `zurzeit ${s.auto.count} Aufgaben je Lerntag: ${s.auto.reason}${s.auto.rate != null ? ` (${s.auto.rate} % richtig)` : ""}`) : null;
      return h("tr", {}, h("td", {}, `${emoji(s.id)} ${s.name}`, autoLine), plan.map((d, i) => {
        if (s.fixed) {
          const auto = s.auto && s.auto.auto && i < 4;
          return h("td", { class: "center" }, h("strong", {}, auto ? s.auto.count : d.count), h("div", { class: "small muted" }, auto ? "auto" : "fest"));
        }
        if (v.auto_count) {
          const on = h("input", { type: "checkbox", checked: d.count > 0, "aria-label": `${s.name} ${v.weekdays[i]}`,
            onchange: (e) => { grid[s.id][i].count = e.target.checked ? (d.count || 5) : 0; } });
          return h("td", { class: "center" }, h("label", { class: "small muted plan-req" }, on, " dran"));
        }
        const n = h("input", { type: "number", min: 0, max: v.max_count, value: d.count, class: "plan-num",
          oninput: (e) => { grid[s.id][i].count = Number(e.target.value); } });
        return h("td", { class: "center" }, n, h("div", { class: "small muted" }, d.count ? "freiwillig" : ""));
      }));
    });
    const ab = h("select", {},
      h("option", { value: "morgen" }, "ab morgen"), h("option", { value: "sofort" }, "sofort (heute)"),
      h("option", { value: "naechste_woche", selected: planView === "naechste" }, "ab nächster Woche"));
    const savePlan = async () => {
      const plans = Object.fromEntries(active.filter((s) => !s.fixed).map((s) => [s.id, grid[s.id]]));
      try { const nv = await api("parent/lernplan", { method: "PUT", body: { plans, ab: ab.value } }); toast("Lernplan gespeichert"); render(nv); } catch (err) { toast(err.message); }
    };
    const pc = h("div", { class: "card scroll" }, h("h2", {}, "Lernplan"),
      h("p", { class: "small muted" }, "An welchen Wochentagen ein Fach drankommt. Nur Mathe ist Pflicht, alle anderen Fächer bringen freiwillige Extra-Sterne."),
      h("details", { class: "eb-help" }, h("summary", {}, "Wie wählt Lernorbit die Aufgabenzahl?"), h("p", { class: "small muted" }, (v.auto_count
        ? "An welchen Wochentagen ein Fach drankommt. Wie viele Aufgaben es sind, entscheidet Lernorbit selbst nach dem Lernstand der letzten 4 Wochen: sicher und stabil 4, gut 5, meistens richtig 6, unsicher 8, viele Fehler 10 (zuletzt schwächer +2, viel im Fehlerheft +1, höchstens 12). "
        : "Wie viele Aufgaben an welchem Wochentag kommen. ")
        + "Nur Mathe ist Pflicht: Montag bis Donnerstag nach Lernstand (mindestens 30, höchstens 45 Minuten: Der Lernstand legt die Übungszeit fest, sicher und stabil 30 Minuten bis viele Fehler 45 Minuten, die gemessene Zeit je Aufgabe ergibt die Aufgabenzahl; wer sicher ist und schnell löst, ist auch früher fertig: dann reichen 15 Aufgaben, bei „klappt gut“ 20; schwache Themen zuerst, sichere zum Warmwerden und zum Schluss), freitags 20 Aufgaben. Alle anderen Fächer sind freiwillig: Wer sie macht, sammelt dort Extra-Sterne. Für jedes Fach gibt es höchstens einen Stern am Tag. Ausgeschaltete Fächer stehen erst hier, wenn sie eingeschaltet sind.")),
      nextDay ? h("div", { class: "row" },
        h("button", { class: "btn sm " + (planView === "jetzt" ? "" : "soft"), onclick: () => { planView = "jetzt"; render(v); } }, "Gilt jetzt"),
        h("button", { class: "btn sm " + (planView === "naechste" ? "" : "soft"), onclick: () => { planView = "naechste"; render(v); } }, `Ab ${fmtDate(nextDay, true)}`)) : null,
      planView === "naechste" ? h("p", { class: "small" }, `Das ist der Plan ab ${fmtDate(nextDay, true)}. Änderungen hier mit „ab nächster Woche“ speichern.`) : null,
      h("label", { class: "small" }, h("input", { type: "checkbox", checked: !!v.auto_count, onchange: async (e) => {
        try { await api("parent/settings", { method: "PUT", body: { fach_anzahl_auto: e.target.checked } });
          toast(e.target.checked ? "Lernorbit wählt die Aufgabenzahl ab jetzt selbst" : "Aufgabenzahl ab jetzt von Hand");
          render(await api("parent/lernwelt")); } catch (err) { toast(err.message); e.target.checked = !e.target.checked; } } }),
        " Aufgabenzahl automatisch nach Lernstand (freiwillige Fächer)"),
      h("label", { class: "small" }, h("input", { type: "checkbox", checked: !!(v.subjects.find((s) => s.fixed)?.auto?.auto), onchange: async (e) => {
        try { await api("parent/settings", { method: "PUT", body: { mathe_anzahl_auto: e.target.checked } });
          toast(e.target.checked ? "Mathe Mo–Do ab jetzt nach Lernstand" : "Mathe Mo–Do ab jetzt fest 15 Aufgaben");
          render(await api("parent/lernwelt")); } catch (err) { toast(err.message); e.target.checked = !e.target.checked; } } }),
        " Mathe Montag bis Donnerstag nach Lernstand (30 bis 45 Minuten)"),
      h("table", { class: "plan-grid" }, h("thead", {}, head), h("tbody", {}, rows)),
      active.some((s) => !s.fixed) ? h("div", { class: "row", style: { marginTop: "10px" } }, "Gilt ", ab, h("button", { class: "btn sm", onclick: savePlan }, "Lernplan speichern")) : null);
    if (v.pending.length) {
      const nm = Object.fromEntries(v.subjects.map((s) => [s.id, s.name]));
      pc.append(h("p", { class: "small muted" }, "Vorgemerkt: " + v.pending.map((x) => `${nm[x.subject]} ab ${fmtDate(x.valid_from, true)}`).join(", ")));
    }
    root.append(pc);
  }
}


// Klassenbuch (EduPage): was im Schuljahr dran war, je Thema zusammengefasst
const KB_STATUS = { neu: ["neu", "warn"], frei: ["frei", "ok"], abgelehnt: ["passt nicht", ""],
  unbekannt: ["kein passendes Thema", ""], lektuere: ["Lektüre, keine Aufgaben", ""], orga: ["ohne Aufgaben", ""], test: ["Test, keine Aufgaben", ""] };
const KB_QUIET = ["frei", "abgelehnt", "lektuere", "orga", "test"];

// In die Zwischenablage; klappt das im eingebetteten Fenster nicht, steht der Text markiert zum Kopieren bereit
export async function copyText(text, card) {
  try {
    await navigator.clipboard.writeText(text);
    toast("Kopiert");
  } catch {
    card.querySelector(".kb-copy")?.remove();
    const box = h("textarea", { class: "kb-copy", readonly: true, rows: 8, style: { width: "100%" } });
    box.value = text;
    card.querySelector("h2").after(box);
    box.focus();
    box.select();
    toast(document.execCommand("copy") ? "Kopiert" : "Text ist markiert, bitte von Hand kopieren");
  }
}

async function klassenbuchCard(card, data = null) {
  let d = data;
  if (!d) {
    try { d = await api("parent/klassenbuch"); } catch (e) { card.remove(); return; }
  }
  card.replaceChildren(h("h2", {}, "📒 Klassenbuch (EduPage)"));
  if (!d.configured) {
    card.append(h("p", { class: "small muted" }, "Lernorbit kann den Lehrstoff aus dem EduPage-Klassenbuch lesen und die passenden Themen freischalten. "
      + "Dafür in Einstellungen → Apps → Lernorbit → Konfiguration „edupage_username“, „edupage_password“ und „edupage_subdomain“ eintragen "
      + "(Schülerkonto des Kindes oder Elternkonto, dann zusätzlich „edupage_child“ mit dem Namen des Kindes) und die App neu starten."));
    return;
  }
  const st = d.status || {};
  if (d.running) {
    card.append(h("p", { class: "small" }, st.last_ok ? "Rufe den Lehrstoff der letzten Tage ab …"
      : `Rufe den Lehrstoff seit ${fmtDate(d.school_year_start, true)} ab. Das dauert beim ersten Mal ein bis zwei Minuten …`));
    setTimeout(() => { if (card.isConnected) klassenbuchCard(card); }, 4000);
    return;
  }
  const fetchBtn = h("button", { class: "btn sm soft" }, "Jetzt abrufen");
  fetchBtn.onclick = async () => {
    fetchBtn.disabled = true;
    try { klassenbuchCard(card, await api("parent/klassenbuch/abrufen", { method: "POST" })); }
    catch (e) { toast(e.message); klassenbuchCard(card); }
  };
  const auto = h("input", { type: "checkbox", checked: d.auto });
  auto.onchange = async () => {
    try { await api("parent/settings", { method: "PUT", body: { klassenbuch_auto: auto.checked } });
      toast(auto.checked ? "Passende Themen werden ab jetzt nach jedem Abruf freigeschaltet" : "Ab jetzt nur Vorschläge"); }
    catch (e) { toast(e.message); auto.checked = !auto.checked; }
  };
  const fauto = h("input", { type: "checkbox", checked: d.subjects_auto !== false });
  fauto.onchange = async () => {
    try { await api("parent/settings", { method: "PUT", body: { klassenbuch_faecher_auto: fauto.checked } });
      toast(fauto.checked ? "Fächer aus dem Stundenplan werden ab jetzt selbst eingeschaltet" : "Fächer schaltest du ab jetzt selbst ein"); }
    catch (e) { toast(e.message); fauto.checked = !fauto.checked; }
  };
  const weigh = h("input", { type: "checkbox", checked: d.weighting !== false });
  weigh.onchange = async () => {
    try { await api("parent/settings", { method: "PUT", body: { klassenbuch_gewichtung: weigh.checked } });
      toast(weigh.checked ? "Neuer Stoff kommt ab jetzt öfter dran" : "Alle freigegebenen Themen kommen gleich oft"); klassenbuchCard(card); }
    catch (e) { toast(e.message); weigh.checked = !weigh.checked; }
  };
  const mauto = h("input", { type: "checkbox", checked: !!d.math_auto });
  mauto.onchange = async () => {
    try { await api("parent/settings", { method: "PUT", body: { klassenbuch_mathe_auto: mauto.checked } });
      toast(mauto.checked ? "Mathe-Lehrstoff kommt ab jetzt automatisch aus dem Klassenbuch" : "Mathe ab jetzt wieder nur mit Wochenvorschlag"); klassenbuchCard(card); }
    catch (e) { toast(e.message); mauto.checked = !mauto.checked; }
  };
  const daily = h("input", { type: "checkbox", checked: !!d.math_daily });
  daily.onchange = async () => {
    try { await api("parent/settings", { method: "PUT", body: { klassenbuch_mathe_taeglich: daily.checked } });
      toast(daily.checked ? "Neuer Mathe-Stoff bringt ab jetzt auch unter der Woche einen Vorschlag" : "Mathe-Vorschlag ab jetzt nur freitags"); klassenbuchCard(card); }
    catch (e) { toast(e.message); daily.checked = !daily.checked; }
  };
  let line = "Noch nicht abgerufen. Beim ersten Abruf holt Lernorbit das ganze Schuljahr, danach werktags ab 15 Uhr die neuen Tage.";
  if (st.last_ok) line = `Zuletzt abgerufen ${fmtDate(st.last_ok.slice(0, 10))}, ${st.last_ok.slice(11, 16)} Uhr: ${st.lessons} Stunden, davon ${st.with_curriculum} mit Lehrstoff.`;
  card.append(h("p", { class: "small muted" }, line));
  if (st.last_ok && st.lessons && !st.with_curriculum) {
    card.append(h("div", { class: "banner bad small" }, "Es kam kein Lehrstoff an. Vielleicht zeigt EduPage diesem Konto keinen Lehrstoff. Probier das andere Konto (Kind oder Eltern)."));
  }
  if (st.error) card.append(h("div", { class: "banner bad small" }, st.error));
  const groups = d.topics || [];
  const fresh = groups.filter((g) => g.status === "neu");
  const allBtn = fresh.length ? h("button", { class: "btn sm" }, `Alle ${fresh.length} neuen freischalten`) : null;
  if (allBtn) allBtn.onclick = async () => {
    try { const nd = await api("parent/klassenbuch/alle-freischalten", { method: "POST" }); toast("Freigeschaltet"); klassenbuchCard(card, nd); }
    catch (e) { toast(e.message); }
  };
  // 0.1.53: Einträge ohne passendes Thema als Text, z. B. zum Weitergeben
  const missing = groups.filter((g) => g.status === "unbekannt");
  const copyBtn = missing.length ? h("button", { class: "btn sm soft", title: "Kopiert Fach, Datum und Eintrag aller Stunden, zu denen es noch kein Thema gibt." },
    `Fehlende Themen kopieren (${missing.length})`) : null;
  if (copyBtn) copyBtn.onclick = () => copyText(missing.map((g) => `${g.subject_name}: ${g.examples.join(" · ")} (${fmtDate(g.last)}${g.count > 1 ? `, ${g.count}×` : ""})`).join("\n"), card);
  card.append(h("div", { class: "row small" }, fetchBtn, allBtn, copyBtn,
    h("label", { title: "Nach jedem Abruf: Ein Fach, das im Stundenplan steht und zur Klasse passt, wird eingeschaltet, mit den Themen, die schon dran waren, und einem Lernplan am Tag nach der Stunde. Schaltest du es danach aus, bleibt es aus." }, fauto, " Fächer aus dem Stundenplan automatisch einschalten"),
    h("label", {}, auto, " passende Themen automatisch freischalten (außer Mathe)"),
    h("label", { title: "Gilt für alle Fächer außer Mathe. Mathe verteilt seine Aufgaben schon selbst nach dem Lernstand." }, weigh, " neuer Stoff öfter, älterer seltener (außer Mathe)"),
    h("label", { title: "Nach jedem Abruf (werktags ab 15 Uhr) wird der Mathe-Stoff der letzten 7 Tage Lehrstoff der Woche, ohne Freigabe. Dazu Festigen und Wiederholung wie im Wochenvorschlag." }, mauto, " Mathe-Lehrstoff automatisch aus dem Klassenbuch"),
    d.math_auto ? null : h("label", { title: "Nach dem täglichen Abruf (werktags ab 15 Uhr): Steht neuer Mathe-Stoff im Klassenbuch, schlägt Lernorbit vor, die laufende Woche anzupassen. Übernommen wird erst, wenn du zustimmst." }, daily, " Mathe-Vorschlag auch unter der Woche bei neuem Stoff")));
  card.append(mathProposalBox(card, d), planProposalBox(card, d));
  if (!groups.length) {
    if (st.last_ok) card.append(h("p", { class: "small muted" }, "In diesem Schuljahr steht noch kein Lehrstoff für Fächer von Lernorbit im Klassenbuch."));
    return;
  }
  card.append(h("p", { class: "small muted" }, `Seit ${fmtDate(d.school_year_start, true)} im Unterricht, je Thema zusammengefasst. In Mathe wird der Stoff der letzten Woche zusätzlich öfter geübt.${d.weighting !== false ? " In den anderen Fächern kommt ein Thema öfter, je kürzer es her ist: gerade dran etwa viermal so oft wie ein Thema, das lange zurückliegt oder nie im Klassenbuch stand; der Vorsprung halbiert sich alle drei Wochen." : ""}`));
  const act = async (path, g) => {
    try {
      const nd = await api(`parent/klassenbuch/${path}`, { method: "POST", body: { subject: g.subject_id, target: g.match.target } });
      toast(path === "freischalten" ? `${g.match.label} ist freigeschaltet` : "Gemerkt");
      klassenbuchCard(card, nd);
    } catch (err) { toast(err.message); }
  };
  const list = h("div", { class: "kb-list" });
  const quiet = (g) => KB_QUIET.includes(g.status);
  const doneGroups = groups.filter(quiet);
  const more = h("details", {}, h("summary", { class: "small" }, `Schon frei, abgelehnt oder ohne Aufgaben (${doneGroups.length})`));
  for (const g of groups) {
    const target = quiet(g) ? more : list;
    const [txt, cls] = KB_STATUS[g.status] || [g.status, ""];
    const btns = g.status === "neu" || g.status === "abgelehnt"
      ? [h("button", { class: "btn sm", onclick: () => act("freischalten", g) }, "Freischalten"),
         g.status === "neu" ? h("button", { class: "btn sm soft", onclick: () => act("passt-nicht", g) }, "Passt nicht") : null]
      : [];
    const when = (g.count === 1 ? `am ${fmtDate(g.last)}` : `${g.count}× dran, zuletzt ${fmtDate(g.last)}`)
      + (g.share != null ? ` · etwa ${g.share} % der ${g.subject_name}-Aufgaben` : "");
    target.append(h("div", { class: "topic" },
      h("div", { class: "row" }, h("strong", {}, `${emoji(g.subject_id)} ${g.match ? g.match.label : g.book ? `${g.subject_name}: Lektüre „${g.book}“` : g.subject_name}`),
        h("span", { class: "badge " + cls }, txt), h("span", { class: "small muted" }, when)),
      h("p", { class: "small muted" }, (g.match ? g.subject_name + " · " : "") + "Klassenbuch: ", h("em", {}, g.examples.join(" · "))),
      btns.length ? h("div", { class: "row small" }, ...btns) : null));
  }
  card.append(list);
  if (doneGroups.length) card.append(more);
}

const WD = ["Mo", "Di", "Mi", "Do", "Fr"];
const LV = { auto: "automatisch", leicht: "leicht", mittel: "mittel", schwer: "schwer" };

function mathProposalBox(card, d) {
  const p = d.math_proposal;
  const box = h("div", { class: "topic" }, h("h3", { style: { margin: "0 0 6px" } }, "🧮 Mathe-Wochenvorschlag"));
  const again = h("button", { class: "btn sm soft" }, p ? "Neu erstellen" : "Vorschlag erstellen");
  again.onclick = async () => {
    try { klassenbuchCard(card, await api("parent/klassenbuch/vorschlag/neu", { method: "POST" })); toast("Vorschlag erstellt"); }
    catch (e) { toast(e.message); }
  };
  if (d.math_auto) {
    const taken = p && p.status === "uebernommen" ? ` Zuletzt gesetzt am ${fmtDate(p.decided_at.slice(0, 10), true)}: ${(p.items || []).filter((i) => i.kind === "schwerpunkt").map((i) => i.label).join(", ") || "–"}.` : "";
    box.querySelector("h3").textContent = "🧮 Mathe aus dem Klassenbuch (automatisch)";
    box.append(h("p", { class: "small muted" }, "Nach jedem Abruf wird der Mathe-Stoff der letzten 7 Tage Schwerpunkt, Unsicheres aus dem ganzen Schuljahr kommt zum Festigen öfter, Stoff von vor 2 bis 4 Wochen zur Wiederholung. Neue Unterthemen starten auf „leicht“. Ohne Mathe-Stoff (Ferien) bleibt alles, wie es ist." + taken));
    return box;
  }
  if (!p) {
    box.append(h("p", { class: "small muted" }, "Freitags nach dem Abruf schlägt Lernorbit aus dem Klassenbuch vor, welche Mathe-Themen nächste Woche drankommen. "
      + (d.math_daily ? "Unter der Woche kommt ein Vorschlag, sobald neuer Mathe-Stoff im Klassenbuch steht. " : "Rufst du unter der Woche von Hand ab, kommt bei neuem Mathe-Stoff ein Vorschlag für die laufende Woche. ")
      + "Du genehmigst den Vorschlag, vorher ändert sich in Mathe nichts."), again);
    return box;
  }
  const week = p.midweek ? `Laufende Woche ab ${fmtDate(p.week, true)} (neuer Stoff seit dem letzten Vorschlag)` : `Woche ab ${fmtDate(p.week, true)}`;
  if (p.status !== "offen") {
    box.append(h("p", { class: "small muted" }, p.status === "uebernommen"
      ? `${week}: übernommen am ${fmtDate(p.decided_at.slice(0, 10), true)} (${p.taken.length} Themen).`
      : `${week}: abgelehnt, in Mathe bleibt alles, wie es war.`), again);
    return box;
  }
  box.append(h("p", { class: "small muted" }, `${week}. Schwerpunkt kommt dreimal so oft, Festigen 1,5- bis 2,5-mal (je mehr Fehler, desto öfter; sitzt es, fällt es nächste Woche weg), Wiederholung normal. Neue Unterthemen starten auf „leicht“. Nichts gilt, bevor du übernimmst.${p.midweek ? " Übernommen gilt es sofort für Aufgaben, die heute noch nicht begonnen sind." : ""}`));
  const rows = [];
  const TITLE = { schwerpunkt: "Schwerpunkt (letzte Woche im Unterricht)",
    festigen: "Festigen (im Schuljahr dran, klappt noch nicht sicher)", wiederholung: "Wiederholung (vor 2 bis 4 Wochen)" };
  for (const kind of ["schwerpunkt", "festigen", "wiederholung"]) {
    const items = p.items.filter((i) => i.kind === kind);
    if (!items.length) continue;
    box.append(h("div", { class: "small", style: { fontWeight: 600, marginTop: "6px" } },
      TITLE[kind]));
    for (const it of items) {
      const on = h("input", { type: "checkbox", checked: it.on });
      const sel = h("select", {}, Object.entries(LV).map(([k, v]) => h("option", { value: k, selected: (it.level || it.current_level) === k }, v)));
      rows.push({ it, on, sel });
      box.append(h("div", { class: "row small" }, h("label", {}, on, ` ${it.label}`),
        h("span", { class: "muted" }, `zuletzt ${fmtDate(it.last)}`),
        it.rate != null ? h("span", { class: "badge " + (it.rate >= 80 ? "ok" : "warn") }, `${it.rate} % richtig`) : null,
        it.kind === "festigen" ? h("span", { class: "small muted" }, `${String(it.weight).replace(".", ",")}-fach`) : null,
        it.neu ? h("span", { class: "badge ok" }, "neu") : null,
        it.active ? null : h("span", { class: "badge warn" }, "noch aus"), h("span", { class: "spacer" }), sel));
    }
  }
  const take = h("button", { class: "btn sm" }, "Übernehmen");
  take.onclick = async () => {
    const items = rows.map(({ it, on, sel }) => ({ target: it.target, on: on.checked,
      level: sel.value === (it.current_level || "auto") && it.active ? null : sel.value }));
    try { klassenbuchCard(card, await api("parent/klassenbuch/vorschlag/uebernehmen", { method: "POST", body: { items } })); toast("Mathe-Plan übernommen"); }
    catch (e) { toast(e.message); }
  };
  const no = h("button", { class: "btn sm soft" }, "Ablehnen");
  no.onclick = async () => {
    try { klassenbuchCard(card, await api("parent/klassenbuch/vorschlag/ablehnen", { method: "POST" })); toast("Abgelehnt"); }
    catch (e) { toast(e.message); }
  };
  box.append(h("div", { class: "row small", style: { marginTop: "8px" } }, take, no, again));
  return box;
}

function planProposalBox(card, d) {
  const props = (d.plan_proposal || []);
  const box = h("div", { class: "topic" }, h("h3", { style: { margin: "0 0 6px" } }, "📅 Lernplan nach Stundenplan"));
  if (!props.length) {
    box.append(h("p", { class: "small muted" }, "Sobald Stunden im Klassenbuch stehen, schlägt Lernorbit vor, an welchen Tagen die anderen Fächer drankommen."));
    return box;
  }
  box.append(h("p", { class: "small muted" }, "Jedes Fach kommt am Schultag nach der Stunde dran (Freitag → Montag), solange der Stoff frisch ist. Übernommen gilt ab morgen, freitags und am Wochenende ab Montag. Die Themen im Fach verteilt Lernorbit selbst."));
  const fmt = (plan) => plan.map((x, i) => x.count ? `${WD[i]} ${x.count}` : null).filter(Boolean).join(", ") || "kein Tag";
  const picks = [];
  for (const p of props) {
    const on = h("input", { type: "checkbox", checked: p.enabled && p.changed, disabled: !p.enabled || !p.changed });
    if (p.enabled && p.changed) picks.push({ p, on });
    box.append(h("div", { class: "small", style: { margin: "4px 0" } },
      h("label", {}, on, ` ${emoji(p.subject_id)} ${p.name}`),
      h("span", { class: "muted" }, ` · Unterricht ${p.lesson_days.join(", ")} · Vorschlag: ${fmt(p.proposed)}`),
      !p.enabled ? h("span", { class: "muted" }, p.available ? " (Fach ist aus)" : " (erst Themen freigeben)")
        : !p.changed ? h("span", { class: "badge ok" }, "passt schon") : h("span", { class: "muted" }, ` (jetzt: ${fmt(p.current)})`)));
  }
  if (picks.length) {
    const take = h("button", { class: "btn sm" }, "Lernplan übernehmen");
    take.onclick = async () => {
      const subjects = picks.filter((x) => x.on.checked).map((x) => x.p.subject_id);
      try { klassenbuchCard(card, await api("parent/klassenbuch/lernplan/uebernehmen", { method: "POST", body: { subjects } })); toast("Lernplan vorgemerkt"); }
      catch (e) { toast(e.message); }
    };
    box.append(h("div", { class: "row small" }, take));
  }
  return box;
}
