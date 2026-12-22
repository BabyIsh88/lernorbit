"""HTTP-Schnittstelle (FastAPI) und Hintergrundaufgaben."""

from __future__ import annotations

import logging
import os
import shutil
import tempfile
import threading
import time
from contextlib import asynccontextmanager
from datetime import date, timedelta
from pathlib import Path

from fastapi import Depends, FastAPI, File, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.background import BackgroundTask

from .auth import RoleResolver, User
from .blitz import Blitz, BlitzError
from .clock import Clock, iso_week, week_monday
from .db import Database, validate_backup_file
from .ha import HAClient
from .mathcore import REGISTRY, run_selftests
from .service import APP_VERSION, MathError, Mathewelt

log = logging.getLogger("mathewelt")

DATA_DIR = Path(os.environ.get("MATHEWELT_DATA", "/data"))
FRONTEND_DIR = Path(os.environ.get("MATHEWELT_FRONTEND", Path(__file__).resolve().parents[2] / "frontend"))


class State:
    mw: Mathewelt
    roles: RoleResolver
    stop = threading.Event()


state = State()


def _scheduler() -> None:
    """Läuft jede Minute: Tageswechsel, Ferien, HA-Sensoren, Sicherung, Wochenbericht."""
    last_day = None
    last_publish = 0.0
    last_holiday = 0.0
    last_lehrstoff = 0.0
    last_klassenbuch = 0.0
    while not state.stop.wait(60):
        try:
            mw = state.mw
            now = mw.clock.now()
            today = now.date()
            if today != last_day:
                mw.expire_old_sessions()
                from . import klassenbuch
                klassenbuch.auto_math(mw)   # 0.1.33: auch nach dem Start aus den gespeicherten Klassenbuch-Daten
                mw.sync_holidays()
                last_holiday = time.monotonic()
                last_day = today
            if time.monotonic() - last_holiday > 1800:
                mw.sync_holidays()
                last_holiday = time.monotonic()
            if time.monotonic() - last_lehrstoff > 300:
                mw.sync_lehrstoff()
                last_lehrstoff = time.monotonic()
            if time.monotonic() - last_klassenbuch > 900:
                from . import klassenbuch
                klassenbuch.tick(mw)
                last_klassenbuch = time.monotonic()
            if time.monotonic() - last_publish > 600:
                mw.publish()
                last_publish = time.monotonic()
            if now.hour == 2 and now.minute < 2 and mw.db.get_meta("last_backup") != today.isoformat():
                mw.db.nightly_backup(DATA_DIR / "backups", today)
                mw.db.set_meta("last_backup", today.isoformat())
            if now.hour >= 19 and today.weekday() >= 4:
                mw.friday_open_notice()   # 0.1.31: Lernzielkontrolle noch offen -> Meldung an die Eltern
            if today.weekday() < 5 and now.hour >= 20 and mw.db.get_meta("report_day") != today.isoformat():
                # 0.1.29: Wochenbericht der laufenden Woche jeden Lerntag abends neu speichern,
                # die Meldung an Home Assistant kommt weiter einmal freitags
                week = iso_week(today)
                friday_event = today.weekday() == 4 and mw.db.get_meta("report_event_week") != week
                mw.build_weekly_report(week, notify=friday_event)
                if friday_event:
                    mw.db.set_meta("report_event_week", week)
                mw.db.set_meta("report_day", today.isoformat())
        except Exception:  # noqa: BLE001 - Hintergrundaufgabe darf nicht sterben
            log.exception("Fehler in der Hintergrundaufgabe")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    run_selftests()
    bad = [g for g in REGISTRY.values() if not g.supported]
    for g in bad:
        log.error("Aufgabentyp %s deaktiviert: %s", g.id, g.selftest_error)
    ha = HAClient() if os.environ.get("SUPERVISOR_TOKEN") else None
    log.info("Home Assistant: %s", "verbunden über Supervisor" if ha else "kein SUPERVISOR_TOKEN, Sensoren aus")
    db = Database(DATA_DIR / "mathewelt.sqlite")
    state.mw = Mathewelt(db, Clock(), ha)
    state.roles = RoleResolver(str(DATA_DIR / "options.json"))
    from . import klassenbuch
    klassenbuch.OPTIONS_FILE = DATA_DIR / "options.json"
    log.info("EduPage-Klassenbuch: %s", "eingerichtet" if klassenbuch.configured() else "nicht eingerichtet")
    for entry in state.roles.name_entries():
        log.warning("Konfiguration: „%s“ ist keine Benutzer-ID und wird ignoriert. "
                    "Bitte die 32-stellige ID aus Einstellungen → Personen → Benutzer eintragen.", entry)
    if state.roles.dev and os.environ.get("MATHEWELT_DEV_NOW"):
        from .clock import FixedClock
        from datetime import datetime
        state.mw.clock = FixedClock(datetime.fromisoformat(os.environ["MATHEWELT_DEV_NOW"]))
    state.mw.sync_holidays()
    state.mw.publish()
    from . import badges
    badges.award_new(state.mw, notify=False)  # rückwirkend, ohne Benachrichtigungsflut
    t = threading.Thread(target=_scheduler, name="scheduler", daemon=True)
    t.start()
    log.info("Lernorbit gestartet (%d Aufgabentypen, %d deaktiviert)", len(REGISTRY), len(bad))
    yield
    state.stop.set()
    db.close()


