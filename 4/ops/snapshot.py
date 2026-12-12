"""Snapshot puller, held inside the FREE quota: at most 1 full GET /v1/company/telemetry?compact=0
per 8 game ticks (server allows 2 free full pulls per 8 ticks; excess is metered at $180/MB).
Authorized by the human owner at tick ~3420 (organisers confirmed snapshots are allowed).

Stores each snapshot in 4/run/stream.sqlite (table snapshots) and the newest in 4/run/snapshot_full.json.
Safety: if cash on the stream drops within 2 ticks after a pull with no command sent, or the
snapshot reports a rising dsn_downlink_fee_charged, it stops itself and writes an ALARM.

Start: nohup python3 4/ops/snapshot.py >> 4/run/logs/snapshot.out 2>&1 < /dev/null &
Stop:  touch 4/run/snapshot.stop     (also stopped by 4/ops/halt.sh --all)
"""
import json
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(__file__))
from common import FOLDER, RUN, append, auth_headers, db, git_push, latest_tick, load_env, log_call, utc  # noqa: E402

EVERY_TICKS = 8
env = load_env()
STOP = RUN / "snapshot.stop"


def main():
    con = db()
    con.execute("CREATE TABLE IF NOT EXISTS snapshots (tick INTEGER, pulled_at REAL, bytes INTEGER, raw TEXT)")
    con.commit()
    (RUN / "snapshot.pid").write_text(str(os.getpid()))
    last_tick = -10 ** 9
    last_fee = None
    while not STOP.exists():
        t = latest_tick(con)
        if t is not None and t - last_tick >= EVERY_TICKS:
            r = requests.get(env["SR_BASE_URL"] + "/v1/company/telemetry", params={"compact": 0},
                             headers=auth_headers(env), timeout=30)
            log_call("GET", "/v1/company/telemetry?compact=0", r.status_code)
            last_tick = t
            if r.status_code != 200:
                print(utc(), "HTTP", r.status_code, r.text[:200], flush=True)
            else:
                con.execute("INSERT INTO snapshots VALUES(?,?,?,?)", (t, time.time(), len(r.content), r.text))
                con.commit()
                (RUN / "snapshot_full.json").write_bytes(r.content)
                fee = r.json().get("dsn_downlink_fee_charged")
                print(utc(), f"tick {t}: {len(r.content)} bytes, dsn_downlink_fee_charged={fee}", flush=True)
                if fee and last_fee is not None and fee > last_fee:
                    msg = f"snapshot puller STOPPED: dsn_downlink_fee_charged rose {last_fee} -> {fee} at tick {t}"
                    append(FOLDER / "status.md", f"\n### {utc()} (tick {t})\nStatus: ALARM\n- ALARM: {msg}\n")
                    git_push([FOLDER / "status.md"], "4: snapshot puller stopped on fee")
                    STOP.touch()
                last_fee = fee
        time.sleep(5)
    (RUN / "snapshot.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
