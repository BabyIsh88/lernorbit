// Elternbereich von Lernorbit. Die Rechte prüft der Server; hier nur Oberfläche.

import { KIND, goalsCard, kindLabel, WDL, addDays, api, fmtDate, gen, h, kid, localToday, longDate, math, mathHTML, mondayOf, names, pct, starRow, toast } from "./core.js";
import { badgeSVG } from "./visual.js";
import { todayCard } from "./lernwelt.js";
import { boardAnswerText } from "./board.js";

const kidGen = () => gen(names.child) || "den";

const TABS = [
  ["uebersicht", "🏠", "Übersicht"], ["faecher", "📚", "Fächer & Lernplan"], ["ergebnisse", "📊", "Ergebnisse"],
  ["sterne", "⭐", "Sterne & Belohnungen"], ["berichte", "📝", "Wochenberichte"], ["noten", "🎓", "Schulnoten"], ["einstellungen", "⚙️", "Einstellungen"],
];
const LEVEL = { auto: "automatisch", 1: "leicht", 2: "mittel", 3: "schwer" };

export function parentNav(active) {
  const nav = h("nav", { class: "ptabs eb-tabs", "aria-label": "Elternbereich" },
    TABS.map(([id, ico, label]) => h("a", { href: `#/eltern/${id}`, class: id === active ? "on" : "", "aria-current": id === active ? "page" : null },
      h("span", { class: "eb-tab-ico", "aria-hidden": "true" }, ico), label)));
  // Auf dem Handy passt die Leiste nicht ganz: den aktiven Reiter in die Mitte schieben, sobald sie angezeigt wird.
  let tries = 0;
  const center = () => {
    const on = nav.querySelector("a.on");
    if (!nav.isConnected || !on) { if (++tries < 120) requestAnimationFrame(center); return; }
    if (nav.scrollWidth > nav.clientWidth) nav.scrollLeft = on.offsetLeft - (nav.clientWidth - on.offsetWidth) / 2;
  };
  requestAnimationFrame(center);
  return nav;
}

// ---------------------------------------------------------------- Bausteine

/** Tabelle, die auf dem Handy in Karten umbricht: Jede Zelle bekommt ihre Spaltenüberschrift als Beschriftung. */
function stack(table) {
  const heads = [...table.querySelectorAll("thead th")].map((th) => th.textContent.replace(/­/g, "").trim());
  for (const tr of table.querySelectorAll("tbody tr")) {
    [...tr.children].forEach((td, i) => { if (heads[i]) td.setAttribute("data-label", heads[i]); else td.removeAttribute("data-label"); });
  }
  table.classList.add("eb-stack");
  return table;
}

/** Freundlicher leerer Zustand mit Symbol, Satz und optionalem Hinweis. */
function empty(icon, text, hint) {
  return h("div", { class: "eb-empty" }, h("span", { class: "eb-empty-ico", "aria-hidden": "true" }, icon),
    h("div", {}, h("div", {}, text), hint ? h("div", { class: "small muted" }, hint) : null));
}

/** Zwischenüberschrift, die zusammengehörige Karten gliedert. */
function section(title, intro, id) {
  return h("div", { class: "eb-section", id: id || null }, h("h2", {}, title), intro ? h("p", { class: "small muted" }, intro) : null);
}

/** Eingabefeld mit Beschriftung darüber und kurzer Erklärung darunter. */
function field(label, input, hint) {
  return h("label", { class: "eb-field" }, h("span", { class: "eb-label" }, label), input, hint ? h("span", { class: "eb-hint" }, hint) : null);
}

/**
 * Führt die Aktion eines Knopfs aus: Der Knopf ist währenddessen gesperrt und zeigt danach kurz „✓ …“.
 * fn darf false liefern (abgebrochen) oder einen Text für die Meldung.
 */
async function run(btn, fn, done = "Gespeichert") {
  if (!btn || btn.disabled) return;
  const label = btn.textContent;
  btn.disabled = true;
  btn.classList.add("eb-busy");
  const reset = () => { btn.disabled = false; btn.classList.remove("eb-busy", "eb-done"); btn.textContent = label; };
  try {
    const msg = await fn();
    if (msg === false) { reset(); return; }
    btn.classList.remove("eb-busy");
    btn.classList.add("eb-done");
    btn.textContent = `✓ ${done}`;
    toast(typeof msg === "string" ? msg : done);
    setTimeout(() => { if (btn.isConnected) reset(); }, 1800);
  } catch (err) {
    reset();
    toast(err.message);
  }
}

const btn = (label, fn, opts = {}) => h("button", { class: `btn sm ${opts.kind || ""}`.trim(), type: "button",
  onclick: (e) => run(e.currentTarget, fn, opts.done) }, label);

const rate = (a, b) => (b ? `${pct(a, b)} %` : "–");
const status = { open: "offen", completed: "abgeschlossen", expired: "abgelaufen" };

function sessionRow(s) {
  const r = s.result || {};
  return h("tr", {},
    h("td", { class: "nowrap" }, h("a", { href: `#/eltern/serie/${s.id}`, title: "Details ansehen" }, fmtDate(s.day))),
    h("td", {}, kindLabel(s)),
    h("td", {}, status[s.status]),
    h("td", {}, `${s.done}/${s.total}`),
    h("td", {}, `${s.first_correct} (${rate(s.first_correct, s.total)})`),
    h("td", {}, `${s.final_correct}`),
    h("td", {}, r.grade || (r.success === true ? h("span", { class: "badge ok" }, "Stern") : r.success === false ? h("span", { class: "badge warn" }, "kein Stern") : "")),
    h("td", {}, h("a", { href: `#/eltern/serie/${s.id}`, class: "nowrap" }, "Details")));
}

function sessionTable(list) {
  if (!list.length) return empty("🗓️", "Noch keine Serien in diesem Zeitraum.", "Sobald geübt wird, steht hier jeder Tag mit Ergebnis.");
  return h("div", { class: "scroll" }, stack(h("table", { class: "eb-sessions" },
    h("thead", {}, h("tr", {}, ["Tag", "Art", "Status", "Bearbeitet", "Erstversuch", "Nach Nach\u00ADbearbeitung", "Ergebnis", ""].map((x) => h("th", {}, x)))),
    h("tbody", {}, list.map(sessionRow)))));
}

function topicTable(stats) {
  if (!stats.length) return empty("📈", "Noch keine Ergebnisse in diesem Zeitraum.", "Die Quoten pro Thema erscheinen nach den ersten Übungen.");
  const rows = [];
  for (const t of stats) {
    rows.push(h("tr", { class: "eb-topicrow" }, h("td", {}, h("strong", {}, t.name)), h("td", {}, t.n), h("td", {}, rate(t.first_correct, t.n)), h("td", {}, rate(t.final_correct, t.n)), h("td", {}, t.trend == null ? "" : `${t.trend > 0 ? "+" : ""}${t.trend} Pkt.`)));
    for (const s of t.subtopics) {
      rows.push(h("tr", { class: "small eb-subrow" }, h("td", { style: { paddingLeft: "22px" } }, s.name, " ", h("span", { class: "badge" }, LEVEL[s.level])), h("td", {}, s.n), h("td", {}, `${s.rate} %`), h("td", {}, rate(s.final_correct, s.n)), h("td")));
    }
  }
  const head = [["Thema / Unterthema", ""], ["Aufgaben", "Aufg."], ["Erstversuch", "1. Versuch"], ["Nach Nachbearbeitung", "Am Ende"], ["Trend", ""]];
  return h("div", { class: "scroll" }, h("table", { class: "eb-topics" },
    h("thead", {}, h("tr", {}, head.map(([x, short]) => h("th", { title: x }, short ? [h("span", { class: "eb-long" }, x), h("span", { class: "eb-short" }, short)] : x)))),
    h("tbody", {}, rows)));
}

// ---------------------------------------------------------------- Übersicht

export async function pOverview(root) {
  const [o, kb] = await Promise.all([api("parent/overview"), api("parent/klassenbuch").catch(() => null)]);
  const t = o.today;
  const main = t.sessions.find((x) => x.kind === t.kind);
  const todayText = !t.kind ? `Heute lernfrei (${t.free_label})`
    : t.placement_required ? "Einstufungstest steht aus"
    : !main ? "Noch nicht begonnen" : main.status === "open" ? `In Arbeit: ${main.done} von ${main.total}`
    : `${main.final_correct} von ${main.total} richtig` + (main.result?.success ? " · Stern verdient" : " · kein Stern");

  root.append(summaryTiles(o, main, todayText), todoCard(o, kb));

  root.append(section("Heute und diese Woche"));
  if (o.lernwelt) root.append(todayCard(o.lernwelt));
  if (o.goals) root.append(goalsCard(o.goals, "Wochenziele"));
  root.append(h("div", { class: "card" }, h("h2", {}, "Diese Woche"),
    h("p", { class: "small muted" }, "Jede Serie mit Ergebnis. „Erstversuch“ zählt, was gleich beim ersten Mal richtig war. Tippe auf den Tag für alle Aufgaben."),
    sessionTable(o.week)));

  root.append(section("Lernplan steuern", "Was gerade in der Schule dran ist und was pausiert ist. Weitere Stellschrauben findest du unter „Fächer & Lernplan“."));
  root.append(lehrstoffCard(o.lehrstoff || {}));
  root.append(h("div", { id: "eb-pausiert" },
    o.not_taught && o.not_taught.length ? notTaughtCard(o.not_taught) : null,
    o.fach_not_taught && o.fach_not_taught.length ? fachNotTaughtCard(o.fach_not_taught) : null));

  root.append(section("Lernstand", `Wo ${kid(false)} sicher ist und wo es noch hakt.`));
  if (o.fehlerheft) root.append(fehlerheftCard(o.fehlerheft, o.fach_fehlerheft));
  root.append(h("div", { class: "card" }, h("h2", {}, "Themen der letzten 4 Wochen"),
    h("p", { class: "small muted" }, "Erfolgsquote im ersten Versuch und nach der Nachbearbeitung. Der Trend vergleicht mit den 4 Wochen davor."),
    topicTable(o.stats_4w)));
  root.append(errorTypesCard(o.error_types_4w || [], "Fehlerarten (4 Wochen)"));
  if (o.badges) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Abzeichen"),
      o.badges.length ? h("div", { class: "badge-strip" }, o.badges.map((b) => h("div", { class: "badge-item", title: b.how, style: { width: "96px" } },
        badgeSVG(b, 48), h("div", { class: "bname" }, b.name), h("div", { class: "bhow" }, fmtDate(b.earned_at.slice(0, 10))))))
        : empty("🏅", `${kid()} hat noch keine Abzeichen.`, "Das erste gibt es für den ersten Stern.")));
  }
  root.append(h("p", { class: "eb-status small muted" },
    h("span", { class: "eb-dot " + (o.ha_connected ? "ok" : "off"), "aria-hidden": "true" }),
    o.ha_connected ? "Home Assistant verbunden: Sensoren und Benachrichtigungen sind aktiv." : "Home Assistant nicht verbunden (Vorschau oder Entwicklung): keine Sensoren und Benachrichtigungen."));
}

/** Kacheln ganz oben: heute, diese Woche, Sterne und was auf die Eltern wartet. */
function summaryTiles(o, main, todayText) {
  const t = o.today;
  const tone = !t.kind ? "" : main?.result?.success ? "ok" : main && main.status !== "open" ? "warn" : main ? "brand" : "";
  const week = (o.week || []).filter((s) => s.kind === "daily" || s.kind === "friday");
  const weekStars = week.filter((s) => s.result?.success).length;
  const weekDone = week.filter((s) => s.status === "completed").length;
  const sum = (o.stats_week || []).reduce((a, x) => [a[0] + x.n, a[1] + x.first_correct], [0, 0]);
  const subs = (o.subjects || []).length ? o.subjects : [o.stars];
  const rewards = subs.flatMap((x) => x.open_rewards || []);
  const toApprove = rewards.filter((r) => r.status === "earned").length;
  const tile = (cls, label, big, sub, href) => h(href ? "a" : "div", { class: `eb-tile ${cls}`, href: href || null },
    h("span", { class: "eb-tile-label" }, label), h("span", { class: "eb-tile-big" }, big), h("span", { class: "eb-tile-sub" }, sub));
  return h("div", { class: "eb-tiles" },
    tile(tone, `Heute · ${t.kind ? KIND[t.kind] || "Lerntag" : "lernfrei"}`, todayText, longDate(t.date), main ? `#/eltern/serie/${main.id}` : null),
    tile("", "Diese Woche", `${weekStars} ${weekStars === 1 ? "Stern" : "Sterne"}`,
      week.length ? `${weekDone} ${weekDone === 1 ? "Lerntag" : "Lerntage"} geschafft` + (sum[0] ? ` · ${pct(sum[1], sum[0])} % im 1. Versuch` : "") : "noch nichts geübt",
      "#/eltern/ergebnisse"),
    tile("", "Mathesterne", `${o.stars.progress} von ${o.stars.goal}`, `bis zur nächsten Belohnung · ${o.stars.balance} auf dem Konto`, "#/eltern/sterne"),
    tile(toApprove ? "warn" : rewards.length ? "brand" : "", "Belohnungen",
      rewards.length ? `${rewards.length} offen` : "keine offen",
      toApprove ? `${toApprove} ${toApprove === 1 ? "wartet" : "warten"} auf deine Freigabe` : rewards.length ? "genehmigt, noch nicht eingelöst" : `${names.reward || "Belohnung"} nach 5 Sternen`,
      "#/eltern/sterne"));
}