def _kb():
    from . import klassenbuch
    return klassenbuch


class _FreshStatic(StaticFiles):
    """0.1.33: Seitendateien immer beim Server nachfragen (ETag), damit nach einem Update nicht die alte Seite bleibt."""

    async def get_response(self, path, scope):
        resp = await super().get_response(path, scope)
        resp.headers["Cache-Control"] = "no-cache"
        return resp


app = FastAPI(title="Mathewelt", lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)


@app.exception_handler(BlitzError)
async def blitz_error(_, exc: BlitzError):
    return JSONResponse({"detail": exc.message}, status_code=exc.status)


@app.exception_handler(MathError)
async def math_error(_, exc: MathError):
    return JSONResponse({"detail": exc.message}, status_code=exc.status)


def current_user(request: Request) -> User:
    ip = request.client.host if request.client else None
    dev_role = request.cookies.get("mw_dev_role") or request.query_params.get("as")
    u = state.roles.resolve(ip, request.headers, dev_role)
    if u.role == "none":
        raise HTTPException(403, "Für dieses Konto ist Lernorbit nicht freigeschaltet.")
    return u


MAX_BODY = 64 * 1024  # 0.1.38: Anfragen außer dem Wiederherstellen sind klein (Antworten, Einstellungen)


@app.middleware("http")
async def _limit_body(request: Request, call_next):
    """Zu große Anfragen gleich ablehnen, damit niemand die Datenbank mit Riesenantworten füllt."""
    if request.method in ("POST", "PUT", "PATCH") and request.url.path != "/api/parent/import":
        try:
            size = int(request.headers.get("content-length") or 0)
        except ValueError:
            size = MAX_BODY + 1
        if size > MAX_BODY:
            return JSONResponse({"detail": "Die Anfrage ist zu groß."}, status_code=413)
    return await call_next(request)


async def _body(request: Request) -> dict:
    """JSON-Inhalt einer Anfrage; alles andere als ein Objekt ist ein Fehler der Anfrage (400), kein Absturz."""
    try:
        body = await request.json()
    except ValueError:
        raise HTTPException(400, "Die Anfrage ist kein gültiges JSON.") from None
    if not isinstance(body, dict):
        raise HTTPException(400, "Die Anfrage hat das falsche Format.")
    return body


def child_or_parent(u: User = Depends(current_user)) -> User:
    return u


def parent_only(u: User = Depends(current_user)) -> User:
    if u.role != "parent":
        raise HTTPException(403, "Dieser Bereich ist nur für Eltern.")
    return u


def mw() -> Mathewelt:
    return state.mw


def _date(s: str) -> date:
    try:
        return date.fromisoformat(s)
    except (TypeError, ValueError):
        raise MathError("Ungültiges Datum") from None


# ====================================================================== allgemein

@app.get("/api/me")
def me(request: Request):
    ip = request.client.host if request.client else None
    dev_role = request.cookies.get("mw_dev_role") or request.query_params.get("as")
    u = state.roles.resolve(ip, request.headers, dev_role)
    if u.role == "none":
        if not u.id:  # nicht über Home Assistant angemeldet
            raise HTTPException(403, "Für dieses Konto ist Lernorbit nicht freigeschaltet.")
        # Nur die eigenen Kontodaten, damit ein Elternteil weiß, was in die App-Konfiguration gehört.
        return {"role": "none", "configured": state.roles.configured(),
                "account": {"id": u.id, "name": u.name, "display": u.display}}
    m = mw()
    m.remember_user(u.id, u.label, u.role)
    return {"role": u.role, "name": m.name_for(u.id, u.label), "child_name": m.child_name, "dev": state.roles.dev,
            "reward": m.settings["reward_name"], "eltern": m.settings.get("eltern_wort") or "",
            "version": APP_VERSION}


@app.get("/api/health")
def health():
    return {"ok": True}


# ====================================================================== Kind

