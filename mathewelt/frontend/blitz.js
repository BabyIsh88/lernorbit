// Blitzrunde Einmaleins: so viele Aufgaben wie möglich in der vorgegebenen Zeit.
// Die Zeit zählt der Server. Hier läuft nur die Anzeige mit.

import { api, comma, fmtDate, h, mathHTML, names, toast } from "./core.js";
import { newBadgesCard } from "./visual.js";

let timer = null;
function stopTimer() { if (timer) { clearInterval(timer); timer = null; } }
window.addEventListener("hashchange", stopTimer);

function bestText(best) {
  return best ? `${best.correct} richtig` : "noch keiner";
}

export async function viewBlitz(root) {
  stopTimer();
  const d = await api("child/blitz");
  root.append(h("div", { class: "hero blitz-hero" },
    h("h2", {}, "⚡ Blitzrunde Einmaleins"),
    h("p", {}, `${d.seconds} Sekunden. So viele Aufgaben wie möglich. Schaffst du einen neuen Rekord?`)));
  root.append(h("div", { class: "card center" },
    h("div", { class: "muted" }, "Dein Rekord"),
    h("div", { class: "blitz-record" }, bestText(d.best)),
    h("p", { class: "small muted" }, "Freiwillig und ohne Sterne. Rechne im Kopf und tippe schnell."),
    h("button", { class: "btn big", onclick: async (e) => {
      e.target.disabled = true;
      try { const v = await api("child/blitz", { method: "POST" }); location.hash = `#/blitz/${v.id}`; }
      catch (err) { toast(err.message); e.target.disabled = false; }
    } }, "Los!")));
  if (d.rounds.length) {
    root.append(h("div", { class: "card" }, h("h2", {}, "Deine letzten Runden"),
      h("table", {}, h("tbody", {}, d.rounds.map((r) => h("tr", {},
        h("td", {}, fmtDate(r.day)), h("td", {}, `${r.correct} richtig`),
        h("td", { class: "muted small" }, r.wrong ? `${r.wrong} falsch` : ""),
        h("td", {}, r.record ? h("span", { class: "badge ok" }, "Rekord") : "")))))));
  }
}

export async function viewBlitzRound(root, id) {
  stopTimer();
  let round = await api(`child/blitz/${id}`);
  if (round.status === "done") { renderResult(root, round); return; }

  let deadline = performance.now() + round.left * 1000;
  let text = "";
  let busy = false;

  const clock = h("div", { class: "blitz-clock", role: "timer", "aria-live": "off" });
  const score = h("div", { class: "blitz-score" });
  const prompt = h("div", { class: "task blitz-task" });
  const input = h("input", { class: "answer", type: "text", inputmode: "none", autocomplete: "off", "aria-label": "Deine Antwort", placeholder: "?" });
  const flash = h("div", { class: "blitz-flash", "aria-live": "polite" });

  const show = () => {
    score.textContent = `${round.correct} richtig`;
    prompt.innerHTML = round.current ? mathHTML(round.current.prompt.replace(/^Berechne\s+/, "") + (/=/.test(round.current.prompt) ? "" : " =")) : "";
    text = ""; input.value = "";
  };
  const tick = () => {
    const left = Math.max(0, (deadline - performance.now()) / 1000);
    clock.textContent = Math.ceil(left);
    clock.classList.toggle("hurry", left <= 10);
    if (left <= 0) end();
  };
  const end = async () => {
    stopTimer();
    try { round = await api(`child/blitz/${id}/finish`, { method: "POST" }); } catch { /* Anzeige trotzdem */ }
    root.innerHTML = "";
    renderResult(root, round);
  };
  const submit = async () => {
    if (busy || !text.trim() || !round.current) return;
    busy = true;
    try {
      const r = await api(`child/blitz/item/${round.current.id}/answer`, { method: "POST", body: { text } });
      round = r.round;
      deadline = performance.now() + round.left * 1000;
      if (r.result && r.result.status === "invalid") { flash.className = "blitz-flash warn"; flash.textContent = r.result.message || "Bitte eine Zahl eingeben."; busy = false; return; }
      if (r.result && r.result.status === "correct") { flash.className = "blitz-flash ok"; flash.textContent = "✓"; }
      else if (r.result) { flash.className = "blitz-flash bad"; flash.innerHTML = "richtig wäre " + mathHTML(r.result.solution); }
      if (round.status === "done") { end(); return; }
      show();
    } catch (err) { toast(err.message); }
    busy = false;
  };

  input.addEventListener("input", (e) => { text = e.target.value.replace(/[^0-9]/g, ""); input.value = text; });
  input.addEventListener("keydown", (e) => { if (e.key === "Enter") submit(); });

  const pad = h("div", { class: "keypad blitz-pad", "aria-label": "Zahlen-Tastatur" });
  for (const k of ["7", "8", "9", "4", "5", "6", "1", "2", "3", "⌫", "0", "OK"]) {
    pad.append(h("button", {
      type: "button", class: k === "OK" ? "okkey" : /[0-9]/.test(k) ? "" : "op",
      "aria-label": k === "⌫" ? "löschen" : k,
      onclick: () => {
        if (k === "OK") { submit(); return; }
        text = k === "⌫" ? text.slice(0, -1) : (text + k).slice(0, 6);
        input.value = text;
      },
    }, k));
  }

  root.append(h("div", { class: "card blitz" },
    h("div", { class: "row" }, h("h2", { style: { margin: 0 } }, "⚡ Blitzrunde"), h("span", { class: "spacer" }), score, clock),
    prompt, h("div", { class: "answer-row" }, input), flash, pad,
    h("div", { class: "actions" }, h("button", { class: "btn ghost sm", onclick: () => { if (confirm("Runde jetzt beenden?")) end(); } }, "Beenden"))));
  show();
  tick();
  timer = setInterval(tick, 200);
}

function renderResult(root, r) {
  root.append(h("div", { class: "hero blitz-hero" },
    h("h2", {}, r.record ? `🏆 Neuer Rekord${comma(names.me)}!` : "Zeit um!"),
    h("p", {}, `${r.correct} richtig in ${r.seconds} Sekunden` + (r.wrong ? `, ${r.wrong} falsch` : ""))));
  const card = h("div", { class: "card center" },
    h("div", { class: "muted" }, "Dein Rekord"), h("div", { class: "blitz-record" }, bestText(r.best)));
  if (r.mistakes && r.mistakes.length) {
    card.append(h("h3", {}, "Die merken wir uns"),
      h("ul", { class: "blitz-mistakes" }, r.mistakes.map((m) => h("li", { html: `${mathHTML(m.prompt)} → <strong>${mathHTML(m.solution)}</strong>` }))));
  }
  card.append(h("div", { class: "actions", style: { justifyContent: "center" } },
    h("button", { class: "btn big", onclick: async () => { const v = await api("child/blitz", { method: "POST" }); location.hash = `#/blitz/${v.id}`; } }, "Nochmal"),
    h("a", { class: "btn soft", href: "#/start" }, "Zur Startseite")));
  root.append(card);
  const nb = newBadgesCard(r.badges_new, true);
  if (nb) root.append(nb);
}
