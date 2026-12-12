"""uzay recorder: hold the company WebSocket stream, write every packet to SQLite.

Read-only. Sends no game commands. Uses only free endpoints:
  POST /v1/company/ws-ticket   -> ticket for the socket
  WS   /ws/company/stream      -> live packets
  GET  /v1/company/stream      -> HTTP backfill when a seq gap is seen
Never calls /v1/company/telemetry or /v1/company/state.

Run:   python3 4/ops/recorder.py          (see 4/runbook.md)
Stop:  4/ops/halt.sh --recorder   or   kill $(cat 4/run/recorder.pid)
"""
import asyncio
import json
import os
import signal
import sys
import time

import requests
import websockets

sys.path.insert(0, os.path.dirname(__file__))
from common import log_call, RUN, LOG_DIR, auth_headers, db, load_env, ws_base  # noqa: E402

PID = RUN / "recorder.pid"
HEARTBEAT = RUN / "recorder.heartbeat"
STOP = RUN / "recorder.stop"
LOG = LOG_DIR / "recorder.log"

env = load_env()
BASE = env["SR_BASE_URL"]
H = auth_headers(env)
con = db()
last_seq = {}   # stream_epoch -> highest seq stored
EPOCH = "0"
stats = {"pkts": 0, "gaps": 0, "reconnects": 0}


def log(msg):
    line = f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {msg}"
    with open(LOG, "a") as f:
        f.write(line + "\n")
    print(line, flush=True)


def first(d, *keys):
    for k in keys:
        if isinstance(d, dict) and d.get(k) is not None:
            return d[k]
    return None


def key_of(pkt):
    epoch = first(pkt, "stream_epoch", "epoch")
    seq = first(pkt, "seq", "sequence")
    if epoch is None and isinstance(pkt.get("meta"), dict):
        epoch, seq = first(pkt["meta"], "stream_epoch", "epoch"), first(pkt["meta"], "seq")
    tick = first(pkt, "tick", "game_tick")
    if tick is None and isinstance(pkt.get("data"), dict):
        tick = first(pkt["data"], "tick")
    typ = first(pkt, "type", "event", "kind", "channel")
    return (str(epoch) if epoch is not None else None,
            int(seq) if isinstance(seq, (int, float)) or (isinstance(seq, str) and seq.isdigit()) else None,
            tick if isinstance(tick, int) else None,
            str(typ) if typ is not None else None)


def store(raw, source="ws"):
    try:
        pkt = json.loads(raw)
    except ValueError:
        pkt = None
    now = time.time()
    if not isinstance(pkt, dict):
        con.execute("INSERT INTO unkeyed_packets(tick,type,received_at,raw) VALUES(NULL,NULL,?,?)",
                    (now, raw if isinstance(raw, str) else raw.decode("utf-8", "replace")))
        con.commit()
        return None
    global EPOCH
    if pkt.get("kind") == "hello" and pkt.get("stream_epoch") is not None:
        EPOCH = str(pkt["stream_epoch"])
    epoch, seq, tick, typ = key_of(pkt)
    if epoch is None and seq is not None:
        epoch = EPOCH   # server envelope {seq,tick,kind,data} has no epoch; use the ticket's or "0"
    if epoch is None or seq is None:
        con.execute("INSERT INTO unkeyed_packets(tick,type,received_at,raw) VALUES(?,?,?,?)",
                    (tick, typ, now, raw))
    else:
        con.execute("INSERT OR IGNORE INTO packets VALUES(?,?,?,?,?,?,?)",
                    (epoch, seq, tick, typ, source, now, raw))
    con.commit()
    stats["pkts"] += 1
    return (epoch, seq) if (epoch is not None and seq is not None) else None