/** Alles, was gerade eine Entscheidung der Eltern braucht, an einer Stelle. */
function todoCard(o, kb) {
  const items = [];
  const subs = (o.subjects || []).length ? o.subjects : [o.stars];
  for (const s of subs) {
    const n = (s.open_rewards || []).length;
    if (!n) continue;
    const wait = s.open_rewards.filter((r) => r.status === "earned").length;
    const wishes = s.open_rewards.filter((r) => r.status === "earned" && r.wish_day).map((r) => fmtDate(r.wish_day, true));
    items.push(["🎁", `${s.subject_name || "Mathematik"}: ${n} Belohnung${n === 1 ? "" : "en"}`,
      wait ? (wishes.length ? `verdient, ${kid()} wünscht sich ${wishes.join(" und ")}` : "verdient, bitte einen Tag genehmigen")
        : "genehmigt, nach dem Belohnungstag als eingelöst markieren", "#/eltern/sterne", wait ? "Genehmigen" : "Ansehen"]);
  }
  if (o.reviews) items.push(["✍️", `${o.reviews} freie Antwort${o.reviews === 1 ? "" : "en"} zu prüfen`, "Erst danach zählt die Serie.", "#/eltern/pruefen", "Jetzt prüfen"]);
  const paused = (o.not_taught || []).length + (o.fach_not_taught || []).length;
  if (paused) items.push(["⏸️", `${paused} ${paused === 1 ? "Thema" : "Themen"} pausiert`, `${kid()} hat „Hatten wir noch nicht“ gemeldet. Freigeben, sobald es im Unterricht dran war.`, "#eb-pausiert", "Ansehen"]);
  if (o.lehrstoff && o.lehrstoff.error) items.push(["⚠️", "Lehrstoff aus Home Assistant nicht übernommen", o.lehrstoff.error, "#eb-lehrstoff", "Ansehen"]);
  if (kb && kb.configured) {
    if (kb.math_proposal && kb.math_proposal.status === "offen") items.push(["🧮", "Mathe-Wochenvorschlag aus dem Klassenbuch", "Wartet auf deine Entscheidung.", "#/eltern/faecher", "Ansehen"]);
    const fresh = (kb.topics || []).filter((g) => g.status === "neu").length;
    if (fresh) items.push(["📒", fresh === 1 ? "1 neues Thema aus dem Klassenbuch" : `${fresh} neue Themen aus dem Klassenbuch`, "Freischalten oder als „passt nicht“ markieren.", "#/eltern/faecher", "Ansehen"]);
    const plan = (kb.plan_proposal || []).filter((p) => p.enabled && p.changed).length;
    if (plan) items.push(["📅", "Lernplan nach Stundenplan", `Vorschlag für ${plan} ${plan === 1 ? "Fach" : "Fächer"}.`, "#/eltern/faecher", "Ansehen"]);
  }
  const card = h("div", { class: "card eb-todo" + (items.length ? "" : " done") }, h("h2", {}, items.length ? "Wartet auf dich" : "Alles erledigt"));
  if (!items.length) {
    card.append(empty("✅", "Gerade wartet nichts auf dich.", "Neue Belohnungen, zu prüfende Antworten und Vorschläge erscheinen hier."));
    return card;
  }
  for (const [ico, title, text, href, label] of items) {
    const go = href.startsWith("#eb-")
      ? h("button", { class: "btn soft sm", type: "button", onclick: () => document.getElementById(href.slice(1))?.scrollIntoView({ behavior: "smooth", block: "start" }) }, label)
      : h("a", { class: "btn soft sm", href }, label);
    card.append(h("div", { class: "eb-todo-row" }, h("span", { class: "eb-todo-ico", "aria-hidden": "true" }, ico),
      h("div", { class: "eb-todo-text" }, h("strong", {}, title), h("div", { class: "small muted" }, text)), go));
  }
  return card;
}

/** Fehlerarten: was dahintersteckt, wo es auftritt und echte Beispiele mit Antwort und Lösung. */
function errorTypesCard(types, title) {
  const card = h("div", { class: "card" }, h("h2", {}, title));
  if (!types.length) { card.append(empty("🎯", "Keine Fehler erfasst.", "Hier erscheinen typische Fehlermuster mit Beispielen, sobald es welche gibt.")); return card; }
  card.append(h("p", { class: "small muted" }, `Erkannte Fehlermuster in ${kidGen()} Antworten. Tippe auf eine Zeile für Beispiele und einen Tipp.`));
  for (const t of types) {
    const where = t.subtopics.slice(0, 3).map((x) => `${x.name} (${x.n})`).join(", ");
    card.append(h("details", { class: "errtype" },
      h("summary", {}, h("strong", {}, t.label), ` · ${t.n}×`, h("span", { class: "small muted" }, ` · ${where}`)),
      t.tip ? h("p", { class: "small" }, t.tip) : null,
      h("div", { class: "scroll" }, stack(h("table", { class: "small" },
        h("thead", {}, h("tr", {}, h("th", {}, "Aufgabe"), h("th", {}, "Antwort"), h("th", {}, "Richtig"))),
        h("tbody", {}, t.examples.map((e) => h("tr", {},
          h("td", { html: mathHTML(e.prompt) }), h("td", { class: "nowrap bad-text" }, e.given), h("td", { class: "nowrap", html: mathHTML(e.solution) })))))))));
  }
  return card;
}

const LEVEL_WORD = { 1: "leicht", 2: "mittel", 3: "schwer", auto: "automatisch" };

/** Lehrstoff der Woche: was gerade in der Schule dran ist, kommt öfter (und auf Wunsch auf einer festen Stufe). */
function lehrstoffCard(l) {
  if (l.auto) return lehrstoffAutoCard(l);   // 0.1.33: kommt aus dem EduPage-Klassenbuch, nichts von Hand
  const input = h("input", { type: "text", value: l.text || "", placeholder: "z. B. Ausmultiplizieren:leicht, Zusammenfassen", style: { width: "100%" } });
  const info = h("div", {});
  const draw = (x) => {
    info.innerHTML = "";
    if (x.on && x.on.length) {
      info.append(h("p", { class: "small" }, h("strong", {}, "Schwerpunkt: "),
        x.on.map((e) => `${e.name} (${e.topic}${e.level ? ", " + LEVEL_WORD[e.level] : ""})`).join(" · ")));
    }
    if (x.off && x.off.length) info.append(h("p", { class: "small" }, h("strong", {}, "Ausgeschaltet: "), x.off.map((e) => e.name).join(", ")));
    if (x.unknown && x.unknown.length) info.append(h("p", { class: "small err" }, "Nicht erkannt: " + x.unknown.join(", ")));
    if (x.error) info.append(h("p", { class: "small err" }, `Aus Home Assistant nicht übernommen („${x.error_text}“): ${x.error}`));
    if (x.at) info.append(h("p", { class: "small muted" }, `Zuletzt geändert am ${fmtDate(x.at.slice(0, 10))} von ${x.by}.`));
  };
  draw(l);
  return h("div", { class: "card", id: "eb-lehrstoff" }, h("h2", {}, "Lehrstoff der Woche"),
    h("p", { class: "small muted" }, "Was gerade in der Schule dran ist, wird eingeschaltet und bekommt einen festen Teil des Tagestrainings (Standard: ein Viertel, einstellbar unter Einstellungen)."),
    field("Unterthemen oder Themen, mit Komma getrennt", input),
    h("details", { class: "eb-help" }, h("summary", {}, "So schreibst du es"),
      h("ul", { class: "small" },
        h("li", {}, "„Kürzen, Erweitern“ – diese Unterthemen kommen öfter."),
        h("li", {}, "„Kürzen:leicht“ – zusätzlich die Stufe festlegen (leicht, mittel oder schwer)."),
        h("li", {}, "„-Sachaufgaben“ – ein Minus davor schaltet ein Unterthema aus."),
        h("li", {}, "Der Schwerpunkt der Vorwoche bleibt eingeschaltet, aber mit normalem Gewicht."))),
    info,
    h("div", { class: "actions" }, btn("Übernehmen", async () => {
      const r = await api("parent/lehrstoff", { method: "POST", body: { text: input.value } }); draw(r); return "Lehrstoff übernommen, gilt ab sofort";
    }, { done: "Übernommen" })));
}

/** 0.1.33: Lehrstoff automatisch aus dem Klassenbuch – nur anzeigen. */
function lehrstoffAutoCard(l) {
  const on = l.on || [];
  return h("div", { class: "card", id: "eb-lehrstoff" }, h("h2", {}, "Lehrstoff der Woche"),
    h("p", { class: "small muted" }, "Kommt automatisch aus dem EduPage-Klassenbuch: Was in den letzten 7 Tagen in Mathe dran war, ist Schwerpunkt und bekommt einen festen Teil des Tagestrainings. Aktualisiert werktags nach dem Abruf ab 15 Uhr."),
    on.length
      ? h("p", { class: "small" }, h("strong", {}, "Schwerpunkt: "), on.map((e) => `${e.name} (${e.topic}${e.level ? ", " + LEVEL_WORD[e.level] : ""})`).join(" · "))
      : h("p", { class: "small muted" }, "Noch kein Mathe-Stoff aus dem Klassenbuch."),
    l.at ? h("p", { class: "small muted" }, `Zuletzt geändert am ${fmtDate(l.at.slice(0, 10))} von ${l.by}.`) : null,
    h("p", { class: "small muted" }, "Abschalten unter Fächer & Lernplan → Klassenbuch."));
}

const REVIEW_STATUS = { open: ["kommt noch", "warn"], done: ["ausgebügelt", "ok"], dropped: ["aufgegeben", "bad"] };

function fehlerheftCard(f, fach) {
  const card = h("div", { class: "card" }, h("h2", {}, "Fehlerheft"),
    h("div", { class: "eb-stats" },
      h("div", { class: "eb-stat" }, h("strong", {}, f.open), h("span", {}, "offen"), f.due ? h("span", { class: "small muted" }, `${f.due} heute fällig`) : null),
      h("div", { class: "eb-stat ok" }, h("strong", {}, f.done), h("span", {}, "ausgebügelt")),
      h("div", { class: "eb-stat" + (f.dropped ? " bad" : "") }, h("strong", {}, f.dropped || 0), h("span", {}, "aufgegeben"))),
    h("details", { class: "eb-help" }, h("summary", {}, "Wie funktioniert das Fehlerheft?"),
      h("p", { class: "small muted" }, `Was beim ersten Versuch nicht geklappt hat, kommt mit neuen Zahlen wieder: nach ${(f.stages || [1, 3, 7]).join(", ").replace(/, (\d+)$/, " und $1")} Tagen. Erst wenn es ${f.rounds || 3}-mal hintereinander klappt, ist die Aufgabe ausgebügelt. Geht es wieder schief, beginnt es von vorn. Nach 3 Fehlversuchen gibt die App sie auf und das Thema solltet ihr zusammen anschauen. Was schon ein- oder zweimal geklappt hat, kommt zuerst dran. Was nach 4 Wochen noch nie geklappt hat (spätestens nach 8 Wochen alles), geht ins normale Üben zurück, damit das Heft nicht immer voller wird.`)));
  const other = Object.values(fach || {});
  if (other.length) {
    card.append(h("p", { class: "small muted", style: { marginTop: "10px" } }, "Andere Fächer: Falsch beantwortete Fragen kommen nach 1, 3 und 7 Tagen wieder, die Antworten neu gemischt."),
      stack(h("table", { class: "report-subjects" }, h("thead", {}, h("tr", {}, ["Fach", "offen", "fällig", "ausgebügelt", "aufgegeben"].map((x) => h("th", {}, x)))),
        h("tbody", {}, other.map((x) => h("tr", {}, h("td", {}, x.name), h("td", {}, x.open), h("td", {}, x.due), h("td", {}, x.done), h("td", {}, x.dropped)))))));
  }
  if (f.recent && f.recent.length) {
    card.append(h("details", {}, h("summary", {}, "Letzte Einträge"),
      h("div", { class: "scroll" }, stack(h("table", {}, h("thead", {}, h("tr", {}, ["Datum", "Unterthema", "Aufgabe", "Stand"].map((x) => h("th", {}, x)))), h("tbody", {}, f.recent.map((r) => h("tr", {},
        h("td", { class: "small nowrap" }, fmtDate(r.created_at.slice(0, 10))),
        h("td", { class: "small" }, r.subtopic),
        h("td", { class: "small", html: mathHTML(r.prompt) }),
        h("td", {}, h("span", { class: "badge " + REVIEW_STATUS[r.status][1] }, REVIEW_STATUS[r.status][0]),
          r.status === "open" ? h("span", { class: "small muted" }, ` Runde ${(r.stage || 0) + 1} von ${f.rounds || 3}, ab ${fmtDate(r.due_day)}`) : null)))))))));
  }
  return card;
}

function fachNotTaughtCard(items) {
  const card = h("div", { class: "card" }, h("h2", {}, "Andere Fächer: noch nicht im Unterricht"),
    h("p", { class: "small muted" }, `${kid()} hat diese Themen als „Hatten wir noch nicht“ gemeldet. Sie sind pausiert und kommen erst wieder, wenn du sie freigibst.`));
  const list = h("div", {});
  const draw = (rows) => {
    list.innerHTML = "";
    if (!rows.length) { list.append(empty("✅", "Nichts mehr pausiert.")); return; }
    rows.forEach((x) => list.append(h("div", { class: "nt-row" },
      h("div", {}, h("strong", {}, `${x.subject_name}: ${x.topic_name}`), h("span", { class: "muted" }, ` · ${x.count}× gemeldet, zuletzt ${fmtDate(x.last.slice(0, 10))}`),
        h("ul", { class: "small" }, x.examples.map((e) => h("li", {}, e)))),
      btn("Jetzt im Unterricht, wieder freigeben", async () => {
        const r = await api(`parent/katalog/${x.subject}/topics/${encodeURIComponent(x.topic)}/reactivate`, { method: "POST" });
        setTimeout(() => draw(r.open), 900); return `${x.topic_name} ist wieder aktiv`;
      }, { done: "Freigegeben" }))));
  };
  draw(items);
  card.append(list);
  return card;
}

function notTaughtCard(items) {
  const card = h("div", { class: "card" }, h("h2", {}, "Noch nicht im Unterricht"),
    h("p", { class: "small muted" }, `${kid()} hat diese Unterthemen als „Hatten wir noch nicht“ gemeldet. Sie sind pausiert und kommen erst wieder, wenn du sie freigibst.`));
  const list = h("div", {});
  const draw = (rows) => {
    list.innerHTML = "";
    if (!rows.length) { list.append(empty("✅", "Nichts mehr pausiert.")); return; }
    rows.forEach((x) => list.append(h("div", { class: "nt-row" },
      h("div", {}, h("strong", {}, x.subtopic), h("span", { class: "muted" }, ` · ${x.topic} · ${x.count}× gemeldet, zuletzt ${fmtDate(x.last.slice(0, 10))}`),
        h("ul", { class: "small" }, x.examples.map((e) => h("li", { html: mathHTML(e) })))),
      btn("Jetzt im Unterricht, wieder aktivieren", async () => {
        const r = await api(`parent/not_taught/${encodeURIComponent(x.subtopic_id)}/reactivate`, { method: "POST" });
        setTimeout(() => draw(r.open), 900); return `${x.subtopic} ist wieder aktiv`;
      }, { done: "Aktiviert" }))));
  };
  draw(items);
  card.append(list);
  return card;
}

