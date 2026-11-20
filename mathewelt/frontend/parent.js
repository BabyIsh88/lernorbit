// Elternbereich der Lernwelt. Die Rechte prüft der Server; hier nur Oberfläche.

import { KIND, goalsCard, kindLabel, WDL, addDays, api, fmtDate, gen, h, kid, localToday, longDate, math, mathHTML, mondayOf, names, pct, starRow, toast } from "./core.js";
import { badgeSVG } from "./visual.js";
import { todayCard } from "./lernwelt.js";

const kidGen = () => gen(names.child) || "den";

const TABS = [
  ["uebersicht", "Übersicht"], ["faecher", "Fächer & Lernplan"], ["ergebnisse", "Ergebnisse"],
  ["sterne", "Sterne & Belohnungen"], ["berichte", "Wochenberichte"], ["noten", "Schulnoten"], ["einstellungen", "Einstellungen"],
];
const LEVEL = { auto: "automatisch", 1: "leicht", 2: "mittel", 3: "schwer" };

export function parentNav(active) {
  return h("nav", { class: "ptabs", "aria-label": "Elternbereich" },
    TABS.map(([id, label]) => h("a", { href: `#/eltern/${id}`, class: id === active ? "on" : "" }, label)));
}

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
  if (!list.length) return h("p", { class: "muted" }, "Noch keine Serien in diesem Zeitraum.");
  return h("div", { class: "scroll" }, h("table", {},
    h("thead", {}, h("tr", {}, ["Tag", "Art", "Status", "Bearbeitet", "Erstversuch", "Nach Nach\u00ADbearbeitung", "Ergebnis", ""].map((x) => h("th", {}, x)))),
    h("tbody", {}, list.map(sessionRow))));
}

function topicTable(stats) {
  if (!stats.length) return h("p", { class: "muted" }, "Noch keine Daten.");
  const rows = [];
  for (const t of stats) {
    rows.push(h("tr", {}, h("td", {}, h("strong", {}, t.name)), h("td", {}, t.n), h("td", {}, rate(t.first_correct, t.n)), h("td", {}, rate(t.final_correct, t.n)), h("td", {}, t.trend == null ? "" : `${t.trend > 0 ? "+" : ""}${t.trend} Pkt.`)));
    for (const s of t.subtopics) {
      rows.push(h("tr", { class: "small" }, h("td", { style: { paddingLeft: "22px" } }, s.name, " ", h("span", { class: "badge" }, LEVEL[s.level])), h("td", {}, s.n), h("td", {}, `${s.rate} %`), h("td", {}, rate(s.final_correct, s.n)), h("td")));
    }
  }
  return h("div", { class: "scroll" }, h("table", {},
    h("thead", {}, h("tr", {}, ["Thema / Unterthema", "Aufgaben", "Erstversuch", "Nach Nachbearbeitung", "Trend"].map((x) => h("th", {}, x)))),
    h("tbody", {}, rows)));
}

// ---------------------------------------------------------------- Übersicht

export async function pOverview(root) {
  const o = await api("parent/overview");
  const t = o.today;
  const main = t.sessions.find((x) => x.kind === t.kind);
  const todayText = !t.kind ? `Heute lernfrei (${t.free_label})`
    : t.placement_required ? "Einstufungstest steht aus"
    : !main ? "Noch nicht begonnen" : main.status === "open" ? `In Arbeit: ${main.done} von ${main.total}`
    : `${main.final_correct} von ${main.total} richtig` + (main.result?.success ? " · Stern verdient" : " · kein Stern");
  root.append(h("div", { class: "grid" },
    h("div", { class: "card" }, h("h2", {}, "Heute in Mathe"), h("div", { class: "kpi" }, todayText), h("p", { class: "muted" }, longDate(t.date))),
    h("div", { class: "card" }, h("h2", {}, "Mathesterne"), starRow(o.stars.progress, o.stars.goal, true),
      h("p", {}, `${o.stars.balance} Sterne gesamt · ${o.stars.text}`),
      o.stars.open_rewards.length ? h("a", { class: "btn sm", href: "#/eltern/sterne" }, `${o.stars.open_rewards.length} Belohnung(en) bearbeiten`) : null),
    h("div", { class: "card" }, h("h2", {}, "Home Assistant"),
      h("p", {}, o.ha_connected ? "Verbunden. Sensoren und Benachrichtigungen sind aktiv." : "Nicht verbunden (Vorschau oder Entwicklung)."))));
  const otherRewards = (o.subjects || []).filter((x) => x.subject !== "mathe" && x.open_rewards.length);
  if (otherRewards.length) {
    root.append(h("div", { class: "banner reward" }, "Offene Belohnungen: " + otherRewards.map((x) => `${x.subject_name} (${x.open_rewards.length})`).join(", "),
      " ", h("a", { class: "btn sm", href: "#/eltern/sterne" }, "Bearbeiten")));
  }
  if (o.reviews) {
    root.append(h("div", { class: "banner info" }, `${o.reviews} freie Antwort${o.reviews === 1 ? "" : "en"} warten auf deine Bewertung. `,
      h("a", { class: "btn sm", href: "#/eltern/pruefen" }, "Jetzt prüfen")));
  }
  if (o.lernwelt) root.append(todayCard(o.lernwelt));
  root.append(lehrstoffCard(o.lehrstoff || {}));
  if (o.goals) root.append(goalsCard(o.goals, "Wochenziele"));
  if (o.not_taught && o.not_taught.length) root.append(notTaughtCard(o.not_taught));
  if (o.fach_not_taught && o.fach_not_taught.length) root.append(fachNotTaughtCard(o.fach_not_taught));
  if (o.fehlerheft) root.append(fehlerheftCard(o.fehlerheft, o.fach_fehlerheft));
  if (o.badges) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Abzeichen"),
      o.badges.length ? h("div", { class: "badge-strip" }, o.badges.map((b) => h("div", { class: "badge-item", title: b.how, style: { width: "96px" } },
        badgeSVG(b, 48), h("div", { class: "bname" }, b.name), h("div", { class: "bhow" }, fmtDate(b.earned_at.slice(0, 10))))))
        : h("p", { class: "muted" }, `${kid()} hat noch keine Abzeichen. Das erste gibt es für den ersten Stern.`)));
  }
  root.append(h("div", { class: "card" }, h("h2", {}, "Diese Woche"), sessionTable(o.week)));
  root.append(h("div", { class: "card" }, h("h2", {}, "Themen der letzten 4 Wochen"), topicTable(o.stats_4w)));
  root.append(errorTypesCard(o.error_types_4w || [], "Fehlerarten (4 Wochen)"));
}

/** Fehlerarten: was dahintersteckt, wo es auftritt und echte Beispiele mit Antwort und Lösung. */
function errorTypesCard(types, title) {
  const card = h("div", { class: "card" }, h("h2", {}, title));
  if (!types.length) { card.append(h("p", { class: "muted" }, "Keine Fehler erfasst.")); return card; }
  card.append(h("p", { class: "small muted" }, `Erkannte Fehlermuster in ${kidGen()} Antworten. Tippe auf eine Zeile für Beispiele und einen Tipp.`));
  for (const t of types) {
    const where = t.subtopics.slice(0, 3).map((x) => `${x.name} (${x.n})`).join(", ");
    card.append(h("details", { class: "errtype" },
      h("summary", {}, h("strong", {}, t.label), ` · ${t.n}×`, h("span", { class: "small muted" }, ` · ${where}`)),
      t.tip ? h("p", { class: "small" }, t.tip) : null,
      h("div", { class: "scroll" }, h("table", { class: "small" },
        h("thead", {}, h("tr", {}, h("th", {}, "Aufgabe"), h("th", {}, "Antwort"), h("th", {}, "Richtig"))),
        h("tbody", {}, t.examples.map((e) => h("tr", {},
          h("td", { html: mathHTML(e.prompt) }), h("td", { class: "nowrap bad-text" }, e.given), h("td", { class: "nowrap", html: mathHTML(e.solution) }))))))));
  }
  return card;
}

const LEVEL_WORD = { 1: "leicht", 2: "mittel", 3: "schwer", auto: "automatisch" };