@app.get("/api/child/home")
def child_home(u: User = Depends(child_or_parent)):
    m = mw()
    from . import badges, goals, review, rueckblick
    return {"today": m.today_state(), "stars": m.stars_summary(), "name": m.name_for(u.id, u.label),
            "badges_unseen": badges.unseen(m), "fehlerheft": review.summary(m),
            "probe_topics": m.probe_topics(), "goals": goals.week_goals(m),
            "rueckblick": rueckblick.week_review(m),   # 0.1.35: Wochenrückblick ab Freitag nach der Kontrolle
            "ferien": m.ferien_state()}               # 0.1.37: Ferien-Fitness an Ferientagen


@app.get("/api/child/badges")
def child_badges(u: User = Depends(child_or_parent)):
    from . import badges, review
    m = mw()
    from . import katalog
    return {"badges": badges.catalog(m), "next": badges.next_up(m), "fehlerheft": review.summary(m), "fach_fehlerheft": katalog.fh_summary(m)}


@app.post("/api/child/badges/seen")
def child_badges_seen(u: User = Depends(child_or_parent)):
    from . import badges
    if u.role == "child":  # Eltern sehen nur zu, das Kind soll die Freude selbst haben
        badges.mark_seen(mw())
    return {"ok": True}


@app.post("/api/child/start")
def child_start(u: User = Depends(child_or_parent)):
    return mw().start_today(u.label)


@app.get("/api/child/session/{sid}")
def child_session(sid: int, u: User = Depends(child_or_parent)):
    return mw().session_view(sid)


@app.post("/api/child/extra/{sid}")
def child_extra(sid: int, u: User = Depends(child_or_parent)):
    return mw().start_extra(sid)


@app.post("/api/child/task/{tid}/answer")
async def child_answer(tid: int, request: Request, u: User = Depends(child_or_parent)):
    body = await _body(request)
    return mw().answer(tid, body.get("answer") or {}, body.get("attempt_no"))


@app.post("/api/child/task/{tid}/not_taught")
def child_not_taught(tid: int, u: User = Depends(child_or_parent)):
    return mw().not_taught(tid)


@app.get("/api/parent/not_taught")
def p_not_taught(u: User = Depends(parent_only)):
    return {"items": mw().not_taught_list()}


@app.post("/api/parent/not_taught/{sid}/reactivate")
def p_not_taught_reactivate(sid: str, u: User = Depends(parent_only)):
    return mw().reactivate_subtopic(sid, u.label)


@app.post("/api/child/task/{tid}/help")
def child_help(tid: int, u: User = Depends(child_or_parent)):
    return mw().help(tid)


@app.post("/api/child/task/{tid}/grid")
async def child_grid(tid: int, request: Request, u: User = Depends(child_or_parent)):
    body = await _body(request)
    return mw().check_grid(tid, body.get("cells", []))


@app.post("/api/child/task/{tid}/lines")
async def child_lines(tid: int, request: Request, u: User = Depends(child_or_parent)):
    """0.1.54: Rechenweg Zeile für Zeile prüfen, zählt nicht als Versuch."""
    body = await _body(request)
    return mw().check_lines(tid, body.get("lines"))


@app.post("/api/child/melden/{area}/{tid}")
async def child_report(area: str, tid: int, request: Request, u: User = Depends(child_or_parent)):
    """0.1.54: „Aufgabe stimmt nicht“ an die Eltern melden (area: mathe oder fach)."""
    from . import meldungen
    if area not in ("mathe", "fach"):
        raise HTTPException(404, "Aufgabe nicht gefunden")
    body = await _body(request)
    return meldungen.report(mw(), area, tid, str(body.get("reason", "")), body.get("note"))


@app.get("/api/parent/meldungen")
def p_reports_tasks(u: User = Depends(parent_only)):
    from . import meldungen
    return meldungen.listing(mw())


@app.post("/api/parent/meldungen/{rid}")
async def p_reports_resolve(rid: int, request: Request, u: User = Depends(parent_only)):
    from . import meldungen
    b = await _body(request)
    return meldungen.resolve(mw(), rid, bool(b.get("faulty")), bool(b.get("lock")), u.label)


@app.get("/api/parent/arbeitsblatt")
def p_sheet_options(u: User = Depends(parent_only)):
    from . import arbeitsblatt
    return arbeitsblatt.options(mw())


@app.post("/api/parent/arbeitsblatt")
async def p_sheet(request: Request, u: User = Depends(parent_only)):
    """0.1.54: Aufgaben für ein Arbeitsblatt, mit Lösungen (deshalb nur für Eltern). Wird nicht gespeichert."""
    from . import arbeitsblatt
    b = await _body(request)
    return arbeitsblatt.build(mw(), str(b.get("subject") or "mathe"), str(b.get("topic") or ""),
                              str(b["subtopic"]) if b.get("subtopic") else None, b.get("level"), b.get("count", 10))


@app.post("/api/child/probe")
async def child_probe(request: Request, u: User = Depends(child_or_parent)):
    body = await _body(request)
    return mw().start_probe(str(body.get("topic", "")), u.label)


