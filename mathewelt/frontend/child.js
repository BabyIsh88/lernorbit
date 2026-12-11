// Ansicht des Kindes: Start, Lernen, Meine Sterne, Mein Fortschritt, Wochenende.

import { WD, api, goalsCard, kindLabel, comma, eltern, fmtDate, h, inputPreviewHTML, math, termPreviewHTML, mathHTML, names, pct, starRow, toast, writtenGrid } from "./core.js";
import { badgeGrid, newBadgesPopup, reviewCard, visualSVG } from "./visual.js";
import { markablePrompt, wantsMarker } from "./marker.js";
import { wishBox } from "./lernwelt.js";
import { boardView } from "./board.js";
import { icon } from "./icons.js";

const learn = { session: null, sending: false };

function greeting() {
  const hr = new Date().getHours();
  return hr < 5 ? "Hallo" : hr < 11 ? "Guten Morgen" : hr < 17 ? "Hallo" : hr < 22 ? "Guten Abend" : "Hallo";
}

function rewardBanner(stars) {
  const open = stars.open_rewards || [];
  if (!open.length) return null;
  const approved = open.filter((r) => r.status === "approved");
  return h("div", { class: "banner reward" },
    `Super gemacht${comma(names.me)}! Du hast dir einen ${names.reward} verdient!`,
    approved.length
      ? h("div", { class: "small" }, `Dein ${names.reward}: ` + approved.map((r) => fmtDate(r.reward_day, true)).join(", "))
      : null,
    open.filter((r) => r.status === "earned").map((r) => wishBox(r)));   // 0.1.36: Wunschtag
}

function starCard(stars) {
  return h("div", { class: "card center" },
    h("h2", {}, "Meine Mathesterne"),
    starRow(stars.progress, stars.goal),
    h("div", { class: "starnum" }, stars.text),
    h("div", { class: "muted small" }, `Insgesamt gesammelt: ${stars.balance} Stern${stars.balance === 1 ? "" : "e"}`));
}

// ---------------------------------------------------------------- Start

export async function viewStart(root) {
  const data = await api("child/home");
  const t = data.today;
  const s = data.stars;
  root.append(rewardBanner(s) || "");
  newBadgesPopup(data.badges_unseen, true);
  if (t.carry) {
    const wkCarry = t.carry.until === "sunday";
    root.append(h("div", { class: "card" },
      h("h3", {}, wkCarry ? "Deine Lernzielkontrolle vom Freitag ist noch offen" : "Von gestern ist noch etwas offen"),
      h("p", {}, `Du hast schon ${t.carry.done} von ${t.carry.total} Aufgaben geschafft. ` +
        (wkCarry ? "Bis Sonntagabend kannst du sie noch fertig machen. Ab 16 richtigen gibt es einen Stern."
                 : "Bis 1 Uhr kannst du sie noch fertig machen.")),
      h("a", { class: "btn big", href: `#/lernen/${t.carry.id}` }, "Fertig machen")));
  }

  if (!t.kind) {
    const wk = t.free_reason === "weekend";
    root.append(h("div", { class: "hero" },
      h("h2", {}, wk ? `Schönes Wochenende${comma(names.me)}! Du hast heute lernfrei!` : `Heute ist lernfrei${comma(names.me)}!`),
      h("p", {}, wk ? "Erhol dich gut. Deine Sterne und Belohnungen bleiben dir erhalten." : `Grund: ${t.free_label}. Genieß den Tag!`)));
    const fc = ferienCard(data.ferien);
    if (fc) root.append(fc);
    if (data.rueckblick) root.append(reviewCard(data.rueckblick));
    root.append(starCard(s));
    if (data.goals && data.goals.total) root.append(goalsCard(data.goals, "Meine Wochenziele"));
    extrasCard(root, t);
    probeCard(root, t, data.probe_topics);
    blitzCard(root);
    return;
  }

  const main = t.sessions.find((x) => x.kind === t.kind);
  let title, text, btn;
  if (t.placement_open || t.placement_required) {
    title = "Erst einmal schauen, was du schon kannst";
    text = "Ein kurzer Einstufungstest mit 12 Aufgaben. Ohne Note und ohne Druck. Danach passen deine Übungen besser zu dir.";
    btn = t.placement_open ? "Einstufung fortsetzen" : "Einstufung starten";
  } else if (!main) {
    title = t.kind === "friday" ? "Heute ist Lernzielkontrolle" : "Deine Übungen für heute";
    text = t.kind === "friday"
      ? "20 Aufgaben zu dem, was du diese Woche geübt hast. Ab 16 richtigen gibt es einen Stern."
      : (() => { const dp = t.daily_plan || { count: 15, minutes: 25 };
          const need = Math.ceil(dp.count * 0.8);
          return `${dp.count} Aufgaben${dp.minutes ? `, etwa ${dp.minutes} Minuten` : ""}. Ab ${need} richtigen gibt es einen Stern.`; })();
    btn = "Los geht's";
  } else if (main.status === "open") {
    title = "Weiter geht's!";
    text = `Du hast schon ${main.done} von ${main.total} Aufgaben geschafft.`;
    btn = "Weitermachen";
  } else {
    const r = main.result || {};
    title = r.success ? "Für heute geschafft!" : "Heute fertig gerechnet";
    text = r.success
      ? `${r.final_correct} von ${r.total} richtig. Super! Dein Stern für heute ist da.`
      : `${r.final_correct} von ${r.total} richtig. Mit der Nachbearbeitung kannst du es noch schaffen.`;
    btn = null;
  }
  root.append(h("div", { class: "hero" },
    h("h2", {}, `${greeting()}${comma(names.me)}!`),
    h("p", {}, `${t.weekday}: ${title}`)));
  const card = h("div", { class: "card today-card" }, h("p", {}, text));
  if (main && main.status === "completed") {
    card.append(h("div", { class: "actions" },
      h("a", { class: "btn soft", href: `#/lernen/${main.id}` }, "Ergebnis ansehen")));
  }
  if (main && main.status !== "completed") {
    card.prepend(h("div", { class: "progress", "aria-hidden": "true" },
      Array.from({ length: main.total }, (_, i) => h("span", { class: i < main.done ? "ok" : "" }))));
  }
  if (btn) {
    card.append(h("button", {
      class: "btn big", onclick: async (e) => {
        e.target.disabled = true;
        try {
          const v = await api("child/start", { method: "POST" });
          location.hash = `#/lernen/${v.id}`;
        } catch (err) { toast(err.message); e.target.disabled = false; }
      },
    }, btn));
  }
  root.append(card);
  if (data.rueckblick) root.append(reviewCard(data.rueckblick));
  root.append(starCard(s));
  if (data.goals && data.goals.total) root.append(goalsCard(data.goals, "Meine Wochenziele"));
  extrasCard(root, t);
  probeCard(root, t, data.probe_topics);
  blitzCard(root);
}

