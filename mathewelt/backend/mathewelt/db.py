"""SQLite-Datenbank: Schema, Migrationen, Sicherung."""

from __future__ import annotations

import json
import os
import sqlite3
import threading
from contextlib import contextmanager
from datetime import date
from pathlib import Path

SCHEMA_VERSION = 1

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
]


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
            self.conn.executescript(SCHEMA)
            for table, col, ddl in ADDED_COLUMNS:
                have = {r[1] for r in self.conn.execute(f"PRAGMA table_info({table})")}
                if col not in have:
                    self.conn.execute(f"ALTER TABLE {table} ADD COLUMN {col} {ddl}")
            row = self.conn.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()
            if row is None:
                self.conn.execute("INSERT INTO meta(key, value) VALUES('schema_version', ?)", (str(SCHEMA_VERSION),))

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