/** Lehrstoff der Woche: was gerade in der Schule dran ist, kommt öfter (und auf Wunsch auf einer festen Stufe). */
function lehrstoffCard(l) {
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
  return h("div", { class: "card" }, h("h2", {}, "Lehrstoff der Woche"),
    h("p", { class: "small muted" }, "Was gerade in der Schule dran ist: Diese Unterthemen werden eingeschaltet und kommen im Tagestraining deutlich öfter. Namen oder Themen mit Komma trennen. Mit „:leicht“, „:mittel“ oder „:schwer“ legst du die Stufe fest, ein Minus davor schaltet ein Unterthema aus. Der Schwerpunkt der Vorwoche bleibt eingeschaltet, aber mit normalem Gewicht."),
    input, info,
    h("div", { class: "actions" }, h("button", { class: "btn sm", onclick: async () => {
      try { const r = await api("parent/lehrstoff", { method: "POST", body: { text: input.value } }); draw(r); toast("Lehrstoff übernommen, gilt ab sofort"); } catch (err) { toast(err.message); }
    } }, "Übernehmen")));
}

const REVIEW_STATUS = { open: ["kommt noch", "warn"], done: ["ausgebügelt", "ok"], dropped: ["aufgegeben", "bad"] };

function fehlerheftCard(f, fach) {
  const card = h("div", { class: "card" }, h("h2", {}, "Fehlerheft"),
    h("p", { class: "small muted" }, `Was beim ersten Versuch nicht geklappt hat, kommt mit neuen Zahlen wieder: nach ${(f.stages || [1, 3, 7]).join(", ").replace(/, (\d+)$/, " und $1")} Tagen. Erst wenn es ${f.rounds || 3}-mal hintereinander klappt, ist die Aufgabe ausgebügelt. Geht es wieder schief, beginnt es von vorn. Nach 3 Fehlversuchen gibt die App sie auf und das Thema solltet ihr zusammen anschauen.`),
    h("div", { class: "row" },
      h("span", {}, h("strong", {}, f.open), " offen", f.due ? ` (${f.due} fällig)` : ""),
      h("span", {}, h("strong", {}, f.done), " ausgebügelt"),
      f.dropped ? h("span", {}, h("strong", {}, f.dropped), " aufgegeben") : null));
  const other = Object.values(fach || {});
  if (other.length) {
    card.append(h("p", { class: "small muted", style: { marginTop: "10px" } }, "Andere Fächer: Falsch beantwortete Fragen kommen nach 1, 3 und 7 Tagen wieder, die Antworten neu gemischt."),
      h("table", { class: "report-subjects" }, h("thead", {}, h("tr", {}, ["Fach", "offen", "fällig", "ausgebügelt", "aufgegeben"].map((x) => h("th", {}, x)))),
        h("tbody", {}, other.map((x) => h("tr", {}, h("td", {}, x.name), h("td", {}, x.open), h("td", {}, x.due), h("td", {}, x.done), h("td", {}, x.dropped))))));
  }
  if (f.recent && f.recent.length) {
    card.append(h("details", {}, h("summary", {}, "Letzte Einträge"),
      h("div", { class: "scroll" }, h("table", {}, h("tbody", {}, f.recent.map((r) => h("tr", {},
        h("td", { class: "small nowrap" }, fmtDate(r.created_at.slice(0, 10))),
        h("td", { class: "small" }, r.subtopic),
        h("td", { class: "small", html: mathHTML(r.prompt) }),
        h("td", {}, h("span", { class: "badge " + REVIEW_STATUS[r.status][1] }, REVIEW_STATUS[r.status][0]),
          r.status === "open" ? h("span", { class: "small muted" }, ` Runde ${(r.stage || 0) + 1} von ${f.rounds || 3}, ab ${fmtDate(r.due_day)}`) : null))))))));
  }
  return card;
}