// Probe-Klassenarbeit: freiwillig, 20 Minuten, ohne Hilfe, am Ende eine Note als Einschätzung.
function probeCard(root, t, topics) {
  const open = (t.extras || []).find((x) => x.mode === "probe");
  if (open) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Probe-Klassenarbeit"),
      h("p", {}, `${open.probe_topic}: ${open.done} von ${open.total} Aufgaben bearbeitet. Die Uhr läuft weiter.`),
      h("a", { class: "btn big", href: `#/lernen/${open.id}` }, "Weiterschreiben")));
    return;
  }
  if (!topics || !topics.length) return;
  const sel = h("select", { id: "probe-topic", "aria-label": "Thema der Probearbeit" }, topics.map((x) => h("option", { value: x.id }, x.name)));
  root.append(h("div", { class: "card" }, h("h2", {}, "Probe-Klassenarbeit"),
    h("p", { class: "muted" }, "Wie eine echte Arbeit: 10 Aufgaben zu einem Thema, von leicht bis schwer, 20 Minuten Zeit. Keine Hilfe, ein Versuch pro Aufgabe, am Ende bekommst du eine Note. Freiwillig und ohne Sterne."),
    h("div", { class: "row" }, sel,
      h("button", { class: "btn", onclick: async (e) => {
        e.target.disabled = true;
        try {
          const r = await api("child/probe", { method: "POST", body: { topic: sel.value } });
          location.hash = `#/lernen/${r.session_id}`;
        } catch (err) { toast(err.message); e.target.disabled = false; }
      } }, "Probearbeit starten"))));
}

function blitzCard(root) {
  root.append(h("a", { class: "card blitz-teaser", href: "#/blitz" },
    h("span", { class: "big-ico", "aria-hidden": "true" }, "⚡"),
    h("span", {}, h("strong", {}, "Blitzrunde Einmaleins"), h("br"),
      h("span", { class: "small muted" }, "Wie viele schaffst du in einer Minute? Freiwillig, ohne Sterne."))));
}

// 0.1.37: Ferien-Fitness. Freiwillig an Ferientagen, ohne Stern, mit eigenem Abzeichen.
export function ferienCard(f) {
  if (!f) return null;
  const s = f.session;
  const done = s && s.status === "completed";
  const go = async (e) => {
    e.currentTarget.disabled = true;
    try {
      const r = await api("child/ferien", { method: "POST" });
      location.hash = `#/lernen/${r.session_id}`;
    } catch (err) { toast(err.message); e.currentTarget.disabled = false; }
  };
  const card = h("div", { class: "card ferien-card" },
    h("div", { class: "row" }, h("span", { class: "ferien-ico", "aria-hidden": "true" }, done ? "🏅" : "☀️"),
      h("h2", { style: { margin: 0 } }, done ? "Ferien-Fitness geschafft!" : "Ferien-Fitness")));
  if (done) {
    const r = s.result || {};
    card.append(h("p", {}, `${r.final_correct ?? s.final_correct} von ${r.total ?? s.total} richtig. Super, so bleibt alles frisch im Kopf!`),
      h("p", { class: "small muted" }, `Schon an ${f.days} Ferientag${f.days === 1 ? "" : "en"} geschafft.`),
      h("div", { class: "actions" }, h("a", { class: "btn soft sm", href: `#/lernen/${s.id}` }, "Ergebnis ansehen")));
  } else {
    card.append(h("p", {}, s ? `Du hast schon ${s.done} von ${s.total} Aufgaben geschafft.`
      : `Nur ${f.count} Aufgaben, etwa ${f.minutes} Minuten, damit in den Ferien nichts vergessen wird.`),
      h("p", { class: "small muted" }, "Freiwillig und ohne Stern. Dafür gibt es eigene Abzeichen: Ferien-Fit, Ferien-Profi und Ferien-Held."),
      h("button", { class: "btn big ok", onclick: go }, s ? "Weitermachen" : "Los geht's"));
  }
  return card;
}

function extrasCard(root, t) {
  t = { ...t, extras: (t.extras || []).filter((x) => x.mode !== "probe" && x.mode !== "ferien") };
  if (!t.extras.length) return;
  root.append(h("div", { class: "card" }, h("h2", {}, "Zusatzübungen"),
    h("p", { class: "muted" }, "Freiwillig, ohne Stern. Einfach zum Üben."),
    t.extras.map((x) => h("div", { class: "row" },
      h("span", {}, `${x.total} Aufgaben, ${x.done} erledigt`),
      h("a", { class: "btn soft sm", href: `#/lernen/${x.id}` }, x.done ? "Weitermachen" : "Starten")))));
}

// ---------------------------------------------------------------- Lernen

export async function viewLearn(root, id) {
  if (!id) {
    const home = await api("child/home");
    const t = home.today;
    const main = t.placement_open || t.sessions.find((x) => x.kind === t.kind && x.status !== "expired");
    if (main) { location.hash = `#/lernen/${main.id}`; return; }
    root.append(h("div", { class: "card" }, h("h2", {}, "Lernen"),
      h("p", {}, t.kind ? "Starte deine Übungen auf der Startseite." : "Heute ist lernfrei."),
      h("a", { class: "btn", href: "#/start" }, "Zur Startseite")));
    return;
  }
  learn.session = await api(`child/session/${id}`);
  renderLearn(root);
}

// Restzeit der Probearbeit. Bei 0 lädt die Seite neu, der Server gibt die Arbeit ab.
let probeTick = null;
function probeTimer(s, root) {
  clearInterval(probeTick);
  const el = h("span", { class: "probe-timer", "aria-live": "off" });
  // Restzeit kommt vom Server (Uhr des Tablets kann abweichen)
  const end = Date.now() + (s.seconds_left ?? 0) * 1000;
  const draw = () => {
    const left = Math.max(0, Math.round((end - Date.now()) / 1000));
    el.textContent = `⏱ ${Math.floor(left / 60)}:${String(left % 60).padStart(2, "0")}`;
    el.classList.toggle("low", left <= 120);
    if (!document.body.contains(el) && left > 0) { clearInterval(probeTick); return; }
    if (left === 0) {
      clearInterval(probeTick);
      setTimeout(async () => { learn.session = await api(`child/session/${s.id}`); renderLearn(root); toast("Die Zeit ist um. Deine Arbeit ist abgegeben."); }, 1500);
    }
  };
  draw();
  probeTick = setInterval(draw, 1000);
  return el;
}

function progressBar(s) {
  const originals = s.tasks.filter((t) => t.retry_of === null);
  const retries = s.tasks.filter((t) => t.retry_of !== null);
  const cur = s.current ? s.current.id : null;
  const hide = s.mode === "probe" && s.status === "open"; // während der Probearbeit keine Rückmeldung
  const cls = (t) => t.id === cur ? "cur" : t.status !== "done" ? "" : hide ? "fix" : t.first_correct ? "ok" : t.final_correct ? "fix" : "bad";
  const marks = new Set((s.etappen && s.etappen.marks) || []);   // 0.1.36: Lücke nach jeder Etappe
  return h("div", {},
    h("div", { class: "progress", "aria-label": `${s.done} von ${s.total} erledigt` },
      originals.map((t, i) => h("span", { class: cls(t) + (marks.has(i + 1) ? " etappe-end" : "") }))),
    retries.length ? h("div", { class: "small muted" }, "Nachbearbeitung") : null,
    retries.length ? h("div", { class: "progress" }, retries.map((t) => h("span", { class: cls(t) }))) : null);
}