// ---------------------------------------------------------------- Ergebnisse

export async function pResults(root) {
  const today = localToday();
  let start = addDays(mondayOf(today), -21), end = addDays(mondayOf(today), 6);
  const box = h("div", {});
  const from = h("input", { type: "date", value: start, onchange: (e) => { start = e.target.value; mark(); load(); } });
  const to = h("input", { type: "date", value: end, onchange: (e) => { end = e.target.value; mark(); load(); } });
  const RANGES = [["Diese Woche", 0], ["4 Wochen", 3], ["3 Monate", 12]];
  const chips = RANGES.map(([label, weeks]) => h("button", { class: "eb-chip", type: "button", "data-weeks": weeks, onclick: () => {
    start = addDays(mondayOf(today), -7 * weeks); end = addDays(mondayOf(today), 6); from.value = start; to.value = end; mark(); load();
  } }, label));
  const mark = () => chips.forEach((c) => c.classList.toggle("on", start === addDays(mondayOf(today), -7 * Number(c.dataset.weeks)) && end === addDays(mondayOf(today), 6)));
  mark();
  root.append(h("div", { class: "card eb-range" }, h("h2", {}, "Zeitraum"),
    h("div", { class: "eb-chips", role: "group", "aria-label": "Schnellauswahl" }, chips),
    h("div", { class: "eb-grid2" }, field("Von", from), field("Bis", to))), box);
  async function load() {
    box.replaceChildren(h("p", { class: "muted eb-loading" }, "Lade Ergebnisse …"));
    const [days, stats] = await Promise.all([api(`parent/days?start=${start}&end=${end}`), api(`parent/stats?start=${start}&end=${end}`)]);
    box.innerHTML = "";
    box.append(h("div", { class: "card" }, h("h2", {}, "Tagesergebnisse und Lernzielkontrollen"),
      h("p", { class: "small muted" }, "Neueste zuerst. Über „Details“ siehst du jede Aufgabe mit allen Antworten."), sessionTable(days.slice().reverse())));
    box.append(h("div", { class: "card" }, h("h2", {}, "Erfolgsquoten pro Thema und Unterthema"),
      h("p", { class: "small muted" }, "„Erstversuch“: gleich richtig. „Nach Nachbearbeitung“: am Ende richtig. Die Stufe zeigt, wie schwer die Aufgaben gerade sind."), topicTable(stats.topics)));
    box.append(errorTypesCard(stats.error_types || [], "Fehlerarten"));
  }
  await load();
  root.append(await blitzCardParent());
}

async function blitzCardParent() {
  const b = await api("parent/blitz");
  const card = h("div", { class: "card" }, h("h2", {}, "⚡ Blitzrunde Einmaleins"),
    h("p", { class: "small muted" }, `Freiwillig, ohne Sterne, ${b.seconds} Sekunden. Rekord: ${b.best ? b.best.correct + " richtig (" + fmtDate(b.best.day, true) + ")" : "noch keiner"}.`));
  if (!b.rounds.length) { card.append(empty("⚡", `${kid()} hat noch keine Blitzrunde gespielt.`, "Die Blitzrunde ist freiwillig und erscheint beim Kind unter „Blitzrunde“.")); return card; }
  if (b.weeks.length) {
    card.append(h("h3", {}, "Pro Woche"), h("div", { class: "scroll" }, stack(h("table", {},
      h("thead", {}, h("tr", {}, ["Woche ab", "Runden", "Bestes Ergebnis", "Durchschnitt"].map((x) => h("th", {}, x)))),
      h("tbody", {}, b.weeks.map((w) => h("tr", {}, h("td", {}, fmtDate(w.first_day, true)), h("td", {}, w.n), h("td", {}, w.best), h("td", {}, String(w.avg).replace(".", ",")))))))));
  }
  card.append(h("h3", {}, "Letzte Runden"), h("div", { class: "scroll" }, stack(h("table", {},
    h("thead", {}, h("tr", {}, ["Tag", "Uhrzeit", "Richtig", "Falsch", "Dauer", ""].map((x) => h("th", {}, x)))),
    h("tbody", {}, b.rounds.map((r) => h("tr", {}, h("td", {}, fmtDate(r.day, true)), h("td", {}, r.started_at.slice(11, 16)),
      h("td", {}, r.correct), h("td", {}, r.wrong), h("td", {}, `${r.seconds} s`), h("td", {}, r.record ? h("span", { class: "badge ok" }, "Rekord") : ""))))))));
  return card;
}

export async function pSession(root, id) {
  const s = await api(`parent/session/${id}`);
  const r = s.result || {};
  root.append(h("div", { class: "card" }, h("a", { class: "btn ghost sm", href: "#/eltern/ergebnisse" }, "← Zurück zu den Ergebnissen"),
    h("h2", {}, `${KIND[s.kind]} am ${fmtDate(s.day, true)}`),
    h("p", {}, `Status: ${status[s.status]} · Erstversuch ${s.first_correct}/${s.total} · nach Nachbearbeitung ${s.final_correct}/${s.total}` +
      (r.grade ? ` · Stufe: ${r.grade}` : "") + (r.success !== undefined ? (r.success ? " · Stern" : " · kein Stern") : "")),
    timingLine(s.timing),
    s.plan ? h("details", {}, h("summary", {}, "Wie wurde die Serie zusammengestellt?"), h("ul", {}, (s.plan.explain || []).map((x) => h("li", {}, x)))) : null));
  if (s.kind === "placement" && (r.placement || r.levels)) {
    const rows = r.placement || Object.entries(r.levels).map(([topic, level]) => ({ topic, level, level_name: LEVEL[level] }));
    root.append(h("div", { class: "card" }, h("h2", {}, "Ergebnis der Einstufung"),
      h("p", { class: "small muted" }, "Pro Thema zählt der erste Versuch: ab 90 % richtig Stufe schwer, ab 50 % mittel, sonst leicht. Die Stufe gilt für alle Unterthemen des Themas und passt sich danach automatisch an."),
      stack(h("table", {}, h("thead", {}, h("tr", {}, ["Thema", "Richtig im Erstversuch", "Eingestuft als"].map((x) => h("th", {}, x)))),
        h("tbody", {}, rows.map((x) => h("tr", {}, h("td", {}, x.topic),
          h("td", {}, x.total ? `${x.correct} von ${x.total}` : "–"),
          h("td", {}, h("span", { class: "badge" }, x.level_name || LEVEL[x.level] || "–"))))))),
      h("p", { class: "small muted" }, "Die aktuelle Stufe jedes Unterthemas siehst du unter Fächer & Lernplan → Mathe-Themen.")));
  }
  const tbl = h("table", { class: "eb-tasks" },
    h("thead", {}, h("tr", {}, ["#", "Thema", "Aufgabe", "Lösung", "Antworten", "Zeit", "Erstversuch", "Am Ende"].map((x) => h("th", {}, x)))),
    h("tbody", {}, s.tasks.map((t) => h("tr", {},
      h("td", {}, t.retry_of ? `N${t.pos + 1}` : t.pos + 1),
      h("td", { class: "small" }, t.topic_name, h("br"), h("span", { class: "muted" }, `${t.subtopic_name} · ${t.level_name}`)),
      h("td", { html: mathHTML(t.prompt) }),
      h("td", {}, math(t.solution || "")),
      h("td", { class: "small" }, t.history.length ? null : h("span", { class: "muted" }, "nicht bearbeitet"),
        t.history.map((a) => h("div", {}, `${a.n}. `, fmtAnswer(a.answer), " ", h("span", { class: "badge " + (a.status === "correct" ? "ok" : "bad") }, a.status === "correct" ? "richtig" : a.status === "form" ? "Form" : "falsch"))),
        t.hints.length ? h("div", { class: "muted" }, `${t.hints.length} Hinweis${t.hints.length > 1 ? "e" : ""} gezeigt`) : null),
      h("td", { class: "small nowrap" }, !t.time ? "–" : t.time.pause && !t.time.seconds ? "nach Pause" : fmtDur(t.time.seconds),
        t.time && t.time.pause && t.time.seconds ? h("div", { class: "muted" }, "+ Pause") : null),
      h("td", {}, t.first_correct == null ? "" : t.first_correct ? "✓" : "✗"),
      h("td", {}, t.final_correct == null ? "" : t.final_correct ? "✓" : "✗")))));
  root.append(h("div", { class: "card" }, h("h2", {}, "Alle Aufgaben"),
    h("p", { class: "small muted" }, "„N“ vor der Nummer heißt Nachbearbeitung: eine falsche Aufgabe kam am Ende noch einmal."),
    h("div", { class: "scroll" }, stack(tbl))));
  if (s.not_taught && s.not_taught.length) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Als „Hatten wir noch nicht“ gemeldet"),
      h("p", { class: "small muted" }, "Diese Aufgaben wurden durch andere ersetzt und zählen nicht."),
      stack(h("table", {}, h("thead", {}, h("tr", {}, ["#", "Unterthema", "Aufgabe", "Versuche vorher", "Uhrzeit"].map((x) => h("th", {}, x)))),
        h("tbody", {}, s.not_taught.map((x) => h("tr", {}, h("td", {}, x.pos + 1), h("td", {}, x.subtopic),
          h("td", { html: mathHTML(x.prompt) }), h("td", {}, x.attempts), h("td", {}, fmtClock(x.at)))))))));
  }
}

function fmtDur(sec) {
  if (sec == null) return "–";
  if (sec < 60) return `${sec} s`;
  const m = Math.floor(sec / 60), r = sec % 60;
  if (m < 60) return r ? `${m} min ${r} s` : `${m} min`;
  return `${Math.floor(m / 60)} h ${m % 60} min`;
}

function fmtClock(iso) {
  return iso ? new Date(iso).toLocaleTimeString("de-DE", { hour: "2-digit", minute: "2-digit" }) : "";
}

function timingLine(t) {
  if (!t || t.active_seconds == null) return null;
  const parts = [`Bearbeitungszeit: ${fmtDur(t.active_seconds)}`];
  if (t.pauses) parts.push(`${t.pauses} Pause${t.pauses > 1 ? "n" : ""} über 10 min nicht mitgezählt`);
  parts.push(`${fmtClock(t.started_at)} bis ${fmtClock(t.completed_at) || "noch offen"} Uhr`);
  return h("p", { class: "small muted" }, parts.join(" · "));
}

function fmtAnswer(a) {
  if (a.tick !== undefined || a.points || a.deg !== undefined) return boardAnswerText(a);   // 0.1.37: Ziehen und Setzen
  if (a.q !== undefined) return `${a.q} Rest ${a.r || 0}`;
  if (a.choice) return a.choice;
  return a.text || "";
}

// ---------------------------------------------------------------- Themen

