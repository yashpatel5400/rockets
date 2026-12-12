"""Shared helpers for uzay Ops: config, paths, DB, git, HALT checks.

Config comes from 4/.env (git-ignored). Never print or log the token.
"""
import json
import os
import re
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

OPS_DIR = Path(__file__).resolve().parent          # 4/ops
FOLDER = OPS_DIR.parent                              # 4/
REPO = FOLDER.parent                                 # repo root
RUN = FOLDER / "run"                                 # git-ignored runtime dir
RUN.mkdir(exist_ok=True)
DB_PATH = Path(os.environ.get("SR_DB", RUN / "stream.sqlite"))
HALT_FILE = RUN / "HALT"
LOG_DIR = RUN / "logs"
LOG_DIR.mkdir(exist_ok=True)


def load_env():
    env = {}
    p = FOLDER / ".env"
    if p.exists():
        for line in p.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip()
    for k in ("SR_TOKEN", "SR_BASE_URL", "SR_AUTH_HEADER", "SR_AUTH_PREFIX"):
        if os.environ.get(k):
            env[k] = os.environ[k]
    if not env.get("SR_TOKEN"):
        raise SystemExit("SR_TOKEN missing in 4/.env")
    if not env.get("SR_BASE_URL"):
        raise SystemExit("SR_BASE_URL missing in 4/.env (game server base URL, e.g. https://host)")
    env["SR_BASE_URL"] = env["SR_BASE_URL"].rstrip("/")
    return env


def auth_headers(env):
    header = env.get("SR_AUTH_HEADER", "Authorization")
    prefix = env.get("SR_AUTH_PREFIX", "Bearer")
    val = f"{prefix} {env['SR_TOKEN']}" if prefix else env["SR_TOKEN"]
    return {header: val}


def ws_base(http_base):
    if http_base.startswith("https://"):
        return "wss://" + http_base[len("https://"):]
    if http_base.startswith("http://"):
        return "ws://" + http_base[len("http://"):]
    return http_base


# ---------------------------------------------------------------- database

SCHEMA = """
CREATE TABLE IF NOT EXISTS packets (
    stream_epoch TEXT NOT NULL,
    seq          INTEGER NOT NULL,
    tick         INTEGER,
    type         TEXT,
    source       TEXT,            -- 'ws' or 'backfill'
    received_at  REAL NOT NULL,
    raw          TEXT NOT NULL,
    PRIMARY KEY (stream_epoch, seq)
);
CREATE TABLE IF NOT EXISTS unkeyed_packets (   -- packets with no (epoch, seq)
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    tick        INTEGER,
    type        TEXT,
    received_at REAL NOT NULL,
    raw         TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS gaps (
    stream_epoch TEXT, from_seq INTEGER, to_seq INTEGER,
    detected_at REAL, filled INTEGER DEFAULT 0, note TEXT
);
CREATE TABLE IF NOT EXISTS sends (            -- every executor send, local mirror of receipts.md
    approval_id TEXT, idempotency_key TEXT PRIMARY KEY, sent_at REAL,
    tick_at_send INTEGER, http_status INTEGER, http_body TEXT, outcome TEXT
);
CREATE INDEX IF NOT EXISTS packets_tick ON packets(tick);
CREATE INDEX IF NOT EXISTS packets_type ON packets(type);
"""


def db(readonly=False):
    if readonly:
        con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True, timeout=30)
    else:
        con = sqlite3.connect(DB_PATH, timeout=30)
        con.execute("PRAGMA journal_mode=WAL")
        con.executescript(SCHEMA)
    return con


def all_packets(con, since_received=0.0):
    rows = con.execute(
        "SELECT tick, type, raw, received_at FROM packets WHERE received_at>=? "
        "UNION ALL SELECT tick, type, raw, received_at FROM unkeyed_packets WHERE received_at>=? "
        "ORDER BY received_at", (since_received, since_received)).fetchall()
    for tick, typ, raw, ts in rows:
        try:
            yield tick, typ, json.loads(raw), ts
        except ValueError:
            continue


