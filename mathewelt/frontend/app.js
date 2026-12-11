// Einstieg: Rolle vom Server holen, dann Hash-Router für Kind bzw. Eltern.
// Die Rolle bestimmt nur, welche Oberfläche angezeigt wird. Der Schutz liegt im Server (403).

import { api, h, names } from "./core.js";
import { icon } from "./icons.js";
import { viewLearn, viewProgress, viewStart } from "./child.js";
import { viewBlitz, viewBlitzRound } from "./blitz.js";
import { pSubjects, viewLernwelt, viewStarsAll } from "./lernwelt.js";
import { pKatalog, pReviews, viewFach } from "./fach.js";
import { pGrades, pOverview, pPlan, pReports, pResults, pSession, pSettings, pStars, pTopics, parentNav } from "./parent.js";

const app = document.getElementById("app");
let me = null;

const CHILD_TABS = [
  ["start", "🏠", "Start"],
  ["blitz", "⚡", "Blitzrunde"],
  ["sterne", "⭐", "Meine Sterne"],
  ["fortschritt", "📈", "Mein Fortschritt"],
];

function childTabbar(active) {
  return h("nav", { class: "tabbar", "aria-label": "Navigation" },
    CHILD_TABS.map(([id, ico, label]) =>
      h("a", { href: `#/${id}`, class: id === active ? "on" : "" }, h("span", { class: "ico", "aria-hidden": "true", html: icon(id) }), label)));
}

function devBar() {
  if (!me.dev) return null;
  const set = (role) => { document.cookie = `mw_dev_role=${role}; path=/; SameSite=Lax`; location.hash = role === "parent" ? "#/eltern/uebersicht" : "#/start"; location.reload(); };
  return h("div", { class: "devbar" }, "Vorschaumodus: ",
    h("button", { class: "btn sm soft", onclick: () => set("child") }, "als Kind"),
    h("button", { class: "btn sm soft", onclick: () => set("parent") }, "als Eltern"));
}

function header(title) {
  return h("header", { class: "top" }, h("img", { class: "brand-logo", src: "static/logo-symbol.svg", alt: "" }), h("h1", {}, title), h("span", { class: "who" }, me.name || ""));
}

async function renderChild(parts, root) {
  const [page, id] = parts;
  root.append(header("Lernorbit"));
  const main = h("main");
  root.append(main);
  if (page === "lernen" && id) await viewLearn(main, Number(id));
  else if (page === "blitz" && id) await viewBlitzRound(main, Number(id));
  else if (page === "blitz") await viewBlitz(main);
  else if (page === "sterne") await viewStarsAll(main);
  else if (page === "fortschritt") await viewProgress(main);
  else if (page === "mathe") await viewStart(main);
  else if (page === "fach" && id) await viewFach(main, id);
  else await viewLernwelt(main);
  if (page !== "lernen" && !(page === "blitz" && id)) root.append(childTabbar(page === "mathe" || page === "fach" ? "start" : page || "start"));
}

async function renderParent(parts, root) {
  const [, page = "uebersicht", arg] = parts;
  root.append(header("Lernorbit Elternbereich"));
  const tab = page === "serie" ? "ergebnisse" : ["katalog", "pruefen", "themen", "wochenplan"].includes(page) ? "faecher" : page;
  root.append(parentNav(tab));
  const main = h("main");
  root.append(main);
  if (page === "themen" || page === "wochenplan") {
    main.append(h("div", { class: "row", style: { marginBottom: "12px" } }, h("a", { class: "btn ghost sm", href: "#/eltern/faecher" }, "← Fächer & Lernplan"),
      h("a", { class: "btn sm " + (page === "themen" ? "" : "soft"), href: "#/eltern/themen" }, "Mathe-Themen"),
      h("a", { class: "btn sm " + (page === "wochenplan" ? "" : "soft"), href: "#/eltern/wochenplan" }, "Mathe-Wochenplan")));
  }
  switch (page) {
    case "ergebnisse": return pResults(main);
    case "serie": return pSession(main, Number(arg));
    case "faecher": return pSubjects(main);
    case "katalog": return pKatalog(main, arg);
    case "pruefen": return pReviews(main);
    case "themen": return pTopics(main);
    case "wochenplan": return pPlan(main, arg);
    case "sterne": return pStars(main);
    case "berichte": return pReports(main, arg);
    case "noten": return pGrades(main);
    case "einstellungen": return pSettings(main);
    default: return pOverview(main);
  }
}