export async function pTopics(root) {
  const data = await api("parent/config");
  const cfg = structuredClone(data.config);
  const cat = data.catalog;
  let mode = "next_day";
  const previewBox = h("div", {});

  // Hinweis „noch nicht gespeichert“, sobald etwas geändert wurde
  const unsaved = h("div", { class: "eb-unsaved hide", role: "status" },
    h("span", {}, "Änderungen noch nicht gespeichert"),
    h("button", { class: "btn sm", type: "button", onclick: () => modeBox.scrollIntoView({ behavior: "smooth", block: "start" }) }, "Zum Speichern"));
  const dirty = () => unsaved.classList.remove("hide");

  const ensure = (tid) => (cfg.topics[tid] ||= { status: "inactive", weight: 1, count: null, difficulty: "auto", subtopics: {} });
  const ensureSub = (tid, sid) => (ensure(tid).subtopics[sid] ||= { status: "inactive", difficulty: "auto", weight: 1 });
  const WEIGHTS = [[0.5, "seltener"], [1, "normal"], [2, "2× so oft"], [3, "3× so oft"]];
  const wsel = (value, onchange) => h("select", { onchange: (e) => { onchange(Number(e.target.value)); preview(); } },
    WEIGHTS.map(([k, v]) => h("option", { value: k, selected: Number(value ?? 1) === k }, v)),
    WEIGHTS.some(([k]) => k === Number(value ?? 1)) ? null : h("option", { value: value, selected: true }, `${value}×`));

  let first = true;
  const preview = async () => {
    if (!first) dirty();
    first = false;
    previewBox.innerHTML = "";
    try {
      const p = await api("parent/config/preview", { method: "POST", body: { config: cfg } });
      const d = p.daily;
      if (d.error) { previewBox.append(h("p", { class: "err" }, d.error)); return; }
      const names = Object.fromEntries(cat.map((t) => [t.id, t.name]));
      previewBox.append(h("div", { class: "plan-preview" }, h("strong", {}, "So sähe ein Tagestraining aus: "), Object.entries(d.topics).map(([k, v]) => `${names[k] || k} ${v}`).join(" · "),
        h("details", {}, h("summary", { class: "small" }, "Rechenweg"), h("ul", { class: "small" }, d.explain.map((x) => h("li", {}, x))))));
    } catch (err) { previewBox.append(h("p", { class: "err" }, err.message)); }
  };

  const sel = (value, onchange) => h("select", { onchange: (e) => { onchange(e.target.value); preview(); } },
    Object.entries(LEVEL).map(([k, v]) => h("option", { value: k, selected: String(value) === k }, v)));
  const sw = (checked, onchange, label) => h("label", { class: "switch", title: label },
    h("input", { type: "checkbox", checked, "aria-label": label, onchange: (e) => { onchange(e.target.checked); preview(); } }), h("span"));

  const list = h("div", {});
  for (const t of cat.filter((x) => !x.archived)) {
    const tc = ensure(t.id);
    const subs = t.subtopics.filter((x) => !x.archived);
    const box = h("div", { class: "topic eb-topic" + (tc.status === "active" ? "" : " off") });
    const body = h("div", { class: "eb-topic-body" });
    const countSubs = () => subs.filter((s) => ensureSub(t.id, s.id).status === "active").length;
    const info = h("span", { class: "small muted" });
    const setInfo = () => { info.textContent = `Klasse ${t.grades || t.grade} · ${countSubs()} von ${subs.length} Unterthemen an`; };
    setInfo();
    // Ausgeschaltete Themen sind zugeklappt, damit die Liste übersichtlich bleibt.
    const open = (v) => { box.classList.toggle("closed", !v); toggle.setAttribute("aria-expanded", String(v)); toggle.textContent = v ? "Zuklappen ▴" : "Einstellen ▾"; };
    const toggle = h("button", { class: "btn ghost sm eb-toggle", type: "button", onclick: () => open(box.classList.contains("closed")) });
    box.append(h("div", { class: "eb-topic-head" },
      sw(tc.status === "active", (v) => { tc.status = v ? "active" : "inactive"; box.classList.toggle("off", !v); if (v) open(true); }, `${t.name} aktiv`),
      h("div", { class: "eb-topic-name" }, h("strong", {}, t.name), " ",
        t.supported ? null : h("span", { class: "badge warn" }, "noch nicht unterstützt"), h("br"), info),
      toggle));
    if (t.description) body.append(h("div", { class: "small muted" }, t.description));
    body.append(h("div", { class: "eb-grid3" },
      field("Gewicht", h("input", { type: "number", min: 0, step: 5, value: tc.weight, onchange: (e) => { tc.weight = Number(e.target.value) || 0; preview(); } }), "Anteil im Vergleich zu den anderen Themen"),
      field("Feste Anzahl", h("input", { type: "number", min: 0, max: 20, placeholder: "–", value: tc.count ?? "", onchange: (e) => { tc.count = e.target.value === "" ? null : Number(e.target.value); preview(); } }), "Leer = nach Gewicht"),
      field("Schwierigkeit", sel(tc.difficulty, (v) => { tc.difficulty = v; }), "„automatisch“ passt sich an")));
    for (const s of subs) {
      const sc = ensureSub(t.id, s.id);
      body.append(h("div", { class: "sub eb-sub" },
        sw(sc.status === "active", (v) => { sc.status = v ? "active" : "inactive"; setInfo(); }, `${s.name} aktiv`),
        h("span", { class: "nm" }, s.name, " ", s.supported ? h("span", { class: "badge" }, `Stufe jetzt: ${LEVEL[s.level]}`) : h("span", { class: "badge warn" }, "noch nicht unterstützt")),
        h("label", { class: "inline small" }, "Häufigkeit ", wsel(sc.weight, (v) => { sc.weight = v; })),
        h("label", { class: "inline small" }, "Schwierigkeit ", sel(sc.difficulty, (v) => { sc.difficulty = v; })),
        s.builtin ? null : h("button", { class: "btn ghost sm", type: "button", onclick: (e) => run(e.currentTarget, async () => {
          if (!confirm(`Unterthema „${s.name}“ archivieren?`)) return false;
          await api(`parent/subtopics/${s.id}`, { method: "PATCH", body: { archived: true } }); setTimeout(rerender, 700);
        }, "Archiviert") }, "Archivieren")));
    }
    body.append(h("div", { class: "row", style: { marginTop: "8px" } },
      h("button", { class: "btn ghost sm", type: "button", onclick: () => addSub(t, body) }, "+ Unterthema"),
      t.builtin ? null : h("button", { class: "btn ghost sm", type: "button", onclick: (e) => run(e.currentTarget, async () => {
        if (!confirm(`Thema „${t.name}“ archivieren? Ergebnisse bleiben erhalten.`)) return false;
        await api(`parent/topics/${t.id}`, { method: "PATCH", body: { archived: true } }); setTimeout(rerender, 700);
      }, "Archiviert") }, "Thema archivieren")));
    box.append(body);
    open(tc.status === "active");
    list.append(box);
  }
  const allBtns = h("div", { class: "row eb-topic-tools" },
    h("button", { class: "btn ghost sm", type: "button", onclick: () => list.querySelectorAll(".eb-topic.closed .eb-toggle").forEach((b) => b.click()) }, "Alle aufklappen"),
    h("button", { class: "btn ghost sm", type: "button", onclick: () => list.querySelectorAll(".eb-topic:not(.closed) .eb-toggle").forEach((b) => b.click()) }, "Alle zuklappen"));

  // Automatik
  if (cfg.auto === undefined) cfg.auto = true;
  const autoBox = h("div", { class: "card" }, h("h2", {}, "Automatischer Plan"),
    h("label", { class: "inline eb-check" }, h("input", { type: "checkbox", checked: cfg.auto, onchange: (e) => { cfg.auto = e.target.checked; preview(); } }),
      `Aufgaben täglich nach ${kidGen()} Ergebnissen verteilen (empfohlen)`),
    h("p", { class: "small muted" }, "Unsichere Unterthemen kommen öfter, sichere seltener, lange nicht geübte kommen wieder. Deine Gewichte, festen Anzahlen und die Häufigkeit pro Unterthema werden dabei mit eingerechnet. Ausgeschaltet gilt nur deine feste Verteilung."));

  // Freitag
  const fr = cfg.friday ||= { mode: "practiced", weights: {} };
  const frBox = h("div", { class: "card" }, h("h2", {}, "Lernzielkontrolle am Freitag"),
    h("p", { class: "small muted" }, "Welche Themen in der Kontrolle am Freitag vorkommen."),
    h("label", { class: "inline eb-check" }, h("input", { type: "radio", name: "frm", checked: fr.mode === "practiced", onchange: () => { fr.mode = "practiced"; frW.classList.add("hide"); dirty(); } }), `Themen, die ${kid(false)} diese Woche tatsächlich geübt hat (empfohlen)`),
    h("label", { class: "inline eb-check" }, h("input", { type: "radio", name: "frm", checked: fr.mode === "custom", onchange: () => { fr.mode = "custom"; frW.classList.remove("hide"); dirty(); } }), "Eigene Gewichtung"));
  const frW = h("div", { class: "eb-grid3 " + (fr.mode === "custom" ? "" : "hide") },
    cat.filter((t) => !t.archived).map((t) => field(t.name,
      h("input", { type: "number", min: 0, step: 5, value: fr.weights[t.id] ?? 0, onchange: (e) => { fr.weights[t.id] = Number(e.target.value) || 0; dirty(); } }))));
  frBox.append(frW);

  // Übernahme
  const eff = data.effective;
  const saveBtn = h("button", { class: "btn", type: "button", onclick: (e) => run(e.currentTarget, async () => {
    const r = await api("parent/config", { method: "POST", body: { config: cfg, mode } });
    unsaved.classList.add("hide");
    setTimeout(rerender, 1200);
    return `Gespeichert, gültig ab ${fmtDate(r.effective_from, true)}` + (r.regenerated ? `, ${r.regenerated} Aufgaben neu zusammengestellt` : "");
  }) }, "Änderungen speichern");
  const modeBox = h("div", { class: "card eb-save" }, h("h2", {}, "Änderungen übernehmen"),
    h("p", { class: "small muted" }, "Ab wann sollen deine Änderungen gelten?"),
    h("div", { class: "eb-radios" }, [["immediate", "Sofort", `für noch nicht begonnene Aufgaben (ab ${fmtDate(eff.immediate)})`],
      ["next_day", "Ab dem nächsten Lerntag", fmtDate(eff.next_day)],
      ["next_week", "Ab der kommenden Woche", fmtDate(eff.next_week)]].map(([m, label, sub]) =>
      h("label", { class: "eb-radio" }, h("input", { type: "radio", name: "mode", checked: m === mode, onchange: () => { mode = m; } }),
        h("span", {}, h("strong", {}, label), h("span", { class: "small muted" }, ` · ${sub}`))))),
    h("p", { class: "small muted" }, "Bereits begonnene Aufgaben, laufende Lernzielkontrollen und gespeicherte Ergebnisse bleiben immer unverändert. Eine neue Änderung ersetzt eine noch nicht gültige, geplante Änderung."),
    previewBox,
    h("div", { class: "actions" }, saveBtn));

  const addBox = h("div", { class: "card" }, h("h2", {}, "Neues Thema anlegen"),
    h("p", { class: "small muted" }, "Ein neues Thema ist erst in automatischen Übungen dabei, wenn ein Unterthema einen geprüften Aufgabentyp hat. Sonst steht dort „noch nicht unterstützt“."),
    (() => {
      const n = h("input", { type: "text", placeholder: "z. B. Prozentrechnung" });
      const d = h("input", { type: "text", placeholder: "optional" });
      const g = h("input", { type: "number", value: 7, min: 1, max: 13 });
      return h("div", {}, h("div", { class: "eb-grid3" }, field("Name", n), field("Beschreibung", d), field("Klasse", g)),
        h("div", { class: "actions" }, btn("Thema anlegen", async () => {
          await api("parent/topics", { method: "POST", body: { name: n.value, description: d.value, grade: Number(g.value) } });
          setTimeout(rerender, 900); return "Thema angelegt (zunächst aus)";
        }, { done: "Angelegt" })));
    })());

  const versions = h("div", { class: "card" }, h("h2", {}, "Änderungsverlauf"),
    data.versions.length ? h("div", { class: "scroll" }, stack(h("table", { class: "eb-versions" }, h("thead", {}, h("tr", {}, ["Gültig ab", "Änderung", "Von"].map((x) => h("th", {}, x)))),
      h("tbody", {}, data.versions.map((v) => h("tr", {}, h("td", { class: "nowrap" }, fmtDate(v.effective_from, true)), h("td", { class: "small" }, v.note || ""), h("td", { class: "small muted" }, `${v.created_by}, ${v.created_at.slice(0, 16).replace("T", " ")}`)))))))
      : empty("🕓", "Noch keine Änderungen gespeichert."));

  root.append(h("div", { class: "card" }, h("h2", {}, "Themen, Gewichtung und Schwierigkeit"),
    h("p", { class: "small muted" }, "Schalte ein, was geübt werden soll. Ausgeschaltete Themen sind zugeklappt."),
    h("details", { class: "eb-help" }, h("summary", {}, "Wie wirken Gewicht, Anzahl und Häufigkeit?"),
      h("ul", { class: "small" },
        h("li", {}, "Gewichte sind relativ: 50/30/20 oder 5/3/2 ergeben dasselbe."),
        h("li", {}, "Eine feste Anzahl hat Vorrang vor dem Gewicht."),
        h("li", {}, "Die Häufigkeit eines Unterthemas verteilt die Aufgaben innerhalb des Themas, z. B. „Schriftlich 3× so oft“."),
        h("li", {}, "Eine von Hand gesetzte Schwierigkeit hat Vorrang vor der Automatik."))),
    allBtns, list),
  autoBox, frBox, modeBox, addBox, versions, unsaved);
  preview();

  async function addSub(t, body) {
    const gens = data.generators.filter((g) => g.supported);
    const dlg = h("div", { class: "eb-add" });
    const n = h("input", { type: "text", placeholder: "Name des Unterthemas" });
    const g = h("select", {}, h("option", { value: "" }, "noch kein Aufgabentyp (noch nicht unterstützt)"), gens.map((x) => h("option", { value: x.id }, `${x.title}`)));
    dlg.append(h("h3", {}, `Neues Unterthema für ${t.name}`), h("div", { class: "eb-grid2" }, field("Name", n), field("Aufgabentyp", g)),
      h("div", { class: "actions" }, btn("Unterthema anlegen", async () => {
        await api(`parent/topics/${t.id}/subtopics`, { method: "POST", body: { name: n.value, generator: g.value || null } });
        setTimeout(rerender, 900); return "Unterthema angelegt (zunächst aus)";
      }, { done: "Angelegt" }),
      h("button", { class: "btn ghost sm", type: "button", onclick: () => dlg.remove() }, "Abbrechen")));
    body.prepend(dlg);
    n.focus();
  }

  function rerender() { root.innerHTML = ""; pTopics(root); }
}

// ---------------------------------------------------------------- Wochenplan

