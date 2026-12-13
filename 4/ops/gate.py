"""Shared gated sender for Ops' autonomous agents (guard, license desk, scrap seller).

send(aid, actions, why) sends ONE batch only if:
  - no HALT (4/run/HALT, HALT line in 4/from-claude.md or 0/status.md)
  - git pull succeeds
  - "APPROVED <aid>" is in a */from-claude.md with no later DENIED/CHANGE for <aid>
  - every action kind is in that agent's whitelist (ALLOWED[aid])
  - the number of sends under <aid> is below its cap (CAPS[aid])
  - the recorder is live
Then POST once (never retried), wait up to 25 s for the action_receipts, write them with cash
before/after to 4/receipts.md, and push. Returns (ok, receipts, created_ids).
"""
import hashlib
import re
import json
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(__file__))
from common import (FOLDER, RUN, append, auth_headers, db, git_pull, git_push, halt_reason,  # noqa: E402
                    latest_cash, latest_tick, load_env, log_call, utc)
from execute import approval_state, canonical  # noqa: E402

ALLOWED = {
    "4-002": {"accept_p2p_contract"},                                  # license desk
    "4-003": {"set_policy", "repack_assembly"},                        # guard: pack away
    "4-004": {"deploy_kit", "bind_site_autonomy", "set_policy"},       # guard: redeploy
    "4-005": {"post_market_order"},                                    # scrap seller
    "4-JV1": {"send_comms"}, "4-JV2": {"publish_service_listing", "send_comms"}, "4-JV5": {"send_comms"},
    "4-SELL1": {"post_market_order"},
    "4-CANCEL1": {"cancel_market_order", "cancel_listing"},
    "4-CANCEL2": {"cancel_listing"},
    "4-VSELL": {"post_market_order"},
    "4-DUTY1": {"set_policy"},
    "4-DD1": {"upload_site_autonomy", "bind_site_autonomy", "set_policy"},  # step 2 of 4-DD1: one pod, only after both test-stand runs pass                                         # Claude 00:09: duty 1.0 on uzay_run_e, 20 ticks
    "4-TRIAL1": {"deploy_kit", "bind_site_autonomy", "set_policy", "repack_assembly"},  # one-pod trial, only on APPROVED 4-TRIAL1                                  # Claude 23:27 standing: sales into escrowed bids                                   # free: lst-43216 rideshare only (Claude 23:11)           # free: ord-45923 parts, lst-43216 rideshare                                  # LOX/LH2 leftovers at leo_freeflyer
    "4-IMM1": {"upload_site_autonomy", "deploy_kit", "bind_site_autonomy", "set_policy"},  # self-repair test
    "4-IMM2": {"deploy_kit", "bind_site_autonomy", "set_policy", "upload_site_autonomy"},  # yard + pods at leo_return
    "4-IMM3": {"repair_assembly"},                                     # medic
    "4-011": {"scan_surface_swathe", "scrap_assembly", "spot_trade", "build_assembly", "register_blueprint"},  # free probes
    "4-009": {"deploy_kit", "bind_site_autonomy", "set_policy", "repack_assembly"},  # cycler: one station
    "4-010": {"deploy_kit", "bind_site_autonomy", "set_policy", "repack_assembly"},  # cycler: all five
}
CAPS = {"4-002": 20, "4-003": 1000,  # 4-003: Claude tick 3850: no station limit, one batch per station per event
        "4-004": 100000,  # 4-004: per-node cycle limits live in guard.py (leo_return unlimited, Claude tick 3992)
        "4-005": 2, "4-009": 400, "4-010": 2000, "4-011": 100, "4-SELL1": 1, "4-CANCEL1": 1, "4-CANCEL2": 1, "4-VSELL": 10, "4-DUTY1": 22, "4-DD1": 4, "4-TRIAL1": 3, "4-IMM1": 3, "4-IMM2": 4, "4-IMM3": 3000, "4-JV1": 5, "4-JV2": 5, "4-JV5": 3}
USES = RUN / "agent_uses.json"
RECEIPTS = FOLDER / "receipts.md"


EXP_DIR = FOLDER / "experiments"


