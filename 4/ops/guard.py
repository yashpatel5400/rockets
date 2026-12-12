"""Agent 1: station guard. Packs the station away on danger (4-003) and redeploys it when safe (4-004).

Watches, every 2 s: the recorder stream (health per tick) and, every 10 s, the public catalog
(leo_return debris and impacts). Config in 4/run/guard.json (written by Ops):
  {"node": "leo_return", "assembly_id": "asm-...", "kit_id": "kit-...", "program_id": "edge-39533",
   "label": "uzay_pilot_1", "redeploy": false}
PACK (4-003, max 3): when the station is deployed and ANY of:
  - a new impact at the node, or debris >= 0.15 t
  - station health falls > 0.5% in one tick, or > 3 points below its health when first seen
  -> ONE batch: set_policy {enabled false, duty 0}, repack_assembly.
REDEPLOY (4-004, max 3 cycles = 6 batches): only if guard.json has "redeploy": true (set by Ops after
Claude's word), the kit is packed, debris < 0.05 t on two samples >= 10 ticks apart, and no impact at
the node in the last 30 ticks -> deploy_kit; on its receipt -> bind_site_autonomy + set_policy on duty 1.0.
Any receipt that is not ok stops the guard (it writes STOP and waits for a human).

Start: nohup python3 4/ops/guard.py >> 4/run/logs/guard.out 2>&1 < /dev/null &
Stop:  touch 4/run/guard.stop    (also 4/ops/halt.sh)
"""
import gzip
import json
import os
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from common import FOLDER, RUN, append, db, git_push, log_call, utc  # noqa: E402
import gate  # noqa: E402

CFG = RUN / "guard.json"
STOP = RUN / "guard.stop"
URL = "https://space-race.durableintel.com/v1/catalog"


def catalog(node):
    req = urllib.request.Request(URL, headers={"Accept-Encoding": "gzip", "User-Agent": "uzay-ops-guard"})
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
    log_call("GET", "/v1/catalog (public, no token)", 200)
    c = json.loads(raw)
    n = next((x for x in c.get("nodes", []) if x.get("id") == node), {})
    imps = [i for i in c.get("recent_impacts", []) if i.get("node_id") == node]
    return c.get("tick"), float(n.get("orbital_debris_t", 0.0)), imps


def note(text):
    append(FOLDER / "status.md", f"\n### {utc()}\nStatus: GUARD\n- {text}\n")
    print(utc(), text, flush=True)
    git_push([FOLDER / "status.md"], "4: guard")


def stop(text):
    note("GUARD STOPPED: " + text)
    STOP.touch()


def main():
    (RUN / "guard.pid").write_text(str(os.getpid()))
    con = db()
    seen_imp = None
    last_cat = 0.0
    tick = debris = None
    safe_since = None         # tick of first safe sample in the current safe run
    last_impact_tick = -10 ** 9
    prev_h = None
    waiting_deploy = False
    base = None              # station health when the guard first saw it
    while not STOP.exists():
        cfg = json.loads(CFG.read_text()) if CFG.exists() else {}
        node = cfg.get("node", "leo_return")
        if time.time() - last_cat > 10:
            try:
                tick, debris, imps = catalog(node)
                ids = {i["id"] for i in imps}
                new = [] if seen_imp is None else [i for i in imps if i["id"] not in seen_imp]
                seen_imp = (seen_imp or set()) | ids
                if imps:
                    last_impact_tick = max(last_impact_tick, max(i.get("tick", 0) for i in imps))
                last_cat = time.time()
            except Exception as e:
                print(utc(), "catalog failed", repr(e), flush=True)
                new = []
        else:
            new = []
        # station state from the newest pulse
        row = con.execute("SELECT tick, raw FROM packets WHERE type='telemetry_pulse' ORDER BY seq DESC LIMIT 1").fetchone()
        st = None
        if row:
            for a in json.loads(row[1])["data"].get("assemblies", []):
                if a.get("assembly_id") == cfg.get("assembly_id") or (
                        a.get("label") == cfg.get("label") and a.get("node_id") == node and not a.get("in_transit")):
                    st = a
        # --- PACK ---
        if st and cfg.get("assembly_id"):
            h = st.get("health", 1.0)
            danger = []
            if new:
                danger.append(f"new impact at {node}: {[i['id'] for i in new]}")
            if debris is not None and debris >= 0.15:
                danger.append(f"debris {debris:.3f} t >= 0.15")
            if prev_h is not None and prev_h - h > 0.005:
                danger.append(f"health fell {100 * (prev_h - h):.2f}% in one tick")
            base = base if base is not None else h
            if h < base - 0.03:
                danger.append(f"health {h:.3f} is > 3 points below {base:.3f} at first sight")
            prev_h = h
            if danger:
                asm = st["assembly_id"]
                ok, datas, created = gate.send("4-003", [
                    {"kind": "set_policy", "assembly_id": asm, "enabled": False, "duty_cycle": 0.0},
                    {"kind": "repack_assembly", "assembly_id": asm}], "; ".join(danger))
                if not ok:
                    stop(f"pack-away for {asm} not ok: {datas}")
                    continue
                kit = next((c for c in created if c and str(c).startswith("kit-")), None)
                cfg.update({"assembly_id": None, "kit_id": kit or cfg.get("kit_id"), "redeploy": False})
                CFG.write_text(json.dumps(cfg))   # redeploy needs a fresh go-ahead after every pack-away
                note(f"PACKED {asm} into {kit} at tick {row[0]} because {'; '.join(danger)}. Redeploy disarmed until Claude says go.")
                prev_h = None
                base = None
        # --- REDEPLOY ---
        if not st and cfg.get("redeploy") and cfg.get("kit_id") and tick is not None and debris is not None:
            if debris < 0.05 and tick - last_impact_tick > 30:
                safe_since = safe_since if safe_since is not None else tick
            else:
                safe_since = None
            if safe_since is not None and tick - safe_since >= 10 and not waiting_deploy:
                ok, datas, created = gate.send("4-004", [
                    {"kind": "deploy_kit", "kit_id": cfg["kit_id"], "label": cfg.get("label", "uzay_pilot_1")}],
                    f"debris {debris:.4f} t < 0.05 for {tick - safe_since} ticks, last impact tick {last_impact_tick}")
                asm = next((c for c in created if c and str(c).startswith("asm-")), None)
                if not ok or not asm:
                    stop(f"deploy of {cfg['kit_id']} not ok: {datas}")
                    continue
                ok2, datas2, _ = gate.send("4-004", [
                    {"kind": "bind_site_autonomy", "assembly_id": asm, "program_id": cfg.get("program_id", "edge-39533")},
                    {"kind": "set_policy", "assembly_id": asm, "enabled": True, "duty_cycle": 1.0, "priority": 1}],
                    f"bind and switch on {asm}")
                cfg.update({"assembly_id": asm, "kit_id": None})
                CFG.write_text(json.dumps(cfg))
                if not ok2:
                    stop(f"bind/switch-on of {asm} not ok: {datas2}")
                    continue
                note(f"REDEPLOYED {asm} at {node}; bound {cfg.get('program_id')}, policy on duty 1.0.")
                safe_since = None
        time.sleep(2)
    (RUN / "guard.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
