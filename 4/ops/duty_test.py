"""4-DUTY1 (Claude 00:09): on uzay_run_e only, re-send set_policy duty 1.0 every tick for 20 ticks while edge-40594 stays bound.
Stop at once (stop re-sending; the program keeps its own duty) if bus > 330 K, any fault, or health drops 0.02.
Per tick: gate.check (HALT, approval, cap, recorder), one POST with a deterministic idempotency key, log.
Results: 4/duty-test.md (+ receipts.md summary)."""
import hashlib, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import requests
import gate
from common import FOLDER, append, auth_headers, db, git_push, load_env, log_call, utc

AID, LABEL, N = "4-DUTY1", "uzay_run_e", 20
OUT = FOLDER / "duty-test.md"
con = db(); env = load_env()

def pulse():
    t, r = con.execute("select tick,raw from packets where type='telemetry_pulse' order by seq desc limit 1").fetchone()
    return t, json.loads(r)["data"]

def rev(d): return d["beamed_power_revenue_usd"] + d["orbital_compute_revenue_usd"]

def snap_duty():
    r = con.execute("select tick,raw from snapshots order by tick desc limit 1").fetchone()
    if not r: return None, None
    for a in json.loads(r[1])["assemblies"].values():
        if a.get("label") == LABEL: return r[0], (a.get("policy") or {}).get("duty_cycle")
    return r[0], None

t0, d0 = pulse()
pod = [a for a in d0["assemblies"] if a["label"] == LABEL]
if not pod: sys.exit("uzay_run_e not deployed")
asm, h0 = pod[0]["assembly_id"], pod[0]["health"]
# baseline: fleet $/tick over the previous 20 ticks
rows = con.execute("select tick,raw from packets where type='telemetry_pulse' and tick<=? order by seq desc limit 21", (t0,)).fetchall()
base = (rev(json.loads(rows[0][1])["data"]) - rev(json.loads(rows[-1][1])["data"])) / max(1, rows[0][0] - rows[-1][0])
append(OUT, f"\n## 4-DUTY1 start {utc()} tick {t0}: {LABEL} {asm}, health {h0}, bus {pod[0]['bus_temp_k']} K; baseline fleet ${base:,.0f}/tick (prev 20 ticks)\n"
            "| tick | sent | bus K | health | fault | snapshot duty (tick) | fleet $ this tick |\n|---|---|---|---|---|---|---|\n")
last_t, last_rev, sent, stop, revs = t0, rev(d0), 0, None, []
while sent < N and not stop:
    while True:
        t, d = pulse()
        if t > last_t: break
        time.sleep(0.3)
    p = [a for a in d["assemblies"] if a["label"] == LABEL]
    if not p: stop = "pod not deployed (guard packed it?)"; break
    p = p[0]
    dr = (rev(d) - last_rev) / (t - last_t); revs.append(dr)
    last_t, last_rev = t, rev(d)
    if p["bus_temp_k"] > 330: stop = f"bus {p['bus_temp_k']} K > 330"
    elif p.get("has_fault"): stop = "fault"
    elif h0 - p["health"] >= 0.02: stop = f"health {p['health']} dropped >= 0.02 from {h0}"
    st, du = snap_duty()
    did = "-"
    if not stop:
        reason = gate.check(AID, [{"kind": "set_policy"}], fast=True)
        if reason: stop = f"gate: {reason}"
        else:
            acts = [{"kind": "set_policy", "assembly_id": asm, "enabled": True, "duty_cycle": 1.0, "priority": 1}]
            n = gate.uses().get(AID, 0) + 1
            u = gate.uses(); u[AID] = n; gate.USES.write_text(json.dumps(u))
            idem = f"uzay-{AID}-{n}-{hashlib.sha256((gate.canonical(acts) + str(t)).encode()).hexdigest()[:16]}"
            try:
                r = requests.post(env["SR_BASE_URL"] + "/v1/company/actions", json={"actions": acts, "idempotency_key": idem},
                                  timeout=10, headers={**auth_headers(env), "Idempotency-Key": idem})
                did = str(r.status_code)
            except requests.RequestException as e:
                did = "neterr"; stop = f"unclear network error, not retried: {e!r}"[:200]
            log_call("POST", "/v1/company/actions", f"{AID}#{n} {did}")
            sent += 1
    append(OUT, f"| {t} | {did} | {p['bus_temp_k']} | {p['health']} | {p.get('has_fault')} | {du} ({st}) | ${dr:,.0f} |\n")
avg = sum(revs[-10:]) / max(1, len(revs[-10:]))
summary = (f"\n**Result {utc()}:** sent {sent}/{N}. Stop: {stop or 'none (completed)'}. Fleet ${base:,.0f}/tick before vs ${avg:,.0f}/tick over the last "
           f"{len(revs[-10:])} ticks. Program left to its own duty from here (no more set_policy).\n")
append(OUT, summary)
append(FOLDER / "receipts.md", f"\n### 4-DUTY1 ({utc()}): {sent} set_policy sends on {asm}; details in duty-test.md.{summary}")
print(git_push([OUT, FOLDER / "receipts.md"], "4: 4-DUTY1 result"))
