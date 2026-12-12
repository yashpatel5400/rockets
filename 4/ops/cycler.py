"""Ops cycler: run stations in a debris field by cycling them (Claude tick 4260: 4-009, 4-010).

Packing and redeploying a kit appears to restore health. In a debris field the cycler keeps a station
earning and resets its wear:
  deploy_kit -> (next receipt) bind_site_autonomy + set_policy on, duty 1.0
  watch health every tick; when health <= 0.92 or falls > 0.5% in one tick:
  set_policy off + repack_assembly (one batch) -> next tick deploy_kit again.
4-009: one station (kit-41786 at leo_freeflyer). 4-010 (conditional): the other four, staggered, only if
4-009 showed health back at 1.00 after redeploy and $0 on the receipts, and "APPROVED 4-010" exists.
Stops and packs everything if a repack is refused or 3 new impacts hit the node within 100 ticks.
The guard leaves cycler-owned stations alone (run/cycler.json). Stop: touch 4/run/cycler.stop.
"""
import json
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(__file__))
import gate  # noqa: E402
from common import FOLDER, RUN, append, db, git_push, utc  # noqa: E402

CFG = RUN / "cycler.json"
STOP = RUN / "cycler.stop"
NODE = "leo_freeflyer"
PROGRAM = "edge-40594"
LIMIT, DROP = 0.92, 0.005
REST = ["kit-41787", "kit-41788", "kit-41789", "kit-41790"]
STAGGER = 15      # ticks between the 4-010 stations


def load():
    if CFG.exists():
        return json.loads(CFG.read_text())
    return {"units": [{"kit": "kit-41786", "asm": None, "state": "packed", "aid": "4-009", "label": "uzay_pod_2"}],
            "report": {}, "impacts": [], "expanded": False}


def save(c):
    CFG.write_text(json.dumps(c, indent=1))


def pulse(con):
    r = con.execute("SELECT tick, raw FROM packets WHERE type='telemetry_pulse' ORDER BY seq DESC LIMIT 1").fetchone()
    if not r:
        return None, {}, 0
    d = json.loads(r[1])["data"]
    rev = d.get("beamed_power_revenue_usd", 0) + d.get("orbital_compute_revenue_usd", 0)
    return r[0], {a["assembly_id"]: a for a in d.get("assemblies", [])}, rev


def note(text, push=True):
    append(FOLDER / "status.md", f"\n### {utc()}\nStatus: CYCLER\n- {text}\n")
    print(utc(), text, flush=True)
    if push:
        git_push([FOLDER / "status.md"], "4: cycler")


def cost(datas):
    return [d.get("summary") for d in datas if "$" in str(d.get("summary"))]