function fachNotTaughtCard(items) {
  const card = h("div", { class: "card" }, h("h2", {}, "Andere Fächer: noch nicht im Unterricht"),
    h("p", { class: "small muted" }, `${kid()} hat diese Themen als „Hatten wir noch nicht“ gemeldet. Sie sind pausiert und kommen erst wieder, wenn du sie freigibst.`));
  const list = h("div", {});
  const draw = (rows) => {
    list.innerHTML = "";
    if (!rows.length) { list.append(h("p", { class: "muted" }, "Nichts mehr pausiert.")); return; }
    rows.forEach((x) => list.append(h("div", { class: "nt-row" },
      h("div", {}, h("strong", {}, `${x.subject_name}: ${x.topic_name}`), h("span", { class: "muted" }, ` · ${x.count}× gemeldet, zuletzt ${fmtDate(x.last.slice(0, 10))}`),
        h("ul", { class: "small" }, x.examples.map((e) => h("li", {}, e)))),
      h("button", { class: "btn sm", onclick: async () => {
        try { const r = await api(`parent/katalog/${x.subject}/topics/${encodeURIComponent(x.topic)}/reactivate`, { method: "POST" }); toast(`${x.topic_name} ist wieder aktiv`); draw(r.open); } catch (err) { toast(err.message); }
      } }, "Jetzt im Unterricht, wieder freigeben"))));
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
    if (!rows.length) { list.append(h("p", { class: "muted" }, "Nichts mehr pausiert.")); return; }
    rows.forEach((x) => list.append(h("div", { class: "nt-row" },
      h("div", {}, h("strong", {}, x.subtopic), h("span", { class: "muted" }, ` · ${x.topic} · ${x.count}× gemeldet, zuletzt ${fmtDate(x.last.slice(0, 10))}`),
        h("ul", { class: "small" }, x.examples.map((e) => h("li", { html: mathHTML(e) })))),
      h("button", { class: "btn sm", onclick: async () => {
        try { const r = await api(`parent/not_taught/${encodeURIComponent(x.subtopic_id)}/reactivate`, { method: "POST" }); toast(`${x.subtopic} ist wieder aktiv`); draw(r.open); } catch (err) { toast(err.message); }
      } }, "Jetzt im Unterricht, wieder aktivieren"))));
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
  const form = h("div", { class: "row card" },
    h("label", { class: "inline" }, "Von ", h("input", { type: "date", value: start, onchange: (e) => { start = e.target.value; load(); } })),
    h("label", { class: "inline" }, "bis ", h("input", { type: "date", value: end, onchange: (e) => { end = e.target.value; load(); } })));
  root.append(form, box);
  async function load() {
    box.innerHTML = "";
    const [days, stats] = await Promise.all([api(`parent/days?start=${start}&end=${end}`), api(`parent/stats?start=${start}&end=${end}`)]);
    box.append(h("div", { class: "card" }, h("h2", {}, "Tagesergebnisse und Lernzielkontrollen"), sessionTable(days.slice().reverse())));
    box.append(h("div", { class: "card" }, h("h2", {}, "Erfolgsquoten pro Thema und Unterthema"), topicTable(stats.topics)));
    box.append(errorTypesCard(stats.error_types || [], "Fehlerarten"));
  }
  await load();
  root.append(await blitzCardParent());
}

async function blitzCardParent() {
  const b = await api("parent/blitz");
  const card = h("div", { class: "card" }, h("h2", {}, "⚡ Blitzrunde Einmaleins"),
    h("p", { class: "small muted" }, `Freiwillig, ohne Sterne, ${b.seconds} Sekunden. Rekord: ${b.best ? b.best.correct + " richtig (" + fmtDate(b.best.day, true) + ")" : "noch keiner"}.`));
  if (!b.rounds.length) { card.append(h("p", { class: "muted" }, `${kid()} hat noch keine Blitzrunde gespielt.`)); return card; }
  if (b.weeks.length) {
    card.append(h("h3", {}, "Pro Woche"), h("div", { class: "scroll" }, h("table", {},
      h("thead", {}, h("tr", {}, ["Woche ab", "Runden", "Bestes Ergebnis", "Durchschnitt"].map((x) => h("th", {}, x)))),
      h("tbody", {}, b.weeks.map((w) => h("tr", {}, h("td", {}, fmtDate(w.first_day, true)), h("td", {}, w.n), h("td", {}, w.best), h("td", {}, String(w.avg).replace(".", ","))))))));
  }
  card.append(h("h3", {}, "Letzte Runden"), h("div", { class: "scroll" }, h("table", {},
    h("thead", {}, h("tr", {}, ["Tag", "Uhrzeit", "Richtig", "Falsch", "Dauer", ""].map((x) => h("th", {}, x)))),
    h("tbody", {}, b.rounds.map((r) => h("tr", {}, h("td", {}, fmtDate(r.day, true)), h("td", {}, r.started_at.slice(11, 16)),
      h("td", {}, r.correct), h("td", {}, r.wrong), h("td", {}, `${r.seconds} s`), h("td", {}, r.record ? h("span", { class: "badge ok" }, "Rekord") : "")))))));
  return card;
}

export async function pSession(root, id) {
  const s = await api(`parent/session/${id}`);
  const r = s.result || {};
  root.append(h("div", { class: "card" }, h("a", { href: "#/eltern/ergebnisse" }, "← zurück"),
    h("h2", {}, `${KIND[s.kind]} am ${fmtDate(s.day, true)}`),
    h("p", {}, `Status: ${status[s.status]} · Erstversuch ${s.first_correct}/${s.total} · nach Nachbearbeitung ${s.final_correct}/${s.total}` +
      (r.grade ? ` · Stufe: ${r.grade}` : "") + (r.success !== undefined ? (r.success ? " · Stern" : " · kein Stern") : "")),
    timingLine(s.timing),
    s.plan ? h("details", {}, h("summary", {}, "Wie wurde die Serie zusammengestellt?"), h("ul", {}, (s.plan.explain || []).map((x) => h("li", {}, x)))) : null));
  if (s.kind === "placement" && (r.placement || r.levels)) {
    const rows = r.placement || Object.entries(r.levels).map(([topic, level]) => ({ topic, level, level_name: LEVEL[level] }));
    root.append(h("div", { class: "card" }, h("h2", {}, "Ergebnis der Einstufung"),
      h("p", { class: "small muted" }, "Pro Thema zählt der erste Versuch: ab 90 % richtig Stufe schwer, ab 50 % mittel, sonst leicht. Die Stufe gilt für alle Unterthemen des Themas und passt sich danach automatisch an."),
      h("table", {}, h("thead", {}, h("tr", {}, ["Thema", "Richtig im Erstversuch", "Eingestuft als"].map((x) => h("th", {}, x)))),
        h("tbody", {}, rows.map((x) => h("tr", {}, h("td", {}, x.topic),
          h("td", {}, x.total ? `${x.correct} von ${x.total}` : "–"),
          h("td", {}, h("span", { class: "badge" }, x.level_name || LEVEL[x.level] || "–")))))),
      h("p", { class: "small muted" }, "Die aktuelle Stufe jedes Unterthemas siehst du unter Fächer & Lernplan → Mathe-Themen.")));
  }
  const tbl = h("table", {},
    h("thead", {}, h("tr", {}, ["#", "Thema", "Aufgabe", "Lösung", "Antworten", "Zeit", "Erst", "End"].map((x) => h("th", {}, x)))),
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
  root.append(h("div", { class: "card scroll" }, tbl));
  if (s.not_taught && s.not_taught.length) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Als „Hatten wir noch nicht“ gemeldet"),
      h("p", { class: "small muted" }, "Diese Aufgaben wurden durch andere ersetzt und zählen nicht."),
      h("table", {}, h("thead", {}, h("tr", {}, ["#", "Unterthema", "Aufgabe", "Versuche vorher", "Uhrzeit"].map((x) => h("th", {}, x)))),
        h("tbody", {}, s.not_taught.map((x) => h("tr", {}, h("td", {}, x.pos + 1), h("td", {}, x.subtopic),
          h("td", { html: mathHTML(x.prompt) }), h("td", {}, x.attempts), h("td", {}, fmtClock(x.at))))))));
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

  const ensure = (tid) => (cfg.topics[tid] ||= { status: "inactive", weight: 1, count: null, difficulty: "auto", subtopics: {} });
  const ensureSub = (tid, sid) => (ensure(tid).subtopics[sid] ||= { status: "inactive", difficulty: "auto", weight: 1 });
  const WEIGHTS = [[0.5, "seltener"], [1, "normal"], [2, "2× so oft"], [3, "3× so oft"]];
  const wsel = (value, onchange) => h("select", { onchange: (e) => { onchange(Number(e.target.value)); preview(); } },
    WEIGHTS.map(([k, v]) => h("option", { value: k, selected: Number(value ?? 1) === k }, v)),
    WEIGHTS.some(([k]) => k === Number(value ?? 1)) ? null : h("option", { value: value, selected: true }, `${value}×`));

  const preview = async () => {
    previewBox.innerHTML = "";
    try {
      const p = await api("parent/config/preview", { method: "POST", body: { config: cfg } });
      const d = p.daily;
      if (d.error) { previewBox.append(h("p", { class: "err" }, d.error)); return; }
      const names = Object.fromEntries(cat.map((t) => [t.id, t.name]));
      previewBox.append(h("p", {}, h("strong", {}, "Tagestraining: "), Object.entries(d.topics).map(([k, v]) => `${names[k] || k} ${v}`).join(" · ")),
        h("details", {}, h("summary", { class: "small" }, "Rechenweg"), h("ul", { class: "small" }, d.explain.map((x) => h("li", {}, x)))));
    } catch (err) { previewBox.append(h("p", { class: "err" }, err.message)); }
  };

  const sel = (value, onchange) => h("select", { onchange: (e) => { onchange(e.target.value); preview(); } },
    Object.entries(LEVEL).map(([k, v]) => h("option", { value: k, selected: String(value) === k }, v)));
  const sw = (checked, onchange, label) => h("label", { class: "switch", title: label },
    h("input", { type: "checkbox", checked, "aria-label": label, onchange: (e) => { onchange(e.target.checked); preview(); } }), h("span"));

  const list = h("div", {});
  for (const t of cat.filter((x) => !x.archived)) {
    const tc = ensure(t.id);
    const box = h("div", { class: "topic" + (tc.status === "active" ? "" : " off") });
    box.append(h("div", { class: "row" },
      sw(tc.status === "active", (v) => { tc.status = v ? "active" : "inactive"; box.classList.toggle("off", !v); }, `${t.name} aktiv`),
      h("strong", { style: { fontSize: "1.1rem" } }, t.name),
      t.supported ? null : h("span", { class: "badge warn" }, "noch nicht unterstützt"),
      h("span", { class: "muted small" }, `Klasse ${t.grades || t.grade}`), h("span", { class: "spacer" }),
      h("label", { class: "inline small" }, "Gewicht ", h("input", { type: "number", min: 0, step: 5, value: tc.weight, onchange: (e) => { tc.weight = Number(e.target.value) || 0; preview(); } })),
      h("label", { class: "inline small" }, "feste Anzahl ", h("input", { type: "number", min: 0, max: 20, placeholder: "–", value: tc.count ?? "", onchange: (e) => { tc.count = e.target.value === "" ? null : Number(e.target.value); preview(); } })),
      h("label", { class: "inline small" }, "Schwierigkeit ", sel(tc.difficulty, (v) => { tc.difficulty = v; }))));
    if (t.description) box.append(h("div", { class: "small muted" }, t.description));
    for (const s of t.subtopics.filter((x) => !x.archived)) {
      const sc = ensureSub(t.id, s.id);
      box.append(h("div", { class: "sub" },
        sw(sc.status === "active", (v) => { sc.status = v ? "active" : "inactive"; }, `${s.name} aktiv`),
        h("span", { class: "nm" }, s.name, " ", s.supported ? h("span", { class: "badge" }, `Stufe jetzt: ${LEVEL[s.level]}`) : h("span", { class: "badge warn" }, "noch nicht unterstützt")),
        h("label", { class: "inline small" }, "Häufigkeit ", wsel(sc.weight, (v) => { sc.weight = v; })),
        h("label", { class: "inline small" }, "Schwierigkeit ", sel(sc.difficulty, (v) => { sc.difficulty = v; })),
        s.builtin ? null : h("button", { class: "btn ghost sm", onclick: async () => { if (!confirm(`Unterthema „${s.name}“ archivieren?`)) return; await api(`parent/subtopics/${s.id}`, { method: "PATCH", body: { archived: true } }); toast("Archiviert"); rerender(); } }, "Archivieren")));
    }
    box.append(h("div", { class: "row", style: { marginTop: "8px" } },
      h("button", { class: "btn ghost sm", onclick: () => addSub(t) }, "+ Unterthema"),
      t.builtin ? null : h("button", { class: "btn ghost sm", onclick: async () => { if (!confirm(`Thema „${t.name}“ archivieren? Ergebnisse bleiben erhalten.`)) return; await api(`parent/topics/${t.id}`, { method: "PATCH", body: { archived: true } }); toast("Archiviert"); rerender(); } }, "Thema archivieren")));
    list.append(box);
  }

  // Automatik
  if (cfg.auto === undefined) cfg.auto = true;
  const autoBox = h("div", { class: "card" }, h("h2", {}, "Automatischer Plan"),
    h("label", { class: "inline" }, h("input", { type: "checkbox", checked: cfg.auto, onchange: (e) => { cfg.auto = e.target.checked; preview(); } }),
      `Aufgaben täglich nach ${kidGen()} Ergebnissen verteilen (empfohlen)`),
    h("p", { class: "small muted" }, "Unsichere Unterthemen kommen öfter, sichere seltener, lange nicht geübte kommen wieder. Deine Gewichte, festen Anzahlen und die Häufigkeit pro Unterthema werden dabei mit eingerechnet. Ausgeschaltet gilt nur deine feste Verteilung."));

  // Freitag
  const fr = cfg.friday ||= { mode: "practiced", weights: {} };
  const frBox = h("div", { class: "card" }, h("h2", {}, "Lernzielkontrolle am Freitag"),
    h("label", { class: "inline" }, h("input", { type: "radio", name: "frm", checked: fr.mode === "practiced", onchange: () => { fr.mode = "practiced"; frW.classList.add("hide"); } }), `Themen, die ${kid(false)} diese Woche tatsächlich geübt hat (empfohlen)`), h("br"),
    h("label", { class: "inline" }, h("input", { type: "radio", name: "frm", checked: fr.mode === "custom", onchange: () => { fr.mode = "custom"; frW.classList.remove("hide"); } }), "Eigene Gewichtung"));
  const frW = h("div", { class: fr.mode === "custom" ? "" : "hide" },
    cat.filter((t) => !t.archived).map((t) => h("label", { class: "inline", style: { marginRight: "16px" } }, t.name, " ",
      h("input", { type: "number", min: 0, step: 5, value: fr.weights[t.id] ?? 0, onchange: (e) => { fr.weights[t.id] = Number(e.target.value) || 0; } }))));
  frBox.append(frW);

  // Übernahme
  const eff = data.effective;
  const modeBox = h("div", { class: "card" }, h("h2", {}, "Änderungen übernehmen"),
    [["immediate", `Sofort, für noch nicht begonnene Aufgaben (ab ${fmtDate(eff.immediate)})`],
     ["next_day", `Ab dem nächsten Lerntag (${fmtDate(eff.next_day)})`],
     ["next_week", `Ab der kommenden Woche (${fmtDate(eff.next_week)})`]].map(([m, label]) =>
      h("div", {}, h("label", { class: "inline" }, h("input", { type: "radio", name: "mode", checked: m === mode, onchange: () => { mode = m; } }), label))),
    h("p", { class: "small muted" }, "Bereits begonnene Aufgaben, laufende Lernzielkontrollen und gespeicherte Ergebnisse bleiben immer unverändert. Eine neue Änderung ersetzt eine noch nicht gültige, geplante Änderung."),
    previewBox,
    h("div", { class: "actions" }, h("button", { class: "btn", onclick: async (e) => {
      e.target.disabled = true;
      try {
        const r = await api("parent/config", { method: "POST", body: { config: cfg, mode } });
        toast(`Gespeichert, gültig ab ${fmtDate(r.effective_from, true)}` + (r.regenerated ? `, ${r.regenerated} Aufgaben neu zusammengestellt` : ""));
        rerender();
      } catch (err) { toast(err.message); e.target.disabled = false; }
    } }, "Speichern")));

  const addBox = h("div", { class: "card" }, h("h2", {}, "Neues Thema"),
    h("p", { class: "small muted" }, "Ein neues Thema ist erst in automatischen Übungen dabei, wenn ein Unterthema einen geprüften Aufgabentyp hat. Sonst steht dort „noch nicht unterstützt“."),
    (() => {
      const n = h("input", { type: "text", placeholder: "Name, z. B. Prozentrechnung" });
      const d = h("input", { type: "text", placeholder: "Beschreibung" });
      const g = h("input", { type: "number", value: 7, min: 1, max: 13 });
      return h("div", { class: "row" }, n, d, h("label", { class: "inline" }, "Klasse ", g),
        h("button", { class: "btn sm", onclick: async () => { try { await api("parent/topics", { method: "POST", body: { name: n.value, description: d.value, grade: Number(g.value) } }); toast("Thema angelegt (zunächst inaktiv)"); rerender(); } catch (err) { toast(err.message); } } }, "Anlegen"));
    })());

  const versions = h("div", { class: "card" }, h("h2", {}, "Änderungsverlauf"),
    h("table", {}, h("tbody", {}, data.versions.map((v) => h("tr", {}, h("td", {}, `gültig ab ${fmtDate(v.effective_from, true)}`), h("td", { class: "small" }, v.note || ""), h("td", { class: "small muted" }, `${v.created_by}, ${v.created_at.slice(0, 16).replace("T", " ")}`))))));

  root.append(h("div", { class: "card" }, h("h2", {}, "Themen, Gewichtung und Schwierigkeit"),
    h("p", { class: "small muted" }, "Gewichte sind relativ: 50/30/20 oder 5/3/2 ergeben dasselbe. Eine feste Anzahl hat Vorrang vor dem Gewicht. Die Häufigkeit eines Unterthemas verteilt die Aufgaben innerhalb des Themas, z. B. „Schriftlich 3× so oft“. Manuell gesetzte Schwierigkeit hat Vorrang vor der Automatik."), list),
  autoBox, frBox, modeBox, addBox, versions);
  preview();

  async function addSub(t) {
    const gens = data.generators.filter((g) => g.supported);
    const dlg = h("div", { class: "card" });
    const n = h("input", { type: "text", placeholder: "Name des Unterthemas" });
    const g = h("select", {}, h("option", { value: "" }, "noch kein Aufgabentyp (noch nicht unterstützt)"), gens.map((x) => h("option", { value: x.id }, `${x.title}`)));
    dlg.append(h("h3", {}, `Neues Unterthema für ${t.name}`), h("div", { class: "row" }, n, g,
      h("button", { class: "btn sm", onclick: async () => { try { await api(`parent/topics/${t.id}/subtopics`, { method: "POST", body: { name: n.value, generator: g.value || null } }); toast("Unterthema angelegt (zunächst inaktiv)"); rerender(); } catch (err) { toast(err.message); } } }, "Anlegen")));
    list.prepend(dlg);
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
      h("div", { class: "row", style: { marginTop: "10px" } },
        h("button", { class: "btn soft sm", onclick: () => copyWeek() }, "Montag-Plan auf Di–Do übertragen"))));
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
        box.append(card);
        continue;
      }
      const past = d.day < today;
      const reason = h("input", { type: "text", placeholder: "Grund (z. B. Krank, Ausflug)", value: free?.reason || "" });
      card.append(h("div", { class: "row" },
        h("h3", { style: { margin: 0 } }, longDate(d.day).replace(/\.\d{4}$/, ".")),
        d.weekday === 4 ? h("span", { class: "badge brand" }, "Lernzielkontrolle") : null,
        free ? h("span", { class: "badge warn" }, `lernfrei: ${free.reason || "ja"}${free.source === "ha" ? " (aus Home Assistant)" : ""}`) : null,
        h("span", { class: "spacer" }),
        reason,
        h("button", { class: "btn ghost sm", onclick: async () => { await api(`parent/free/${d.day}`, { method: "PUT", body: { free: !free || free.source === "ha", reason: reason.value || "lernfrei" } }); load(); } }, free && free.source === "manual" ? "Lernfrei aufheben" : "Als lernfrei markieren")));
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
        const inputs = topics.map((t) => h("label", { class: "inline", style: { marginRight: "14px" } }, t.name, " ",
          h("input", { type: "number", min: 0, step: 5, value: weights[t.id], title: "Gewicht", onchange: (e) => { weights[t.id] = Number(e.target.value) || 0; } }),
          h("span", { class: "small muted" }, " oder fest "),
          h("input", { type: "number", min: 0, max: 15, value: counts[t.id], placeholder: "–", title: "feste Anzahl", onchange: (e) => { counts[t.id] = e.target.value; } })));
        card.append(h("details", plan ? { open: true } : {}, h("summary", { class: "small" }, plan ? "Eigener Plan für diesen Tag" : "Eigenen Tagesplan festlegen (überschreibt die Automatik)"),
          h("div", {}, inputs),
          h("div", { class: "actions" },
            h("button", { class: "btn sm", onclick: async () => {
              try {
                const c = Object.fromEntries(Object.entries(counts).filter(([, v]) => v !== "" && Number(v) > 0).map(([k, v]) => [k, Number(v)]));
                const w = Object.fromEntries(Object.entries(weights).filter(([, v]) => v > 0));
                await api(`parent/plans/${d.day}`, { method: "PUT", body: { plan: { weights: w, counts: c } } }); toast("Tagesplan gespeichert"); load();
              } catch (err) { toast(err.message); }
            } }, "Tagesplan speichern"),
            plan ? h("button", { class: "btn ghost sm", onclick: async () => { await api(`parent/plans/${d.day}`, { method: "PUT", body: { plan: null } }); toast("Tagesplan entfernt"); load(); } }, "Zurück zur Automatik") : null)));
      } else {
        card.append(h("p", { class: "small muted" }, "Inhalte der Freitagskontrolle stellst du unter „Mathe-Themen“ ein."));
      }
      box.append(card);
    }
  }

  async function copyWeek() {
    const p = await api(`parent/plans?start=${mon}&end=${mon}`);
    const plan = p.plans[mon];
    if (!plan) { toast("Für Montag gibt es keinen eigenen Plan."); return; }
    for (let i = 1; i <= 3; i++) await api(`parent/plans/${addDays(mon, i)}`, { method: "PUT", body: { plan: { weights: plan.weights, counts: plan.counts } } });
    toast("Plan auf Dienstag bis Donnerstag übertragen");
    load();
  }

  await load();
}