export async function pPlan(root, weekStart) {
  const today = localToday();
  let mon = weekStart || mondayOf(today);
  const box = h("div", {});
  root.append(box);
  const cfg = await api("parent/config");
  const topics = cfg.catalog.filter((t) => !t.archived && t.supported);

  async function load() {
    box.innerHTML = "";
    const fri = addDays(mon, 4);
    const [p, auto, done] = await Promise.all([api(`parent/plans?start=${mon}&end=${addDays(mon, 6)}`), api(`parent/plans/preview?start=${mon}`),
      api(`parent/days?start=${mon}&end=${addDays(mon, 6)}`)]);
    const names = Object.fromEntries(cfg.catalog.map((t) => [t.id, t.name]));
    const subNames = Object.fromEntries(cfg.catalog.flatMap((t) => t.subtopics.map((s) => [s.id, s.name])));
    box.append(h("div", { class: "card" },
      h("div", { class: "row", style: { flexWrap: "nowrap" } },
        h("button", { class: "btn ghost sm", "aria-label": "Vorige Woche", onclick: () => { mon = addDays(mon, -7); load(); } }, "←"),
        h("strong", { style: { flex: "1", textAlign: "center" } }, `Woche ${fmtDate(mon, true)} bis ${fmtDate(fri, true)}`),
        h("button", { class: "btn ghost sm", "aria-label": "Nächste Woche", onclick: () => { mon = addDays(mon, 7); load(); } }, "→")),
      h("div", { class: "row", style: { marginTop: "10px", justifyContent: "center" } },
        h("button", { class: "btn soft sm", type: "button", title: "Übernimmt den eigenen Tagesplan vom Montag für Dienstag bis Donnerstag", onclick: (e) => run(e.currentTarget, copyWeek, "Übertragen") }, "Montag-Plan auf Di–Do übertragen"))));
    box.append(h("div", { class: "card" }, h("h2", {}, auto.auto ? "Automatischer Wochenplan" : "Wochenplan"),
      h("p", { class: "small muted" }, auto.auto
        ? `Die App stellt jeden Tag nach ${kidGen()} Ergebnissen zusammen: Unsicheres öfter, Sicheres seltener, lange nicht Geübtes kommt wieder. Ein eigener Tagesplan unten geht vor. Die Vorschau zeigt den heutigen Stand und ändert sich mit jedem Ergebnis.`
        : "Die Automatik ist aus (Mathe-Themen → Automatischer Plan). Es gilt die feste Gewichtung."),
      needsTable(auto.needs)));
    for (const d of p.days.slice(0, 5)) {
      const plan = p.plans[d.day];
      const prev = auto.days.find((x) => x.day === d.day);
      const free = p.free.find((f) => f.day === d.day);
      const weights = {};
      for (const t of topics) weights[t.id] = plan?.weights?.[t.id] ?? 0;
      const counts = {};
      for (const t of topics) counts[t.id] = plan?.counts?.[t.id] ?? "";
      const card = h("div", { class: "card" });
      const practiced = done.find((x) => x.day === d.day && (x.kind === "daily" || x.kind === "friday"));
      if (practiced) {
        // Vergangene bzw. begonnene Tage: zeigen, was wirklich geübt wurde, statt einer Vorschau
        const r = practiced.result || {};
        card.append(h("div", { class: "row" },
          h("h3", { style: { margin: 0 } }, longDate(d.day).replace(/\.\d{4}$/, ".")),
          h("span", { class: "badge brand" }, KIND[practiced.kind]),
          practiced.status === "open" ? h("span", { class: "badge" }, `in Arbeit: ${practiced.done} von ${practiced.total}`)
            : r.success === true ? h("span", { class: "badge ok" }, "Stern") : r.success === false ? h("span", { class: "badge warn" }, "kein Stern") : null,
          h("span", { class: "spacer" }),
          h("a", { class: "btn ghost sm", href: `#/eltern/serie/${practiced.id}` }, "Details")));
        const pt = practiced.plan || {};
        card.append(h("div", { class: "plan-preview" },
          h("div", {}, h("strong", {}, practiced.status === "open" ? "Aufgaben: " : "Geübt: "), Object.entries(pt.topics || {}).filter(([, v]) => v).map(([k, v]) => `${names[k] || k} ${v}`).join(" · ")),
          Object.entries(pt.subtopics || {}).map(([tid, subs]) => h("div", { class: "small muted" },
            h("span", { style: { fontWeight: 600 } }, `${names[tid] || tid}: `),
            Object.entries(subs).filter(([, n]) => n).map(([sid, n]) => `${subNames[sid] || sid} ${n}`).join(", ")))));
        if (practiced.status === "open") {
          // 0.1.38: aus Versehen angefangen? Der Tag lässt sich trotzdem lernfrei machen (ohne Stern, ohne Erinnerung).
          const unfreeP = free && free.source === "manual";
          const reasonP = h("input", { type: "text", placeholder: "Grund, z. B. krank, Ausflug", value: free?.reason || "", "aria-label": "Grund für lernfrei" });
          card.append(h("div", { class: "row" },
            free ? h("span", { class: "badge warn" }, `lernfrei: ${free.reason || "ja"}`) : null,
            h("div", { class: "eb-free" }, unfreeP ? null : reasonP,
              h("button", { class: "btn ghost sm", type: "button", onclick: (e) => run(e.currentTarget, async () => {
                await api(`parent/free/${d.day}`, { method: "PUT", body: { free: !free || free.source === "ha", reason: reasonP.value || "lernfrei" } }); setTimeout(load, 700);
                return unfreeP ? "Wieder ein Lerntag" : "Als lernfrei markiert";
              }, unfreeP ? "Aufgehoben" : "Markiert") }, unfreeP ? "Lernfrei aufheben" : "Trotzdem lernfrei machen"))),
            h("p", { class: "small muted" }, "Das angefangene Training wird dann nicht weitergeführt und zählt nicht als ausgefallen."));
        }
        box.append(card);
        continue;
      }
      const past = d.day < today;
      const reason = h("input", { type: "text", placeholder: "Grund, z. B. krank, Ausflug", value: free?.reason || "", "aria-label": "Grund für lernfrei" });
      const unfree = free && free.source === "manual";
      card.append(h("div", { class: "row" },
        h("h3", { style: { margin: 0 } }, longDate(d.day).replace(/\.\d{4}$/, ".")),
        d.weekday === 4 ? h("span", { class: "badge brand" }, "Lernzielkontrolle") : null,
        free ? h("span", { class: "badge warn" }, `lernfrei: ${free.reason || "ja"}${free.source === "ha" ? " (aus Home Assistant)" : ""}`) : null),
        h("div", { class: "eb-free" }, unfree ? null : reason,
          h("button", { class: "btn ghost sm", type: "button", onclick: (e) => run(e.currentTarget, async () => {
            await api(`parent/free/${d.day}`, { method: "PUT", body: { free: !free || free.source === "ha", reason: reason.value || "lernfrei" } }); setTimeout(load, 700);
            return unfree ? "Wieder ein Lerntag" : "Als lernfrei markiert";
          }, unfree ? "Aufgehoben" : "Markiert") }, unfree ? "Lernfrei aufheben" : "Als lernfrei markieren")));
      if (past) {
        if (!free) card.append(h("p", { class: "small muted" }, "An diesem Tag wurde nicht geübt."));
      } else if (prev && prev.topics) {
        card.append(h("div", { class: "plan-preview" },
          h("div", {}, h("strong", {}, plan ? "Mit deinem Tagesplan: " : d.weekday === 4 ? "Voraussichtlich: " : "Automatisch: "),
            Object.entries(prev.topics).map(([k, v]) => `${names[k] || k} ${v}`).join(" · ")),
          Object.entries(prev.subtopics).map(([tid, subs]) => h("div", { class: "small muted" },
            h("span", { style: { fontWeight: 600 } }, `${names[tid] || tid}: `),
            Object.entries(subs).map(([sid, n]) => `${subNames[sid] || sid} ${n}`).join(", "))),
          h("details", {}, h("summary", { class: "small" }, "Warum so?"), h("ul", { class: "small" }, prev.explain.map((x) => h("li", {}, x))))));
      } else if (prev && prev.error) {
        card.append(h("p", { class: "err small" }, prev.error));
      }
      if (past) {
        // kein Tagesplan mehr für vergangene Tage
      } else if (d.weekday < 4) {
        const inputs = topics.map((t) => h("div", { class: "eb-planrow" }, h("strong", {}, t.name),
          h("label", { class: "inline small" }, "Gewicht ", h("input", { type: "number", min: 0, step: 5, value: weights[t.id], title: "Gewicht", onchange: (e) => { weights[t.id] = Number(e.target.value) || 0; } })),
          h("label", { class: "inline small" }, "oder fest ", h("input", { type: "number", min: 0, max: 15, value: counts[t.id], placeholder: "–", title: "feste Anzahl", onchange: (e) => { counts[t.id] = e.target.value; } }))));
        card.append(h("details", plan ? { open: true } : {}, h("summary", { class: "small" }, plan ? "Eigener Plan für diesen Tag" : "Eigenen Tagesplan festlegen (überschreibt die Automatik)"),
          h("p", { class: "small muted" }, "Gewicht = Anteil im Vergleich zu den anderen Themen, eine feste Anzahl geht vor. 0 oder leer = Thema an diesem Tag nicht."),
          h("div", {}, inputs),
          h("div", { class: "actions" },
            btn("Tagesplan speichern", async () => {
              const c = Object.fromEntries(Object.entries(counts).filter(([, v]) => v !== "" && Number(v) > 0).map(([k, v]) => [k, Number(v)]));
              const w = Object.fromEntries(Object.entries(weights).filter(([, v]) => v > 0));
              await api(`parent/plans/${d.day}`, { method: "PUT", body: { plan: { weights: w, counts: c } } }); setTimeout(load, 900); return "Tagesplan gespeichert";
            }),
            plan ? btn("Zurück zur Automatik", async () => { await api(`parent/plans/${d.day}`, { method: "PUT", body: { plan: null } }); setTimeout(load, 900); return "Tagesplan entfernt"; }, { kind: "ghost", done: "Entfernt" }) : null)));
      } else {
        card.append(h("p", { class: "small muted" }, "Inhalte der Freitagskontrolle stellst du unter „Mathe-Themen“ ein."));
      }
      box.append(card);
    }
  }

  async function copyWeek() {
    const p = await api(`parent/plans?start=${mon}&end=${mon}`);
    const plan = p.plans[mon];
    if (!plan) { toast("Für Montag gibt es keinen eigenen Plan. Lege ihn zuerst beim Montag fest."); return false; }
    for (let i = 1; i <= 3; i++) await api(`parent/plans/${addDays(mon, i)}`, { method: "PUT", body: { plan: { weights: plan.weights, counts: plan.counts } } });
    setTimeout(load, 900);
    return "Plan auf Dienstag bis Donnerstag übertragen";
  }

  await load();
}

function needsTable(needs) {
  if (!needs.length) return empty("🧩", "Noch keine aktiven Themen.", "Schalte unter „Mathe-Themen“ ein, was geübt werden soll.");
  const label = (f) => f >= 2.5 ? h("span", { class: "badge bad" }, "viel üben") : f >= 1.5 ? h("span", { class: "badge warn" }, "öfter") : f < 1 ? h("span", { class: "badge ok" }, "seltener") : h("span", { class: "badge" }, "normal");
  return h("details", {}, h("summary", {}, "Übungsbedarf pro Unterthema"),
    h("div", { class: "scroll" }, stack(h("table", {},
      h("thead", {}, h("tr", {}, ["Thema", "Unterthema", "Stufe", "Bedarf", "Grund"].map((x) => h("th", {}, x)))),
      h("tbody", {}, needs.map((n) => h("tr", {}, h("td", {}, n.topic), h("td", {}, n.subtopic), h("td", {}, LEVEL[n.level]), h("td", {}, label(n.factor)), h("td", { class: "small muted" }, n.why))))))));
}

// ---------------------------------------------------------------- Sterne & Belohnungen

function nextWeekendDays() {
  const out = [];
  let d = new Date();
  for (let i = 0; i < 28 && out.length < 6; i++) {
    const wd = d.getDay();
    if (wd === 6 || wd === 0) out.push(new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10));
    d = new Date(d.getTime() + 86400000);
  }
  return out;
}