@app.post("/api/child/ferien")
def child_ferien(u: User = Depends(child_or_parent)):
    """0.1.37: Ferien-Fitness starten oder fortsetzen (freiwillig, ohne Stern, einmal am Tag)."""
    return mw().start_ferien(u.label)


@app.post("/api/child/session/{sid}/finish_early")
def child_finish_early(sid: int, u: User = Depends(child_or_parent)):
    """0.1.29: Tagestraining nach 45 Minuten beenden (nur Kind-Ansicht, Server prüft Zeit und Mindestzahl)."""
    return mw().finish_early(sid)


@app.post("/api/child/session/{sid}/etappe")
async def child_etappe(sid: int, request: Request, u: User = Depends(child_or_parent)):
    """0.1.36: Etappe im Tagestraining geschafft: weiter oder kurze Pause."""
    body = await _body(request)
    try:
        n = int(body.get("n"))
    except (TypeError, ValueError):
        raise HTTPException(400, "Etappe fehlt") from None
    return mw().etappe(sid, n, bool(body.get("pause")))


@app.post("/api/child/rewards/{rid}/wish")
async def child_reward_wish(rid: int, request: Request, u: User = Depends(child_or_parent)):
    """0.1.36: Wunschtag für die Belohnung. Festlegen und einlösen können nur die Eltern."""
    if u.role != "child":
        raise HTTPException(403, "Den Wunschtag sucht das Kind aus. Du legst den Tag unter Sterne & Belohnungen fest.")
    b = await _body(request)
    return mw().wish_reward(rid, _date(b.get("day")), u.label)


@app.post("/api/child/session/{sid}/retry")
def child_retry(sid: int, u: User = Depends(child_or_parent)):
    return mw().retry_session(sid)


@app.get("/api/child/stars")
def child_stars(u: User = Depends(child_or_parent)):
    return mw().stars_summary()


@app.get("/api/child/stars/all")
def child_stars_all(u: User = Depends(child_or_parent)):
    """Sternenkonten aller Fächer, jedes für sich, mit kurzer Historie."""
    from . import lernwelt
    return {"subjects": lernwelt.stars_detail(mw())}


@app.get("/api/child/lernwelt")
def child_lernwelt(u: User = Depends(child_or_parent)):
    """Startseite von Lernorbit: Tagesplan über alle Fächer und die Sternenkonten."""
    from . import badges, goals, lernwelt, rueckblick
    m = mw()
    t = m.today_state()
    return {"plan": lernwelt.today_plan(m), "subjects": m.stars_all(),
            "mathe": {"carry": t.get("carry"), "extras": t.get("extras") or []},   # 0.1.52: statt der Mathe-Zwischenseite
            "name": m.name_for(u.id, u.label),
            "badges_unseen": badges.unseen(m), "goals": goals.week_goals(m),
            "rueckblick": rueckblick.week_review(m),   # 0.1.35: Wochenrückblick
            "woche": rueckblick.week_strip(m),         # 0.1.36: Wochenstreifen Mo–Fr
            "ferien": m.ferien_state()}                # 0.1.37: Ferien-Fitness an Ferientagen


def blitz() -> Blitz:
    return Blitz(state.mw)


@app.post("/api/child/blitz")
def child_blitz_start(u: User = Depends(child_or_parent)):
    return blitz().start()


@app.get("/api/child/blitz")
def child_blitz_overview(u: User = Depends(child_or_parent)):
    return blitz().history(10)


@app.get("/api/child/blitz/{rid}")
def child_blitz_view(rid: int, u: User = Depends(child_or_parent)):
    return blitz().view(rid)


@app.post("/api/child/blitz/item/{iid}/answer")
async def child_blitz_answer(iid: int, request: Request, u: User = Depends(child_or_parent)):
    body = await _body(request)
    return blitz().answer(iid, str(body.get("text", ""))[:40])


@app.post("/api/child/blitz/{rid}/finish")
def child_blitz_finish(rid: int, u: User = Depends(child_or_parent)):
    return blitz().finish(rid)


@app.get("/api/parent/blitz")
def parent_blitz(u: User = Depends(parent_only)):
    return blitz().history(30)


@app.get("/api/child/progress")
def child_progress(u: User = Depends(child_or_parent)):
    return mw().progress(8)


# ====================================================================== Eltern