function needsTable(needs) {
  if (!needs.length) return h("p", { class: "muted" }, "Noch keine aktiven Themen.");
  const label = (f) => f >= 2.5 ? h("span", { class: "badge bad" }, "viel üben") : f >= 1.5 ? h("span", { class: "badge warn" }, "öfter") : f < 1 ? h("span", { class: "badge ok" }, "seltener") : h("span", { class: "badge" }, "normal");
  return h("details", {}, h("summary", {}, "Übungsbedarf pro Unterthema"),
    h("div", { class: "scroll" }, h("table", {},
      h("thead", {}, h("tr", {}, ["Thema", "Unterthema", "Stufe", "Bedarf", "Grund"].map((x) => h("th", {}, x)))),
      h("tbody", {}, needs.map((n) => h("tr", {}, h("td", {}, n.topic), h("td", {}, n.subtopic), h("td", {}, LEVEL[n.level]), h("td", {}, label(n.factor)), h("td", { class: "small muted" }, n.why)))))));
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
  root.append(h("div", { class: "card center" }, h("h2", {}, "Mathesterne"), starRow(s.progress, s.goal),
    h("p", { class: "starnum" }, `${s.balance} Sterne gesamt · ${s.text}`)));
  const subs = d.subjects || [];
  const subName = Object.fromEntries(subs.map((x) => [x.subject, x.subject_name]));
  if (subs.length > 1) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Sternenkonten je Fach"),
      h("p", { class: "small muted" }, "Jedes Fach hat ein eigenes Konto. Pro Fach gibt es höchstens einen Stern am Tag, 5 Sterne im selben Fach ergeben eine Belohnung. Fächer, die noch aus sind, bekommen erst Aufgaben, wenn du sie einschaltest."),
      h("table", {}, h("tbody", {}, subs.map((x) => h("tr", {},
        h("td", {}, h("span", { style: { color: x.color } }, "● "), x.subject_name),
        h("td", {}, `${x.balance} Sterne`), h("td", { class: "small muted" }, x.enabled ? x.text : "noch aus")))))));
  }

  const rw = h("div", { class: "card" }, h("h2", {}, "Belohnungen"),
    h("p", { class: "small muted" }, "Die Lernwelt verwaltet nur die Belohnung. Was am Belohnungstag erlaubt ist (z. B. mehr Spielzeit), gibst du selbst frei; sie schaltet nichts automatisch frei."));
  const open = d.rewards.filter((r) => r.status === "earned" || r.status === "approved");
  if (!open.length) rw.append(h("p", {}, "Keine offenen Belohnungen."));
  for (const r of open) {
    const days = nextWeekendDays();
    const pick = h("select", {}, days.map((x) => h("option", { value: x, selected: x === r.reward_day }, fmtDate(x, true))));
    rw.append(h("div", { class: "topic" },
      h("div", { class: "row" }, h("strong", {}, `${subName[r.subject_id] || "Mathematik"}: Belohnung Nr. ${r.seq}`), h("span", { class: "badge " + (r.status === "approved" ? "ok" : "warn") }, r.status === "approved" ? `genehmigt für ${fmtDate(r.reward_day, true)}` : "verdient, wartet auf Freigabe"),
        h("span", { class: "small muted" }, `verdient am ${fmtDate(r.earned_at, true)}`)),
      h("div", { class: "row", style: { marginTop: "8px" } }, "Tag: ", pick,
        h("button", { class: "btn sm", onclick: async () => { try { await api(`parent/rewards/${r.id}/approve`, { method: "POST", body: { day: pick.value } }); toast("Genehmigt"); rerender(); } catch (err) { toast(err.message); } } }, r.status === "approved" ? "Tag ändern" : "Genehmigen"),
        r.status === "approved" ? h("button", { class: "btn ok sm", onclick: async () => { if (!confirm("Als eingelöst markieren? Dabei werden 5 Sterne abgezogen.")) return; try { await api(`parent/rewards/${r.id}/redeem`, { method: "POST" }); toast("Eingelöst, 5 Sterne abgezogen"); rerender(); } catch (err) { toast(err.message); } } }, "Als eingelöst markieren") : null)));
  }
  const done = d.rewards.filter((r) => r.status === "redeemed" || r.status === "cancelled");
  if (done.length) {
    rw.append(h("h3", {}, "Bereits eingelöst"), h("table", {}, h("tbody", {}, done.map((r) => h("tr", {},
      h("td", {}, `${subName[r.subject_id] || "Mathematik"} Nr. ${r.seq}`), h("td", {}, r.status === "redeemed" ? `${names.reward} ${fmtDate(r.reward_day, true)}` : `zurückgenommen: ${r.note}`),
      h("td", { class: "small muted" }, r.redeemed_by ? `bestätigt von ${r.redeemed_by}` : ""))))));
  }
  root.append(rw);

  const delta = h("input", { type: "number", value: 1, min: -20, max: 20 });
  const reason = h("input", { type: "text", placeholder: "Grund (Pflicht)", style: { flex: 1 } });
  const fach = h("select", {}, (subs.length ? subs : [{ subject: "mathe", subject_name: "Mathematik" }]).map((x) => h("option", { value: x.subject }, x.subject_name)));
  root.append(h("div", { class: "card" }, h("h2", {}, "Sterne korrigieren"),
    h("div", { class: "row" }, "Fach ", fach, "Änderung ", delta, reason,
      h("button", { class: "btn sm", onclick: async () => { try { await api("parent/stars/correct", { method: "POST", body: { delta: Number(delta.value), reason: reason.value, subject: fach.value } }); toast("Korrektur gespeichert"); rerender(); } catch (err) { toast(err.message); } } }, "Buchen"))));

  root.append(h("div", { class: "card scroll" }, h("h2", {}, "Sternbewegungen"), h("table", {},
    h("thead", {}, h("tr", {}, ["Datum", "Fach", "Änderung", "Grund", "Notiz", "von"].map((x) => h("th", {}, x)))),
    h("tbody", {}, d.ledger.map((l) => h("tr", {}, h("td", {}, l.created_at.slice(0, 16).replace("T", " ")), h("td", {}, subName[l.subject_id] || "Mathematik"), h("td", {}, l.delta > 0 ? `+${l.delta}` : l.delta),
      h("td", {}, { daily: "Lerntag", friday: "Freitagskontrolle", redeem: "Einlösung", correction: "Korrektur" }[l.reason] || l.reason), h("td", {}, l.note), h("td", { class: "small" }, l.created_by)))))));

  function rerender() { root.innerHTML = ""; pStars(root); }
}