export async function pStars(root) {
  const d = await api("parent/stars");
  const s = d.summary;
  const subs = d.subjects || [];
  const subName = Object.fromEntries(subs.map((x) => [x.subject, x.subject_name]));
  const open = d.rewards.filter((r) => r.status === "earned" || r.status === "approved");
  const waiting = open.filter((r) => r.status === "earned").length;

  root.append(h("div", { class: "card eb-starhead" },
    h("div", {}, h("h2", {}, "Mathesterne"), starRow(s.progress, s.goal),
      h("p", { class: "eb-starline" }, h("strong", {}, `${s.progress} von ${s.goal}`), ` bis zur nächsten Belohnung · ${s.balance} ${s.balance === 1 ? "Stern" : "Sterne"} auf dem Konto`)),
    h("div", { class: "eb-stats" },
      h("div", { class: "eb-stat" + (waiting ? " warn" : "") }, h("strong", {}, waiting), h("span", {}, "zur Freigabe")),
      h("div", { class: "eb-stat" }, h("strong", {}, open.length - waiting), h("span", {}, "genehmigt")),
      h("div", { class: "eb-stat ok" }, h("strong", {}, d.rewards.filter((r) => r.status === "redeemed").length), h("span", {}, "eingelöst")))));

  const rw = h("div", { class: "card" }, h("h2", {}, "Belohnungen"),
    h("ol", { class: "eb-steps small" },
      h("li", {}, h("strong", {}, "Verdient: "), `nach 5 Sternen in einem Fach.`),
      h("li", {}, h("strong", {}, "Genehmigen: "), `du wählst den Tag für den ${names.reward || "Belohnungstag"}.`),
      h("li", {}, h("strong", {}, "Einlösen: "), "danach als eingelöst markieren, dabei werden 5 Sterne abgezogen.")),
    h("p", { class: "small muted" }, "Lernorbit verwaltet nur die Belohnung. Was am Belohnungstag erlaubt ist (z. B. mehr Spielzeit), gibst du selbst frei; die App schaltet nichts automatisch frei."));
  if (!open.length) rw.append(empty("🎁", "Gerade keine offenen Belohnungen.", `${kid()} braucht noch ${s.missing ?? s.goal - s.progress} ${(s.missing ?? 1) === 1 ? "Stern" : "Sterne"} in Mathe bis zur nächsten.`));
  for (const r of open) {
    const days = nextWeekendDays();
    if (r.wish_day && !days.includes(r.wish_day)) days.push(r.wish_day);
    const want = r.status === "approved" ? r.reward_day : r.wish_day;   // 0.1.36: Wunschtag des Kindes vorausgewählt
    const pick = h("select", { "aria-label": "Tag der Belohnung" }, days.map((x) => h("option", { value: x, selected: x === want },
      fmtDate(x, true) + (x === r.wish_day && r.status === "earned" ? " (Wunsch)" : ""))));
    const approved = r.status === "approved";
    rw.append(h("div", { class: "topic eb-reward " + (approved ? "ok" : "warn") },
      h("div", { class: "row" }, h("span", { class: "eb-reward-ico", "aria-hidden": "true" }, "🎁"),
        h("div", { style: { flex: 1, minWidth: "12em" } }, h("strong", {}, `${subName[r.subject_id] || "Mathematik"}: Belohnung Nr. ${r.seq}`),
          h("div", { class: "small muted" }, `verdient am ${fmtDate(r.earned_at, true)}`),
          !approved && r.wish_day ? h("div", { class: "small" }, `💭 ${kid()} wünscht sich ${fmtDate(r.wish_day, true)}`) : null),
        h("span", { class: "badge " + (approved ? "ok" : "warn") }, approved ? `genehmigt für ${fmtDate(r.reward_day, true)}` : "wartet auf deine Freigabe")),
      h("div", { class: "eb-reward-act" }, field(approved ? "Tag ändern" : "An welchem Tag?", pick),
        btn(approved ? "Tag ändern" : "Genehmigen", async () => {
          await api(`parent/rewards/${r.id}/approve`, { method: "POST", body: { day: pick.value } }); setTimeout(rerender, 900);
          return `Genehmigt für ${fmtDate(pick.value, true)}`;
        }, { kind: approved ? "soft" : "", done: "Genehmigt" }),
        approved ? btn("Als eingelöst markieren", async () => {
          if (!confirm("Als eingelöst markieren? Dabei werden 5 Sterne abgezogen.")) return false;
          await api(`parent/rewards/${r.id}/redeem`, { method: "POST" }); setTimeout(rerender, 900); return "Eingelöst, 5 Sterne abgezogen";
        }, { kind: "ok", done: "Eingelöst" }) : null)));
  }
  const done = d.rewards.filter((r) => r.status === "redeemed" || r.status === "cancelled");
  if (done.length) {
    rw.append(h("h3", {}, "Bereits eingelöst"), stack(h("table", {}, h("thead", {}, h("tr", {}, ["Belohnung", "Wann", "Bestätigt"].map((x) => h("th", {}, x)))),
      h("tbody", {}, done.map((r) => h("tr", {},
        h("td", {}, `${subName[r.subject_id] || "Mathematik"} Nr. ${r.seq}`), h("td", {}, r.status === "redeemed" ? `${names.reward} ${fmtDate(r.reward_day, true)}` : `zurückgenommen: ${r.note}`),
        h("td", { class: "small muted" }, r.redeemed_by ? `von ${r.redeemed_by}` : "")))))));
  }
  root.append(rw);

  if (subs.length > 1) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Sternenkonten je Fach"),
      h("p", { class: "small muted" }, "Jedes Fach hat ein eigenes Konto. Pro Fach gibt es höchstens einen Stern am Tag, 5 Sterne im selben Fach ergeben eine Belohnung. Fächer, die noch aus sind, bekommen erst Aufgaben, wenn du sie einschaltest."),
      h("div", { class: "eb-accounts" }, subs.map((x) => h("div", { class: "eb-account" + (x.enabled ? "" : " off"), style: { borderLeftColor: x.color } },
        h("strong", {}, x.subject_name), h("span", { class: "eb-account-n" }, `${x.balance} ${x.balance === 1 ? "Stern" : "Sterne"}`),
        h("span", { class: "small muted" }, x.enabled ? x.text : "Fach noch aus"))))));
  }

  const delta = h("input", { type: "number", value: 1, min: -20, max: 20 });
  const reason = h("input", { type: "text", placeholder: "z. B. Extra-Übung am Wochenende" });
  const fach = h("select", {}, (subs.length ? subs : [{ subject: "mathe", subject_name: "Mathematik" }]).map((x) => h("option", { value: x.subject }, x.subject_name)));
  root.append(h("div", { class: "card" }, h("h2", {}, "Sterne von Hand korrigieren"),
    h("p", { class: "small muted" }, "Für Ausnahmen, z. B. wenn ein Stern wegen eines Fehlers fehlt. Plus gibt Sterne, Minus nimmt welche weg. Jede Korrektur steht mit Grund in den Sternbewegungen."),
    h("div", { class: "eb-grid3" }, field("Fach", fach), field("Änderung", delta, "z. B. 1 oder -1"), field("Grund (Pflicht)", reason)),
    h("div", { class: "actions" }, btn("Korrektur buchen", async () => {
      if (!reason.value.trim()) { toast("Bitte einen Grund angeben."); return false; }
      await api("parent/stars/correct", { method: "POST", body: { delta: Number(delta.value), reason: reason.value, subject: fach.value } });
      setTimeout(rerender, 900); return "Korrektur gespeichert";
    }, { done: "Gebucht" }))));

  const REASON = { daily: "Lerntag", friday: "Freitagskontrolle", redeem: "Einlösung", correction: "Korrektur" };
  root.append(h("div", { class: "card" }, h("h2", {}, "Sternbewegungen"),
    d.ledger.length ? h("div", { class: "scroll" }, stack(h("table", { class: "eb-ledger" },
      h("thead", {}, h("tr", {}, ["Datum", "Fach", "Änderung", "Grund", "Notiz", "von"].map((x) => h("th", {}, x)))),
      h("tbody", {}, d.ledger.map((l) => h("tr", {}, h("td", { class: "nowrap" }, `${fmtDate(l.created_at.slice(0, 10))} ${l.created_at.slice(11, 16)}`),
        h("td", {}, subName[l.subject_id] || "Mathematik"),
        h("td", {}, h("span", { class: "badge " + (l.delta > 0 ? "ok" : "bad") }, l.delta > 0 ? `+${l.delta}` : l.delta)),
        h("td", {}, REASON[l.reason] || l.reason), h("td", {}, l.note), h("td", { class: "small" }, l.created_by)))))))
      : empty("⭐", "Noch keine Sterne gesammelt.", "Für jeden geschafften Lerntag gibt es einen Stern.")));

  function rerender() { root.innerHTML = ""; pStars(root); }
}

// ---------------------------------------------------------------- Berichte

export async function pReports(root, week) {
  const list = await api("parent/reports");
  const cur = isoWeek(localToday());
  const sel = h("select", { onchange: (e) => { location.hash = `#/eltern/berichte/${e.target.value}`; } },
    list.map((r) => h("option", { value: r.week, selected: r.week === week }, r.week === cur ? `${r.week} (diese Woche)` : r.week)));
  root.append(h("div", { class: "card" }, h("h2", {}, "Wochenbericht"),
    h("p", { class: "small muted" }, "Jeder Bericht zählt nur seine eigene Woche (Montag bis Sonntag). Die laufende Woche wird bei jedem Öffnen neu berechnet und jeden Lerntag abends gespeichert. Ältere Wochen bleiben, wie sie am Wochenende waren."),
    h("div", { class: "row" }, list.length ? field("Woche", sel) : null)));
  week = week || (list[0] && list[0].week);
  if (!week) { root.append(h("div", { class: "card" }, empty("📝", "Noch keine Berichte.", "Der erste entsteht nach der Freitagskontrolle."))); return; }
  const r = await api(`parent/reports/${week}`);
  const fr = r.friday;
  root.append(h("div", { class: "card" }, h("h2", {}, `Woche ${r.week} (${fmtDate(r.from, true)} bis ${fmtDate(r.to, true)})`),
    r.running ? h("p", { class: "small muted" }, `Woche läuft noch. Stand: ${fmtDate(r.updated_at.slice(0, 10), true)}, ${r.updated_at.slice(11, 16)} Uhr.`) : null,
    h("ul", {}, r.summary.map((x) => h("li", {}, x))),
    h("p", {}, `Sterne diese Woche: ${r.stars_week}`),
    fr && fr.result ? h("p", {}, h("strong", {}, "Lernzielkontrolle: "),
      `Erstversuch ${fr.result.first_correct} von ${fr.result.total} (${fr.result.grade}), nach Nachbearbeitung ${fr.result.final_correct}`) : h("p", { class: "muted" }, "Keine abgeschlossene Lernzielkontrolle in dieser Woche.")));
  if (r.faecher) root.append(subjectsReport(r.faecher));
  root.append(h("div", { class: "card" }, h("h2", {}, "Mathe: Ergebnisse pro Thema (mit Vergleich zur Vorwoche)"), topicTable(r.topics)));
  root.append(h("div", { class: "grid" },
    h("div", { class: "card eb-good" }, h("h2", {}, "💪 Stärken"), r.strengths.length ? h("ul", {}, r.strengths.map((x) => h("li", {}, x))) : empty("📊", "Noch zu wenig Daten.")),
    h("div", { class: "card eb-need" }, h("h2", {}, "🎯 Förderbedarf"), r.needs.length ? h("ul", {}, r.needs.map((x) => h("li", {}, x))) : empty("👍", "Nichts Auffälliges.")),
    h("div", { class: "card" }, h("h2", {}, "🔍 Häufigste Fehler"), r.errors.length ? h("ul", {}, r.errors.map((e) => h("li", {}, `${e.label} bei ${e.subtopic}: ${e.n}×`))) : empty("✅", "Keine Fehler in dieser Woche."))));
  root.append(h("details", { class: "card small" }, h("summary", {}, "So wird gerechnet"),
    h("ul", {},
      h("li", {}, "Nur Aufgaben aus dieser Woche (Montag bis Sonntag): Tagestraining, Lernzielkontrolle und Zusatzübungen, ohne Einstufung und ohne Nachbearbeitung."),
      h("li", {}, "Prozent = Anteil der Aufgaben eines Unterthemas, die beim ersten Versuch richtig waren."),
      h("li", {}, "Stärken: mindestens 3 Aufgaben und mindestens 85 % beim ersten Versuch richtig."),
      h("li", {}, "Förderbedarf: mindestens 2 Aufgaben und unter 60 % beim ersten Versuch richtig."),
      h("li", {}, "Häufigste Fehler: Fehlerart, die die App in der falschen Antwort erkennt. Jede Aufgabe zählt je Fehlerart einmal, auch wenn mehrere Versuche falsch waren. Die 6 häufigsten werden gezeigt."))));
  root.append(h("div", { class: "card" }, h("h2", {}, "Vorschlag für die nächste Woche"),
    h("p", {}, Object.entries(r.suggestion).map(([k, v]) => `${r.suggestion_names[k]} ${v} %`).join(" · ")),
    h("p", { class: "small muted" }, "Übernehmen kannst du den Vorschlag unter „Mathe-Themen“ mit „ab der kommenden Woche“.")));
  root.append(h("div", { class: "card" }, h("h2", {}, "Tage"), sessionTable(r.days)));
}

function subjectsReport(f) {
  const pct = (x) => (x === null || x === undefined ? "–" : `${x} %`);
  const wrap = h("div", {});
  wrap.append(h("div", { class: "card" }, h("h2", {}, "Alle Fächer"),
    h("p", {}, h("strong", {}, f.total.text)),
    stack(h("table", { class: "report-subjects" }, h("thead", {}, h("tr", {}, ["Fach", "Serien geschafft", "Aufgaben", "Erster Versuch", "Sterne"].map((x) => h("th", {}, x)))),
      h("tbody", {}, f.subjects.map((w) => h("tr", {},
        h("td", {}, h("span", { class: "dot", style: `background:${w.color}` }), " ", w.name),
        h("td", {}, w.sessions ? `${w.success} von ${w.sessions}` : "–"), h("td", {}, w.tasks || "–"),
        h("td", {}, pct(w.rate)), h("td", {}, w.stars))))))));
  for (const w of f.subjects) {
    if (w.subject === "mathe" || !w.tasks) continue;
    const card = h("div", { class: "card" }, h("h2", {}, `${w.name}: ${w.tasks} Aufgaben, ${pct(w.rate)} im ersten Versuch`));
    card.append(stack(h("table", {}, h("thead", {}, h("tr", {}, ["Thema", "Aufgaben", "Erster Versuch"].map((x) => h("th", {}, x)))),
      h("tbody", {}, w.topics.map((t) => h("tr", {}, h("td", {}, t.name), h("td", {}, t.n), h("td", {}, pct(t.rate))))))));
    if (w.strengths.length) card.append(h("p", {}, h("strong", {}, "Sicher: "), w.strengths.join(", ")));
    if (w.needs.length) card.append(h("p", {}, h("strong", {}, "Mehr Übung: "), w.needs.join(", ")));
    if (w.wrong.length) card.append(h("details", {}, h("summary", {}, `Falsch gelöst (${w.wrong.length})`),
      h("ul", {}, w.wrong.map((x) => h("li", {}, h("span", { class: "muted" }, `${x.topic}: `), x.q)))));
    if (w.review_open) card.append(h("p", { class: "small muted" }, `${w.review_open} Serie wartet noch auf deine Prüfung (Übersicht → „Jetzt prüfen“).`));
    wrap.append(card);
  }
  return wrap;
}

function isoWeek(iso) {
  const [y, m, d] = iso.split("-").map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d));
  const day = (dt.getUTCDay() + 6) % 7;
  dt.setUTCDate(dt.getUTCDate() - day + 3);
  const fy = dt.getUTCFullYear();
  const jan4 = new Date(Date.UTC(fy, 0, 4));
  const w = 1 + Math.round(((dt - jan4) / 86400000 - 3 + ((jan4.getUTCDay() + 6) % 7)) / 7);
  return `${fy}-W${String(w).padStart(2, "0")}`;
}

// ---------------------------------------------------------------- Einstellungen

function namesCard(people) {
  const ROLE = { child: "Kind", parent: "Eltern" };
  const fields = people.map((p) => [p, h("input", { type: "text", maxlength: 30, value: p.name, placeholder: p.ha_name || "Name", "aria-label": `Name für ${p.ha_name || ROLE[p.role]}` })]);
  const card = h("div", { class: "card" }, h("h2", {}, "Namen"),
    h("p", { class: "small muted" }, "So spricht Lernorbit die angemeldete Person an. Leer lassen = Name aus Home Assistant."));
  if (!people.length) { card.append(empty("👤", "Noch kein Konto bekannt.", "Ein Konto erscheint hier, sobald es Lernorbit einmal geöffnet hat.")); return card; }
  card.append(h("div", { class: "eb-people" }, fields.map(([p, inp]) => h("div", { class: "eb-person" },
    h("div", {}, h("span", { class: "badge" }, ROLE[p.role] || p.role), " ", h("span", { class: "small muted" }, p.ha_name || "ohne Namen")), inp))),
    h("p", { class: "small muted" }, "Ein Konto erscheint hier, sobald es Lernorbit einmal geöffnet hat."),
    h("div", { class: "actions" }, btn("Speichern", async () => {
      const body = { names: Object.fromEntries(fields.map(([p, inp]) => [p.id, inp.value.trim()])) };
      await api("parent/settings", { method: "PUT", body }); return "Gespeichert. Gilt beim nächsten Öffnen.";
    })));
  return card;
}

/** Einstellungskarte: Titel, kurze Erklärung, Felder und ein Knopf zum Speichern. */
function settingCard(title, hint, fields, action) {
  return h("div", { class: "card eb-setting" }, h("h3", {}, title), hint ? h("p", { class: "small muted" }, hint) : null,
    fields, action ? h("div", { class: "actions" }, action) : null);
}

