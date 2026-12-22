"""SQLite-Datenbank: Schema, Migrationen, Sicherung."""

from __future__ import annotations

import json
import os
import sqlite3
import threading
from contextlib import contextmanager
from datetime import date, datetime
from pathlib import Path

SCHEMA_VERSION = 2

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

-- Themen und Unterthemen: Stammdaten (Name, Beschreibung, Generator).
-- Aktiv/inaktiv, Gewichtung und Schwierigkeit stehen versioniert in config_versions.
CREATE TABLE IF NOT EXISTS topics (
    id          TEXT PRIMARY KEY,
    name        TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    grade       INTEGER NOT NULL DEFAULT 7,
    builtin     INTEGER NOT NULL DEFAULT 0,
    archived    INTEGER NOT NULL DEFAULT 0,
    sort        INTEGER NOT NULL DEFAULT 100,
    created_at  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS subtopics (
    id          TEXT PRIMARY KEY,
    topic_id    TEXT NOT NULL REFERENCES topics(id),
    name        TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    generator   TEXT,                 -- NULL = noch kein Generator
    builtin     INTEGER NOT NULL DEFAULT 0,
    archived    INTEGER NOT NULL DEFAULT 0,
    sort        INTEGER NOT NULL DEFAULT 100,
    created_at  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS config_versions (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    effective_from TEXT NOT NULL,     -- YYYY-MM-DD
    created_at     TEXT NOT NULL,
    created_by     TEXT NOT NULL,
    note           TEXT NOT NULL DEFAULT '',
    data           TEXT NOT NULL      -- JSON
);

CREATE TABLE IF NOT EXISTS day_plans (
    day   TEXT PRIMARY KEY,           -- YYYY-MM-DD
    data  TEXT NOT NULL,              -- JSON {"weights": {...}} oder {"counts": {...}}
    note  TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL,
    updated_by TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS free_days (
    day    TEXT PRIMARY KEY,
    reason TEXT NOT NULL DEFAULT '',
    source TEXT NOT NULL DEFAULT 'manual'   -- manual | ha
);

CREATE TABLE IF NOT EXISTS sessions (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    day          TEXT NOT NULL,
    kind         TEXT NOT NULL CHECK (kind IN ('placement','daily','friday','extra')),
    seq          INTEGER NOT NULL DEFAULT 0,
    status       TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open','completed','expired')),
    config       TEXT NOT NULL,       -- eingefrorene Zusammenstellung (JSON)
    result       TEXT,                -- JSON nach Abschluss
    retry_used   INTEGER NOT NULL DEFAULT 0,
    created_at   TEXT NOT NULL,
    completed_at TEXT,
    UNIQUE (day, kind, seq)
);

CREATE TABLE IF NOT EXISTS tasks (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id    INTEGER NOT NULL REFERENCES sessions(id),
    pos           INTEGER NOT NULL,
    topic_id      TEXT NOT NULL,
    subtopic_id   TEXT NOT NULL,
    generator     TEXT NOT NULL,
    level         INTEGER NOT NULL,
    data          TEXT NOT NULL,      -- Aufgabe inkl. Lösung (JSON)
    signature     TEXT NOT NULL,
    retry_of      INTEGER REFERENCES tasks(id),
    status        TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open','done')),
    attempts      INTEGER NOT NULL DEFAULT 0,
    first_correct INTEGER,
    final_correct INTEGER,
    hint_level    INTEGER NOT NULL DEFAULT 0,
    steps_shown   INTEGER NOT NULL DEFAULT 0,
    hint_before_first INTEGER NOT NULL DEFAULT 0,
    UNIQUE (session_id, pos)
);
CREATE INDEX IF NOT EXISTS idx_tasks_sub ON tasks(subtopic_id);
CREATE INDEX IF NOT EXISTS idx_tasks_sig ON tasks(signature);

CREATE TABLE IF NOT EXISTS attempts (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id    INTEGER NOT NULL REFERENCES tasks(id),
    n          INTEGER NOT NULL,
    answer     TEXT NOT NULL,
    status     TEXT NOT NULL,
    code       TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL,
    UNIQUE (task_id, n)
);

CREATE TABLE IF NOT EXISTS skills (
    subtopic_id TEXT PRIMARY KEY,
    level       INTEGER NOT NULL DEFAULT 2,
    since       TEXT NOT NULL,        -- Zeitpunkt der letzten Stufenänderung
    source      TEXT NOT NULL DEFAULT 'default'
);

CREATE TABLE IF NOT EXISTS star_ledger (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    key        TEXT NOT NULL UNIQUE,  -- verhindert doppelte Buchungen
    delta      INTEGER NOT NULL,
    reason     TEXT NOT NULL,         -- day | friday | redeem | correction
    note       TEXT NOT NULL DEFAULT '',
    day        TEXT,
    created_at TEXT NOT NULL,
    created_by TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS rewards (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    seq         INTEGER NOT NULL UNIQUE,
    status      TEXT NOT NULL CHECK (status IN ('earned','approved','redeemed','cancelled')),
    earned_at   TEXT NOT NULL,
    approved_at TEXT,
    approved_by TEXT,
    reward_day  TEXT,
    redeemed_at TEXT,
    redeemed_by TEXT,
    note        TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS weekly_reports (
    week       TEXT PRIMARY KEY,      -- z. B. 2026-W45
    created_at TEXT NOT NULL,
    data       TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS blitz_rounds (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    day         TEXT NOT NULL,
    started_at  TEXT NOT NULL,
    ends_at     TEXT NOT NULL,
    finished_at TEXT,
    seconds     INTEGER NOT NULL,
    status      TEXT NOT NULL DEFAULT 'open',
    correct     INTEGER NOT NULL DEFAULT 0,
    wrong       INTEGER NOT NULL DEFAULT 0,
    record      INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS blitz_rounds_day ON blitz_rounds(day);
CREATE TABLE IF NOT EXISTS blitz_items (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    round_id    INTEGER NOT NULL REFERENCES blitz_rounds(id),
    pos         INTEGER NOT NULL,
    data        TEXT NOT NULL,
    given       TEXT,
    status      TEXT,
    answered_at TEXT,
    UNIQUE(round_id, pos)
);
CREATE TABLE IF NOT EXISTS not_taught (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    subtopic_id TEXT NOT NULL,
    topic_id    TEXT NOT NULL,
    generator   TEXT NOT NULL,
    prompt      TEXT NOT NULL,
    session_id  INTEGER NOT NULL,
    task_pos    INTEGER NOT NULL,
    attempts    INTEGER NOT NULL DEFAULT 0,
    created_at  TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'open',  -- open = pausiert, reactivated = Eltern haben freigegeben
    resolved_at TEXT,
    resolved_by TEXT
);
CREATE INDEX IF NOT EXISTS not_taught_sub ON not_taught(subtopic_id, status);
-- Fehlerheft: falsch gelöste Aufgaben kommen ein paar Tage später in neuer Form wieder
CREATE TABLE IF NOT EXISTS review_items (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    source_task_id INTEGER NOT NULL UNIQUE REFERENCES tasks(id),
    topic_id       TEXT NOT NULL,
    subtopic_id    TEXT NOT NULL,
    generator      TEXT NOT NULL,
    level          INTEGER NOT NULL,
    prompt         TEXT NOT NULL,
    due_day        TEXT NOT NULL,
    tries          INTEGER NOT NULL DEFAULT 0,    -- Fehlversuche beim Wiederholen
    stage          INTEGER NOT NULL DEFAULT 0,    -- erledigte Wiederholungsrunden (1, 3, 7 Tage)
    status         TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open','done','dropped')),
    created_at     TEXT NOT NULL,
    done_at        TEXT
);
CREATE INDEX IF NOT EXISTS review_due ON review_items(status, due_day);
-- Abzeichen: jedes genau einmal
CREATE TABLE IF NOT EXISTS badges (
    code      TEXT PRIMARY KEY,
    earned_at TEXT NOT NULL,
    day       TEXT,
    seen      INTEGER NOT NULL DEFAULT 0
);
-- Schulnoten zum Vergleich mit dem Lernstand in der App
CREATE TABLE IF NOT EXISTS school_grades (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    day        TEXT NOT NULL,
    title      TEXT NOT NULL,
    topics     TEXT NOT NULL DEFAULT '[]',
    grade      TEXT NOT NULL,
    note       TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL,
    created_by TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS audit (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    at      TEXT NOT NULL,
    user    TEXT NOT NULL,
    action  TEXT NOT NULL,
    details TEXT NOT NULL DEFAULT '{}'
);
"""


# Spalten, die nach der ersten Version dazugekommen sind (ältere Datenbanken bekommen sie beim Start)
ADDED_COLUMNS = [
    ("review_items", "stage", "INTEGER NOT NULL DEFAULT 0"),  # 0.6.7: Wiederholen nach 1, 3, 7 Tagen
    ("lw_tasks", "fh_id", "INTEGER"),                          # Lernorbit 0.1.8: Aufgabe kam aus dem Fehlerheft
    ("subject_topics", "paused", "INTEGER NOT NULL DEFAULT 0"),  # 0.1.8: „Hatten wir noch nicht“
    ("rewards", "wish_day", "TEXT"),                           # 0.1.36: Wunschtag des Kindes für die Belohnung
    ("lw_tasks", "gen", "TEXT"),                               # 0.1.43: erzeugte Zufallsaufgabe (Format und Daten)
] + [
    # Lernorbit 0.1.0: alles Bisherige gehört zum Fach Mathematik
    (t, "subject_id", "TEXT NOT NULL DEFAULT 'mathe'")
    for t in ("topics", "skills", "review_items", "badges", "weekly_reports", "sessions", "tasks",
              "not_taught", "blitz_rounds", "school_grades")
]

# Schema 2 (Lernorbit): Fächer, getrennte Sternenkonten und Belohnungen je Fach
SUBJECTS_TABLE = """
CREATE TABLE IF NOT EXISTS subjects (
    id         TEXT PRIMARY KEY,
    name       TEXT NOT NULL,
    color      TEXT NOT NULL,
    icon       TEXT NOT NULL,
    enabled    INTEGER NOT NULL DEFAULT 0,
    archived   INTEGER NOT NULL DEFAULT 0,
    sort       INTEGER NOT NULL DEFAULT 100,
    builtin    INTEGER NOT NULL DEFAULT 1,
    rules      TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL
);
-- Lernplan der Fächer außer Mathe: Aufgaben je Wochentag (0 = Montag … 4 = Freitag).
-- Versioniert: es gilt jeweils der neueste Eintrag mit valid_from <= Tag.
CREATE TABLE IF NOT EXISTS subject_plans (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id TEXT NOT NULL REFERENCES subjects(id),
    valid_from TEXT NOT NULL,
    plan       TEXT NOT NULL,
    created_at TEXT NOT NULL,
    created_by TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_subject_plans ON subject_plans(subject_id, valid_from, id);
-- Aufgabenkatalog der Fächer außer Mathe (geprüfte Aufgabenpakete aus packs/*.json).
-- Ein Thema wird erst gestellt, wenn die Eltern es einschalten (= Freigabe).
CREATE TABLE IF NOT EXISTS subject_topics (
    subject_id TEXT NOT NULL REFERENCES subjects(id),
    id         TEXT NOT NULL,
    name       TEXT NOT NULL,
    grade      TEXT NOT NULL DEFAULT '',
    sort       INTEGER NOT NULL DEFAULT 100,
    sensitive  INTEGER NOT NULL DEFAULT 0,
    note       TEXT NOT NULL DEFAULT '',
    enabled    INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (subject_id, id)
);
CREATE TABLE IF NOT EXISTS task_bank (
    id         TEXT PRIMARY KEY,
    subject_id TEXT NOT NULL REFERENCES subjects(id),
    topic_id   TEXT NOT NULL,
    format     TEXT NOT NULL,
    data       TEXT NOT NULL,
    pack_version INTEGER NOT NULL DEFAULT 1,
    locked     INTEGER NOT NULL DEFAULT 0,
    retired    INTEGER NOT NULL DEFAULT 0,
    updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_task_bank ON task_bank(subject_id, topic_id);
-- Serien und Aufgaben der Katalogfächer (getrennt von den Mathe-Serien)
CREATE TABLE IF NOT EXISTS lw_sessions (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id   TEXT NOT NULL REFERENCES subjects(id),
    day          TEXT NOT NULL,
    kind         TEXT NOT NULL DEFAULT 'daily',
    status       TEXT NOT NULL DEFAULT 'open',
    total        INTEGER NOT NULL,
    created_at   TEXT NOT NULL,
    completed_at TEXT,
    result       TEXT,
    UNIQUE (subject_id, day, kind)
);
CREATE TABLE IF NOT EXISTS lw_tasks (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id    INTEGER NOT NULL REFERENCES lw_sessions(id),
    idx           INTEGER NOT NULL,
    bank_id       TEXT NOT NULL,
    payload       TEXT NOT NULL,
    answer        TEXT,
    attempts      INTEGER NOT NULL DEFAULT 0,
    first_correct INTEGER,
    final_correct INTEGER,
    done          INTEGER NOT NULL DEFAULT 0,
    review        TEXT,
    review_by     TEXT,
    review_at     TEXT,
    review_note   TEXT,
    answered_at   TEXT,
    UNIQUE (session_id, idx)
);
CREATE INDEX IF NOT EXISTS idx_lw_tasks_review ON lw_tasks(review);
-- 0.1.8: Fehlerheft und „Hatten wir noch nicht“ für die Katalogfächer
CREATE TABLE IF NOT EXISTS lw_review (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id TEXT NOT NULL REFERENCES subjects(id),
    bank_id    TEXT NOT NULL,
    stage      INTEGER NOT NULL DEFAULT 0,
    tries      INTEGER NOT NULL DEFAULT 0,
    status     TEXT NOT NULL DEFAULT 'open',   -- open | done | dropped
    due_day    TEXT NOT NULL,
    created_at TEXT NOT NULL,
    done_at    TEXT
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_lw_review_open ON lw_review(subject_id, bank_id) WHERE status='open';
CREATE TABLE IF NOT EXISTS lw_not_taught (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id  TEXT NOT NULL REFERENCES subjects(id),
    topic_id    TEXT NOT NULL,
    bank_id     TEXT NOT NULL,
    session_id  INTEGER NOT NULL,
    task_idx    INTEGER NOT NULL,
    status      TEXT NOT NULL DEFAULT 'open',  -- open | reactivated
    created_at  TEXT NOT NULL,
    resolved_at TEXT,
    resolved_by TEXT
);
-- Lernorbit 0.1.12: Lehrstoff aus dem EduPage-Klassenbuch
CREATE TABLE IF NOT EXISTS kb_lessons (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    day        TEXT NOT NULL,
    period     TEXT NOT NULL DEFAULT '',
    subject    TEXT NOT NULL,
    curriculum TEXT NOT NULL,
    fetched_at TEXT NOT NULL,
    UNIQUE (day, period, subject)
);
-- 0.1.54: „Aufgabe stimmt nicht“: vom Kind gemeldete Aufgaben, mit Inhalt zum Zeitpunkt der Meldung
CREATE TABLE IF NOT EXISTS task_reports (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id  TEXT NOT NULL REFERENCES subjects(id),
    task_id     INTEGER NOT NULL,          -- tasks.id (Mathe) oder lw_tasks.id
    source      TEXT NOT NULL,             -- Aufgabentyp (Mathe) oder Kennung in task_bank
    topic       TEXT NOT NULL,
    prompt      TEXT NOT NULL,
    solution    TEXT NOT NULL,
    given       TEXT NOT NULL DEFAULT '',  -- letzte Antwort des Kindes
    reason      TEXT NOT NULL,
    note        TEXT NOT NULL DEFAULT '',
    status      TEXT NOT NULL DEFAULT 'open',  -- open | ok (Aufgabe stimmt) | bad (Fehler bestätigt)
    created_at  TEXT NOT NULL,
    resolved_at TEXT,
    resolved_by TEXT,
    UNIQUE (subject_id, task_id)
);
CREATE TABLE IF NOT EXISTS kb_dismissed (
    subject_id TEXT NOT NULL,
    target     TEXT NOT NULL,
    created_at TEXT NOT NULL,
    PRIMARY KEY (subject_id, target)
);
"""
STAR_LEDGER_V2 = """
CREATE TABLE star_ledger_v2 (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id TEXT NOT NULL REFERENCES subjects(id),
    key        TEXT NOT NULL,            -- day:<Datum>, reward:<id>, corr:<zufall>
    delta      INTEGER NOT NULL,
    reason     TEXT NOT NULL,            -- daily | friday | redeem | correction
    note       TEXT NOT NULL DEFAULT '',
    day        TEXT,
    session_id INTEGER,
    reward_id  INTEGER,
    created_at TEXT NOT NULL,
    created_by TEXT NOT NULL,
    UNIQUE (subject_id, key)             -- höchstens ein Tagesstern je Fach und Tag
)"""
REWARDS_V2 = """
CREATE TABLE rewards_v2 (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id  TEXT NOT NULL REFERENCES subjects(id),
    seq         INTEGER NOT NULL,
    status      TEXT NOT NULL CHECK (status IN ('earned','approved','redeemed','cancelled')),
    earned_at   TEXT NOT NULL,
    approved_at TEXT,
    approved_by TEXT,
    reward_day  TEXT,
    redeemed_at TEXT,
    redeemed_by TEXT,
    note        TEXT NOT NULL DEFAULT '',
    seen        INTEGER NOT NULL DEFAULT 0,
    wish_day    TEXT,
    UNIQUE (subject_id, seq)
)"""
STARS_PER_REWARD = 5
CHECK_TABLES = ("attempts", "audit", "badges", "blitz_items", "blitz_rounds", "config_versions", "day_plans",
                "free_days", "not_taught", "review_items", "rewards", "school_grades", "sessions", "skills",
                "star_ledger", "subtopics", "tasks", "topics", "weekly_reports")


class MigrationError(RuntimeError):
    """Die Umstellung hat eine Abweichung gefunden; die Datenbank blieb unverändert."""


def _star_snapshot(conn: sqlite3.Connection, subject: str | None = None) -> dict:
    """Prüfwerte für Sterne und Belohnungen (vor und nach der Umstellung)."""
    w = " WHERE subject_id=?" if subject else ""
    p = (subject,) if subject else ()
    led = [tuple(r) for r in conn.execute(
        f"SELECT id,key,delta,reason,note,day,created_at,created_by FROM star_ledger{w} ORDER BY id", p)]
    rew = [tuple(r) for r in conn.execute(
        "SELECT id,seq,status,earned_at,approved_at,approved_by,reward_day,redeemed_at,redeemed_by,note "
        f"FROM rewards{w} ORDER BY id", p)]
    balance = sum(r[2] for r in led)
    by_reason: dict[str, int] = {}
    for r in led:
        by_reason[r[3]] = by_reason.get(r[3], 0) + r[2]
    open_n = sum(1 for r in rew if r[2] in ("earned", "approved"))
    progress = min(STARS_PER_REWARD - 1, max(0, balance - STARS_PER_REWARD * open_n))
    return {"ledger": led, "rewards": rew, "balance": balance, "by_reason": by_reason,
            "open_rewards": open_n, "progress": progress}


class Database:
    """Dünne Hülle um sqlite3 mit einer Verbindung und einer Sperre.

    Die App ist klein und hat genau eine Nutzerin; eine einzelne
    Verbindung mit Sperre ist einfacher und robuster als ein Pool.
    """

    def __init__(self, path: str | Path):
        self.path = str(path)
        if self.path != ":memory:":
            Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.path, check_same_thread=False, isolation_level=None)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        if self.path != ":memory:":
            self.conn.execute("PRAGMA journal_mode = WAL")
            self.conn.execute("PRAGMA synchronous = NORMAL")
        self.lock = threading.RLock()
        self._migrate()

    def _migrate(self) -> None:
        with self.lock:
            row = self.conn.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='meta'").fetchone()
            existing = bool(row) and self.conn.execute(
                "SELECT value FROM meta WHERE key='schema_version'").fetchone()
            self.conn.executescript(SCHEMA)
            self.conn.executescript(SUBJECTS_TABLE)
            self._seed_subjects()
            for table, col, ddl in ADDED_COLUMNS:
                have = {r[1] for r in self.conn.execute(f"PRAGMA table_info({table})")}
                if col not in have:
                    self.conn.execute(f"ALTER TABLE {table} ADD COLUMN {col} {ddl}")
            if not existing:
                # Neue Datenbank: wie eine alte anlegen und denselben Umstellungsweg gehen
                self.conn.execute("INSERT INTO meta(key, value) VALUES('schema_version', '1')")
            version = int(self.conn.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()[0])
            if version < 2:
                self._migrate_v2(backup=bool(existing))

    def _seed_subjects(self) -> None:
        from .subjects import DEFAULT_RULES, MATH, MATH_RULES, SUBJECTS
        for sid, name, color, icon, enabled, sort in SUBJECTS:
            rules = MATH_RULES if sid == MATH else DEFAULT_RULES
            self.conn.execute(
                "INSERT OR IGNORE INTO subjects(id,name,color,icon,enabled,sort,builtin,rules,created_at) "
                "VALUES(?,?,?,?,?,?,1,?,datetime('now'))", (sid, name, color, icon, enabled, sort, json.dumps(rules)))

    def _migrate_v2(self, backup: bool = True) -> dict:
        """Lernorbit: Sterne und Belohnungen bekommen ein Fach; alles Bisherige wird Mathematik.

        Vorher wird die Datenbank nach backups/vor-lernwelt-<Zeit>.sqlite kopiert. Die Umstellung
        läuft in einer Transaktion; weichen Prüfwerte vorher/nachher ab, wird alles zurückgerollt.
        """
        c = self.conn
        if backup and self.path != ":memory:":
            stamp = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
            self.backup_to(Path(self.path).parent / "backups" / f"vor-lernwelt-{stamp}.sqlite")
        before = _star_snapshot(c)
        counts = {t: c.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0] for t in CHECK_TABLES}
        c.execute("BEGIN IMMEDIATE")
        try:
            c.execute(STAR_LEDGER_V2)
            c.execute("INSERT INTO star_ledger_v2(id,subject_id,key,delta,reason,note,day,session_id,reward_id,"
                      "created_at,created_by) SELECT id,'mathe',key,delta,reason,note,day,NULL,"
                      "CASE WHEN key LIKE 'reward:%' THEN CAST(substr(key,8) AS INTEGER) END,"
                      "created_at,created_by FROM star_ledger ORDER BY id")
            c.execute("DROP TABLE star_ledger")
            c.execute("ALTER TABLE star_ledger_v2 RENAME TO star_ledger")
            c.execute("CREATE INDEX IF NOT EXISTS idx_ledger_subject ON star_ledger(subject_id, day)")
            c.execute(REWARDS_V2)
            c.execute("INSERT INTO rewards_v2(id,subject_id,seq,status,earned_at,approved_at,approved_by,reward_day,"
                      "redeemed_at,redeemed_by,note,seen) SELECT id,'mathe',seq,status,earned_at,approved_at,"
                      "approved_by,reward_day,redeemed_at,redeemed_by,note,1 FROM rewards ORDER BY id")
            c.execute("DROP TABLE rewards")
            c.execute("ALTER TABLE rewards_v2 RENAME TO rewards")
            # Nummernzähler mitnehmen, damit keine Buchungsnummer doppelt vergeben wird
            for t in ("star_ledger", "rewards"):
                c.execute("DELETE FROM sqlite_sequence WHERE name IN (?,?)", (t, t + "_v2"))
                m = c.execute(f"SELECT MAX(id) FROM {t}").fetchone()[0]
                if m:
                    c.execute("INSERT INTO sqlite_sequence(name,seq) VALUES(?,?)", (t, m))
            after = _star_snapshot(c, "mathe")
            problems = [k for k in ("ledger", "rewards", "balance", "by_reason", "open_rewards", "progress")
                        if before[k] != after[k]]
            for t, n in counts.items():
                if c.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0] != n:
                    problems.append(f"Anzahl {t}")
            if c.execute("SELECT COUNT(*) FROM star_ledger WHERE subject_id<>'mathe'").fetchone()[0]:
                problems.append("Sterne in anderen Fächern")
            if c.execute("PRAGMA foreign_key_check").fetchall():
                problems.append("Fremdschlüssel")
            if problems:
                raise MigrationError("Umstellung auf Lernorbit abgebrochen, Daten unverändert: "
                                     + ", ".join(problems))
            report = {"from": 1, "to": 2, "stars": after["balance"], "entries": len(after["ledger"]),
                      "rewards": len(after["rewards"]), "open_rewards": after["open_rewards"],
                      "progress": after["progress"]}
            c.execute("UPDATE meta SET value='2' WHERE key='schema_version'")
            c.execute("INSERT INTO meta(key,value) VALUES('migration_lernwelt',?) "
                      "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (json.dumps(report),))
            c.execute("INSERT INTO audit(at,user,action,details) VALUES(?,?,?,?)",
                      (datetime.now().astimezone().isoformat(timespec="seconds"), "system",
                       "migration_lernwelt", json.dumps(report)))
            c.execute("COMMIT")
        except BaseException:
            c.execute("ROLLBACK")
            raise
        return report

    @contextmanager
    def tx(self):
        """Transaktion mit Sperre. Verschachtelte Aufrufe laufen in der äußeren mit."""
        with self.lock:
            if self.conn.in_transaction:
                yield self.conn
                return
            self.conn.execute("BEGIN IMMEDIATE")
            try:
                yield self.conn
            except BaseException:
                self.conn.execute("ROLLBACK")
                raise
            else:
                self.conn.execute("COMMIT")

    def q(self, sql: str, params=()) -> list[sqlite3.Row]:
        with self.lock:
            return self.conn.execute(sql, params).fetchall()

    def one(self, sql: str, params=()) -> sqlite3.Row | None:
        with self.lock:
            return self.conn.execute(sql, params).fetchone()

    def x(self, sql: str, params=()) -> sqlite3.Cursor:
        with self.lock:
            return self.conn.execute(sql, params)

    # ---------------------------------------------------------- meta

    def get_meta(self, key: str, default=None):
        row = self.one("SELECT value FROM meta WHERE key=?", (key,))
        return json.loads(row["value"]) if row else default

    def set_meta(self, key: str, value) -> None:
        self.x("INSERT INTO meta(key, value) VALUES(?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
               (key, json.dumps(value)))

    # ---------------------------------------------------------- Sicherung

    def backup_to(self, target: str | Path) -> None:
        target = Path(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        tmp = target.with_suffix(".tmp")
        with self.lock:
            dst = sqlite3.connect(str(tmp))
            try:
                self.conn.backup(dst)
            finally:
                dst.close()
        os.replace(tmp, target)

    def nightly_backup(self, folder: str | Path, today: date, keep: int = 30) -> Path:
        folder = Path(folder)
        target = folder / f"mathewelt-{today.isoformat()}.sqlite"
        self.backup_to(target)
        files = sorted(folder.glob("mathewelt-*.sqlite"))
        for old in files[:-keep]:
            old.unlink(missing_ok=True)
        return target

    def close(self) -> None:
        with self.lock:
            self.conn.close()


def validate_backup_file(path: str | Path) -> bool:
    """Prüft, ob eine hochgeladene Datei eine Mathewelt-Datenbank ist."""
    try:
        con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            ok = con.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        finally:
            con.close()
    except sqlite3.DatabaseError:
        return False
    needed = {"meta", "sessions", "tasks", "attempts", "star_ledger", "rewards", "topics"}
    return ok and needed <= tables