// ---------------------------------------------------------------- Berichte

export async function pReports(root, week) {
  const list = await api("parent/reports");
  const today = localToday();
  const sel = h("select", { onchange: (e) => { location.hash = `#/eltern/berichte/${e.target.value}`; } },
    list.map((r) => h("option", { value: r.week, selected: r.week === week }, r.week)));
  root.append(h("div", { class: "card row" }, h("strong", {}, "Wochenbericht"), list.length ? sel : h("span", { class: "muted" }, "Noch keine Berichte. Der erste entsteht nach der Freitagskontrolle."),
    h("span", { class: "spacer" }),
    h("button", { class: "btn soft sm", onclick: async () => {
      const wk = isoWeek(today);
      await api(`parent/reports/${wk}/build`, { method: "POST" }); location.hash = `#/eltern/berichte/${wk}`;
    } }, "Bericht dieser Woche erstellen")));
  week = week || (list[0] && list[0].week);
  if (!week) return;
  const r = await api(`parent/reports/${week}`);
  const fr = r.friday;
  root.append(h("div", { class: "card" }, h("h2", {}, `Woche ${r.week} (${fmtDate(r.from, true)} bis ${fmtDate(r.to, true)})`),
    h("ul", {}, r.summary.map((x) => h("li", {}, x))),
    h("p", {}, `Sterne diese Woche: ${r.stars_week}`),
    fr && fr.result ? h("p", {}, h("strong", {}, "Lernzielkontrolle: "),
      `Erstversuch ${fr.result.first_correct} von ${fr.result.total} (${fr.result.grade}), nach Nachbearbeitung ${fr.result.final_correct}`) : h("p", { class: "muted" }, "Keine abgeschlossene Lernzielkontrolle in dieser Woche.")));
  if (r.faecher) root.append(subjectsReport(r.faecher));
  root.append(h("div", { class: "card" }, h("h2", {}, "Mathe: Ergebnisse pro Thema (mit Vergleich zur Vorwoche)"), topicTable(r.topics)));
  root.append(h("div", { class: "grid" },
    h("div", { class: "card" }, h("h2", {}, "Stärken"), r.strengths.length ? h("ul", {}, r.strengths.map((x) => h("li", {}, x))) : h("p", { class: "muted" }, "Noch zu wenig Daten.")),
    h("div", { class: "card" }, h("h2", {}, "Förderbedarf"), r.needs.length ? h("ul", {}, r.needs.map((x) => h("li", {}, x))) : h("p", { class: "muted" }, "Nichts Auffälliges.")),
    h("div", { class: "card" }, h("h2", {}, "Häufigste Fehler"), r.errors.length ? h("ul", {}, r.errors.map((e) => h("li", {}, `${e.label} bei ${e.subtopic}: ${e.n}×`))) : h("p", { class: "muted" }, "Keine."))));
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
    h("table", { class: "report-subjects" }, h("thead", {}, h("tr", {}, ["Fach", "Serien geschafft", "Aufgaben", "Erster Versuch", "Sterne"].map((x) => h("th", {}, x)))),
      h("tbody", {}, f.subjects.map((w) => h("tr", {},
        h("td", {}, h("span", { class: "dot", style: `background:${w.color}` }), " ", w.name),
        h("td", {}, w.sessions ? `${w.success} von ${w.sessions}` : "–"), h("td", {}, w.tasks || "–"),
        h("td", {}, pct(w.rate)), h("td", {}, w.stars)))))));
  for (const w of f.subjects) {
    if (w.subject === "mathe" || !w.tasks) continue;
    const card = h("div", { class: "card" }, h("h2", {}, `${w.name}: ${w.tasks} Aufgaben, ${pct(w.rate)} im ersten Versuch`));
    card.append(h("table", {}, h("thead", {}, h("tr", {}, ["Thema", "Aufgaben", "Erster Versuch"].map((x) => h("th", {}, x)))),
      h("tbody", {}, w.topics.map((t) => h("tr", {}, h("td", {}, t.name), h("td", {}, t.n), h("td", {}, pct(t.rate)))))));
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
    h("p", { class: "small muted" }, "So spricht die Lernwelt die angemeldete Person an. Leer lassen = Name aus Home Assistant."));
  if (!people.length) { card.append(h("p", { class: "muted" }, "Noch kein Konto bekannt.")); return card; }
  card.append(h("table", {}, h("tbody", {}, fields.map(([p, inp]) => h("tr", {},
    h("td", {}, h("span", { class: "badge" }, ROLE[p.role] || p.role)),
    h("td", { class: "small muted" }, p.ha_name || "ohne Namen"),
    h("td", {}, inp))))),
    h("p", { class: "small muted" }, "Ein Konto erscheint hier, sobald es die Lernwelt einmal geöffnet hat."),
    h("div", { class: "actions" }, h("button", { class: "btn sm", onclick: async () => {
      const body = { names: Object.fromEntries(fields.map(([p, inp]) => [p.id, inp.value.trim()])) };
      try { await api("parent/settings", { method: "PUT", body }); toast("Gespeichert. Gilt beim nächsten Öffnen."); } catch (err) { toast(err.message); }
    } }, "Speichern")));
  return card;
}