let renderId = 0;

async function route() {
  const my = ++renderId;
  const parts = location.hash.replace(/^#\/?/, "").split("/").filter(Boolean);
  const root = h("div");
  document.documentElement.dataset.role = me.role || "";   // 0.1.40: Kinderseite hat eigenen Stil
  const bar = devBar();
  if (bar) root.append(bar);
  try {
    if (me.role === "parent") {
      if (parts[0] !== "eltern") { location.replace("#/eltern/uebersicht"); return; }
      await renderParent(parts, root);
    } else if (me.role === "child") {
      if (parts[0] === "eltern") { location.replace("#/start"); return; }
      await renderChild(parts, root);
    }
  } catch (e) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Hoppla"), h("p", {}, e.message || String(e)),
      h("button", { class: "btn", onclick: () => route() }, "Nochmal versuchen")));
  }
  if (my !== renderId) return; // inzwischen wurde weiter navigiert
  if (me.version) root.append(h("p", { class: "app-version" }, `Lernorbit ${me.version}`));
  app.replaceChildren(root);
  window.scrollTo(0, 0);
}

// Hinweis für Konten ohne Rolle. Beim ersten Start ist noch niemand eingetragen.
function setupCard(m) {
  const a = m.account || {};
  const card = h("div", { class: "card" }, h("h2", {}, m.configured === false ? "Willkommen bei Lernorbit" : "Kein Zugang"));
  if (m.configured === false) {
    card.append(h("p", {}, "Lernorbit ist noch nicht eingerichtet. Ein Administrator trägt einmalig ein, wer Elternteil und wer Kind ist:"),
      h("ol", {},
        h("li", {}, "Einstellungen → Apps → Lernorbit → Konfiguration öffnen."),
        h("li", {}, "Unter „parent_users“ die Eltern eintragen, unter „child_user“ das Kind. Eingetragen wird die Benutzer-ID (32 Zeichen) aus Einstellungen → Personen → Benutzer. Jedes Konto sieht seine ID auch hier unten auf dieser Seite."),
        h("li", {}, "Speichern und die App neu starten, dann diese Seite neu laden.")));
  } else {
    card.append(h("p", {}, "Dieses Konto ist für Lernorbit nicht freigeschaltet. Ein Elternteil kann es in der Konfiguration der App eintragen."));
  }
  if (a.id) {
    card.append(h("p", { class: "small muted" }, "Dein Konto: ",
      h("strong", {}, a.display || a.name || "ohne Namen"), a.name ? ` · Benutzername ${a.name}` : "", ` · ID ${a.id}`));
  }
  return card;
}

async function boot() {
  try {
    me = await api("me");
  } catch (e) {
    if (e.status === 403) me = { role: "none" };
  }
  if (!me) {
    app.replaceChildren(h("div", { class: "card" }, h("h2", {}, "Keine Verbindung"), h("p", {}, "Lernorbit ist gerade nicht erreichbar. Bitte später nochmal versuchen.")));
    return;
  }
  names.me = me.name || "";
  names.child = me.role === "child" ? names.me : (me.child_name || "");
  if (me.reward) names.reward = me.reward;
  names.eltern = me.eltern || "";
  if (me.role === "none") {
    app.replaceChildren(setupCard(me));
    return;
  }
  window.addEventListener("hashchange", route);
  route();
}

boot();