// 0.1.29: Übungszeit im Tagestraining. Zeigt, wie lange es noch etwa dauert; ab 45 Minuten „genug für heute“.
function clockPill(s) {
  const c = s.clock;
  if (!c) return null;
  const txt = c.over ? `⏱ ${c.limit_minutes} Min. geübt` : c.left_minutes ? `⏱ noch ca. ${c.left_minutes} Min.` : null;
  return txt ? h("span", { class: "clock-pill" + (c.over ? " over" : ""), title: "Geschätzte Restzeit" }, txt) : null;
}

const keepGoing = new Set(); // Serien, in denen das Kind nach 45 Minuten trotzdem weitermachen wollte

function learnHead(s, root) {
  const probe = s.mode === "probe" && s.status === "open";
  return h("div", { class: "row learn-head" },
    h("h2", { style: { margin: 0 } }, kindLabel(s)),
    h("span", { class: "spacer" }),
    probe ? probeTimer(s, root) : clockPill(s),
    s.etappen && s.status === "open" && !s.etappen.pending ? h("span", { class: "etappe-pill" }, `Etappe ${s.etappen.now} von ${s.etappen.of}`) : null,
    h("span", { class: "count-pill" }, `${s.done} von ${s.total}`));
}

function renderLearn(root) {
  root.innerHTML = "";
  const s = learn.session;
  root.append(learnHead(s, root));
  root.append(progressBar(s));
  if (!s.current) { renderSummary(root, s); return; }
  if (s.clock && s.clock.can_end && !keepGoing.has(s.id)) { renderEnough(root, s); return; }
  if (s.etappen && s.etappen.pending) { renderEtappe(root, s); return; }
  renderTask(root, s.current, null, s.mode === "probe");
}

// 0.1.36: Etappe geschafft. Kurz feiern, dann weiter oder 2 Minuten Pause (zählt nicht als Übungszeit).
let etappeTimer = null;
function renderEtappe(root, s) {
  const p = s.etappen.pending;
  clearInterval(etappeTimer);
  const send = async (pause, btn) => {
    if (btn) btn.disabled = true;
    try {
      learn.session = await api(`child/session/${s.id}/etappe`, { method: "POST", body: { n: p.n, pause } });
      clearInterval(etappeTimer);
      renderLearn(root);
      window.scrollTo({ top: 0, behavior: "smooth" });
    } catch (err) { toast(err.message); if (btn) btn.disabled = false; }
  };
  const left = s.total - s.done;
  const card = h("div", { class: "card center summary-card etappe-card" },
    h("div", { class: "enough-ico", "aria-hidden": "true" }, p.n === 1 ? "🚀" : "🎉"),
    h("h2", {}, `Etappe ${p.n} von ${p.of} geschafft!`),
    h("p", {}, `${p.done} Aufgaben sind fertig, noch ${left} ${left === 1 ? "Aufgabe" : "Aufgaben"}. ${p.n + 1 === p.of ? "Jetzt kommt die letzte Etappe!" : "Weiter so!"}`));
  if (p.pause_left === null || p.pause_left === undefined) {
    card.append(
      h("button", { class: "btn big", onclick: (e) => send(false, e.currentTarget) }, "Weiter", h("span", { class: "ico", "aria-hidden": "true" }, "→")),
      h("div", { class: "actions", style: { justifyContent: "center" } },
        h("button", { class: "btn ghost sm", onclick: (e) => send(true, e.currentTarget) }, `☕ ${Math.round(p.pause_seconds / 60)} Minuten Pause`)));
  } else {
    // Pause läuft (auch nach dem Neuladen weiter, die Zeit kommt vom Server)
    const end = Date.now() + p.pause_left * 1000;
    const clock = h("div", { class: "etappe-clock", "aria-live": "polite" });
    const go = h("button", { class: "btn big", onclick: (e) => send(false, e.currentTarget) }, "Weiter", h("span", { class: "ico", "aria-hidden": "true" }, "→"));
    const tick = () => {
      const sec = Math.max(0, Math.round((end - Date.now()) / 1000));
      clock.textContent = sec ? `Pause: noch ${Math.floor(sec / 60)}:${String(sec % 60).padStart(2, "0")}` : "Pause vorbei. Auf geht's!";
      if (!sec) clearInterval(etappeTimer);
    };
    tick();
    etappeTimer = setInterval(() => { if (!document.body.contains(clock)) { clearInterval(etappeTimer); return; } tick(); }, 1000);
    card.append(h("p", { class: "small muted" }, "Steh kurz auf, trink etwas oder schau aus dem Fenster. Die Pause zählt nicht als Übungszeit."),
      clock, go);
  }
  root.append(card);
}

// Ab 45 Minuten: freundlicher Abschluss statt immer weiterer Aufgaben
function renderEnough(root, s) {
  const left = s.total - s.done;
  const need = Math.ceil(s.done * 0.8);
  const card = h("div", { class: "card center summary-card enough-card" },
    h("div", { class: "enough-ico", "aria-hidden": "true" }, "🎉"),
    h("h2", {}, `Super gearbeitet${comma(names.me)}!`),
    h("p", {}, `Du hast schon ${s.clock.limit_minutes} Minuten geübt und ${s.done} Aufgaben geschafft. Für heute reicht's!`),
    h("p", { class: "small muted" }, `Die übrigen ${left} Aufgaben fallen heute weg. Für den Stern zählen deine ${s.done} Aufgaben, ab ${need} richtigen.`),
    h("button", { class: "btn big ok", onclick: async (e) => {
      e.currentTarget.disabled = true;
      try { learn.session = await api(`child/session/${s.id}/finish_early`, { method: "POST" }); renderLearn(root); window.scrollTo({ top: 0, behavior: "smooth" }); }
      catch (err) { toast(err.message); e.currentTarget.disabled = false; }
    } }, "Für heute fertig"),
    h("div", { class: "actions", style: { justifyContent: "center" } },
      h("button", { class: "btn ghost sm", onclick: () => { keepGoing.add(s.id); renderLearn(root); } }, "Ich mache noch weiter")));
  root.append(card);
}