export async function pSettings(root) {
  const [c, people] = await Promise.all([api("parent/config"), api("parent/people")]);
  const s = c.settings;
  root.append(namesCard(people));
  const grade = h("select", {}, [h("option", { value: "", selected: !s.child_grade }, "nicht gewählt"),
    ...[5, 6, 7, 8, 9, 10, 11, 12].map((g) => h("option", { value: g, selected: s.child_grade === g }, `Klasse ${g}`))]);
  const review = h("input", { type: "checkbox", checked: !!s.review_previous });
  root.append(h("div", { class: "card" }, h("h2", {}, "Klasse"),
    h("p", { class: "small muted" }, `Wählst du eine Klasse, sind ab sofort genau die Themen dieser Klasse aktiv. Eigene Themen bleiben, wie sie sind. ${kid()} bekommt danach zuerst einen kurzen Einstufungstest ohne Stern. Unter Fächer & Lernplan → „Mathe-Themen“ kannst du alles weiter anpassen.`),
    h("div", { class: "row" }, h("label", { class: "inline" }, "Klasse ", grade),
      h("label", { class: "inline" }, review, "Stoff der Vorklasse wiederholen"),
      h("button", { class: "btn sm", onclick: async () => {
        if (!grade.value) { toast("Bitte eine Klasse auswählen."); return; }
        const g = Number(grade.value), rv = review.checked;
        if (s.child_grade === g && !!s.review_previous === rv) { toast("Das ist schon so eingestellt."); return; }
        if (!confirm(`Themen für Klasse ${g}${rv ? ` mit Wiederholung Klasse ${g - 1}` : ""} einschalten? Themen anderer Klassen werden ausgeschaltet.`)) return;
        try {
          await api("parent/settings", { method: "PUT", body: { child_grade: g, review_previous: rv } });
          s.child_grade = g; s.review_previous = rv;
          toast(`Klasse ${g}${rv ? ` mit Wiederholung Klasse ${g - 1}` : ""} eingestellt`);
        } catch (err) { toast(err.message); }
      } }, "Übernehmen")),
    h("p", { class: "small muted" }, "Mit Wiederholung kommen die Themen der Vorklasse mit halbem Gewicht dazu.")));
  const hol = h("input", { type: "checkbox", checked: s.holidays_free });
  const ents = h("input", { type: "text", value: (s.holiday_entities || []).join(", "), style: { width: "100%" } });
  const wd = h("input", { type: "text", value: s.workday_entity || "", style: { width: "100%" } });
  root.append(h("div", { class: "card" }, h("h2", {}, "Lernfreie Tage aus Home Assistant"),
    h("label", { class: "inline" }, hol, "Schulferien und Feiertage sind lernfrei"),
    h("p", { class: "small muted" }, "Ferien-Sensoren (Komma-getrennt, Zustand „an“ = Ferien):"), ents,
    h("p", { class: "small muted" }, "Arbeitstag-Sensor (Zustand „aus“ an einem Werktag = Feiertag):"), wd,
    h("div", { class: "actions" }, h("button", { class: "btn sm", onclick: async () => {
      try { await api("parent/settings", { method: "PUT", body: { holidays_free: hol.checked, holiday_entities: ents.value.split(",").map((x) => x.trim()).filter(Boolean), workday_entity: wd.value.trim() } }); toast("Gespeichert"); } catch (err) { toast(err.message); }
    } }, "Speichern"))));
  const lse = h("input", { type: "text", value: s.lehrstoff_entity || "", placeholder: "input_text.mathewelt_lehrstoff", style: { width: "100%" } });
  root.append(h("div", { class: "card" }, h("h2", {}, "Lehrstoff der Woche aus Home Assistant"),
    h("p", { class: "small muted" }, "Optional: Ein Textfeld-Helfer in Home Assistant. Ändert sich sein Text, übernimmt die App ihn innerhalb von 5 Minuten als Lehrstoff der Woche (gleiches Format wie auf der Übersicht)."), lse,
    h("div", { class: "actions" }, h("button", { class: "btn sm", onclick: async () => {
      try { await api("parent/settings", { method: "PUT", body: { lehrstoff_entity: lse.value.trim() } }); toast("Gespeichert"); } catch (err) { toast(err.message); }
    } }, "Speichern"))));

  const rname = h("input", { type: "text", maxlength: 40, value: s.reward_name || "", placeholder: "Belohnungstag" });
  root.append(h("div", { class: "card" }, h("h2", {}, "Belohnung"),
    h("p", { class: "small muted" }, "So heißt die Belohnung für 5 Sterne, z. B. „Spieletag“ oder „Kinotag“."),
    h("div", { class: "row" }, rname, h("button", { class: "btn sm", onclick: async () => {
      try { await api("parent/settings", { method: "PUT", body: { reward_name: rname.value } }); toast("Gespeichert. Gilt beim nächsten Öffnen."); } catch (err) { toast(err.message); }
    } }, "Speichern"))));

  const ewort = h("input", { type: "text", maxlength: 40, value: s.eltern_wort || "", placeholder: "deine Eltern" });
  root.append(h("div", { class: "card" }, h("h2", {}, "Anrede der Eltern"),
    h("p", { class: "small muted" }, "So nennt die Lernwelt euch gegenüber dem Kind, z. B. „Mama oder Papa“. Leer lassen für „deine Eltern“."),
    h("div", { class: "row" }, ewort, h("button", { class: "btn sm", onclick: async () => {
      try { await api("parent/settings", { method: "PUT", body: { eltern_wort: ewort.value } }); toast("Gespeichert. Gilt beim nächsten Öffnen."); } catch (err) { toast(err.message); }
    } }, "Speichern"))));

  const hpre = h("input", { type: "text", maxlength: 20, value: s.ha_praefix || "", placeholder: "z. B. mia", style: { width: "10em" } });
  const hpreHint = () => { const p = hpre.value.trim().toLowerCase().replace(/^_+|_+$/g, ""); return `Sensoren: sensor.${p ? p + "_" : ""}lernwelt_heute, sensor.${p ? p + "_" : ""}mathewelt_heute … Ereignisse: ${p ? p + "_" : ""}mathewelt_…`; };
  const hpreInfo = h("p", { class: "small muted" }, hpreHint());
  hpre.addEventListener("input", () => { hpreInfo.textContent = hpreHint(); });
  root.append(h("div", { class: "card" }, h("h2", {}, "Namen in Home Assistant"),
    h("p", { class: "small muted" }, "Optional: eine Vorsilbe für Sensoren und Ereignisse, z. B. für mehrere Kinder oder damit bestehende Automationen weiterlaufen. Nach dem Ändern Automationen und Dashboards anpassen."),
    h("div", { class: "row" }, hpre, h("button", { class: "btn sm", onclick: async () => {
      try { const r = await api("parent/settings", { method: "PUT", body: { ha_praefix: hpre.value } }); hpre.value = r.ha_praefix || ""; hpreInfo.textContent = hpreHint(); toast("Gespeichert"); } catch (err) { toast(err.message); }
    } }, "Speichern")), hpreInfo));

  const bsec = h("select", {}, [30, 60, 90, 120].map((x) => h("option", { value: x, selected: s.blitz_seconds === x }, `${x} Sekunden`)));
  const blev = h("select", {}, [["klein", "Kleines 1×1 (auch mit Lücke)"], ["gross", "Mit großem 1×1 (11–19)"]].map(([k, v]) => h("option", { value: k, selected: s.blitz_levels === k }, v)));
  root.append(h("div", { class: "card" }, h("h2", {}, "⚡ Blitzrunde Einmaleins"),
    h("p", { class: "small muted" }, "Freiwillige Kopfrechen-Runde auf Zeit, ohne Sterne. Ein Rekord zählt jeweils für dieselbe Dauer."),
    h("div", { class: "row" }, h("label", { class: "inline" }, "Dauer ", bsec), h("label", { class: "inline" }, "Aufgaben ", blev),
      h("button", { class: "btn sm", onclick: async () => {
        try { await api("parent/settings", { method: "PUT", body: { blitz_seconds: Number(bsec.value), blitz_levels: blev.value } }); toast("Gespeichert"); } catch (err) { toast(err.message); }
      } }, "Speichern"))));

  const rpd = h("select", {}, [0, 1, 2, 3, 4, 5].map((x) => h("option", { value: x, selected: (s.review_per_day ?? 3) === x }, x === 0 ? "aus" : `bis zu ${x}`)));
  root.append(h("div", { class: "card" }, h("h2", {}, "Fehlerheft"),
    h("p", { class: "small muted" }, "So viele Aufgaben aus dem Fehlerheft kommen höchstens pro Tagestraining dazu. Sie ersetzen normale Aufgaben, das Training wird also nicht länger."),
    h("div", { class: "row" }, h("label", { class: "inline" }, "Pro Tag ", rpd),
      h("button", { class: "btn sm", onclick: async () => {
        try { await api("parent/settings", { method: "PUT", body: { review_per_day: Number(rpd.value) } }); toast("Gespeichert"); } catch (err) { toast(err.message); }
      } }, "Speichern"))));

  const cnt = h("input", { type: "number", value: 5, min: 1, max: 30 });
  root.append(h("div", { class: "card" }, h("h2", {}, "Zusätzliche Übungen freigeben"),
    h("p", { class: "small muted" }, "Freiwillig für heute, ohne Stern. Verteilung nach der aktuellen Gewichtung."),
    h("div", { class: "row" }, "Anzahl ", cnt, h("button", { class: "btn sm", onclick: async () => { try { await api("parent/extra", { method: "POST", body: { count: Number(cnt.value) } }); toast("Zusatzübung freigegeben"); } catch (err) { toast(err.message); } } }, "Freigeben"))));

  root.append(h("div", { class: "card" }, h("h2", {}, "Einstufungstest"),
    h("p", { class: "small muted" }, `Nach größeren Themenwechseln sinnvoll. ${kid()} bekommt beim nächsten Lerntag zuerst 12 unbenotete Aufgaben aus den aktiven Themen, ohne Stern.`),
    h("button", { class: "btn soft sm", onclick: async () => { if (!confirm("Neuen Einstufungstest auslösen?")) return; await api("parent/placement", { method: "POST" }); toast("Einstufungstest ausgelöst"); } }, "Neuen Einstufungstest auslösen")));

  const keep = h("input", { type: "checkbox", checked: true });
  const word = h("input", { type: "text", maxlength: 3, placeholder: "NEU", autocomplete: "off", style: { width: "5em" } });
  root.append(h("div", { class: "card" }, h("h2", {}, "Neu anfangen"),
    h("p", { class: "small muted" }, `Löscht den Lernverlauf von ${kid(false)}: alle Übungen, Ergebnisse, Stufen, Fehlerheft, Blitzrunden und Wochenberichte. ${kid()} beginnt beim nächsten Öffnen mit dem Einstufungstest. Themen, Einstellungen, Wochenpläne, Schulnoten und das Protokoll bleiben. Vorher legt die App automatisch eine Sicherung im Ordner /data/backups an.`),
    h("label", { class: "inline" }, keep, "Sterne, Belohnungen und Abzeichen behalten"),
    h("div", { class: "row", style: { marginTop: "8px" } }, h("span", { class: "small" }, "Zur Bestätigung NEU eingeben:"), word,
      h("button", { class: "btn danger sm", onclick: async (e) => {
        if (word.value.trim().toUpperCase() !== "NEU") { toast("Bitte NEU eingeben."); return; }
        if (!confirm(keep.checked ? "Lernverlauf wirklich löschen? Die Sterne bleiben." : "Lernverlauf UND alle Sterne, Belohnungen und Abzeichen wirklich löschen?")) return;
        e.target.disabled = true;
        try {
          await api("parent/reset", { method: "POST", body: { confirm: "NEU", keep_stars: keep.checked } });
          toast(`Erledigt. ${kid()} startet mit dem Einstufungstest.`); word.value = "";
        } catch (err) { toast(err.message); } finally { e.target.disabled = false; }
      } }, "Neu anfangen"))));

  const fileName = h("span", { class: "small muted" }, "Keine Datei gewählt");
  const file = h("input", { type: "file", accept: ".sqlite,application/octet-stream", class: "visually-hidden",
    onchange: () => { fileName.textContent = file.files[0] ? file.files[0].name : "Keine Datei gewählt"; } });
  const picker = h("label", { class: "btn soft sm" }, file, "Datei wählen");
  root.append(h("div", { class: "card" }, h("h2", {}, "Sicherung"),
    h("p", { class: "small muted" }, "Die Daten sind in deinen Home-Assistant-Backups enthalten. Zusätzlich legt die App jede Nacht eine Kopie an (30 Tage). Hier kannst du eine Sicherung herunterladen oder wiederherstellen."),
    h("div", { class: "row" }, h("a", { class: "btn soft sm", href: "api/parent/export" }, "Sicherung herunterladen")),
    h("div", { class: "row", style: { marginTop: "10px" } }, picker, fileName, h("button", { class: "btn danger sm", onclick: async () => {
      if (!file.files[0]) { toast("Bitte zuerst eine Datei wählen."); return; }
      if (!confirm("Alle aktuellen Daten durch diese Sicherung ersetzen? Der jetzige Stand wird vorher gesichert.")) return;
      const fd = new FormData(); fd.append("file", file.files[0]);
      try { await api("parent/import", { method: "POST", body: fd }); toast("Sicherung wiederhergestellt"); } catch (err) { toast(err.message); }
    } }, "Wiederherstellen"))));

  const [audit, cfg] = await Promise.all([api("parent/audit"), api("parent/config")]);
  const idNames = {};
  for (const t of cfg.catalog || []) {
    idNames[t.id] = t.name;
    for (const st of t.subtopics || []) idNames[st.id] = `${t.name}: ${st.name}`;
  }
  let showStarts = false;
  const body = h("tbody", {});
  const draw = () => {
    body.innerHTML = "";
    const rows = audit.filter((a) => showStarts || a.action !== "session_start");
    if (!rows.length) body.append(h("tr", {}, h("td", { class: "muted" }, "Noch keine Einträge.")));
    rows.forEach((a) => body.append(h("tr", {},
      h("td", { class: "small nowrap" }, `${a.at.slice(8, 10)}.${a.at.slice(5, 7)}. ${a.at.slice(11, 16)}`),
      h("td", { class: "small" }, a.user), h("td", {}, AUDIT_LABELS[a.action] || a.action),
      h("td", { class: "small muted" }, auditDetails(a.details, idNames)))));
  };
  draw();
  root.append(h("div", { class: "card audit" }, h("h2", {}, "Protokoll"),
    h("label", { class: "inline small" }, h("input", { type: "checkbox", onchange: (e) => { showStarts = e.target.checked; draw(); } }),
      ` Auch Übungsstarts von ${kid()} zeigen`),
    h("div", { class: "scroll" }, h("table", {}, body))));
}

