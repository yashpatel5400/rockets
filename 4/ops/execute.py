"""uzay executor: the ONLY path that sends game commands. One batch per call.

    python3 4/ops/execute.py --approval 2-003 --batch path/to/batch.json [--dry-run]

Hard gate, checked in this order; any failure means NO SEND:
  1. no HALT (4/run/HALT, a HALT line in 4/from-claude.md or 0/status.md)
  2. git pull --rebase succeeds (we act on the newest approvals)
  3. "APPROVED <id>" appears in some */from-claude.md, and no later
     "DENIED <id>" / "CHANGE <id>" for the same id
  4. this approval id has not already been used for a send (one approval, one send)
  5. the recorder is live (heartbeat < 30 s old), so cash and receipts are captured
Then: POST /v1/company/actions once, with a deterministic idempotency_key.
No retries. HTTP 200 = queued; we wait for the action_receipt on the stream.
Receipts + cash before/after go to 4/receipts.md, then commit and push.
There is no loop here: one invocation = at most one POST.
"""
import argparse
import fcntl
import hashlib
import json
import os
import re
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(__file__))
from common import (FOLDER, REPO, RUN, append, auth_headers, db, git_pull,  # noqa: E402
                    git_push, halt_reason, log_call, latest_cash, latest_tick, load_env, utc)

RECEIPTS = FOLDER / "receipts.md"
USED = RUN / "used_approvals.json"
LOCK = RUN / "executor.lock"
PID = RUN / "executor.pid"


def die(msg):
    print(f"NO SEND: {msg}", file=sys.stderr)
    sys.exit(2)


def approval_state(aid):
    """Return 'approved', or a reason it is not."""
    pat = re.compile(rf"\b(APPROVED|DENIED|CHANGE)\s+{re.escape(aid)}\b")
    events = []
    for f in sorted(REPO.glob("*/from-claude.md")):
        for m in pat.finditer(f.read_text()):
            events.append((f, m.start(), m.group(1)))
    if not events:
        return f"no 'APPROVED {aid}' in any */from-claude.md"
    # last word for this id inside each file wins; any DENIED/CHANGE anywhere after approval blocks
    words = [w for _, _, w in sorted(events, key=lambda e: (str(e[0]), e[1]))]
    if "APPROVED" not in words:
        return f"{aid} is {words[-1]}, not approved"
    if words[-1] != "APPROVED":
        return f"{aid} has a later {words[-1]}"
    return "approved"


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--approval", required=True, help="approval id, e.g. 2-003")
    ap.add_argument("--batch", required=True, help="JSON file: the exact batch in the approved request")
    ap.add_argument("--dry-run", action="store_true", help="run every gate, print the body, do not POST")
    ap.add_argument("--receipt-wait", type=int, default=180, help="seconds to wait for action_receipt")
    a = ap.parse_args()
    aid = a.approval.strip()
    if not re.fullmatch(r"\d+-\d{3,}", aid):
        die(f"bad approval id {aid!r}")

    lockf = open(LOCK, "w")
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        die("another executor is running")
    PID.write_text(str(os.getpid()))
    try:
        run(a, aid)
    finally:
        PID.unlink(missing_ok=True)