@app.get("/api/parent/overview")
def p_overview(u: User = Depends(parent_only)):
    m = mw()
    today = m.clock.today()
    mon = week_monday(today)
    from . import katalog, lernwelt, meldungen
    return {"today": m.today_state(), "stars": m.stars_summary(), "lernwelt": lernwelt.today_plan(m),
            "reviews": len(katalog.pending_reviews(m)), "meldungen": meldungen.open_count(m),
            "subjects": m.stars_all(),
            "week": m.day_results(mon, mon + timedelta(days=6)),
            "stats_week": m.topic_stats(mon, mon + timedelta(days=6)),
            "stats_4w": m.topic_stats(mon - timedelta(days=21), today),
            "errors_4w": m.error_stats(mon - timedelta(days=21), today)[:8],
            "error_types_4w": m.error_overview(mon - timedelta(days=21), today),
            "not_taught": m.not_taught_list(),
            "fach_not_taught": katalog.not_taught_list(m),
            "fach_fehlerheft": katalog.fh_summary(m),
            "badges": [b for b in _badges().catalog(m) if b["earned"]],
            "fehlerheft": {**_review().summary(m), "recent": _review().recent(m, 12)},
            "lehrstoff": {**m.lehrstoff(), "auto": _kb().math_auto_on(m)},
            "goals": _goals().week_goals(m),
            "ha_connected": bool(m.ha)}


def _goals():
    from . import goals
    return goals


def _badges():
    from . import badges
    return badges


def _review():
    from . import review
    return review


def _grades():
    from . import grades
    return grades


@app.get("/api/parent/grades")
def p_grades(u: User = Depends(parent_only)):
    return _grades().listing(mw())


@app.post("/api/parent/grades")
async def p_grades_add(request: Request, u: User = Depends(parent_only)):
    body = await _body(request)
    return _grades().add(mw(), body or {}, u.label)


@app.delete("/api/parent/grades/{gid}")
def p_grades_delete(gid: int, u: User = Depends(parent_only)):
    return _grades().delete(mw(), gid, u.label)


@app.get("/api/parent/days")
def p_days(start: str, end: str, u: User = Depends(parent_only)):
    return mw().day_results(_date(start), _date(end))


@app.get("/api/parent/session/{sid}")
def p_session(sid: int, u: User = Depends(parent_only)):
    return mw().session_view(sid, reveal=True)


@app.get("/api/parent/stats")
def p_stats(start: str, end: str, u: User = Depends(parent_only)):
    m = mw()
    return {"topics": m.topic_stats(_date(start), _date(end)), "errors": m.error_stats(_date(start), _date(end)),
            "error_types": m.error_overview(_date(start), _date(end))}


@app.get("/api/parent/progress")
def p_progress(weeks: int = 8, u: User = Depends(parent_only)):
    return mw().progress(max(1, min(26, weeks)))


@app.get("/api/parent/config")
def p_config(u: User = Depends(parent_only)):
    m = mw()
    return {"catalog": m.topic_catalog(), "config": m.latest_config(), "versions": m.config_versions(),
            "generators": m.generators(), "settings": m.settings, "lehrstoff_auto": _kb().math_auto_on(m),
            "holiday_auto": [] if m.settings.get("holiday_entities") else m.auto_holiday_entities(),
            "effective": {mode: m.effective_date(mode).isoformat() for mode in ("immediate", "next_day", "next_week")}}


@app.post("/api/parent/config")
async def p_config_save(request: Request, u: User = Depends(parent_only)):
    body = await _body(request)
    return mw().save_config(body.get("config") or {}, body.get("mode", "next_day"), u.label, body.get("note", ""))


@app.post("/api/parent/config/preview")
async def p_config_preview(request: Request, u: User = Depends(parent_only)):
    """Zeigt, wie viele Aufgaben pro Thema bei dieser Einstellung entstehen."""
    body = await _body(request)
    m = mw()
    cfg = m.validate_config(body.get("config") or {})
    out = {}
    for kind in ("daily", "placement"):
        try:
            p = m.plan_for(m.clock.today(), kind, cfg) if kind != "daily" else None
        except MathError as exc:
            p = {"error": exc.message}
        if kind == "daily":
            try:
                usable = m._usable(cfg)
                from .planner import allocate
                weights = {t: cfg["topics"][t].get("weight") or 0 for t in usable}
                fixed = {t: cfg["topics"][t].get("count") for t in usable if cfg["topics"][t].get("count") is not None}
                counts, explain = allocate(m.settings["daily_count"], weights, fixed)
                p = {"topics": {k: v for k, v in counts.items() if v}, "explain": explain}
                if not usable:
                    p = {"error": "Es ist kein Thema mit unterstütztem Aufgabentyp aktiv."}
            except MathError as exc:
                p = {"error": exc.message}
        out[kind] = p
    return out


@app.post("/api/parent/topics")
async def p_topic_create(request: Request, u: User = Depends(parent_only)):
    b = await _body(request)
    return mw().create_topic(b.get("name", ""), b.get("description", ""), b.get("grade", 7), u.label)


@app.patch("/api/parent/topics/{tid}")
async def p_topic_update(tid: str, request: Request, u: User = Depends(parent_only)):
    mw().update_topic(tid, await _body(request), u.label)
    return {"ok": True}


