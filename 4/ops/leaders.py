"""Leader analyst (read-only, public endpoints only, no token). Every 5 minutes:
  /v1/leaderboard   NEV, off-Earth assets, contracts, boosters for the top 10 (+ uzay), and NEV growth per tick
  /v1/p2p/listings  what each leader sells (service kinds, prices, nodes)
  /v1/market/orderbook  what each leader buys/sells on the book
  /v1/rfps          contracts won and public utilities (tariffs) the leaders run
  /v1/comms         the leaders' public broadcasts
Writes 4/leaders.md (rewritten each run). When a leader's NEV jumps > 5% between runs, or a leader
starts a new line of business (new service kind, utility, RFP win), it posts a note to 0/requests.md
for Claude. Copy-able practices become Ops REQUESTs only after a human or Claude asks.

Start: nohup python3 4/ops/leaders.py >> 4/run/logs/leaders.out 2>&1 < /dev/null &
Stop:  touch 4/run/leaders.stop
"""
import json
import os
import sys
import time
from collections import Counter, defaultdict

import requests

sys.path.insert(0, os.path.dirname(__file__))
from common import FOLDER, REPO, RUN, append, git, git_pull, log_call, utc  # noqa: E402

BASE = "https://space-race.durableintel.com"
ME = "co-38121"
OUT = FOLDER / "leaders.md"
STATE = RUN / "leaders_state.json"


def get(path):
    r = requests.get(BASE + path, timeout=60, headers={"User-Agent": "uzay-ops-leaders"})
    log_call("GET", path + " (public, no token)", r.status_code)
    r.raise_for_status()
    return r.json()


def run(st):
    lb = get("/v1/leaderboard")
    tick = lb.get("tick")
    rows = lb["leaderboard"]
    top = [r for r in rows if r["rank"] <= 10] + [r for r in rows if r["score"]["company_id"] == ME]
    lst = get("/v1/p2p/listings")
    lst = lst.get("listings", lst) if isinstance(lst, dict) else lst
    ob = get("/v1/market/orderbook")
    rf = get("/v1/rfps")
    cm = get("/v1/comms")
    ids = {r["score"]["company_id"] for r in top}
    sells = defaultdict(list)
    for x in lst:
        if x.get("company_id") in ids:
            sells[x["company_id"]].append(x)
    orders = defaultdict(list)
    for o in ob.get("orders", []):
        if o.get("company_id") in ids:
            orders[o["company_id"]].append(o)
    utils = defaultdict(list)
    for u in rf.get("public_utilities", []):
        if u.get("company_id") in ids:
            utils[u["company_id"]].append(u)
    wins = defaultdict(list)
    for x in rf.get("rfps", []):
        for c, amt in (x.get("awarded_bidders") or {}).items():
            if c in ids:
                wins[c].append((x["id"], amt))
    talk = defaultdict(list)
    for m in cm.get("messages", []):
        if m.get("sender_id") in ids:
            talk[m["sender_id"]].append(m)

    notes = []
    lines = [f"# 4 / How the leaders earn (auto, public data only)\n",
             f"Updated {utc()}, tick {tick}. Rewritten every 5 minutes by `4/ops/leaders.py`.\n",
             "| Rank | Company | NEV | NEV/tick since last | Off-Earth assets | Contracts | Boosters recovered | Sells | Utilities | RFP wins |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    prev = st.get("nev", {})
    for r in top:
        s = r["score"]
        cid, nev = s["company_id"], s["net_economic_value"]
        p = prev.get(cid)
        rate = (nev - p[1]) / (tick - p[0]) if p and tick > p[0] else None
        kinds = Counter(x["service_kind"] for x in sells[cid])
        lines.append(f"| {r['rank']} | {s['name']} ({cid}) | ${nev:,.0f} | {'' if rate is None else f'{rate:+,.0f}'} | "
                     f"${s.get('physical_off_earth_assets_value', 0):,.0f} | {s.get('contracts_completed', 0)} | "
                     f"{s.get('booster_recovered_count', 0)} | {dict(kinds) or '-'} | "
                     f"{', '.join(u['label'] + '@' + u['node_id'] for u in utils[cid]) or '-'} | "
                     f"{', '.join(f'{a} ${b:,.0f}' for a, b in wins[cid]) or '-'} |")
        if p and p[1] and (nev - p[1]) / p[1] > 0.05:
            notes.append(f"{s['name']} ({cid}) NEV jumped {100 * (nev - p[1]) / p[1]:+.1f}% "
                         f"(${p[1]:,.0f} -> ${nev:,.0f}) between ticks {p[0]} and {tick}.")
        old = set(st.get("kinds", {}).get(cid, []))
        newk = set(kinds) | {"utility:" + u["label"] for u in utils[cid]} | {"rfp:" + a for a, _ in wins[cid]}
        if cid in st.get("kinds", {}) and newk - old and cid != ME:
            notes.append(f"{s['name']} ({cid}) started: {sorted(newk - old)}.")
        st.setdefault("kinds", {})[cid] = sorted(newk)
        prev[cid] = [tick, nev]
    st["nev"] = prev
    lines.append("\n## Details per leader\n")
    for r in top:
        cid = r["score"]["company_id"]
        if cid == ME:
            continue
        lines.append(f"### {r['rank']}. {r['score']['name']} ({cid})")
        for x in sells[cid][:8]:
            lines.append(f"- sells {x['service_kind']} at {x.get('node_id')} for ${x.get('unit_price', 0):,.0f}: {x.get('description', '')[:160]}")
        for o in orders[cid][:6]:
            lines.append(f"- order: {o['side'] if 'side' in o else ''} {o.get('commodity')} {o.get('remaining_qty', o.get('quantity'))} t @ ${o.get('limit_price', 0):,.0f} at {o.get('node_id')}")
        for u in utils[cid][:6]:
            lines.append(f"- utility {u['label']} at {u['node_id']}: tariff {json.dumps(u.get('tariff'))[:200]}")
        for m in talk[cid][:3]:
            lines.append(f"- says (tick {m.get('tick')}): {str(m.get('body', ''))[:200]}")
        if len(lines) and lines[-1].startswith("###"):
            lines.append("- nothing public beyond the leaderboard row")
        lines.append("")
    OUT.write_text("\n".join(lines) + "\n")
    return notes


def main():
    (RUN / "leaders.pid").write_text(str(os.getpid()))
    st = json.loads(STATE.read_text()) if STATE.exists() else {}
    while not (RUN / "leaders.stop").exists():
        try:
            notes = run(st)
            STATE.write_text(json.dumps(st))
            files = [str(OUT)]
            if notes:
                append(REPO / "0" / "requests.md", f"\n### {utc()} from Ops (4): leader moves\n" +
                       "".join(f"- {n}\n" for n in notes) + "Details: `4/leaders.md`.\n")
                files.append(str(REPO / "0" / "requests.md"))
            git("add", *files, check=False)
            git("commit", "-m", "4: leader analysis" + (" + notes" if notes else ""), check=False)
            for i in range(3):
                git_pull()
                if git("push", "origin", "HEAD:main", check=False).returncode == 0:
                    break
                time.sleep(3 * (i + 1))
            print(utc(), "ok", notes, flush=True)
        except Exception as e:
            print(utc(), "failed", repr(e), flush=True)
        time.sleep(300)
    (RUN / "leaders.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