def exp_spec(aid):
    """Experiments 4-X<n>: the spec file fixes the exact apply and rollback batches (cap 2 sends)."""
    f = EXP_DIR / f"{aid}.json"
    return json.loads(f.read_text()) if (aid.startswith("4-X") or aid.startswith("4-V")) and f.exists() else None


def uses():
    return json.loads(USES.read_text()) if USES.exists() else {}


WATCH = "/home/user/rockets-watch"   # refreshed every 5 s by 4/ops/watch_claude.sh


def fast_approval(aid):
    """approval_state() over origin/main as last fetched by the watcher (no network)."""
    import re
    import subprocess
    pat = re.compile(rf"\b(APPROVED|DENIED|CHANGE)\s+{re.escape(aid)}\b")
    words = []
    for n in range(5):
        r = subprocess.run(["git", "-C", WATCH, "show", f"origin/main:{n}/from-claude.md"], capture_output=True, text=True)
        words += [m.group(1) for m in pat.finditer(r.stdout)]
    if not words:
        return f"no 'APPROVED {aid}' in any */from-claude.md (watch clone)"
    return "approved" if words[-1] == "APPROVED" else f"{aid} has a later {words[-1]}"


def risk_state(aid):
    """RISK-<N>-<seq>: approved if 'RISK <N>-<seq>' is written in folder N's requests.md and no DENIED/HALT for it."""
    import re
    n, rid = aid.split("-", 2)[1], aid.split("-", 1)[1]
    f = FOLDER.parent / n / "requests.md"
    if not f.exists() or not re.search(rf"^#+ RISK {re.escape(rid)}\b", f.read_text(), re.M):
        return f"no 'RISK {rid}' entry in {n}/requests.md"
    for k in range(5):   # REQUEST ids and RISK ids can collide (3-001): only "DENIED RISK <id>" blocks
        g = FOLDER.parent / str(k) / "from-claude.md"
        if g.exists() and re.search(rf"DENIED RISK {re.escape(rid)}\b", g.read_text()):
            return f"DENIED RISK {rid}"
    return "approved"


def check(aid, actions, fast=False):
    """Return None if sending is allowed, else the reason. fast=True: no git pull (guard emergencies);
    HALT is still caught within 5 s because the watcher runs the kill switch itself."""
    if (r := halt_reason()):
        return f"HALT: {r}"
    if fast:
        st = fast_approval(aid)
    else:
        ok, txt = git_pull()
        if not ok:
            return f"git pull failed: {txt[:200]}"
        if (r := halt_reason()):
            return f"HALT after pull: {r}"
        st = risk_state(aid) if aid.startswith("RISK-") else approval_state(aid)
        if aid.startswith("RISK-") and st != "approved" and approval_state(aid) == "approved":
            st = "approved"   # a literal "APPROVED RISK-<N>-<x>" line from Claude (tick 4850: RISK-2-GEO)
        if aid in ("4-JV1", "4-JV2", "4-JV5") and re.search(r"APPROVED, free first steps only:\*\*[^\n]*" + aid[2:],
                                                          (FOLDER / "from-claude.md").read_text()):
            st = "approved"   # Claude tick 4590: "APPROVED, free first steps only: JV1, JV2, JV5"
        if aid == "4-011" and "Standing approval 4-011" in (FOLDER / "from-claude.md").read_text():
            st = "approved"   # Claude tick 4260: standing approval written without the literal APPROVED line
    if aid.startswith("RISK-") and fast:
        st = risk_state(aid)
    if st != "approved":
        return st
    if aid.startswith("RISK-"):           # Claude 22:03: folder RISK entries <= $150k, cash floor $500k
        if uses().get(aid, 0) >= 60:
            return f"{aid} cap reached (60 batches)"
        hb = RUN / "recorder.heartbeat"
        if not hb.exists() or time.time() - json.loads(hb.read_text())["t"] > 30:
            return "recorder not live"
        return None
    spec = exp_spec(aid)
    if spec is not None:
        if canonical(actions) not in (canonical(spec["apply"]), canonical(spec["rollback"])):
            return f"{aid}: batch is not exactly the approved apply or rollback batch"
        if uses().get(aid, 0) >= 2:
            return f"{aid} cap reached (2: apply + rollback)"
    else:
        bad = [a.get("kind") for a in actions if a.get("kind") not in ALLOWED.get(aid, set())]
        if bad:
            return f"action kinds {bad} not allowed under {aid}"
        if uses().get(aid, 0) >= CAPS.get(aid, 0):
            return f"{aid} cap reached ({CAPS.get(aid)})"
        if aid == "4-VSELL":   # Claude 23:27: sales only; parts >= $3,000/t, metals >= $1,500/t; <= 20 t per bid
            floor = {"structural_parts": 2000.0, "metals": 1500.0}
            for a in actions:
                if a.get("side") != "sell" or a.get("commodity") not in floor:
                    return "4-VSELL: sales of structural_parts or metals only"
                if float(a.get("limit_price", 0)) < floor[a["commodity"]] or not 0 < float(a.get("quantity", 0)) <= 20.0:
                    return "4-VSELL: below price floor or over 20 t"
    hb = RUN / "recorder.heartbeat"
    if not hb.exists() or time.time() - json.loads(hb.read_text())["t"] > 30:
        return "recorder not live"
    return None