@app.post("/api/parent/topics/{tid}/subtopics")
async def p_sub_create(tid: str, request: Request, u: User = Depends(parent_only)):
    b = await _body(request)
    return mw().create_subtopic(tid, b.get("name", ""), b.get("generator"), b.get("description", ""), u.label)


@app.patch("/api/parent/subtopics/{sid}")
async def p_sub_update(sid: str, request: Request, u: User = Depends(parent_only)):
    mw().update_subtopic(sid, await _body(request), u.label)
    return {"ok": True}


@app.get("/api/parent/plans")
def p_plans(start: str, end: str, u: User = Depends(parent_only)):
    m = mw()
    s, e = _date(start), _date(end)
    days = []
    d = s
    while d <= e:
        info = m.day_info(d)
        days.append({"day": d.isoformat(), "weekday": d.weekday(), **info})
        d += timedelta(days=1)
    return {"days": days, "plans": m.day_plans(s, e), "free": m.free_days(s, e)}


@app.get("/api/parent/plans/preview")
def p_plan_preview(start: str, u: User = Depends(parent_only)):
    m = mw()
    d = _date(start)
    return {"days": m.week_preview(week_monday(d)), "needs": m.subtopic_needs(),
            "auto": m.latest_config().get("auto", True)}


@app.put("/api/parent/plans/{day}")
async def p_plan_set(day: str, request: Request, u: User = Depends(parent_only)):
    b = await _body(request)
    mw().set_day_plan(_date(day), b.get("plan"), u.label, b.get("note", ""))
    return {"ok": True}


@app.put("/api/parent/free/{day}")
async def p_free_set(day: str, request: Request, u: User = Depends(parent_only)):
    b = await _body(request)
    mw().set_free_day(_date(day), bool(b.get("free")), b.get("reason", ""), u.label)
    return {"ok": True}


@app.post("/api/parent/placement")
def p_placement(u: User = Depends(parent_only)):
    mw().require_placement(u.label)
    return {"ok": True}


@app.post("/api/parent/reset")
async def p_reset(request: Request, u: User = Depends(parent_only)):
    body = await _body(request)
    if (body or {}).get("confirm") != "NEU":
        raise HTTPException(400, "Bitte zur Bestätigung NEU eingeben.")
    m = mw()
    m.db.backup_to(DATA_DIR / "backups" / f"vor-neuanfang-{m.clock.iso().replace(':', '-')}.sqlite")
    return m.reset_progress(u.label, keep_stars=bool(body.get("keep_stars", True)))


@app.post("/api/parent/extra")
async def p_extra(request: Request, u: User = Depends(parent_only)):
    b = await _body(request)
    return mw().release_extra(b.get("count", 5), b.get("weights"), u.label)


@app.get("/api/parent/stars")
def p_stars(u: User = Depends(parent_only)):
    m = mw()
    return {"summary": m.stars_summary(), "ledger": m.ledger(),
            "rewards": [dict(r) for r in m.db.q("SELECT * FROM rewards ORDER BY id DESC")],
            "subjects": m.stars_all()}


# ---------------------------------------------------------------- Fächer mit Aufgabenkatalog

@app.post("/api/child/fach/{subject}/start")
def child_fach_start(subject: str, u: User = Depends(child_or_parent)):
    from . import katalog
    return katalog.start(mw(), subject, u.label)


@app.get("/api/child/fach/{subject}")
def child_fach(subject: str, u: User = Depends(child_or_parent)):
    """Fachseite: heutige Serie (falls schon begonnen), Plan und Sterne des Fachs."""
    from . import katalog, lernwelt
    m = mw()
    s = katalog.today_session(m, subject)
    plan = next((i for i in lernwelt.today_plan(m)["items"] if i["subject"] == subject), None)
    if not plan or subject == "mathe":
        raise HTTPException(404, "Fach nicht gefunden")
    return {"plan": plan, "stars": m.stars_summary(subject),
            "session": katalog.session_view(m, s["id"]) if s else None}


@app.post("/api/child/fach/task/{tid}/answer")
async def child_fach_answer(tid: int, request: Request, u: User = Depends(child_or_parent)):
    from . import katalog
    body = await _body(request)
    return katalog.answer(mw(), tid, body.get("answer"))


@app.post("/api/child/fach/task/{tid}/not_taught")
def child_fach_not_taught(tid: int, u: User = Depends(child_or_parent)):
    from . import katalog
    return katalog.not_taught(mw(), tid, u.label)


@app.get("/api/parent/katalog/{subject}")
def p_katalog(subject: str, u: User = Depends(parent_only)):
    from . import katalog
    return katalog.catalog(mw(), subject)


