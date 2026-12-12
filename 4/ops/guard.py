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


def catalog_all():
    req = urllib.request.Request(URL, headers={"Accept-Encoding": "gzip", "User-Agent": "uzay-ops-guard"})
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
    log_call("GET", "/v1/catalog (public, no token)", 200)
    c = json.loads(raw)
    return c.get("tick"), {n.get("id"): float(n.get("orbital_debris_t", 0.0)) for n in c.get("nodes", [])}, c.get("recent_impacts", [])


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


def stations(con):
    """Every deployed assembly of ours off Earth (not in transit): {assembly_id: pulse dict}."""
    row = con.execute("SELECT tick, raw FROM packets WHERE type='telemetry_pulse' ORDER BY seq DESC LIMIT 1").fetchone()
    if not row:
        return None, {}
    out = {a["assembly_id"]: a for a in json.loads(row[1])["data"].get("assemblies", [])
           if not str(a.get("node_id", "earth")).startswith("earth") and not a.get("in_transit")}
    return row[0], out


def main():
    (RUN / "guard.pid").write_text(str(os.getpid()))
    con = db()
    seen_imp = None
    last_cat = 0.0
    ctick, debris, imps = None, {}, []
    prev_h, base = {}, {}
    safe_since = None
    while not STOP.exists():
        cfg = json.loads(CFG.read_text()) if CFG.exists() else {}
        ptick, sts = stations(con)
        period = 2.0 if sts else 10.0
        new = []
        if time.time() - last_cat >= period:
            try:
                ctick, debris, imps = catalog_all()
                ids = {i["id"] for i in imps}
                new = [] if seen_imp is None else [i for i in imps if i["id"] not in seen_imp]
                seen_imp = (seen_imp or set()) | ids
                last_cat = time.time()
            except Exception as e:
                print(utc(), "catalog failed", repr(e), flush=True)
        # --- PACK: any station of ours, on any node ---
        for asm, a in sts.items():
            node, h = a.get("node_id"), a.get("health", 1.0)
            danger = []
            hits = [i["id"] for i in new if i.get("node_id") == node]
            if hits:
                danger.append(f"new impact at {node}: {hits}")
            if debris.get(node, 0.0) >= 0.15:
                danger.append(f"{node} debris {debris[node]:.3f} t >= 0.15")
            if asm in prev_h and prev_h[asm] - h > 0.005:
                danger.append(f"health fell {100 * (prev_h[asm] - h):.2f}% in one tick")
            base.setdefault(asm, h)
            if h < base[asm] - 0.03:
                danger.append(f"health {h:.3f} > 3 points below {base[asm]:.3f}")
            prev_h[asm] = h
            if not danger:
                continue
            t0 = time.time()
            ok, datas, created = gate.send("4-003", [
                {"kind": "set_policy", "assembly_id": asm, "enabled": False, "duty_cycle": 0.0},
                {"kind": "repack_assembly", "assembly_id": asm}], "; ".join(danger), fast=True,
                dry_run=bool(cfg.get("dry_run")))
            if cfg.get("dry_run"):
                print(utc(), f"DRY RUN decision-to-send {time.time() - t0:.2f} s for {asm}", flush=True)
                continue
            if not ok:
                if datas:
                    stop(f"pack-away for {asm} not ok: {datas}")
                continue   # not approved / cap / halt: gate already logged why; keep watching
            kit = next((c for c in created if c and str(c).startswith("kit-")), None)
            cfg.update({"kit_id": kit or cfg.get("kit_id"), "node": node, "redeploy": False})
            CFG.write_text(json.dumps(cfg))
            prev_h.pop(asm, None)
            base.pop(asm, None)
            note(f"PACKED {asm} into {kit} at {node}, tick {ptick}, because {'; '.join(danger)}. Redeploy disarmed until Claude says go.")
        # --- REDEPLOY: only the configured kit, only after Claude's go (cfg.redeploy) ---
        node = cfg.get("node", "leo_return")
        if cfg.get("redeploy") and cfg.get("kit_id") and ctick is not None:
            recent = [i for i in imps if i.get("node_id") == node and i.get("tick", 0) > ctick - 30]
            if debris.get(node, 1.0) < 0.05 and not recent:
                safe_since = safe_since if safe_since is not None else ctick
            else:
                safe_since = None
            if safe_since is not None and ctick - safe_since >= 10:
                ok, datas, created = gate.send("4-004", [
                    {"kind": "deploy_kit", "kit_id": cfg["kit_id"], "label": cfg.get("label", "uzay_pilot_1")}],
                    f"{node} debris {debris.get(node):.4f} t < 0.05 for {ctick - safe_since} ticks, no impact in 30")
                asm = next((c for c in created if c and str(c).startswith("asm-")), None)
                if not ok or not asm:
                    if datas:
                        stop(f"deploy of {cfg['kit_id']} not ok: {datas}")
                    safe_since = None
                    time.sleep(2)
                    continue
                ok2, datas2, _ = gate.send("4-004", [
                    {"kind": "bind_site_autonomy", "assembly_id": asm, "program_id": cfg.get("program_id", "edge-39533")},
                    {"kind": "set_policy", "assembly_id": asm, "enabled": True, "duty_cycle": 1.0, "priority": 1}],
                    f"bind and switch on {asm}", fast=True)
                cfg.update({"kit_id": None, "redeploy": False})
                CFG.write_text(json.dumps(cfg))
                if not ok2:
                    stop(f"bind/switch-on of {asm} not ok: {datas2}")
                    continue
                note(f"REDEPLOYED {asm} at {node}; bound {cfg.get('program_id')}, policy on duty 1.0.")
                safe_since = None
        time.sleep(0.5)
    (RUN / "guard.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
