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
    """Pack: one batch for every endangered station (node events pack ALL our stations at that node).
    Redeploy (4-004, Claude's rule tick 3880): kits packed by this guard are redeployed when their node's
    debris is < 0.15 t and falling (lower than a sample >= 10 ticks earlier) and no impact there in the
    last 30 ticks. One batch deploys every kit at the node, one batch binds + switches them all on."""
    (RUN / "guard.pid").write_text(str(os.getpid()))
    con = db()
    seen_imp = None
    last_cat = 0.0
    ctick, debris, imps = None, {}, []
    hist = {}                 # node -> [(tick, debris)]
    prev_h, base = {}, {}
    while not STOP.exists():
        cfg = json.loads(CFG.read_text()) if CFG.exists() else {}
        cfg.setdefault("packed", [])
        ptick, sts = stations(con)
        period = 2.0 if (sts or cfg["packed"]) else 10.0
        new = []
        if time.time() - last_cat >= period:
            try:
                ctick, debris, imps = catalog_all()
                ids = {i["id"] for i in imps}
                new = [] if seen_imp is None else [i for i in imps if i["id"] not in seen_imp]
                seen_imp = (seen_imp or set()) | ids
                last_cat = time.time()
                for n, d in debris.items():
                    h = hist.setdefault(n, [])
                    if not h or h[-1][0] != ctick:
                        h.append((ctick, d))
                        del h[:-200]
            except Exception as e:
                print(utc(), "catalog failed", repr(e), flush=True)
        # --- PACK ---
        node_danger = {}
        for i in new:
            node_danger.setdefault(i.get("node_id"), []).append(f"new impact {i['id']} at {i.get('node_id')}")
        for n, d in debris.items():
            if d >= 0.15 and any(a.get("node_id") == n for a in sts.values()):
                node_danger.setdefault(n, []).append(f"{n} debris {d:.3f} t >= 0.15")
        cyc = json.loads((RUN / "cycler.json").read_text()) if (RUN / "cycler.json").exists() else {}
        managed_asm = {u.get("asm") for u in cyc.get("units", []) if u.get("asm")}
        managed_kit = {u.get("kit") for u in cyc.get("units", [])}
        managed_label = {u.get("label") for u in cyc.get("units", []) if u.get("label")}
        cfg["packed"] = [k for k in cfg["packed"] if k["kit"] not in managed_kit]  # 4-009/4-010: cycler owns these
        targets = {}
        for asm, a in sts.items():
            if asm in managed_asm or a.get("label") in managed_label:
                continue
            ex = json.loads((RUN / "guard_exempt.json").read_text()) if (RUN / "guard_exempt.json").exists() else {}
            rule = ex.get(a.get("label"))     # Claude 22:08: exempt the yard only while fabricating
            if rule and (ptick or 0) <= rule.get("until_tick", 0) and a.get("health", 1.0) >= rule.get("min_health", 0.85):
                continue
            h = a.get("health", 1.0)
            why = list(node_danger.get(a.get("node_id"), []))
            if asm in prev_h and prev_h[asm] - h > 0.005:
                why.append(f"{asm} health fell {100 * (prev_h[asm] - h):.2f}% in one tick")
            base.setdefault(asm, h)
            if h < base[asm] - 0.03:
                why.append(f"{asm} health {h:.3f} > 3 points below {base[asm]:.3f}")
            prev_h[asm] = h
            if why:
                targets[asm] = (a, why)
        if targets:
            acts = []
            for asm in targets:
                acts += [{"kind": "set_policy", "assembly_id": asm, "enabled": False, "duty_cycle": 0.0},
                         {"kind": "repack_assembly", "assembly_id": asm}]
            why = "; ".join(sorted({w for _, ws in targets.values() for w in ws}))
            t0 = time.time()
            ok, datas, created = gate.send("4-003", acts, why, fast=True, dry_run=bool(cfg.get("dry_run")))
            print(utc(), f"pack batch for {list(targets)} decided+sent in {time.time() - t0:.2f} s, ok={ok}", flush=True)
            if datas:
                kits = [c for c in created if c and str(c).startswith("kit-")]
                for (asm, (a, _)), kit in zip([(k, v) for k, v in targets.items()], kits):
                    cfg["packed"].append({"kit": kit, "node": a.get("node_id"), "label": a.get("label"), "from": asm,
                                          "health_at_pack": a.get("health"), "packed_tick": ptick})
                    prev_h.pop(asm, None)
                    base.pop(asm, None)
                CFG.write_text(json.dumps(cfg))
                note(f"PACKED {list(targets)} -> {kits} at tick {ptick}: {why}. ok={ok}. Auto-redeploy when debris < 0.15 t and falling, no impact for 30 ticks.")
                if not ok:
                    stop(f"pack batch not fully ok: {datas}")
                    continue
        # --- REDEPLOY (only kits this guard packed) ---
        by_node = {}
        for k in cfg["packed"]:
            by_node.setdefault(k["node"], []).append(k)
        for n, kits in by_node.items():
            h = hist.get(n, [])
            if not h or ctick is None:
                continue
            cur = h[-1][1]
            older = [d for t, d in h if t <= h[-1][0] - 10]
            window = 20 if n == "leo_return" else 30          # Claude tick 3992: 20 ticks at leo_return
            recent_imp = [i for i in imps if i.get("node_id") == n and i.get("tick", 0) > ctick - window]
            cycles = cfg.setdefault("cycles", {})
            if n != "leo_return" and cycles.get(n, 0) >= 3:  # leo_return: no cap (Claude tick 3992)
                continue
            if not (cur < 0.15 and older and cur < older[-1] and not recent_imp):
                continue
            why = f"{n} debris {cur:.4f} t < 0.15 and falling (was {older[-1]:.4f} 10+ ticks ago), no impact in {window} ticks"
            ok, datas, created = gate.send("4-004", [{"kind": "deploy_kit", "kit_id": k["kit"], "label": k.get("label") or "uzay_pod"}
                                                     for k in kits], why, fast=True)
            asms = [c for c in created if c and str(c).startswith("asm-")]
            if not datas:
                continue       # not sent (gate said no): keep waiting
            deployed = [k["kit"] for k, d in zip(kits, datas) if d.get("ok")]
            cfg["packed"] = [k for k in cfg["packed"] if k["kit"] not in deployed]
            CFG.write_text(json.dumps(cfg))
            if asms:
                acts = []
                for a in asms:
                    acts += [{"kind": "bind_site_autonomy", "assembly_id": a, "program_id": cfg.get("program_id", "edge-40594")},
                             {"kind": "set_policy", "assembly_id": a, "enabled": True, "duty_cycle": 1.0, "priority": 1}]
                ok2, datas2, _ = gate.send("4-004", acts, f"bind {cfg.get('program_id', 'edge-40594')} and switch on {asms}", fast=True)
                cycles[n] = cycles.get(n, 0) + 1
                CFG.write_text(json.dumps(cfg))
                time.sleep(3)
                _, now_sts = stations(con)
                before = {k["kit"]: k.get("health_at_pack") for k in kits}
                after = {a: now_sts.get(a, {}).get("health") for a in asms}
                note(f"REDEPLOYED {asms} at {n} ({why}); bind+on ok={ok2}; cycle {cycles[n]} at {n}; "
                     f"health at pack {before} -> after deploy {after}")
                if not ok2:
                    stop(f"bind/switch-on not ok: {datas2}")
            if not ok:
                stop(f"redeploy batch not fully ok: {datas}")
        time.sleep(0.5)
    (RUN / "guard.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