@app.put("/api/parent/katalog/{subject}/topics/{topic}")
async def p_katalog_topic(subject: str, topic: str, request: Request, u: User = Depends(parent_only)):
    from . import katalog
    return katalog.set_topic(mw(), subject, topic, bool((await _body(request)).get("enabled")), u.label)


@app.post("/api/parent/katalog/{subject}/topics/{topic}/reactivate")
def p_katalog_reactivate(subject: str, topic: str, u: User = Depends(parent_only)):
    from . import katalog
    return katalog.reactivate_topic(mw(), subject, topic, u.label)


@app.put("/api/parent/katalog/task/{task_id}")
async def p_katalog_task(task_id: str, request: Request, u: User = Depends(parent_only)):
    from . import katalog
    return katalog.set_task_locked(mw(), task_id, bool((await _body(request)).get("locked")), u.label)


@app.get("/api/parent/reviews")
def p_reviews(u: User = Depends(parent_only)):
    from . import katalog
    return {"pending": katalog.pending_reviews(mw())}


@app.post("/api/parent/reviews/{tid}")
async def p_review(tid: int, request: Request, u: User = Depends(parent_only)):
    from . import katalog
    b = await _body(request)
    return katalog.review(mw(), tid, bool(b.get("ok")), b.get("note", ""), u.label)


@app.get("/api/parent/lernwelt")
def p_lernwelt(u: User = Depends(parent_only)):
    from . import lernwelt
    return lernwelt.parent_view(mw())


@app.put("/api/parent/subjects/{sid}")
async def p_subject(sid: str, request: Request, u: User = Depends(parent_only)):
    from . import lernwelt
    return lernwelt.update_subject(mw(), sid, await _body(request), u.label)


@app.put("/api/parent/lernplan")
async def p_lernplan(request: Request, u: User = Depends(parent_only)):
    from . import lernwelt
    b = await _body(request)
    return lernwelt.set_plan(mw(), b.get("plans") or {}, b.get("ab") or "morgen", u.label)


@app.post("/api/parent/stars/correct")
async def p_stars_correct(request: Request, u: User = Depends(parent_only)):
    b = await _body(request)
    return mw().correct_stars(b.get("delta", 0), b.get("reason", ""), u.label, b.get("subject") or "mathe")


@app.post("/api/parent/rewards/{rid}/approve")
async def p_reward_approve(rid: int, request: Request, u: User = Depends(parent_only)):
    b = await _body(request)
    return mw().approve_reward(rid, _date(b.get("day")), u.label)


@app.post("/api/parent/rewards/{rid}/redeem")
def p_reward_redeem(rid: int, u: User = Depends(parent_only)):
    return mw().redeem_reward(rid, u.label)


@app.get("/api/parent/reports")
def p_reports(u: User = Depends(parent_only)):
    return mw().weekly_reports()


@app.get("/api/parent/reports/{week}")
def p_report(week: str, u: User = Depends(parent_only)):
    r = mw().weekly_report(week)
    if r is None:
        raise HTTPException(404, "Für diese Woche gibt es noch keinen Bericht.")
    return r


@app.post("/api/parent/reports/{week}/build")
def p_report_build(week: str, u: User = Depends(parent_only)):
    return mw().build_weekly_report(week)


@app.put("/api/parent/settings")
async def p_settings(request: Request, u: User = Depends(parent_only)):
    return mw().update_settings(await _body(request), u.label)


@app.get("/api/parent/lehrstoff")
def p_lehrstoff(u: User = Depends(parent_only)):
    m = mw()
    return {**m.lehrstoff(), "entity": m.settings.get("lehrstoff_entity", "")}


@app.post("/api/parent/lehrstoff")
async def p_lehrstoff_set(request: Request, u: User = Depends(parent_only)):
    body = await _body(request)
    if _kb().math_auto_on(mw()):
        raise HTTPException(409, "Der Lehrstoff kommt automatisch aus dem Klassenbuch. Von Hand geht es nur, wenn "
                                 "„Mathe-Lehrstoff automatisch aus dem Klassenbuch“ ausgeschaltet ist.")
    return mw().apply_lehrstoff(str(body.get("text", "")), u.label)


@app.get("/api/parent/klassenbuch")
def p_klassenbuch(u: User = Depends(parent_only)):
    from . import klassenbuch
    return klassenbuch.overview(mw())


@app.post("/api/parent/klassenbuch/abrufen")
def p_klassenbuch_fetch(u: User = Depends(parent_only)):
    from . import klassenbuch
    return klassenbuch.start_fetch(mw(), u.label)


@app.post("/api/parent/klassenbuch/alle-freischalten")
def p_klassenbuch_apply_all(u: User = Depends(parent_only)):
    from . import klassenbuch
    return klassenbuch.apply_all(mw(), u.label)