const AUDIT_LABELS = {
  topic_update: "Thema geändert", topic_create: "Thema angelegt", subtopic_update: "Unterthema geändert",
  subtopic_create: "Unterthema angelegt", star_correction: "Sterne korrigiert", settings: "Einstellungen",
  session_start: "Übung gestartet", reward_redeem: "Belohnung eingelöst", reward_approve: "Belohnung bestätigt",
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
  title: "", schulnote: "Note", review_per_day: "Fehlerheft pro Tag", keep_stars: "Sterne behalten", sessions: "Serien", tasks: "Aufgaben",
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
  const title = h("input", { type: "text", maxlength: 80, placeholder: "z. B. Klassenarbeit Brüche", style: { width: "100%" } });
  const grade = h("select", {}, ["1+", "1", "1-", "2+", "2", "2-", "3+", "3", "3-", "4+", "4", "4-", "5+", "5", "5-", "6"].map((g) => h("option", { value: g, selected: g === "3" }, g)));
  const note = h("input", { type: "text", maxlength: 200, placeholder: "optional", style: { width: "100%" } });
  const boxes = topics.map((t) => ({ id: t.id, el: h("input", { type: "checkbox" }), name: t.name, active: t.status === "active" }));
  const listBox = h("div", {});
  root.append(h("div", { class: "card" }, h("h2", {}, "Schulnote eintragen"),
    h("p", { class: "small muted" }, `Trag Noten aus Klassenarbeiten oder Tests ein. Die App vergleicht sie mit dem, was ${kid()} in den ${list.window_days} Tagen davor in denselben Themen geübt hat.`),
    h("div", { class: "row" }, h("label", { class: "inline" }, "Datum ", day), h("label", { class: "inline" }, "Note ", grade)),
    h("p", { class: "small", style: { marginBottom: "4px" } }, "Was war es?"), title,
    h("p", { class: "small", style: { marginBottom: "4px" } }, "Welche Themen kamen dran?"),
    h("div", { class: "row", style: { flexWrap: "wrap" } }, boxes.filter((b) => b.active).map((b) => h("label", { class: "inline small" }, b.el, b.name))),
    boxes.some((b) => !b.active) ? h("details", { class: "small" }, h("summary", { class: "muted" }, "Weitere Themen (gerade nicht aktiv)"),
      h("div", { class: "row", style: { flexWrap: "wrap" } }, boxes.filter((b) => !b.active).map((b) => h("label", { class: "inline small muted" }, b.el, b.name)))) : null,
    h("p", { class: "small", style: { marginBottom: "4px" } }, "Notiz"), note,
    h("div", { class: "actions" }, h("button", { class: "btn sm", onclick: async (e) => {
      e.target.disabled = true;
      try {
        const r = await api("parent/grades", { method: "POST", body: { day: day.value, title: title.value, grade: grade.value, note: note.value,
          topics: boxes.filter((b) => b.el.checked).map((b) => b.id) } });
        title.value = ""; note.value = ""; boxes.forEach((b) => { b.el.checked = false; });
        toast("Eingetragen"); draw(r);
      } catch (err) { toast(err.message); } finally { e.target.disabled = false; }
    } }, "Eintragen"))));
  root.append(listBox);

  function draw(l) {
    listBox.innerHTML = "";
    const card = h("div", { class: "card" }, h("h2", {}, "Noten und App-Lernstand"));
    if (!l.grades.length) card.append(h("p", { class: "muted" }, "Noch keine Noten eingetragen."));
    for (const g of l.grades) {
      const a = g.app;
      const tone = a.verdict === "passt" ? "ok" : a.verdict ? "warn" : "";
      card.append(h("div", { class: "card", style: { boxShadow: "none", border: "1px solid var(--line)", margin: "10px 0" } },
        h("div", { class: "row" }, h("strong", {}, g.title), h("span", { class: "badge brand" }, `Note ${g.grade}`),
          h("span", { class: "muted small" }, fmtDate(g.day, true)), h("span", { class: "spacer" }),
          h("button", { class: "btn ghost sm", onclick: async () => {
            if (!confirm(`„${g.title}“ (Note ${g.grade}) löschen?`)) return;
            try { draw(await api(`parent/grades/${g.id}`, { method: "DELETE" })); toast("Gelöscht"); } catch (err) { toast(err.message); }
          } }, "Löschen")),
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