def main():
    (RUN / "cycler.pid").write_text(str(os.getpid()))
    STOP.unlink(missing_ok=True)
    con = db()
    c = load()
    save(c)
    prev_h = {}
    last_cat, seen = 0, None
    while not STOP.exists():
        tick, asms, rev = pulse(con)
        if tick is None:
            time.sleep(1)
            continue
        # impacts at the node (public catalog, every 10 s)
        if time.time() - last_cat > 10:
            try:
                cat = requests.get("https://space-race.durableintel.com/v1/catalog", timeout=10).json()
                imps = [i for i in cat.get("recent_impacts", []) if i.get("node_id") == NODE]
                ids = {i["id"] for i in imps}
                if seen is not None:
                    for i in imps:
                        if i["id"] not in seen:
                            c["impacts"].append(i.get("tick", tick))
                seen = (seen or set()) | ids
                last_cat = time.time()
            except Exception as e:
                print(utc(), "catalog", repr(e)[:120], flush=True)
        c["impacts"] = [t for t in c["impacts"] if t > tick - 100]
        if len(c["impacts"]) >= 3:
            on = [u for u in c["units"] if u["state"] == "on" and u.get("asm")]
            if on:
                acts = []
                for u in on:
                    acts += [{"kind": "set_policy", "assembly_id": u["asm"], "enabled": False, "duty_cycle": 0.0},
                             {"kind": "repack_assembly", "assembly_id": u["asm"]}]
                gate.send(on[0]["aid"], acts, f"3 new impacts at {NODE} within 100 ticks: pack all, stop", fast=True)
            note(f"CYCLER STOPPED: 3 new impacts at {NODE} within 100 ticks ({c['impacts']}); packed {[u['asm'] for u in on]}")
            STOP.touch()
            break
        for u in c["units"]:
            if u.get("not_before", 0) > tick:
                continue
            aid = u["aid"]
            if u["state"] == "packed":
                ok, datas, created = gate.send(aid, [{"kind": "deploy_kit", "kit_id": u["kit"], "label": u["label"]}],
                                               f"cycle: deploy {u['kit']} at {NODE}", fast=True)
                a = next((x for x in created if x and str(x).startswith("asm-")), None)
                if a:   # register with the guard BEFORE binding, so the guard never packs it (race at tick 4325)
                    u.update({"asm": a, "kit": None, "state": "deploying"})
                    save(c)
                if not (ok and a):
                    if datas:
                        note(f"CYCLER STOPPED: deploy of {u['kit']} not ok: {[d.get('summary') for d in datas]}")
                        STOP.touch()
                    break
                ok2, datas2, _ = gate.send(aid, [{"kind": "bind_site_autonomy", "assembly_id": a, "program_id": PROGRAM},
                                                 {"kind": "set_policy", "assembly_id": a, "enabled": True, "duty_cycle": 1.0, "priority": 1}],
                                           f"cycle: bind {PROGRAM} + on, duty 1.0, {a}", fast=True)
                time.sleep(3)
                _, asms, rev = pulse(con)
                h = asms.get(a, {}).get("health")
                u.update({"asm": a, "kit": None, "state": "on", "on_tick": tick, "rev0": rev, "h_deploy": h,
                          "deploys": u.get("deploys", 0) + 1})
                prev_h.pop(a, None)
                r = c["report"].setdefault(aid, [])
                r.append({"event": "deploy", "tick": tick, "asm": a, "health_after_deploy": h,
                          "receipt_costs": cost(datas + datas2), "bind_on_ok": ok2})
                save(c)
                note(f"{aid} DEPLOYED {a} at {NODE}, health after deploy {h}, bind+on ok={ok2}, "
                     f"receipt cost lines: {cost(datas + datas2) or 'none ($0)'}")
                if not ok2:
                    note("CYCLER STOPPED: bind/switch-on not ok")
                    STOP.touch()
                break
            if u["state"] == "on":
                a = asms.get(u["asm"])
                if not a:
                    continue
                h = a.get("health", 1.0)
                drop = prev_h.get(u["asm"], h) - h
                prev_h[u["asm"]] = h
                if h > LIMIT and drop <= DROP:
                    continue
                ticks_on = max(1, tick - u["on_tick"])
                ok, datas, created = gate.send(aid, [{"kind": "set_policy", "assembly_id": u["asm"], "enabled": False, "duty_cycle": 0.0},
                                                     {"kind": "repack_assembly", "assembly_id": u["asm"]}],
                                               f"cycle: {u['asm']} health {h:.3f} (limit {LIMIT}, drop {drop:.4f}): pack", fast=True)
                k = next((x for x in created if x and str(x).startswith("kit-")), None)
                rec = {"event": "pack", "tick": tick, "asm": u["asm"], "health_before_pack": h, "ticks_on": ticks_on,
                       "fleet_rev_per_tick_while_on": round((rev - u["rev0"]) / ticks_on, 1),
                       "bus_temp_k": a.get("bus_temp_k"), "receipt_costs": cost(datas), "ok": ok}
                c["report"].setdefault(aid, []).append(rec)
                if not (ok and k):
                    save(c)
                    note(f"CYCLER STOPPED: repack of {u['asm']} refused/not ok: {[d.get('summary') for d in datas]}. "
                         f"Other kits stay packed.")
                    STOP.touch()
                    break
                u.update({"kit": k, "asm": None, "state": "packed", "not_before": tick + 1})
                save(c)
                note(f"{aid} PACKED {rec['asm']} -> {k}: health before pack {h:.3f}, on {ticks_on} ticks, "
                     f"fleet revenue {rec['fleet_rev_per_tick_while_on']}/tick while on, bus {a.get('bus_temp_k')} K, "
                     f"receipt cost lines: {rec['receipt_costs'] or 'none ($0)'}. Redeploy next tick.")
                break
        # second deploy of 4-009 decides whether health is restored
        r = [e for e in c["report"].get("4-009", []) if e["event"] == "deploy"]
        if len(r) >= 2 and not c.get("verdict"):
            restored = (r[-1]["health_after_deploy"] or 0) >= 0.995 and not r[-1]["receipt_costs"]
            c["verdict"] = "restored" if restored else "not_restored"
            save(c)
            note(f"4-009 RESULT: health after redeploy {r[-1]['health_after_deploy']} "
                 f"(before pack {[e.get('health_before_pack') for e in c['report']['4-009'] if e['event'] == 'pack'][-1:]}); "
                 f"receipt costs {r[-1]['receipt_costs'] or '$0'} -> {'RESTORED: 4-010 may start' if restored else 'NOT restored: other four stay packed'}")
        if c.get("verdict") == "restored" and not c["expanded"] and gate.fast_approval("4-010") == "approved":
            for i, kit in enumerate(REST):
                c["units"].append({"kit": kit, "asm": None, "state": "packed", "aid": "4-010",
                                   "label": f"uzay_pod_{3 + i}", "not_before": tick + STAGGER * (i + 1)})
            c["expanded"] = True
            save(c)
            note(f"4-010 STARTED: cycling the other four kits {REST}, staggered every {STAGGER} ticks")
        time.sleep(1)
    (RUN / "cycler.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