def walk(obj):
    """Yield every dict nested anywhere inside obj."""
    stack = [obj]
    while stack:
        o = stack.pop()
        if isinstance(o, dict):
            yield o
            stack.extend(o.values())
        elif isinstance(o, list):
            stack.extend(o)


CASH_KEYS = ("cash", "cash_usd", "balance")


def find_cash(obj):
    for d in walk(obj):
        for k in CASH_KEYS:
            v = d.get(k)
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                return float(v)
    return None


def latest_cash(con):
    """(tick, cash) from the newest packet that carries a cash figure."""
    for tick, raw in con.execute(
            "SELECT tick, raw FROM packets ORDER BY received_at DESC LIMIT 2000"):
        try:
            c = find_cash(json.loads(raw))
        except ValueError:
            continue
        if c is not None:
            return tick, c
    return None, None


def latest_tick(con):
    r = con.execute("SELECT MAX(tick) FROM packets").fetchone()
    return r[0] if r else None


# ---------------------------------------------------------------- HALT / git

HALT_RE = re.compile(r"^\s*(?:#+\s*)?\**HALT\**\b", re.M)


def halt_reason():
    """Return a reason string if anything says HALT, else None."""
    if HALT_FILE.exists():
        return f"local kill file {HALT_FILE}"
    for f in (FOLDER / "from-claude.md", REPO / "0" / "status.md"):
        if f.exists() and HALT_RE.search(f.read_text()):
            return f"HALT line in {f.relative_to(REPO)}"
    return None


def git(*args, check=True):
    return subprocess.run(["git", "-C", str(REPO), *args], check=check,
                          capture_output=True, text=True)


import contextlib
import fcntl


@contextlib.contextmanager
def _git_lock():
    """One git operation at a time across all Ops agents (collision at tick ~5110 left a stuck rebase)."""
    RUN.mkdir(exist_ok=True)
    with open(RUN / "git.lock", "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def git_pull():
    with _git_lock():
        return _git_pull()


def _git_pull():
    r = git("pull", "--rebase", "--autostash", "origin", "main", check=False)
    return r.returncode == 0, (r.stdout + r.stderr).strip()


def git_push(paths, message):
    with _git_lock():
        return _git_push(paths, message)


def _git_push(paths, message):
    """Commit the given paths (inside 4/ only) and push. Returns (ok, text)."""
    for p in paths:
        rp = Path(p).resolve()
        if rp == (FOLDER.parent / "0" / "requests.md").resolve():
            continue  # PROTOCOL: sub-orchestrators may append requests to 0/requests.md
        if FOLDER not in rp.parents and rp != FOLDER:
            raise ValueError(f"refusing to commit outside 4/: {p}")
    try:  # board.md is rewritten at every push
        import board
        board.render()
        paths = list(paths) + [FOLDER / "board.md"]
    except Exception as e:
        print(f"board render failed: {e!r}", file=sys.stderr)
    git("add", *[str(p) for p in paths], check=False)
    c = git("commit", "-m", message, check=False)
    ok, txt = _git_pull()
    for i in range(4):
        r = git("push", "origin", "HEAD:main", check=False)
        if r.returncode == 0:
            return True, "pushed"
        txt = (r.stdout + r.stderr).strip()
        time.sleep(2 * 2 ** i)
        _git_pull()
    return False, txt


CALLS = RUN / "game_calls.jsonl"


def log_call(method, endpoint, result=""):
    """Record every call to the game server (for board.md 'Game-facing activity')."""
    with open(CALLS, "a") as f:
        f.write(json.dumps({"t": time.time(), "who": os.path.basename(sys.argv[0]),
                            "method": method, "endpoint": endpoint, "result": str(result)[:80]}) + "\n")


def append(path, text):
    with open(path, "a") as f:
        f.write(text)


def utc():
    return time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