@app.post("/api/parent/klassenbuch/freischalten")
async def p_klassenbuch_apply(request: Request, u: User = Depends(parent_only)):
    from . import klassenbuch
    body = await _body(request)
    return klassenbuch.apply(mw(), str(body.get("subject", "")), str(body.get("target", "")), u.label)


@app.post("/api/parent/klassenbuch/passt-nicht")
async def p_klassenbuch_dismiss(request: Request, u: User = Depends(parent_only)):
    from . import klassenbuch
    body = await _body(request)
    return klassenbuch.dismiss(mw(), str(body.get("subject", "")), str(body.get("target", "")), u.label)


@app.post("/api/parent/klassenbuch/vorschlag/neu")
def p_klassenbuch_proposal_new(u: User = Depends(parent_only)):
    from . import klassenbuch
    return klassenbuch.new_math_proposal(mw())


@app.post("/api/parent/klassenbuch/vorschlag/uebernehmen")
async def p_klassenbuch_proposal_accept(request: Request, u: User = Depends(parent_only)):
    from . import klassenbuch
    body = await _body(request)
    return klassenbuch.accept_math(mw(), body.get("items"), u.label)


@app.post("/api/parent/klassenbuch/vorschlag/ablehnen")
def p_klassenbuch_proposal_reject(u: User = Depends(parent_only)):
    from . import klassenbuch
    return klassenbuch.reject_math(mw(), u.label)


@app.post("/api/parent/klassenbuch/lernplan/uebernehmen")
async def p_klassenbuch_plan_accept(request: Request, u: User = Depends(parent_only)):
    from . import klassenbuch
    body = await _body(request)
    return klassenbuch.accept_plan(mw(), body.get("subjects"), u.label)


@app.get("/api/parent/people")
def p_people(u: User = Depends(parent_only)):
    return mw().people()


@app.get("/api/parent/audit")
def p_audit(u: User = Depends(parent_only)):
    return [dict(r) for r in mw().db.q("SELECT * FROM audit ORDER BY id DESC LIMIT 200")]


@app.get("/api/parent/export")
def p_export(u: User = Depends(parent_only)):
    m = mw()
    tmp = Path(tempfile.mkdtemp()) / f"mathewelt-export-{m.clock.today().isoformat()}.sqlite"
    m.db.backup_to(tmp)
    m.audit(u.label, "export", {})
    # 0.1.38: Kopie nach dem Senden löschen, sonst sammeln sich vollständige Datenbank-Kopien in /tmp
    return FileResponse(tmp, filename=tmp.name, media_type="application/vnd.sqlite3",
                        background=BackgroundTask(shutil.rmtree, tmp.parent, ignore_errors=True))


@app.post("/api/parent/import")
async def p_import(file: UploadFile = File(...), u: User = Depends(parent_only)):
    tmpdir = Path(tempfile.mkdtemp())
    try:
        return _import_from(tmpdir, file, u)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)  # 0.1.38: hochgeladene Datei nicht liegen lassen


def _import_from(tmpdir: Path, file: UploadFile, u: User) -> dict:
    path = tmpdir / "upload.sqlite"
    with path.open("wb") as f:
        shutil.copyfileobj(file.file, f)
    if not validate_backup_file(path):
        raise HTTPException(400, "Die Datei ist keine gültige Sicherung von Lernorbit (oder Mathewelt).")
    m = mw()
    # aktuellen Stand vorher sichern
    before = DATA_DIR / "backups" / f"vor-import-{m.clock.iso().replace(':', '-')}.sqlite"
    m.db.backup_to(before)
    target = DATA_DIR / "mathewelt.sqlite"
    with m.db.lock:
        m.db.close()
        for suffix in ("-wal", "-shm"):
            Path(str(target) + suffix).unlink(missing_ok=True)
        shutil.copyfile(path, target)
        try:
            state.mw = Mathewelt(Database(target), m.clock, m.ha)
        except Exception:
            # Umstellung der eingespielten Sicherung gescheitert: vorherigen Stand zurückholen
            log.exception("Wiederherstellen fehlgeschlagen, vorheriger Stand wird zurückgeholt")
            for suffix in ("-wal", "-shm"):
                Path(str(target) + suffix).unlink(missing_ok=True)
            shutil.copyfile(before, target)
            state.mw = Mathewelt(Database(target), m.clock, m.ha)
            raise HTTPException(409, "Die Sicherung ließ sich nicht umstellen. Der vorherige Stand ist wiederhergestellt.")
    state.mw.audit(u.label, "import", {"file": file.filename})
    state.mw.publish()
    return {"ok": True}


# ====================================================================== Oberfläche

@app.get("/")
def index():
    return FileResponse(FRONTEND_DIR / "index.html", headers={"Cache-Control": "no-cache"})


if FRONTEND_DIR.exists():
    app.mount("/static", _FreshStatic(directory=FRONTEND_DIR), name="static")
