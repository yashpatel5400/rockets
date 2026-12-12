"""Opportunity scanner (read-only, sends no game commands). Every 30 s (the comms board keeps posts only 16 ticks):
  - /v1/rfps (public): any RFP open for bids (bid_deadline_tick > tick) not seen before
  - our snapshots (4/ops/snapshot.py): p2p contract proposals addressed to uzay
  - our stream: dm_received packets (another company writing to us)
  - /v1/comms (public): broadcasts that look like someone wants to buy what we have
  - /v1/market/macro (public): sector price move >= 10% since last report, or a new supplier
New finds are appended to 4/opportunities.md and 0/requests.md (for Claude) and pushed at once.
Ops turns a find into a REQUEST with exact actions; nothing is sent without APPROVED <id>.

Start: nohup python3 4/ops/opportunities.py >> 4/run/logs/opps.out 2>&1 < /dev/null &
Stop:  touch 4/run/opps.stop
"""
import json
import os
import re
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(__file__))
from common import FOLDER, REPO, RUN, append, db, git, git_pull, log_call, utc  # noqa: E402

BASE = "https://space-race.durableintel.com"
ME = "co-38121"
OPPS = FOLDER / "opportunities.md"
ZERO = REPO / "0" / "requests.md"
STATE = RUN / "opps_state.json"
BUY_RE = re.compile(r"\b(buy|buying|need|needs|wanted|want|seeking|looking for|wtb|hire|pay)\b", re.I)
WHAT_RE = re.compile(r"\b(ascent|booster|landing|gnc|software|launch|lift|rideshare|pad|tanegashima|debris|intel|telemetry)\b", re.I)


def get(path):
    r = requests.get(BASE + path, timeout=30, headers={"User-Agent": "uzay-ops-scanner"})
    log_call("GET", path + " (public, no token)", r.status_code)
    r.raise_for_status()
    return r.json()


def push(finds):
    stamp = utc()
    body = "".join(f"- {f}\n" for f in finds)
    append(OPPS, f"\n### {stamp}\n{body}")
    append(ZERO, f"\n### {stamp} from Ops (4): opportunity\n{body}Ops will write a REQUEST with exact actions if you want to pursue it.\n")
    git("add", str(OPPS), str(ZERO), check=False)
    git("commit", "-m", f"4: {len(finds)} opportunity(ies)", check=False)
    for i in range(4):
        git_pull()
        if git("push", "origin", "HEAD:main", check=False).returncode == 0:
            return True
        time.sleep(2 * 2 ** i)
    return False


def scan(st):
    finds = []
    # RFPs open for bids
    r = get("/v1/rfps")
    tick = r.get("tick", 0)
    for x in r.get("rfps", []):
        if x.get("bid_deadline_tick", 0) > tick and x["id"] not in st["rfps"]:
            st["rfps"].append(x["id"])
            req = {k: x[k] for k in ("min_kw", "min_bandwidth", "commodity", "quantity", "min_nodes_surveyed", "node_id") if x.get(k)}
            finds.append(f"OPEN RFP `{x['id']}` ({x.get('kind')}): payout ${x.get('payout', 0):,.0f}, bids {x.get('bid_count')}, "
                         f"bid by tick {x.get('bid_deadline_tick')}, deliver by {x.get('deadline_tick')}, needs {req} (tick {tick})")
    # proposals to us, from our snapshots
    con = db()
    row = con.execute("SELECT raw FROM snapshots ORDER BY tick DESC LIMIT 1").fetchone() if \
        con.execute("SELECT name FROM sqlite_master WHERE name='snapshots'").fetchone() else None
    if row:
        cs = json.loads(row[0]).get("p2p_contracts") or []
        for c in (cs.values() if isinstance(cs, dict) else cs):
            cid = str(c.get("id") or c.get("contract_id"))
            if cid not in st["contracts"] and str(c.get("counterparty_id")) == ME:
                st["contracts"].append(cid)
                finds.append(f"P2P PROPOSAL TO US `{cid}`: {json.dumps(c)[:400]}")
    # direct messages to us
    for seq, raw in con.execute("SELECT seq, raw FROM packets WHERE type='dm_received' AND seq>?", (st["dm_seq"],)):
        st["dm_seq"] = max(st["dm_seq"], seq)
        finds.append(f"DM TO US (seq {seq}): {json.loads(raw).get('data')!s:.400}")
    # public broadcasts that look like demand for what we have
    try:
        cm = get("/v1/comms")
        msgs = cm if isinstance(cm, list) else (cm.get("messages") or cm.get("comms") or [])
        for m in msgs:
            mid = str(m.get("id") or m.get("message_id") or hash(json.dumps(m, sort_keys=True)))
            text = f"{m.get('topic', '')} {m.get('body', '')}"
            if mid not in st["comms"] and m.get("sender_id", m.get("company_id")) != ME:
                st["comms"].append(mid)
                sig = f"{m.get('sender_id', m.get('company_id'))}|{m.get('topic', '')}"
                if BUY_RE.search(text) and sig not in st.setdefault("comm_sigs", []):
                    st["comm_sigs"].append(sig)  # report each sender+topic once, not every rebroadcast
                    finds.append(f"DEMAND in public comms from {m.get('sender_id', m.get('company_id'))} (tick {m.get('tick')}): {text[:400]}")
    except Exception as e:
        print(utc(), "comms:", repr(e), flush=True)
    # market moves
    mm = get("/v1/market/macro").get("sectors", {})
    for k, v in mm.items():
        p, sup = v.get("clearing_price_usd"), v.get("tick_world_supply", 0)
        last = st["prices"].get(k)
        if last is None:
            st["prices"][k] = [p, sup]
            continue
        if last[0] and abs(p - last[0]) / last[0] >= 0.10:
            finds.append(f"MARKET `{k}`: ${last[0]:,.0f} -> ${p:,.0f} ({100 * (p - last[0]) / last[0]:+.0f}%), saturation {v.get('saturation_ratio', 0):.2f}")
            st["prices"][k] = [p, sup]
        elif not last[1] and sup:
            finds.append(f"MARKET `{k}`: first supplier appeared (world supply {sup:.1f}/tick, price ${p:,.0f})")
            st["prices"][k] = [p, sup]
    for key in ("rfps", "contracts", "comms"):
        st[key] = st[key][-2000:]
    return finds


def main():
    st = json.loads(STATE.read_text()) if STATE.exists() else {"rfps": [], "contracts": [], "comms": [], "dm_seq": 0, "prices": {}}
    if not OPPS.exists():
        OPPS.write_text("# 4 / Opportunities found by the Ops scanner\n\nNewest at the bottom. Each is also posted to `0/requests.md` for Claude.\n\n---\n")
    (RUN / "opps.pid").write_text(str(os.getpid()))
    first = not STATE.exists()
    while not (RUN / "opps.stop").exists():
        try:
            f = scan(st)
            STATE.write_text(json.dumps(st))
            if f:
                print(utc(), "push", push(f), f, flush=True)
            first = False
        except Exception as e:
            print(utc(), "scan failed:", repr(e), flush=True)
        time.sleep(30)
    (RUN / "opps.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