function renderTask(root, task, lastResult = null, probe = false) {
  const wrap = h("div", { class: "layout-learn" });
  const left = h("div", { class: "card task-card" });
  const right = h("div", {});
  wrap.append(left, right);
  root.append(wrap);

  const isRetry = task.retry_of !== null;
  left.append(h("div", { class: "row small muted task-meta" },
    h("span", {}, `Aufgabe ${task.pos + 1}`),
    h("span", { class: "lvl" }, task.level_name),
    isRetry ? h("span", { class: "badge warn" }, "Nachbearbeitung") : null,
    task.review ? h("span", { class: "badge review", title: "Diese Art Aufgabe war vor Kurzem knifflig. Sie kommt noch ein paarmal wieder, bis sie sitzt." }, "Aus deinem Fehlerheft") : null,
    // 0.1.29: „Hatten wir noch nicht“ steckt im Menü, damit man es nicht aus Versehen statt „Hilfe“ antippt
    task.status !== "done" && !task.retry_of && !probe ? h("span", { class: "spacer" }) : null,
    task.status !== "done" && !task.retry_of && !probe ? h("details", { class: "task-more" },
      h("summary", { "aria-label": "Mehr" }, "⋯"),
      h("div", { class: "task-more-menu" },
        h("button", { class: "btn ghost sm", onclick: () => notTaught() }, "🙋 Hatten wir noch nicht"))) : null));
  const long = task.prompt.length > 70;
  const taskCls = "task" + (long ? " long" : "");
  left.append(wantsMarker(task) ? markablePrompt(task, taskCls) : h("div", { class: taskCls, html: mathHTML(task.prompt) }));
  // 0.1.29: Im Hochformat (eine Spalte) steht der Hinweis direkt unter der Aufgabe statt unter dem Zahlenfeld
  const twoCols = window.matchMedia("(min-width: 900px) and (orientation: landscape)").matches;
  if (!twoCols) { right.classList.add("inline-help"); left.append(right); }

  const done = task.status === "done";
  const st = { text: "", q: "", r: "", choice: "", field: "text", board: null };
  // 0.1.37: Ziehen und Setzen. Die Antwort entsteht direkt in der Zeichnung (Zahlenstrahl, Punkte, Winkel).
  const onBoard = ["numberline", "points", "angle"].includes(task.input);
  let ready = false;
  if (task.board) {
    const hist = task.history || [];
    const prev = hist.length ? hist[hist.length - 1].answer : null;
    const view = boardView(task, {}, (v) => { st.board = v; if (ready) upd(); }, prev && typeof prev === "object" ? prev : null);
    if (view) { if (right.parentNode === left) left.insertBefore(view, right); else left.append(view); }
  }

  // Eingabe
  const inputs = h("div", {});
  let mainInput = null;
  const preview = h("div", { class: "preview", "aria-live": "polite" });
  const textual = ["number", "expr", "set"].includes(task.input);
  const upd = () => {
    if (task.input === "number") preview.innerHTML = st.text ? "= " + inputPreviewHTML(st.text) : "";
    if (task.input === "expr") preview.innerHTML = st.text ? termPreviewHTML(st.text) : "";
    const empty = onBoard ? !st.board : !(textual ? st.text.trim() : task.input === "remainder" ? st.q.trim() : st.choice);
    const same = last && (onBoard ? boardKey(st.board) === boardKey(last)
      : textual ? st.text === last.text : task.input === "remainder" ? st.q === last.q && st.r === last.r : st.choice === last.choice);
    checkBtn.disabled = done || empty || same;
    // Der Knopf sagt, was noch fehlt, statt nur grau zu sein
    if (!done && !probe) checkBtn.textContent = empty ? (onBoard ? "Erst in der Zeichnung setzen" : "Erst Antwort eingeben") : same ? "Antwort ändern, dann prüfen" : "Antwort prüfen";
  };
  // Nach einem Fehler steht die letzte Antwort wieder im Feld, damit man sie nur verbessern muss
  const lastTry = !done && task.attempts > 0 && (task.history || []).length ? task.history[task.history.length - 1].answer : null;
  const last = lastTry && typeof lastTry === "object" ? lastTry : null;
  if (textual) {
    const ph = { number: "Antwort", expr: "z. B. 3x^2 − 2x + 1", set: "z. B. 3; −2" }[task.input];
    mainInput = h("input", {
      class: "answer" + (task.input === "number" ? "" : " wide"), type: "text", inputmode: "none", autocomplete: "off", autocapitalize: "off",
      "aria-label": "Deine Antwort", placeholder: ph, disabled: done,
      oninput: (e) => { st.text = e.target.value; upd(); },
      onkeydown: (e) => { if (e.key === "Enter") checkBtn.click(); },
    });
    if (last && typeof last.text === "string") { st.text = last.text; mainInput.value = last.text.replace(/-/g, "−"); mainInput.classList.add("was-wrong"); }
    inputs.append(h("div", { class: "answer-row" }, mainInput, task.unit ? h("span", { class: "unit" }, task.unit) : null), preview);
    if (task.input === "set") inputs.append(h("p", { class: "small muted" }, "Mehrere Zahlen trennst du mit ; (Strichpunkt)."));
  } else if (task.input === "remainder") {
    // Zwei Felder: Das aktive Feld bleibt sichtbar markiert, auch wenn gerade eine Taste des Zahlenfelds
    // gedrückt wird (sonst sieht man nicht, ob die Ziffer ins Ergebnis oder in den Rest geht).
    const setField = (f) => {
      st.field = f;
      q.classList.toggle("active", f === "q");
      r.classList.toggle("active", f === "r");
    };
    const q = h("input", { class: "answer small", type: "text", inputmode: "none", placeholder: "Ergebnis", "aria-label": "Ergebnis", disabled: done,
      onfocus: () => setField("q"), onclick: () => setField("q"), oninput: (e) => { st.q = e.target.value; upd(); } });
    const r = h("input", { class: "answer small", type: "text", inputmode: "none", placeholder: "Rest", "aria-label": "Rest", disabled: done,
      onfocus: () => setField("r"), onclick: () => setField("r"), oninput: (e) => { st.r = e.target.value; upd(); } });
    mainInput = q;
    inputs.append(h("div", { class: "answer-row remainder" },
      h("label", { class: "field" }, h("span", { class: "field-label" }, "Ergebnis"), q),
      h("label", { class: "field" }, h("span", { class: "field-label" }, "Rest"), r)));
    inputs._fields = { q, r };
    if (last && last.q !== undefined) { st.q = String(last.q ?? ""); st.r = String(last.r ?? ""); q.value = st.q; r.value = st.r; }
    setField("q");
  } else if (onBoard) {
    // Antwort steht in der Zeichnung darüber, kein Eingabefeld
  } else {
    const box = h("div", { class: "compare" });
    for (const sym of ["<", "=", ">"]) {
      box.append(h("button", {
        type: "button", "aria-label": { "<": "kleiner als", "=": "gleich", ">": "größer als" }[sym], disabled: done,
        onclick: (e) => { st.choice = sym; box.querySelectorAll("button").forEach((b) => b.classList.remove("sel")); e.currentTarget.classList.add("sel"); upd(); },
      }, sym));
    }
    inputs.append(box);
  }
  left.append(inputs);
  // 0.1.29: Rückmeldung direkt unter dem Antwortfeld, nicht erst unter dem Zahlenfeld
  const fb = h("div", { "aria-live": "polite", class: "fb-slot" });
  left.append(fb);
  if (task.grid_blank && !done) left.append(selfGrid(task, probe));

  // Tastenfeld
  if (task.input !== "compare" && !onBoard && !done) {
    const keys = task.input === "expr"
      ? ["7", "8", "9", "⌫", "4", "5", "6", "x", "1", "2", "3", "²", "0", ",", "^", "C", "+", "−", "·", "/", "(", ")"]
      : task.input === "set"
        ? ["7", "8", "9", "⌫", "4", "5", "6", "/", "1", "2", "3", "−", "0", ",", ";", "C"]
        : ["7", "8", "9", "⌫", "4", "5", "6", "/", "1", "2", "3", "−", "0", ",", "␣", "C"];
    const inline = task.input !== "number"; // Minus wird angehängt statt umgeschaltet
    const pad = h("div", { class: "keypad", "aria-label": "Zahlen-Tastatur" });
    for (const k of keys) {
      if (task.input === "remainder" && ["/", "−", ",", "␣"].includes(k)) { pad.append(h("span")); continue; }
      pad.append(h("button", {
        type: "button", class: /[0-9]/.test(k) ? "" : "op",
        // Fokus bleibt im Eingabefeld, die Taste stiehlt ihn nicht
        onpointerdown: (e) => e.preventDefault(), onmousedown: (e) => e.preventDefault(),
        "aria-label": { "⌫": "löschen", "␣": "Leerzeichen für gemischte Zahl", C: "alles löschen", "−": "minus", "/": "Bruchstrich", ",": "Komma",
          ";": "Strichpunkt, trennt mehrere Lösungen", "^": "hoch", "²": "hoch zwei", "·": "mal", "+": "plus", "(": "Klammer auf", ")": "Klammer zu" }[k] || k,
        onclick: () => {
          const f = task.input === "remainder" ? st.field : "text";
          let v = st[f];
          if (k === "⌫") v = v.slice(0, -1);
          else if (k === "C") v = "";
          else if (k === "␣") v = v.endsWith(" ") || !v ? v : v + " ";
          else if (k === "−" && !inline) v = v.startsWith("-") ? v.slice(1) : "-" + v;
          else if (k === "−") v += "-";
          else if (k === "²") v += "^2";
          else if (k === ";") v += "; ";
          else v += k;
          st[f] = v;
          const el = task.input === "remainder" ? inputs._fields[f] : mainInput;
          el.value = inline ? v.replace(/-/g, "−") : v.replace(/^-/, "−");
          upd();
        },
      }, k === "␣" ? "Leer" : k));
    }
    left.append(pad);
  }

  const checkBtn = h("button", { class: "btn big", disabled: true, onclick: () => submit() }, "Antwort prüfen");
  const helpBtn = h("button", { class: "btn soft", onclick: () => askHelp() }, h("span", { class: "ico", "aria-hidden": "true", html: icon("hilfe") }), "Hilfe");
  const nextBtn = h("button", { class: "btn ok big", onclick: () => next() }, "Nächste Aufgabe", h("span", { class: "ico", "aria-hidden": "true" }, "→"));
  const actions = h("div", { class: "actions learn-actions" });
  if (probe) checkBtn.textContent = "Antwort abgeben";
  if (done) actions.append(nextBtn); else { actions.append(checkBtn); if (!probe) actions.append(helpBtn); }
  left.append(actions);
  ready = true;
  upd();

  // Hinweise / Lösungsweg rechts
  const renderHelp = (t) => {
    right.innerHTML = "";
    const pic = visualSVG(t.visual);
    if (t.hints.length || pic) {
      right.append(h("div", { class: "card" }, h("h3", { style: { marginTop: 0 } }, "Hinweis"),
        pic ? h("div", { class: "vis-wrap" }, pic) : null,
        t.hints.map((x) => h("p", { html: mathHTML(x) }))));
    }
    if (t.steps.length) right.append(stepCard(t));
  };
  renderHelp(task);

  if (lastResult) showResult(lastResult, task);
  else if (done) showResult(null, task);

  function showResult(res, t) {
    fb.innerHTML = "";
    const box = (cls, ico, ...body) => h("div", { class: "feedback " + cls }, h("span", { class: "fb-ico", "aria-hidden": "true" }, ico), h("div", { class: "fb-body" }, ...body));
    if (res && res.status === "invalid") { fb.append(box("warn", "!", res.message)); return; }
    if (t.status === "done") {
      if (t.final_correct) {
        const msg = t.attempts === 1 ? ["Super, richtig!", "Klasse!", "Genau richtig!", "Stark gerechnet!", "Sauber gelöst!", "Stimmt genau!"][t.id % 6]
          : "Richtig! Toll, dass du drangeblieben bist.";
        // Nur direkt nach dem Prüfen kurz aufleuchten, nicht beim erneuten Öffnen
        fb.append(box("ok" + (res ? " celebrate" : ""), "✓", msg, res && res.note ? h("div", { class: "small" }, res.note) : null));
      } else {
        fb.append(box("info", "💡", "Diese Aufgabe war knifflig. Schau dir den Lösungsweg in Ruhe an. Beim nächsten Mal klappt es!"));
      }
    } else if (res) {
      const left = t.max_attempts - t.attempts;
      const base = res.status === "form" ? res.message : (res.message || "Noch nicht ganz.");
      fb.append(box("bad", "↻", base,
        h("div", { class: "small" }, t.steps.length ? "Schau dir den Lösungsweg an und versuche es noch einmal." : "Lies den Hinweis und versuche es noch einmal.",
          ` (noch ${left} Versuch${left === 1 ? "" : "e"})`)));
    }
  }

  async function submit() {
    if (learn.sending) return;
    learn.sending = true;
    checkBtn.disabled = true;
    const answer = onBoard ? st.board : textual ? { text: st.text } : task.input === "remainder" ? { q: st.q, r: st.r } : { choice: st.choice };
    try {
      const r = await api(`child/task/${task.id}/answer`, { method: "POST", body: { answer, attempt_no: task.attempts + 1 } });
      if (r.duplicate) { await reload(); return; }
      if (r.result.status === "invalid") { showResult(r.result, task); upd(); return; }
      learn.session = await api(`child/session/${learn.session.id}`);
      if (probe) { renderLearn(root); window.scrollTo({ top: 0, behavior: "smooth" }); return; } // ohne Rückmeldung weiter
      root.innerHTML = "";
      const s = learn.session;
      root.append(learnHead(s, root));
      root.append(progressBar(s));
      const t = s.tasks.find((x) => x.id === task.id);
      renderTask(root, t, r.result);
      if (t.status !== "done") setTimeout(() => root.querySelector(".answer")?.focus({ preventScroll: true }), 50);
    } catch (err) {
      toast(err.message);
      if (probe) { learn.session = await api(`child/session/${learn.session.id}`); renderLearn(root); return; }
      upd();
    } finally { learn.sending = false; }
  }

  async function askHelp() {
    try {
      const r = await api(`child/task/${task.id}/help`, { method: "POST" });
      if (r.kind === "no_more") toast("Probier es jetzt selbst. Nach deinem ersten Versuch zeige ich dir den Lösungsweg.");
      task.hints = r.task.hints; task.steps = r.task.steps; task.solution = r.task.solution; task.visual = r.task.visual;
      renderHelp(r.task);
      right.scrollIntoView({ behavior: "smooth", block: "nearest" });
    } catch (err) { toast(err.message); }
  }

  async function notTaught() {
    if (!confirm(`Hattet ihr das wirklich noch nicht im Unterricht? Dann bekommst du eine andere Aufgabe. ${eltern("nom", true)} sehen, welches Thema das war.`)) return;
    try {
      learn.session = await api(`child/task/${task.id}/not_taught`, { method: "POST" });
      toast("Alles klar, hier kommt eine andere Aufgabe.");
      renderLearn(root);
    } catch (err) { toast(err.message); }
  }

  async function next() { await reload(); window.scrollTo({ top: 0, behavior: "smooth" }); }
  async function reload() { learn.session = await api(`child/session/${learn.session.id}`); renderLearn(root); }
}