def run(a, aid):
    if (r := halt_reason()):
        die(f"HALT: {r}")
    ok, txt = git_pull()
    if not ok:
        die(f"git pull failed, refusing to act on stale approvals: {txt[:300]}")
    if (r := halt_reason()):
        die(f"HALT after pull: {r}")
    st = approval_state(aid)
    if st != "approved":
        die(st)
    used = json.loads(USED.read_text()) if USED.exists() else {}
    if aid in used:
        die(f"approval {aid} already used at {used[aid]}")

    batch = json.loads(open(a.batch).read())
    actions = batch["actions"] if isinstance(batch, dict) and "actions" in batch else batch
    if not isinstance(actions, list) or not actions:
        die("batch must be a non-empty list of actions or {\"actions\": [...]}")
    digest = hashlib.sha256(canonical(actions).encode()).hexdigest()[:20]
    idem = f"uzay-{aid}-{digest}"
    body = dict(batch) if isinstance(batch, dict) else {}
    body["actions"] = actions
    body["idempotency_key"] = idem

    con = db()
    hb = RUN / "recorder.heartbeat"
    if not hb.exists() or time.time() - json.loads(hb.read_text())["t"] > 30:
        die("recorder not live (heartbeat missing or > 30 s old); start it first")
    tick0, cash0 = latest_cash(con)
    print(f"gate passed: {aid} approved; idempotency_key={idem}; cash before={cash0} (tick {tick0})")
    if a.dry_run:
        print(json.dumps(body, indent=2))
        return

    env = load_env()
    sent_at = time.time()
    used[aid] = utc()
    USED.write_text(json.dumps(used, indent=1))          # mark used BEFORE sending: never double-send
    status, text, outcome = None, "", "sent"
    try:
        r = requests.post(f"{env['SR_BASE_URL']}/v1/company/actions", json=body, timeout=30,
                          headers={**auth_headers(env), "Idempotency-Key": idem})
        status, text = r.status_code, r.text[:4000]
        log_call("POST", "/v1/company/actions", f"{aid} {status}")
        outcome = "queued" if r.status_code == 200 else f"http_{r.status_code}"
    except requests.RequestException as e:
        # unclear network result: DO NOT retry (could double-spend / double test-stand)
        text, outcome = repr(e)[:1000], "unclear_network_error_no_retry"
        log_call("POST", "/v1/company/actions", f"{aid} network error")
    con.execute("INSERT OR REPLACE INTO sends VALUES(?,?,?,?,?,?,?)",
                (aid, idem, sent_at, latest_tick(con), status, text, outcome))
    con.commit()
    print(f"POST -> {status} {outcome}")

    # wait for receipts on the stream (recorded by the recorder)
    ids = {idem}
    try:
        rb = json.loads(text)
        for k in ("batch_id", "id", "action_batch_id", "request_id"):
            if isinstance(rb, dict) and rb.get(k):
                ids.add(str(rb[k]))
    except ValueError:
        pass
    receipts = []
    deadline = time.time() + (0 if (status is not None and status >= 400) else a.receipt_wait)
    while time.time() < deadline:
        rows = con.execute("SELECT tick, type, raw FROM packets WHERE received_at>=? ORDER BY seq",
                           (sent_at,)).fetchall()
        # receipts carry no idempotency key: take action_receipts recorded after our POST, in order
        receipts = [(t, ty, raw) for t, ty, raw in rows if ty == "action_receipt"][:len(actions)]
        if receipts and len(receipts) >= len(actions):
            break
        time.sleep(2.5)
    time.sleep(5)  # let one or two ticks settle the cash
    tick1, cash1 = latest_cash(con)

    delta = (cash1 - cash0) if (cash0 is not None and cash1 is not None) else None
    entry = [f"\n### {aid}  ({utc()}, tick {tick0} -> {tick1})",
             f"- idempotency_key: `{idem}`",
             f"- actions: {len(actions)}  batch file: `{os.path.relpath(a.batch, REPO)}`",
             f"- HTTP: {status} ({outcome})",
             f"- HTTP body: `{text[:600].replace('`', chr(39))}`",
             f"- cash before: {cash0}  after: {cash1}  delta: {delta}",
             f"- receipts ({len(receipts)}):"]
    bad = [raw for _, _, raw in receipts if '"ok":false' in raw.replace(" ", "")]
    if bad or len(receipts) < len(actions):
        entry.append(f"- **STOP: {len(bad)} failed receipt(s), {len(actions) - len(receipts)} missing. Next batch must not be sent.**")
    for t, ty, raw in receipts[:50]:
        entry.append(f"  - tick {t} {ty}: `{raw[:500].replace('`', chr(39))}`")
    if not receipts:
        entry.append("  - NONE SEEN within wait window (check 4/run/stream.sqlite; HTTP 200 only means queued)")
    append(RECEIPTS, "\n".join(entry) + "\n")
    ok, txt = git_push([RECEIPTS], f"4: receipts for {aid}")
    print("receipts written;", "pushed" if ok else f"PUSH FAILED: {txt[:300]}")


if __name__ == "__main__":
    main()
