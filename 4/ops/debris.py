"""Debris watch at leo_return (folder 1 survival rules). Public GET /v1/catalog, no token, $0.

Every ~25 s (about 10 ticks): read nodes[leo_return].orbital_debris_t and recent_impacts.
  warn      debris >= 0.05 t
  CRITICAL  debris >= 0.15 t, or any new impact at leo_return,
            or a station's health falling > 0.5% in one tick (from the recorder)
Writes every sample to 4/run/stream.sqlite (table debris), alarms to 4/status.md (pushed at once),
and the latest state to 4/run/debris_now.json. Sends no game commands.

Start: nohup python3 4/ops/debris.py >> 4/run/logs/debris.out 2>&1 < /dev/null &
Stop:  touch 4/run/debris.stop
"""
import gzip
import json
import os
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from common import FOLDER, RUN, append, db, git_push, log_call, utc  # noqa: E402

URL = "https://space-race.durableintel.com/v1/catalog"
NODE = "leo_return"
WARN, CRIT = 0.05, 0.15
STATUS = FOLDER / "status.md"
NOW = RUN / "debris_now.json"


def fetch():
    req = urllib.request.Request(URL, headers={"Accept-Encoding": "gzip", "User-Agent": "uzay-ops-debris"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
    log_call("GET", "/v1/catalog (public, no token)", 200)
    return json.loads(raw)


def health_drops(con, since_tick):
    """Station health falling > 0.5% in one tick, from telemetry."""
    out, prev = [], {}
    for tick, raw in con.execute("SELECT tick, raw FROM packets WHERE type='telemetry_pulse' AND tick>=? ORDER BY seq",
                                 (since_tick,)):
        for a in json.loads(raw)["data"].get("assemblies", []):
            h, i = a.get("health"), a.get("assembly_id")
            if h is None:
                continue
            if i in prev and prev[i] - h > 0.005:
                out.append((tick, i, prev[i], h))
            prev[i] = h
    return out


def alarm(level, text):
    entry = f"\n### {utc()}\nStatus: {level} DEBRIS ALARM\n- {level}: {text}\n"
    append(STATUS, entry)
    print(entry, flush=True)
    ok, txt = git_push([STATUS], f"4: {level} debris alarm")
    print("push", ok, txt[:120], flush=True)


def main():
    con = db()
    con.execute("CREATE TABLE IF NOT EXISTS debris (tick INTEGER, node TEXT, debris_t REAL, "
                "collision_risk_pct REAL, sampled_at REAL)")
    con.execute("CREATE TABLE IF NOT EXISTS impacts (id TEXT PRIMARY KEY, tick INTEGER, node_id TEXT, raw TEXT)")
    con.commit()
    (RUN / "debris.pid").write_text(str(os.getpid()))
    level_prev, seen_health = "ok", set()
    seen_imp = {r[0] for r in con.execute("SELECT id FROM impacts")}
    first = not seen_imp
    while not (RUN / "debris.stop").exists():
        try:
            c = fetch()
            tick = c.get("tick")
            n = next((x for x in c.get("nodes", []) if x.get("id") == NODE), {})
            d = float(n.get("orbital_debris_t", 0.0))
            con.execute("INSERT INTO debris VALUES(?,?,?,?,?)", (tick, NODE, d, n.get("collision_risk_pct"), time.time()))
            new_imp = []
            for i in c.get("recent_impacts", []):
                iid = str(i.get("id"))
                if iid not in seen_imp:
                    seen_imp.add(iid)
                    con.execute("INSERT OR IGNORE INTO impacts VALUES(?,?,?,?)", (iid, i.get("tick"), i.get("node_id"), json.dumps(i)))
                    if i.get("node_id") == NODE and not first:
                        new_imp.append(i)
            con.commit()
            recent = [r[0] for r in con.execute("SELECT tick FROM impacts WHERE node_id=? AND tick>=?", (NODE, (tick or 0) - 30))]
            level = "CRITICAL" if (d >= CRIT or new_imp) else ("WARN" if d >= WARN else "ok")
            NOW.write_text(json.dumps({"tick": tick, "debris_t": d, "level": level,
                                       "impacts_last_30_ticks": len(recent),
                                       "deploy_gate_ok": d < WARN and not recent, "at": utc()}))
            if new_imp:
                alarm("CRITICAL", f"new impact at {NODE}, tick {tick}: {json.dumps(new_imp)[:400]}; debris {d:.4f} t")
            elif level != level_prev and level != "ok":
                alarm(level, f"{NODE} debris {d:.4f} t at tick {tick} (warn {WARN}, critical {CRIT})")
            elif level == "ok" and level_prev != "ok":
                alarm("CLEARED", f"{NODE} debris back to {d:.4f} t at tick {tick}")
            level_prev, first = level, False
            for t, i, a, b in health_drops(con, (tick or 0) - 15):
                if (t, i) not in seen_health:
                    seen_health.add((t, i))
                    alarm("CRITICAL", f"{i} health fell {100 * (a - b):.2f}% in one tick ({a:.4f} -> {b:.4f}) at tick {t}")
        except Exception as e:
            print(utc(), "sample failed:", repr(e), flush=True)
        time.sleep(25)
    (RUN / "debris.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