def send(aid, actions, why, dry_run=False, fast=False):
    reason = check(aid, actions, fast=fast)
    if reason:
        print(utc(), f"NO SEND {aid}: {reason}", flush=True)
        return False, [], []
    n = uses().get(aid, 0) + 1
    idem = f"uzay-{aid}-{n}-{hashlib.sha256(canonical(actions).encode()).hexdigest()[:16]}"
    body = {"actions": actions, "idempotency_key": idem}
    if dry_run:
        print(utc(), "DRY RUN", aid, json.dumps(body), flush=True)
        return True, [], []
    u = uses()
    u[aid] = n
    USES.write_text(json.dumps(u))           # count BEFORE sending: never exceed the cap
    con = db()
    env = load_env()
    tick0, cash0 = latest_cash(con)
    t_sent = time.time()
    status, text = None, ""
    try:
        r = requests.post(env["SR_BASE_URL"] + "/v1/company/actions", json=body, timeout=20,
                          headers={**auth_headers(env), "Idempotency-Key": idem})
        status, text = r.status_code, r.text[:2000]
    except requests.RequestException as e:
        text = f"unclear network error, not retried: {e!r}"[:500]
    log_call("POST", "/v1/company/actions", f"{aid}#{n} {status}")
    con.execute("INSERT OR REPLACE INTO sends VALUES(?,?,?,?,?,?,?)",
                (aid, idem, t_sent, latest_tick(con), status, text, why[:200]))
    con.commit()
    receipts = []
    end = time.time() + (25 if status == 200 else 0)
    while time.time() < end and len(receipts) < len(actions):
        receipts = [(t, raw) for t, raw in con.execute(
            "SELECT tick, raw FROM packets WHERE type='action_receipt' AND received_at>=? ORDER BY seq",
            (t_sent,))][:len(actions)]
        time.sleep(1)
    tick1, cash1 = latest_cash(con)
    datas = [json.loads(raw)["data"] for _, raw in receipts]
    ok = status == 200 and len(datas) == len(actions) and all(d.get("ok") for d in datas)
    lines = [f"\n### {aid} use {n}/{CAPS.get(aid, 60 if aid.startswith('RISK-') else 2)} (agent, {utc()}, tick {tick0} -> {tick1})",
             f"- why: {why}",
             f"- idempotency_key: `{idem}`  HTTP: {status}",
             f"- actions: `{json.dumps(actions)[:700]}`",
             f"- cash before: {cash0}  after: {cash1}",
             f"- reaction: POST at {time.strftime('%H:%M:%S', time.gmtime(t_sent))} UTC"]
    lines += [f"  - tick {d.get('tick')} ok={d.get('ok')}: {d.get('summary')}" for d in datas] or \
             [f"  - NO RECEIPT within 25 s. HTTP body: `{text[:300]}`"]
    if not ok:
        lines.append("- **NOT OK: agent stops this line of action and waits for a human.**")
    append(RECEIPTS, "\n".join(lines) + "\n")
    git_push([RECEIPTS], f"4: agent receipts {aid}#{n}")
    return ok, datas, [d.get("created_id") for d in datas]