const put = (body, msg = "Gespeichert") => async () => { await api("parent/settings", { method: "PUT", body: typeof body === "function" ? body() : body }); return msg; };

export async function pSettings(root) {
  const [c, people] = await Promise.all([api("parent/config"), api("parent/people")]);
  const s = c.settings;
  const parts = [];
  const group = (id, title, intro) => { const el = section(title, intro, `eb-set-${id}`); parts.push([id, title, el]); return el; };
  const jump = h("nav", { class: "eb-chips eb-jump", "aria-label": "Bereiche der Einstellungen" });
  root.append(jump);

  // ---- Familie
  root.append(group("familie", "👪 Familie und Anrede", "Wie Lernorbit euch nennt und wie die Belohnung heißt."));
  root.append(namesCard(people));
  const ewort = h("input", { type: "text", maxlength: 40, value: s.eltern_wort || "", placeholder: "deine Eltern" });
  const rname = h("input", { type: "text", maxlength: 40, value: s.reward_name || "", placeholder: "Belohnungstag" });
  root.append(h("div", { class: "eb-cards2" },
    settingCard("Anrede der Eltern", "So nennt Lernorbit euch gegenüber dem Kind, z. B. „Mama oder Papa“. Leer lassen für „deine Eltern“.",
      field("Anrede", ewort), btn("Speichern", put(() => ({ eltern_wort: ewort.value }), "Gespeichert. Gilt beim nächsten Öffnen."))),
    settingCard("Name der Belohnung", "So heißt die Belohnung für 5 Sterne, z. B. „Spieletag“ oder „Kinotag“.",
      field("Belohnung", rname), btn("Speichern", put(() => ({ reward_name: rname.value }), "Gespeichert. Gilt beim nächsten Öffnen.")))));

  // ---- Lernen
  root.append(group("lernen", "📚 Lernen", `Klasse, Umfang und Extras für ${kid(false)}.`));
  const grade = h("select", {}, [h("option", { value: "", selected: !s.child_grade }, "nicht gewählt"),
    ...[5, 6, 7, 8, 9, 10, 11, 12].map((g) => h("option", { value: g, selected: s.child_grade === g }, `Klasse ${g}`))]);
  const review = h("input", { type: "checkbox", checked: !!s.review_previous });
  root.append(settingCard("Klasse",
    `Wählst du eine Klasse, sind ab sofort genau die Mathe-Themen dieser Klasse aktiv. Eigene Themen bleiben, wie sie sind. ${kid()} bekommt danach zuerst einen kurzen Einstufungstest ohne Stern. Unter Fächer & Lernplan → „Mathe-Themen“ kannst du alles weiter anpassen.`,
    h("div", {}, field("Klasse", grade),
      h("label", { class: "inline eb-check" }, review, h("span", {}, "Stoff der Vorklasse wiederholen", h("span", { class: "eb-hint" }, "Die Themen der Vorklasse kommen mit halbem Gewicht dazu.")))),
    btn("Übernehmen", async () => {
      if (!grade.value) { toast("Bitte eine Klasse auswählen."); return false; }
      const g = Number(grade.value), rv = review.checked;
      if (s.child_grade === g && !!s.review_previous === rv) { toast("Das ist schon so eingestellt."); return false; }
      if (!confirm(`Themen für Klasse ${g}${rv ? ` mit Wiederholung Klasse ${g - 1}` : ""} einschalten? Themen anderer Klassen werden ausgeschaltet.`)) return false;
      await api("parent/settings", { method: "PUT", body: { child_grade: g, review_previous: rv } });
      s.child_grade = g; s.review_previous = rv;
      return `Klasse ${g}${rv ? ` mit Wiederholung Klasse ${g - 1}` : ""} eingestellt`;
    }, { done: "Übernommen" })));

  const rpd = h("select", {}, [0, 1, 2, 3, 4, 5].map((x) => h("option", { value: x, selected: (s.review_per_day ?? 4) === x }, x === 0 ? "aus" : `bis zu ${x}`)));
  const lsa = h("select", {}, [0, 15, 25, 35, 50].map((x) => h("option", { value: x, selected: (s.lehrstoff_anteil ?? 25) === x }, x === 0 ? "aus (nur höheres Gewicht im Thema)" : `${x} %`)));
  const etp = h("select", {}, [0, 2, 3, 4].map((x) => h("option", { value: x, selected: (s.etappen ?? 3) === x }, x === 0 ? "aus" : `${x} Etappen`)));
  const ffOn = h("input", { type: "checkbox", checked: s.ferien_fitness ?? true });
  const ffMin = h("select", {}, [5, 10, 15].map((x) => h("option", { value: x, selected: (s.ferien_minuten ?? 10) === x }, `etwa ${x} Minuten`)));
  const bsec = h("select", {}, [30, 60, 90, 120].map((x) => h("option", { value: x, selected: s.blitz_seconds === x }, `${x} Sekunden`)));
  const blev = h("select", {}, [["klein", "Kleines 1×1 (auch mit Lücke)"], ["gross", "Mit großem 1×1 (11–19)"]].map(([k, v]) => h("option", { value: k, selected: s.blitz_levels === k }, v)));
  root.append(h("div", { class: "eb-cards2" },
    settingCard("Fehlerheft", "So viele Aufgaben aus dem Fehlerheft kommen höchstens pro Tagestraining dazu. Sie ersetzen normale Aufgaben, das Training wird also nicht länger.",
      field("Aufgaben pro Tag", rpd), btn("Speichern", put(() => ({ review_per_day: Number(rpd.value) })))),
    settingCard("Anteil Lehrstoff der Woche", "So viel vom Mathe-Tagestraining kommt fest aus dem Lehrstoff der Woche (mindestens 2 Aufgaben, höchstens die Hälfte). Bei mehreren Schwerpunkten wird gleichmäßig verteilt. Ein Tagesplan für einen bestimmten Tag hat Vorrang.",
      field("Anteil", lsa), btn("Speichern", put(() => ({ lehrstoff_anteil: Number(lsa.value) })))),
    settingCard("Etappen im Mathe-Tagestraining", `Das Tagestraining wird in Etappen geteilt. Nach jeder Etappe sieht ${kid(false)} „Etappe geschafft“ und kann gleich weitermachen oder 2 Minuten Pause machen; die Pause zählt nicht als Übungszeit. Erst ab 8 Aufgaben, nicht bei der Lernzielkontrolle.`,
      field("Etappen", etp), btn("Speichern", put(() => ({ etappen: Number(etp.value) })))),
    settingCard("☀️ Ferien-Fitness", `An Ferientagen von Montag bis Freitag kann ${kid(false)} freiwillig ein kurzes Training machen: unsichere und lange nicht geübte Themen, dazu fällige Aufgaben aus dem Fehlerheft. Ohne Stern, dafür mit eigenen Abzeichen. Ferientage erkennt die App über die Ferien-Sensoren oder einen lernfreien Tag mit „Ferien“ im Grund.`,
      h("div", {}, h("label", { class: "inline eb-check" }, ffOn, "Ferien-Fitness anbieten"), field("Dauer", ffMin)),
      btn("Speichern", put(() => ({ ferien_fitness: ffOn.checked, ferien_minuten: Number(ffMin.value) })))),
    settingCard("⚡ Blitzrunde Einmaleins", "Freiwillige Kopfrechen-Runde auf Zeit, ohne Sterne. Ein Rekord zählt jeweils für dieselbe Dauer.",
      h("div", { class: "eb-grid2" }, field("Dauer", bsec), field("Aufgaben", blev)),
      btn("Speichern", put(() => ({ blitz_seconds: Number(bsec.value), blitz_levels: blev.value }))))));

  const cnt = h("input", { type: "number", value: 5, min: 1, max: 30 });
  root.append(h("div", { class: "eb-cards2" },
    settingCard("Zusätzliche Übungen freigeben", "Freiwillig für heute, ohne Stern. Verteilung nach der aktuellen Gewichtung.",
      field("Anzahl Aufgaben", cnt),
      btn("Freigeben", async () => { await api("parent/extra", { method: "POST", body: { count: Number(cnt.value) } }); return "Zusatzübung freigegeben"; }, { done: "Freigegeben" })),
    settingCard("Einstufungstest", `Nach größeren Themenwechseln sinnvoll. ${kid()} bekommt beim nächsten Lerntag zuerst 12 unbenotete Aufgaben aus den aktiven Themen, ohne Stern.`,
      null,
      btn("Neuen Einstufungstest auslösen", async () => {
        if (!confirm("Neuen Einstufungstest auslösen?")) return false;
        await api("parent/placement", { method: "POST" }); return "Einstufungstest ausgelöst";
      }, { kind: "soft", done: "Ausgelöst" }))));

  // ---- Home Assistant
  root.append(group("ha", "🏡 Home Assistant", "Optional: Verbindung zu Sensoren und Helfern in Home Assistant. Ohne diese Angaben funktioniert Lernorbit genauso."));
  const hol = h("input", { type: "checkbox", checked: s.holidays_free });
  const einst = h("select", {}, [0, 1, 2, 3, 4, 5].map((x) => h("option", { value: x, selected: (s.ferien_einstimmen ?? 2) === x }, x === 0 ? "aus" : x === 1 ? "letzter Ferientag" : `letzte ${x} Ferientage`)));
  const ents = h("input", { type: "text", value: (s.holiday_entities || []).join(", "), placeholder: "z. B. calendar.schulferien" });
  const wd = h("input", { type: "text", value: s.workday_entity || "", placeholder: "z. B. binary_sensor.workday_sensor" });
  root.append(settingCard("Lernfreie Tage", "Ferien und Feiertage aus Home Assistant werden automatisch lernfrei. Einzelne Tage markierst du im Mathe-Wochenplan.",
    h("div", {}, h("label", { class: "inline eb-check" }, hol, "Schulferien und Feiertage sind lernfrei"),
      field("Ferien-Sensoren", ents, "Mehrere mit Komma trennen. Zustand „an“ = Ferien."
        + ((c.holiday_auto || []).length ? ` Leer gelassen, gefunden und genutzt: ${c.holiday_auto.join(", ")}.` : " Leer gelassen, sucht Lernorbit selbst einen Schulferien-Sensor.")),
      field("Vor Schulbeginn wieder lernen", einst, "Diese Ferientage sind normale Lerntage mit Stern, zum Einstimmen auf die Schule. Gezählt wird Montag bis Freitag ohne Feiertage, Heiligabend und Silvester, nur in Ferien ab 5 Werktagen und wenn der Ferien-Sensor ein Enddatum liefert."),
      field("Arbeitstag-Sensor", wd, "Zustand „aus“ an einem Werktag = Feiertag.")),
    btn("Speichern", put(() => ({ holidays_free: hol.checked, ferien_einstimmen: Number(einst.value), holiday_entities: ents.value.split(",").map((x) => x.trim()).filter(Boolean), workday_entity: wd.value.trim() })))));
  const lse = h("input", { type: "text", value: s.lehrstoff_entity || "", placeholder: "input_text.mathewelt_lehrstoff" });
  const hpre = h("input", { type: "text", maxlength: 20, value: s.ha_praefix || "", placeholder: "z. B. mia" });
  const hpreHint = () => { const p = hpre.value.trim().toLowerCase().replace(/^_+|_+$/g, ""); return `Sensoren: sensor.${p ? p + "_" : ""}lernwelt_heute, sensor.${p ? p + "_" : ""}mathewelt_heute … Ereignisse: ${p ? p + "_" : ""}mathewelt_…`; };
  const hpreInfo = h("p", { class: "small muted eb-code" }, hpreHint());
  hpre.addEventListener("input", () => { hpreInfo.textContent = hpreHint(); });
  root.append(h("div", { class: "eb-cards2" },
    c.lehrstoff_auto ? null : settingCard("Lehrstoff der Woche aus Home Assistant", "Ein Textfeld-Helfer in Home Assistant. Ändert sich sein Text, übernimmt die App ihn innerhalb von 5 Minuten als Lehrstoff der Woche (gleiches Format wie auf der Übersicht).",
      field("Textfeld-Helfer", lse), btn("Speichern", put(() => ({ lehrstoff_entity: lse.value.trim() })))),
    settingCard("Namen in Home Assistant", "Eine Vorsilbe für Sensoren und Ereignisse, z. B. für mehrere Kinder oder damit bestehende Automationen weiterlaufen. Nach dem Ändern Automationen und Dashboards anpassen.",
      h("div", {}, field("Vorsilbe", hpre), hpreInfo),
      btn("Speichern", async () => {
        const r = await api("parent/settings", { method: "PUT", body: { ha_praefix: hpre.value } }); hpre.value = r.ha_praefix || ""; hpreInfo.textContent = hpreHint(); return "Gespeichert";
      }))));

  // ---- Daten
  root.append(group("daten", "💾 Daten und Sicherung", "Sichern, wiederherstellen oder ganz von vorn beginnen."));
  const fileName = h("span", { class: "small muted" }, "Keine Datei gewählt");
  const file = h("input", { type: "file", accept: ".sqlite,application/octet-stream", class: "visually-hidden",
    onchange: () => { fileName.textContent = file.files[0] ? file.files[0].name : "Keine Datei gewählt"; } });
  const picker = h("label", { class: "btn soft sm" }, file, "Datei wählen");
  root.append(settingCard("Sicherung", "Die Daten sind in deinen Home-Assistant-Backups enthalten. Zusätzlich legt die App jede Nacht eine Kopie an (30 Tage). Hier kannst du eine Sicherung herunterladen oder wiederherstellen.",
    h("div", {},
      h("div", { class: "row" }, h("a", { class: "btn soft sm", href: "api/parent/export" }, "⬇ Sicherung herunterladen")),
      h("h3", {}, "Wiederherstellen"),
      h("p", { class: "small muted" }, "Ersetzt alle aktuellen Daten durch die gewählte Sicherung. Der jetzige Stand wird vorher gesichert."),
      h("div", { class: "row" }, picker, fileName, btn("Wiederherstellen", async () => {
        if (!file.files[0]) { toast("Bitte zuerst eine Datei wählen."); return false; }
        if (!confirm("Alle aktuellen Daten durch diese Sicherung ersetzen? Der jetzige Stand wird vorher gesichert.")) return false;
        const fd = new FormData(); fd.append("file", file.files[0]);
        await api("parent/import", { method: "POST", body: fd }); return "Sicherung wiederhergestellt";
      }, { kind: "danger", done: "Wiederhergestellt" }))), null));

  const keep = h("input", { type: "checkbox", checked: true });
  const word = h("input", { type: "text", maxlength: 3, placeholder: "NEU", autocomplete: "off", style: { width: "6em" }, "aria-label": "Zur Bestätigung NEU eingeben" });
  root.append(h("div", { class: "card eb-danger" }, h("h3", {}, "⚠️ Neu anfangen"),
    h("p", { class: "small" }, `Löscht den Lernverlauf von ${kid(false)}: alle Übungen, Ergebnisse, Stufen, Fehlerheft, Blitzrunden und Wochenberichte. ${kid()} beginnt beim nächsten Öffnen mit dem Einstufungstest.`),
    h("p", { class: "small muted" }, "Themen, Einstellungen, Wochenpläne, Schulnoten und das Protokoll bleiben. Vorher legt die App automatisch eine Sicherung im Ordner /data/backups an."),
    h("label", { class: "inline eb-check" }, keep, "Sterne, Belohnungen und Abzeichen behalten"),
    h("div", { class: "row", style: { marginTop: "8px" } }, h("span", { class: "small" }, "Zur Bestätigung NEU eingeben:"), word,
      btn("Neu anfangen", async () => {
        if (word.value.trim().toUpperCase() !== "NEU") { toast("Bitte NEU eingeben."); return false; }
        if (!confirm(keep.checked ? "Lernverlauf wirklich löschen? Die Sterne bleiben." : "Lernverlauf UND alle Sterne, Belohnungen und Abzeichen wirklich löschen?")) return false;
        await api("parent/reset", { method: "POST", body: { confirm: "NEU", keep_stars: keep.checked } });
        word.value = ""; return `Erledigt. ${kid()} startet mit dem Einstufungstest.`;
      }, { kind: "danger", done: "Erledigt" }))));

  // ---- Protokoll
  root.append(group("protokoll", "🕓 Protokoll", "Wer wann was geändert hat."));
  const [audit, cfg] = await Promise.all([api("parent/audit"), api("parent/config")]);
  const idNames = {};
  for (const t of cfg.catalog || []) {
    idNames[t.id] = t.name;
    for (const st of t.subtopics || []) idNames[st.id] = `${t.name}: ${st.name}`;
  }
  let showStarts = false;
  const body = h("tbody", {});
  const table = h("table", {}, h("thead", {}, h("tr", {}, ["Wann", "Wer", "Was", "Details"].map((x) => h("th", {}, x)))), body);
  const draw = () => {
    body.innerHTML = "";
    const rows = audit.filter((a) => showStarts || a.action !== "session_start");
    if (!rows.length) body.append(h("tr", {}, h("td", { class: "muted", colspan: 4 }, "Noch keine Einträge.")));
    rows.forEach((a) => body.append(h("tr", {},
      h("td", { class: "small nowrap" }, `${a.at.slice(8, 10)}.${a.at.slice(5, 7)}. ${a.at.slice(11, 16)}`),
      h("td", { class: "small" }, a.user), h("td", {}, AUDIT_LABELS[a.action] || a.action),
      h("td", { class: "small muted" }, auditDetails(a.details, idNames)))));
    stack(table);
  };
  draw();
  root.append(h("div", { class: "card audit" },
    h("label", { class: "inline small eb-check" }, h("input", { type: "checkbox", onchange: (e) => { showStarts = e.target.checked; draw(); } }),
      ` Auch Übungsstarts von ${kid()} zeigen`),
    h("div", { class: "scroll" }, table)));

  jump.append(...parts.map(([, title, el]) => h("button", { class: "eb-chip", type: "button", onclick: () => el.scrollIntoView({ behavior: "smooth", block: "start" }) }, title)));
}