// 0.1.37: Vergleich zweier Antworten aus der Zeichnung (gleiche Antwort nicht noch einmal prüfen)
function boardKey(a) {
  if (!a) return "";
  if (a.tick !== undefined) return `t${a.tick}`;
  if (a.points) return "p" + JSON.stringify(Object.keys(a.points).sort().map((k) => [k, a.points[k]]));
  if (a.deg !== undefined) return `d${a.deg}`;
  return JSON.stringify(a);
}

// Selbst rechnen im Rechenkästchen wie im Heft. Die App prüft auf Wunsch, ohne dass es als Versuch zählt,
// und markiert nur das erste falsche Kästchen. Eingaben bleiben erhalten, solange die Seite offen ist.
const gridMemory = new Map();

function selfGrid(task, probe = false) {
  const g = task.grid_blank;
  const mem = gridMemory.get(task.id) || { open: false, cells: {}, sel: null, bad: [] };
  gridMemory.set(task.id, mem);
  const wrap = h("div", { class: "selfgrid" });
  const msg = h("p", { class: "small", "aria-live": "polite" });
  const tbl = h("table", { class: "written self" });
  const key = (r, c) => `${r}:${c}`;
  const draw = () => {
    tbl.innerHTML = "";
    g.rows.forEach((row, r) => {
      const tr = h("tr", { class: row.kind || "" });
      row.cells.forEach((given, c) => {
        if (!row.edit[c]) { tr.append(h("td", { class: "given" }, given === "-" ? "−" : given)); return; }
        const k = key(r, c);
        const cls = ["cell", mem.sel === k ? "sel" : "", mem.bad.includes(k) ? "bad" : ""].filter(Boolean).join(" ");
        tr.append(h("td", { class: cls, role: "button", tabindex: 0, "aria-label": `Zeile ${r + 1}, Spalte ${c + 1}`,
          onclick: () => { mem.sel = k; draw(); } }, mem.cells[k] || ""));
      });
      tbl.append(tr);
    });
  };
  const move = (k) => {
    const [r, c] = k.split(":").map(Number);
    const step = g.dir === "ltr" ? 1 : -1;
    for (let x = c + step; x >= 0 && x < g.cols; x += step) if (g.rows[r].edit[x]) return key(r, x);
    return k;
  };
  const type = (d) => {
    if (!mem.sel) { msg.textContent = "Tippe zuerst ein Kästchen an."; return; }
    if (d === "⌫") { delete mem.cells[mem.sel]; }
    else { mem.cells[mem.sel] = d; mem.sel = move(mem.sel); }
    mem.bad = [];
    draw();
  };
  const check = async () => {
    const cells = Object.entries(mem.cells).filter(([, v]) => v).map(([k, v]) => [...k.split(":").map(Number), v]);
    try {
      const r = await api(`child/task/${task.id}/grid`, { method: "POST", body: { cells } });
      mem.bad = r.cells.map(([a, b]) => key(a, b));
      if (mem.bad.length) mem.sel = mem.bad[0];
      msg.className = "small feedback " + ({ complete: "ok", wrong: "bad", misplaced: "warn" }[r.status] || "info");
      msg.textContent = r.message + (r.need && r.status !== "complete" ? ` (${r.ok} von ${r.need} Ziffern richtig)` : "");
      draw();
    } catch (err) { toast(err.message); }
  };
  const pad = h("div", { class: "keypad grid-keys" }, ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "⌫"].map((d) =>
    h("button", { type: "button", class: d === "⌫" ? "op" : "", "aria-label": d === "⌫" ? "Kästchen löschen" : d, onclick: () => type(d) }, d)));
  const body = h("div", { class: "card", hidden: !mem.open },
    h("p", { class: "small muted", style: { marginTop: 0 } }, g.dir === "ltr"
      ? "Rechne wie im Heft: Tippe ein Kästchen an und schreibe die Ziffer. Beim Teilen geht es von links nach rechts."
      : "Rechne wie im Heft: Tippe ein Kästchen an und schreibe die Ziffer. Beim Malnehmen geht es von rechts nach links. Überträge (kleine Zeile) darfst du weglassen."),
    h("div", { class: "written-wrap" }, tbl), pad, msg,
    h("div", { class: "actions" },
      probe ? null : h("button", { class: "btn sm", onclick: check }, "Kästchen prüfen"),
      h("button", { class: "btn soft sm", onclick: () => { mem.cells = {}; mem.bad = []; msg.textContent = ""; draw(); } }, "Alles löschen")));
  const toggle = h("button", { class: "btn soft sm", onclick: () => { mem.open = !mem.open; body.hidden = !mem.open; toggle.textContent = mem.open ? "Rechenkästchen zuklappen" : "Im Rechenkästchen rechnen"; } },
    mem.open ? "Rechenkästchen zuklappen" : "Im Rechenkästchen rechnen");
  draw();
  wrap.append(toggle, body);
  return wrap;
}

