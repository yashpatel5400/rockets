"""uzay alarms: read the recorder DB (read-only), append new alarms to 4/status.md, push.

Sends no game commands. Packet field names are matched loosely until we have
seen real packets; tighten FIELD lists once 4/run/stream.sqlite has data.

    python3 4/ops/alarms.py            # watch loop, every 10 s
    python3 4/ops/alarms.py --once     # single scan, print, no push
Stop: 4/ops/halt.sh --all   or   kill $(cat 4/run/alarms.pid)
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
from common import (DB_PATH, FOLDER, RUN, all_packets, append, db, find_cash,  # noqa: E402
                    git_push, utc, walk)

STATUS = FOLDER / "status.md"
STATE = RUN / "alarms_state.json"
PID = RUN / "alarms.pid"

ID_KEYS = ("assembly_id", "vehicle_id", "asset_id", "station_id", "id")
TEMP_KEYS = ("bus_temp_k", "temperature_k", "temp_k", "hull_temp_k", "thermal_k", "temperature", "temp")
HEALTH_KEYS = ("health", "health_pct", "integrity", "hp_pct")
FAULT_KEYS = ("has_fault", "fault", "faults", "fault_flags", "fault_flag")
EVENT_WORDS = ("impact", "thermal_runaway", "subsystem_fault", "fault", "collision", "debris", "thermal", "overheat", "shatter", "breakup", "destroyed")
OFF_EARTH_WORDS = ("orbit", "leo", "meo", "geo", "heo", "lunar", "moon", "lagrange", "l1", "l2", "transfer")
LOC_KEYS = ("location", "node", "status", "state", "phase", "regime", "orbit", "site", "body")


CASHDROP_MIN = 50.0   # background drain is ~$6.26 per ~8 ticks with no command; ignore below this


def num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def vid(d):
    for k in ID_KEYS:
        if d.get(k) is not None:
            return str(d[k])
    return None


def scan(window_start):
    """Return list of (key, text, tick) alarms from packets received since window_start."""
    con = db(readonly=True)
    out = []
    cash_series = []  # (tick, ts, cash)
    for tick, typ, pkt, ts in all_packets(con, window_start):
        c = find_cash(pkt)
        if c is not None and tick is not None:
            cash_series.append((tick, ts, c))
        tl = (typ or "").lower()
        if any(w in tl for w in EVENT_WORDS):
            out.append((f"event:{typ}:{tick}", f"EVENT {typ} at tick {tick}: {json.dumps(pkt)[:300]}", tick))
        for d in walk(pkt):
            et = str(d.get("category") or d.get("event") or d.get("type") or "").lower()
            if et and any(w in et for w in EVENT_WORDS) and d is not pkt:
                out.append((f"event:{et}:{tick}:{vid(d)}", f"EVENT {et} at tick {tick}: {json.dumps(d)[:300]}", tick))
            v = vid(d)
            if not v:
                continue
            for k in TEMP_KEYS:
                t = num(d.get(k))
                if t is not None and t > 370:
                    out.append((f"hot:{v}", f"{v} at {t:.0f} K (> 370 K), tick {tick}", tick))
                    break
            for k in HEALTH_KEYS:
                h = num(d.get(k))
                if h is not None:
                    pct = h * 100 if h <= 1.0 else h
                    if pct < 50:
                        out.append((f"health:{v}", f"{v} health {pct:.0f}% (< 50%), tick {tick}", tick))
                    break
            for k in FAULT_KEYS:
                f = d.get(k)
                if f and f not in ("none", "ok", "nominal") and f != [] and f != {}:
                    out.append((f"fault:{v}:{json.dumps(f)[:60]}", f"{v} FAULT {json.dumps(f)[:200]}, tick {tick}", tick))
            if "node_id" in d and not d.get("in_transit") and not str(d["node_id"]).startswith("earth") \
                    and not any("autonomy" in k.lower() or "site_program" in k.lower() for k in d):
                out.append((f"noauto-unknown:{v}", f"{v} off Earth at {d['node_id']}: telemetry has no autonomy field; confirm site program is bound (tick {tick})", tick))
            locs = " ".join(str(d.get(k, "")).lower() for k in LOC_KEYS)
            off_earth = d.get("off_earth") is True or any(w in locs.split() or f"_{w}" in locs or f"{w}_" in locs
                                                          for w in OFF_EARTH_WORDS)
            auto_keys = [k for k in d if "autonomy" in k.lower()]
            if off_earth and auto_keys and not any(d.get(k) for k in auto_keys):
                out.append((f"noauto:{v}", f"{v} off Earth ({locs.strip()[:80]}) with NO site autonomy, tick {tick}", tick))

    # cash checks
    sends = [r[0] for r in con.execute("SELECT sent_at FROM sends").fetchall()]
    cash_series.sort()
    for i, (tk, ts, c) in enumerate(cash_series):
        past = [p for p in cash_series[:i] if tk - 20 <= p[0] < tk]
        if past:
            hi = max(p[2] for p in past)
            if hi > 0 and (hi - c) / hi > 0.03:
                out.append((f"cash3:{tk // 20}", f"cash down {100 * (hi - c) / hi:.1f}% in 20 ticks: {hi:,.0f} -> {c:,.0f} at tick {tk}", tk))
        if i and c < cash_series[i - 1][2] - CASHDROP_MIN:
            if not any(ts - 300 <= s <= ts for s in sends):
                out.append((f"cashdrop:{tk}", f"cash dropped {cash_series[i - 1][2] - c:,.0f} at tick {tk} with no command sent in the prior 5 min", tk))
    con.close()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--every", type=float, default=10)
    a = ap.parse_args()
    if not DB_PATH.exists():
        sys.exit("no DB yet; start the recorder first")
    if a.once:
        for k, t, _ in scan(0):
            print("ALARM", t)
        return
    PID.write_text(str(os.getpid()))
    state = json.loads(STATE.read_text()) if STATE.exists() else {"seen": {}, "last_push": 0}
    pending = []
    while not (RUN / "alarms.stop").exists():
        now = time.time()
        for k, text, tick in scan(now - 3600):
            last = state["seen"].get(k)
            # vehicle conditions re-alarm every 100 ticks while they persist
            if last is None or (tick is not None and last is not None and tick - last >= 100):
                state["seen"][k] = tick if tick is not None else 0
                pending.append(text)
        if pending:
            latest = db(readonly=True).execute("SELECT MAX(tick) FROM packets").fetchone()[0]
            entry = (f"\n### {utc()} (tick {latest})\n"
                     "Status: ALARM\n" + "".join(f"- ALARM: {p}\n" for p in pending))
            append(STATUS, entry)
            print(entry, flush=True)
            if now - state["last_push"] > 60:
                ok, txt = git_push([STATUS], f"4: {len(pending)} alarm(s)")
                print("push", ok, txt[:200], flush=True)
                state["last_push"] = now
            pending = []
        STATE.write_text(json.dumps(state))
        time.sleep(a.every)
    PID.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