def backfill(epoch, from_seq, to_seq):
    """Fetch the missing packets over HTTP. Free read. Best effort."""
    con.execute("INSERT INTO gaps(stream_epoch,from_seq,to_seq,detected_at) VALUES(?,?,?,?)",
                (epoch, from_seq, to_seq, time.time()))
    con.commit()
    stats["gaps"] += 1
    try:
        r = requests.get(f"{BASE}/v1/company/stream", headers=H, timeout=20,
                         params={"after_seq": from_seq - 1, "limit": 1000})
        log_call("GET", "/v1/company/stream", r.status_code)
        if r.status_code != 200:
            log(f"backfill {epoch} {from_seq}-{to_seq}: HTTP {r.status_code} {r.text[:200]}")
            return
        body = r.json()
        items = body if isinstance(body, list) else first(body, "packets", "events", "items", "data") or []
        n = 0
        for it in items:
            if store(json.dumps(it), source="backfill"):
                n += 1
        have = con.execute("SELECT COUNT(*) FROM packets WHERE stream_epoch=? AND seq BETWEEN ? AND ?",
                           (epoch, from_seq, to_seq)).fetchone()[0]
        filled = int(have >= to_seq - from_seq + 1)
        con.execute("UPDATE gaps SET filled=?, note=? WHERE stream_epoch=? AND from_seq=?",
                    (filled, f"got {n} items, have {have}", epoch, from_seq))
        con.commit()
        log(f"backfill {epoch} {from_seq}-{to_seq}: got {n}, have {have}, filled={filled}")
    except Exception as e:  # never crash the recorder on backfill
        log(f"backfill error {epoch} {from_seq}-{to_seq}: {e!r}")


def ticket():
    r = requests.post(f"{BASE}/v1/company/ws-ticket", headers=H, timeout=20)
    log_call("POST", "/v1/company/ws-ticket", r.status_code)
    r.raise_for_status()
    b = r.json()
    global EPOCH
    if first(b, "stream_epoch", "epoch") is not None:
        EPOCH = str(first(b, "stream_epoch", "epoch"))
    t = first(b, "ticket", "ws_ticket", "token")
    url = first(b, "url", "ws_url")
    if url and url.startswith("/"):
        url = ws_base(BASE) + url
    if not url:
        url = f"{ws_base(BASE)}/ws/company/stream"
    if t and "ticket=" not in url:
        url += ("&" if "?" in url else "?") + f"ticket={t}"
    if last_seq.get(EPOCH) is not None and "after_seq=" not in url:
        url += f"&after_seq={last_seq[EPOCH]}"
    return url


async def run():
    backoff = 1
    while not STOP.exists():
        try:
            url = ticket()
            async with websockets.connect(url, max_size=None, ping_interval=20, ping_timeout=40) as ws:
                log("connected")
                log_call("WS", "/ws/company/stream", "connected")
                backoff = 1
                async for raw in ws:
                    k = store(raw)
                    try:
                        h = json.loads(raw)
                    except ValueError:
                        h = {}
                    if isinstance(h, dict) and h.get("kind") == "hello":
                        lo, hi = h.get("min_available_seq"), h.get("latest_seq")
                        prev = last_seq.get(EPOCH)
                        start = lo if prev is None else max(prev + 1, lo or 0)
                        if lo is not None and hi is not None and start <= hi:
                            backfill(EPOCH, start, hi)
                            got = con.execute("SELECT MAX(seq) FROM packets WHERE stream_epoch=?", (EPOCH,)).fetchone()[0]
                            if got is not None:
                                last_seq[EPOCH] = got
                        if prev is not None and lo is not None and prev + 1 < lo:
                            log(f"LOST seq {prev + 1}-{lo - 1}: evicted from server buffer before reconnect")
                    if k:
                        epoch, seq = k
                        prev = last_seq.get(epoch)
                        if prev is not None and seq > prev + 1:
                            log(f"gap {epoch}: {prev + 1}-{seq - 1}")
                            backfill(epoch, prev + 1, seq - 1)
                        last_seq[epoch] = max(seq, prev or seq)
                    HEARTBEAT.write_text(json.dumps({"t": time.time(), **stats}))
                    if STOP.exists():
                        break
        except Exception as e:
            stats["reconnects"] += 1
            log(f"stream error: {e!r}; reconnect in {backoff}s")
            await asyncio.sleep(backoff)
            backoff = min(backoff * 2, 30)
    log("stop file seen; recorder exiting")


def main():
    if PID.exists():
        try:
            os.kill(int(PID.read_text()), 0)
            sys.exit(f"recorder already running, pid {PID.read_text()}")
        except (OSError, ValueError):
            pass
    STOP.unlink(missing_ok=True)
    PID.write_text(str(os.getpid()))
    signal.signal(signal.SIGTERM, lambda *_: (log("SIGTERM"), sys.exit(0)))
    for (epoch, mx) in con.execute("SELECT stream_epoch, MAX(seq) FROM packets GROUP BY stream_epoch"):
        last_seq[epoch] = mx
    try:
        asyncio.run(run())
    finally:
        PID.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