// Rechenweg zum Durchklicken: ein Schritt nach dem anderen, das Raster wächst mit.
// Beim neuen Raster (v: 2) erscheint jede Ziffer in ihrem eigenen Schritt; die Ziffern,
// mit denen gerade gerechnet wird, sind blau umrandet, die neu geschriebene ist gelb.
function stepCard(t) {
  const n = t.steps.length;
  const walk = n >= 3 || !!t.written;
  let k = walk ? 0 : n - 1;
  const card = h("div", { class: "card" });
  const v2 = t.written && t.written.v === 2;
  const draw = () => {
    const at = !v2 && t.written && t.written.upto ? t.written.upto[k] : null;
    const li = (x, i) => {
      const sub = /^\s{3}/.test(x);
      const cls = [sub ? "substep" : "", walk && i === k ? "now" : "", walk && i < k ? "past" : ""].filter(Boolean).join(" ");
      return h("li", { class: cls, html: mathHTML(sub ? x.trim() : x) });
    };
    const last = k >= n - 1;
    const grid = t.written ? writtenGrid(t.written, at ? at[0] : null, at ? at[1] : null, v2 ? Math.min(k, t.written.focus.length - 1) : null) : null;
    const list = h("ol", { class: "steps" + (t.written ? " detail" : "") + (walk ? " walk" : "") }, t.steps.slice(0, k + 1).map(li));
    card.replaceChildren(...[
      h("div", { class: "row" }, h("h3", { style: { margin: 0 } }, "Schritt für Schritt"), h("span", { class: "spacer" }),
        walk ? h("span", { class: "muted small" }, `Schritt ${k + 1} von ${n}`) : null),
      grid ? h("div", { class: "written-wrap" }, grid) : null,
      v2 && walk ? h("div", { class: "legend small muted" }, h("span", { class: "lg focus" }), "damit rechnest du gerade ",
        h("span", { class: "lg new" }), "das schreibst du hin") : null,
      walk ? h("div", { class: "actions step-nav" },
        h("button", { class: "btn soft sm", disabled: k === 0, onclick: () => { k -= 1; draw(); } }, "Zurück"),
        last ? null : h("button", { class: "btn sm", onclick: () => { k += 1; draw(); } }, "Nächster Schritt"),
        last ? null : h("button", { class: "btn soft sm", onclick: () => { k = n - 1; draw(); } }, "Alles zeigen")) : null,
      list,
      last && t.solution ? h("p", {}, h("strong", {}, "Lösung: "), math(t.solution)) : null,
      last && t.result_hidden ? h("p", { class: "small muted" }, "Den letzten Schritt rechnest du selbst. Das Ergebnis siehst du nach deinem letzten Versuch.") : null].filter(Boolean));
    // Der aktuelle Schritt bleibt im Blick, auch wenn die Liste lang wird
    const now = list.querySelector("li.now");
    if (now && walk) list.scrollTop = now.offsetTop - list.clientHeight + now.offsetHeight + 8;
  };
  draw();
  return card;
}