const AUDIT_LABELS = {
  topic_update: "Thema geändert", topic_create: "Thema angelegt", subtopic_update: "Unterthema geändert",
  subtopic_create: "Unterthema angelegt", star_correction: "Sterne korrigiert", settings: "Einstellungen",
  session_start: "Übung gestartet", reward_redeem: "Belohnung eingelöst", reward_approve: "Belohnung bestätigt", reward_wish: "Wunschtag für die Belohnung",
  placement_required: "Einstufung ausgelöst", not_taught_reactivate: "Unterthema wieder aktiv",
  free_day: "Lernfreier Tag", extra_release: "Zusatzübung freigegeben", day_plan_delete: "Tagesplan gelöscht",
  day_plan: "Tagesplan", config: "Konfiguration", import: "Sicherung wiederhergestellt", export: "Sicherung heruntergeladen",
  school_grade: "Schulnote eingetragen", school_grade_delete: "Schulnote gelöscht", reset_progress: "Neu angefangen",
  lehrstoff: "Lehrstoff der Woche",
};

// Details aus dem Protokoll lesbar machen: {"mode": "immediate", "effective_from": "2026-11-04"} → sofort · gilt ab Mi 04.11.
const AUDIT_KEYS = {
  effective_from: "gilt ab", note: "", day: "Tag", reason: "Grund", delta: "Sterne", count: "Anzahl", name: "Name",
  topic: "Thema", subtopic: "Unterthema", generator: "Aufgabentyp", file: "Datei", topics: "Themen", status: "Status",
  weight: "Gewicht", difficulty: "Schwierigkeit", archived: "archiviert", description: "Beschreibung", grade: "Klasse",
  child_grade: "Klasse", review_previous: "Vorklasse wiederholen", reward_name: "Belohnung", eltern_wort: "Anrede der Eltern", ha_praefix: "Präfix in Home Assistant", weights: "Gewichte",
  counts: "Anzahl", free: "lernfrei", session: "Serie", holiday_entities: "Ferien-Sensoren", workday_entity: "Arbeitstag-Sensor", lehrstoff_entity: "Lehrstoff-Textfeld", text: "Text", unknown: "nicht erkannt",
  holidays_free: "Ferien lernfrei", names: "Namen", blitz_seconds: "Blitzrunde Sekunden", blitz_mode: "Blitzrunde Aufgaben",
  title: "", schulnote: "Note", review_per_day: "Fehlerheft pro Tag", lehrstoff_anteil: "Lehrstoff-Anteil", etappen: "Etappen", ferien_fitness: "Ferien-Fitness", ferien_minuten: "Ferien-Fitness Minuten", ferien_einstimmen: "Vor Schulbeginn wieder lernen", keep_stars: "Sterne behalten", sessions: "Serien", tasks: "Aufgaben",
};
const AUDIT_VALUES = {
  immediate: "sofort", next_day: "ab dem nächsten Lerntag", next_week: "ab der nächsten Woche",
  active: "aktiv", inactive: "aus", auto: "automatisch",
};
const AUDIT_LEVELS = { 1: "leicht", 2: "mittel", 3: "schwer", auto: "automatisch" };
const ISO_DAY = /^\d{4}-\d{2}-\d{2}$/;

function auditValue(v, idNames, key = "") {
  if (key === "difficulty" && AUDIT_LEVELS[v]) return AUDIT_LEVELS[v];
  if (key === "delta" && typeof v === "number") return v > 0 ? `+${v}` : String(v);
  if (v === true) return "ja";
  if (v === false) return "nein";
  if (v === null || v === undefined || v === "") return "–";
  if (Array.isArray(v)) return v.length ? v.map((x) => auditValue(x, idNames)).join(", ") : "keine";
  if (typeof v === "object") return Object.entries(v).map(([k, x]) => `${idNames[k] || AUDIT_KEYS[k] || k} ${auditValue(x, idNames)}`).join(", ");
  if (typeof v === "string" && ISO_DAY.test(v)) return fmtDate(v);
  if (idNames[v]) return idNames[v];
  return AUDIT_VALUES[v] || String(v);
}

function auditDetails(d, idNames = {}) {
  if (!d) return "";
  try {
    const o = JSON.parse(d);
    if (o && typeof o === "object" && !Array.isArray(o)) {
      return Object.entries(o).filter(([k]) => k !== "id" && (k !== "kind" || KIND[o.kind]))
        .map(([k, v]) => {
          if (k === "kind") return KIND[v];
          if (k === "mode") return AUDIT_VALUES[v] || v;
          const label = AUDIT_KEYS[k] ?? k.replace(/_/g, " ");
          return label ? `${label}: ${auditValue(v, idNames, k)}` : auditValue(v, idNames, k);
        }).filter(Boolean).join(" · ");
    }
  } catch { /* kein JSON */ }
  return d;
}

// ---------------------------------------------------------------- Schulnoten

export async function pGrades(root) {
  const [list, cfg] = await Promise.all([api("parent/grades"), api("parent/config")]);
  const topics = (cfg.catalog || []).filter((t) => !t.archived).sort((a, b) => (b.status === "active") - (a.status === "active"));
  const day = h("input", { type: "date", value: localToday(), max: localToday() });
  const title = h("input", { type: "text", maxlength: 80, placeholder: "z. B. Klassenarbeit Brüche" });
  const grade = h("select", {}, ["1+", "1", "1-", "2+", "2", "2-", "3+", "3", "3-", "4+", "4", "4-", "5+", "5", "5-", "6"].map((g) => h("option", { value: g, selected: g === "3" }, g)));
  const note = h("input", { type: "text", maxlength: 200, placeholder: "optional, z. B. Textaufgaben waren schwer" });
  const boxes = topics.map((t) => ({ id: t.id, el: h("input", { type: "checkbox" }), name: t.name, active: t.status === "active" }));
  const listBox = h("div", {});
  root.append(h("div", { class: "card" }, h("h2", {}, "Schulnote eintragen"),
    h("p", { class: "small muted" }, `Trag Noten aus Klassenarbeiten oder Tests ein. Die App vergleicht sie mit dem, was ${kid()} in den ${list.window_days} Tagen davor in denselben Themen geübt hat.`),
    h("div", { class: "eb-grid3" }, field("Was war es?", title), field("Datum", day), field("Note", grade)),
    h("div", { class: "eb-label", style: { marginTop: "12px" } }, "Welche Themen kamen dran?"),
    h("div", { class: "eb-checks" }, boxes.filter((b) => b.active).map((b) => h("label", { class: "eb-checkchip" }, b.el, b.name))),
    boxes.some((b) => !b.active) ? h("details", { class: "small eb-help" }, h("summary", {}, "Weitere Themen (gerade nicht aktiv)"),
      h("div", { class: "eb-checks" }, boxes.filter((b) => !b.active).map((b) => h("label", { class: "eb-checkchip" }, b.el, b.name)))) : null,
    h("p", { class: "eb-hint" }, "Nichts angekreuzt = alle Themen."),
    field("Notiz", note),
    h("div", { class: "actions" }, btn("Note eintragen", async () => {
      const r = await api("parent/grades", { method: "POST", body: { day: day.value, title: title.value, grade: grade.value, note: note.value,
        topics: boxes.filter((b) => b.el.checked).map((b) => b.id) } });
      title.value = ""; note.value = ""; boxes.forEach((b) => { b.el.checked = false; });
      draw(r); return "Note eingetragen";
    }, { done: "Eingetragen" }))));
  root.append(listBox);

  function draw(l) {
    listBox.innerHTML = "";
    const card = h("div", { class: "card" }, h("h2", {}, "Noten und App-Lernstand"));
    if (!l.grades.length) card.append(empty("🎓", "Noch keine Noten eingetragen.", `Trag oben die erste Note ein. Dann siehst du hier, ob sie zu ${kidGen()} Lernstand in der App passt.`));
    for (const g of l.grades) {
      const a = g.app;
      const tone = a.verdict === "passt" ? "ok" : a.verdict ? "warn" : "";
      card.append(h("div", { class: "eb-grade " + tone },
        h("div", { class: "row" }, h("span", { class: "eb-grade-note", "aria-label": `Note ${g.grade}` }, g.grade),
          h("div", { style: { flex: 1, minWidth: "10em" } }, h("strong", {}, g.title), h("div", { class: "muted small" }, fmtDate(g.day, true))),
          btn("Löschen", async () => {
            if (!confirm(`„${g.title}“ (Note ${g.grade}) löschen?`)) return false;
            const r = await api(`parent/grades/${g.id}`, { method: "DELETE" }); setTimeout(() => draw(r), 700); return "Gelöscht";
          }, { kind: "ghost", done: "Gelöscht" })),
        g.topic_names.length ? h("div", { class: "small muted" }, "Themen: " + g.topic_names.join(", ")) : h("div", { class: "small muted" }, "Themen: alle"),
        g.note ? h("div", { class: "small" }, g.note) : null,
        h("div", { class: "grade-cmp", style: { marginTop: "8px" } },
          a.tasks
            ? h("div", {}, `App vom ${fmtDate(a.from)} bis ${fmtDate(a.to)}: ${a.tasks} Aufgaben, ${a.rate} % beim ersten Versuch richtig, das entspricht etwa `, h("strong", {}, a.stufe), ".")
            : h("div", { class: "muted" }, "In den Tagen davor gab es in der App keine Aufgaben zu diesen Themen."),
          a.friday ? h("div", { class: "small" }, `Lernzielkontrolle am ${fmtDate(a.friday.day)}: ${a.friday.first_correct} von ${a.friday.total}` + (a.friday.grade ? ` (${a.friday.grade})` : "")) : null,
          a.verdict ? h("div", {}, h("span", { class: "badge " + tone }, a.verdict)) : null,
          a.per_topic.length > 1 ? h("div", { class: "small muted" }, a.per_topic.map((t) => `${t.name}: ${t.n} Aufg., ${t.rate ?? "–"} %`).join(" · ")) : null)));
    }
    card.append(h("p", { class: "small muted" }, "Die Stufe der App ist nur ein grober Anhaltspunkt und keine Schulnote. In der Schule zählen auch Zeitdruck, Textaufgaben und Aufregung. Zeigt die Schule ein deutlich schlechteres Bild, lohnt sich ein Blick, woran es lag."));
    listBox.append(card);
  }
  draw(list);
}