function renderSummary(root, s) {
  const r = s.result || {};
  const card = h("div", { class: "card center summary-card" + (r.success ? " win" : "") });
  if (s.kind === "placement") {
    card.append(h("h2", {}, `Danke${comma(names.me)}!`), h("p", {}, "Die Einstufung ist fertig. Ab jetzt passen deine Aufgaben besser zu dir."),
      h("a", { class: "btn big", href: "#/start" }, "Zur Startseite"));
    root.append(card);
    return;
  }
  if (r.probe) {
    const p = r.probe;
    const mins = Math.max(1, Math.round(p.seconds / 60));
    card.append(h("h2", {}, `Probearbeit ${s.probe_topic || ""}: ${p.grade}`),
      h("p", { class: "starnum" }, `${p.correct} von ${r.total} richtig`),
      h("p", { class: "muted" }, p.timeout ? `Die 20 Minuten waren um, ${p.answered} von ${r.total} Aufgaben hast du bearbeitet.` : `Fertig nach ${mins} Minute${mins === 1 ? "" : "n"}.`),
      h("p", { class: "small muted" }, "Die Note ist eine Einschätzung wie bei einer Klassenarbeit, sie zählt nicht für Sterne."),
      h("table", { class: "small probe-table" }, h("tbody", {}, p.by_subtopic.map((b) => h("tr", {},
        h("td", {}, b.subtopic), h("td", { class: "nowrap" }, `${b.correct} von ${b.n}`))))));
  } else if (r.success) {
    card.append(h("h2", {}, s.kind === "friday" ? "Lernzielkontrolle geschafft!" : "Für heute geschafft!"),
      starRow(1, 1), h("p", { class: "starnum" }, `${r.final_correct} von ${r.total} richtig`));
    if (s.kind !== "extra") card.append(h("p", {}, "Dafür bekommst du einen Stern. Super gemacht!"));
  } else if (s.mode === "ferien") {
    card.append(h("div", { class: "enough-ico", "aria-hidden": "true" }, "☀️"), h("h2", {}, "Ferien-Fitness geschafft!"),
      h("p", { class: "starnum" }, `${r.final_correct} von ${r.total} richtig`),
      h("p", {}, "Toll, dass du auch in den Ferien drangeblieben bist. Jetzt aber raus und Ferien genießen!"));
  } else if (s.kind === "extra" && !r.probe) {
    card.append(h("h2", {}, "Zusatzübung fertig!"), h("p", { class: "starnum" }, `${r.final_correct} von ${r.total} richtig`));
  } else if (!r.probe) {
    card.append(h("h2", {}, "Gut gekämpft!"), h("p", { class: "starnum" }, `${r.final_correct} von ${r.total} richtig`),
      h("p", {}, `Für den Stern brauchst du ${r.needed}. Mit der Nachbearbeitung übst du die kniffligen Aufgaben noch einmal.`));
  }
  if (r.ended_early) card.append(h("p", { class: "small muted" }, `Nach ${r.ended_early.minutes} Minuten beendet. Genug geübt für heute!`));
  if (s.kind === "friday" && r.grade) card.append(h("p", { class: "muted" }, `Erster Versuch: ${r.first_correct} von ${r.total} (${r.grade})`));
  if (s.can_retry) {
    card.append(h("button", { class: "btn big", onclick: async (e) => {
      e.target.disabled = true;
      try { learn.session = await api(`child/session/${s.id}/retry`, { method: "POST" }); renderLearn(root); } catch (err) { toast(err.message); e.target.disabled = false; }
    } }, "Nachbearbeitung starten"));
  }
  card.append(h("div", { class: "actions", style: { justifyContent: "center" } }, h("a", { class: "btn soft", href: "#/start" }, "Zur Startseite")));
  root.append(card);
  newBadgesPopup(r.badges_new, true);

  const wrong = s.tasks.filter((t) => t.retry_of === null && !t.first_correct);
  if (wrong.length) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Fehler besprechen"),
      h("p", { class: "muted" }, `Diese Aufgaben waren nicht gleich beim ersten Mal richtig. Schau sie dir mit ${eltern("dat")} an.`),
      wrong.map((t) => h("details", { class: "topic" },
        h("summary", { html: mathHTML(t.prompt) }),
        h("ol", { class: "steps" }, t.steps.map((x) => h("li", { html: mathHTML(x) }))),
        h("p", {}, h("strong", {}, "Lösung: "), math(t.solution))))));
  }
}

// ---------------------------------------------------------------- Sterne

export async function viewStars(root) {
  const s = await api("child/stars");
  root.append(rewardBanner(s) || "");
  root.append(starCard(s));
  const card = h("div", { class: "card" }, h("h2", {}, "Meine Belohnungen"));
  if (!s.open_rewards.length && !s.redeemed.length) {
    card.append(h("p", { class: "muted" }, `Bei 5 Sternen bekommst du einen ${names.reward}. ${eltern("nom", true)} suchen dafür einen Samstag oder Sonntag aus.`));
  }
  for (const r of s.open_rewards) {
    card.append(h("div", { class: "row" }, h("span", { style: { fontSize: "1.6rem" } }, "🎮"),
      h("span", {}, r.status === "approved" ? `${names.reward} am ${fmtDate(r.reward_day, true)}` : `Verdient! Wartet auf ${eltern("akk")}.`),
      h("span", { class: "badge " + (r.status === "approved" ? "ok" : "warn") }, r.status === "approved" ? "geplant" : "verdient")));
  }
  if (s.redeemed.length) {
    card.append(h("h3", {}, "Schon eingelöst"));
    for (const r of s.redeemed) card.append(h("div", { class: "row small" }, "✓ ", `${names.reward} am ${fmtDate(r.reward_day, true)}`));
  }
  card.append(h("p", { class: "small muted" }, `Den Belohnungstag geben ${eltern("nom")} frei. Die gewohnten Regeln für Sicherheit und Schlafenszeit gelten weiter.`));
  root.append(card);
  try {
    const b = await api("child/badges");
    const got = b.badges.filter((x) => x.earned).length;
    root.append(h("div", { class: "card" }, h("h2", {}, "Meine Abzeichen"),
      h("p", { class: "muted" }, got ? `${got} von ${b.badges.length} gesammelt. Die grauen kannst du noch bekommen.` : "Hier sammelst du Abzeichen. Wie du sie bekommst, steht darunter."),
      badgeGrid(b.badges)));
    if (b.badges.some((x) => x.earned && !x.seen)) api("child/badges/seen", { method: "POST" }).catch(() => {});
  } catch { /* Abzeichen sind nur Zugabe */ }
}

// ---------------------------------------------------------------- Fortschritt

export async function viewProgress(root) {
  const p = await api("child/progress");
  root.append(h("div", { class: "card" }, h("h2", {}, "Mein Fortschritt"),
    h("p", {}, `Erfolgreiche Lerntage in den letzten 8 Wochen: `, h("strong", {}, p.completed_days)), calendar(p.days),
    h("div", { class: "row small muted", style: { marginTop: "8px" } },
      legend("star", "Stern"), legend("done", "bearbeitet"), legend("miss", "verpasst"), legend("free", "lernfrei"))));
  root.append(h("div", { class: "card" }, h("h2", {}, "Richtig beim ersten Versuch"), weekBars(p.weekly)));
  try {
    const fb = await api("child/badges");
    const f = fb.fehlerheft;
    const other = Object.values(fb.fach_fehlerheft || {}).filter((x) => x.open || x.done);
    root.append(h("div", { class: "card" }, h("h2", {}, "Mein Fehlerheft"),
      h("p", { class: "muted" }, "Aufgaben, die beim ersten Versuch nicht geklappt haben, kommen mit anderen Zahlen wieder: am nächsten Tag, dann nach 3 und nach 7 Tagen. Klappt es dreimal, ist die Aufgabe ausgebügelt."),
      f.total ? h("div", { class: "row" },
        h("span", {}, h("strong", {}, f.done), " ausgebügelt"),
        h("span", {}, h("strong", {}, f.open), " kommen noch"))
        : h("p", {}, "Noch leer. Gut so!"),
      other.length ? h("ul", { class: "small" }, other.map((x) => h("li", {}, `${x.name}: ${x.done} ausgebügelt, ${x.open} ${x.open === 1 ? "kommt" : "kommen"} noch`))) : null));
  } catch { /* optional */ }
  const tc = h("div", { class: "card" }, h("h2", {}, "Meine Themen"));
  if (!p.topics.length) tc.append(h("p", { class: "muted" }, "Sobald du übst, siehst du hier, wie gut es läuft."));
  for (const t of p.topics) {
    tc.append(h("div", { style: { margin: "10px 0" } },
      h("div", { class: "row" }, h("strong", {}, t.name), h("span", { class: "spacer" }), h("span", {}, `${t.rate} %`)),
      h("div", { class: "meter" }, h("i", { style: { width: `${t.rate}%` } }))));
  }
  root.append(tc);
}

function legend(cls, text) {
  return h("span", { class: "legend" }, h("span", { class: "d " + cls }), text);
}

function calendar(days) {
  const cal = h("div", { class: "cal" }, h("span"), WD.map((d) => h("span", { class: "center muted" }, d)));
  const today = days.length ? days[days.length - 1].day : null;
  // Tage vor dem ersten Üben zählen nicht als verpasst (die App gab es da noch nicht)
  const first = (days.find((d) => d.status || d.star) || {}).day || today;
  let week = [];
  const flush = () => {
    if (!week.length) return;
    // Wochen vor dem ersten Üben weglassen, statt leere Zeilen zu zeigen
    if (week.every((d) => d.day < first && !d.star && !d.status)) { week = []; return; }
    cal.append(h("span", { class: "wk" }, week[0].day.slice(8, 10) + "." + week[0].day.slice(5, 7) + "."));
    for (let i = 0; i < 7; i++) {
      const d = week[i];
      if (!d) { cal.append(h("span", { class: "d future" })); continue; }
      let cls = "d";
      if (d.free) cls += " free";
      else if (d.star) cls += " star";
      else if (d.status === "completed") cls += " done";
      else if (d.day < first) cls += " before";
      else if (d.day < today) cls += " miss";
      cal.append(h("span", { class: cls, title: d.day }, d.star ? "★" : ""));
    }
    week = [];
  };
  for (const d of days) { if (d.weekday === 0) flush(); week.push(d); }
  flush();
  return cal;
}

function weekBars(all) {
  const ns = "http://www.w3.org/2000/svg";
  const start = all.findIndex((w) => w.rate !== null);
  const weekly = start > 0 ? all.slice(start) : all;  // erst ab der ersten Übungswoche
  const slots = Math.max(weekly.length, 4);
  const W = 640, H = 200, pad = 28, bw = (W - pad * 2) / slots;
  const off = (slots - weekly.length) * bw / 2;
  const svg = document.createElementNS(ns, "svg");
  svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
  svg.setAttribute("class", "bars");
  svg.setAttribute("role", "img");
  svg.setAttribute("aria-label", "Anteil richtig beim ersten Versuch pro Woche");
  const mk = (tag, attrs, text) => { const e = document.createElementNS(ns, tag); for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v); if (text !== undefined) e.textContent = text; svg.append(e); return e; };
  mk("line", { x1: pad, x2: W - pad, y1: H - pad, y2: H - pad, stroke: "currentColor", "stroke-opacity": .2 });
  weekly.forEach((w, i) => {
    const x = pad + off + i * bw + bw * .18, wdt = bw * .64;
    const v = w.rate ?? 0;
    const hgt = (H - pad * 2) * v / 100;
    if (w.rate !== null) {
      mk("rect", { x, y: H - pad - hgt, width: wdt, height: Math.max(hgt, 2), rx: 6, fill: "var(--brand)" });
      mk("text", { x: x + wdt / 2, y: H - pad - hgt - 6, "text-anchor": "middle", class: "bar-label" }, `${v} %`);
    }
    mk("text", { x: x + wdt / 2, y: H - 8, "text-anchor": "middle", class: "bar-label" }, w.monday.slice(8, 10) + "." + w.monday.slice(5, 7) + ".");
  });
  return svg;
}
