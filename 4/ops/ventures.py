"""Ops venture builder (user, tick ~5545): spot opportunities -> draft a business with an exact first batch ->
push to Claude for an immediate decision -> send that exact batch the moment "APPROVED 4-V<n>" appears.

Every ~60 s it scans free public data and our own recorded stream:
  A. BUY orders in the P2P book for a commodity we hold at that node      -> sell into the bid (post_market_order)
  B. open RFPs whose bid window is still open                              -> sealed bid at the ceiling (submit_rfp_bid)
  C. P2P proposals addressed to us with real payment (>= $3,000)            -> accept (accept_p2p_contract)
  D. DMs to us that ask to buy/sell/partner                                 -> polite reply with our offer (send_comms)
  E. market sector price spikes (beamed/compute +25% in 100 ticks)         -> note for Claude (guard handles redeploys)
Each venture is a REQUEST 4-V<n> in 4/requests.md plus a "decide now" line in 0/requests.md, with its exact
batch in 4/experiments/4-V<n>.json. gate.py sends ONLY that exact batch, once, after a literal APPROVED line.
Unanswered ventures expire after 200 ticks; duplicates are suppressed. Stop: touch 4/run/ventures.stop.
"""
import json
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(__file__))
import gate  # noqa: E402
from common import FOLDER, RUN, append, db, git_push, halt_reason, utc  # noqa: E402

BASE = "https://space-race.durableintel.com"
ME = "co-38121"
STATE, STOP = RUN / "ventures.json", RUN / "ventures.stop"
REQS, CLAUDE, LOG = FOLDER / "requests.md", FOLDER.parent / "0" / "requests.md", FOLDER / "ventures.md"
EXPIRE = 200
MIN_PAY = 3000.0


def log(tick, msg):
    append(LOG, f"- {utc()} tick {tick}: {msg}\n")


def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {"next": 1, "v": {}, "seen": {}, "prices": []}


def snap(con):
    r = con.execute("SELECT tick, raw FROM snapshots ORDER BY tick DESC LIMIT 1").fetchone()
    return (r[0], json.loads(r[1])) if r else (None, None)


def get(path):
    return requests.get(BASE + path, timeout=20).json()


def scan(st, tick, d, con):
    """Return a list of venture drafts: {key, title, why, value, batch}."""
    out = []
    inv = d.get("inventories", {}) if d else {}
    # A. bids we can fill
    try:
        ob = get("/v1/market/orderbook")
    except Exception:
        ob = {}
    for o in ob.get("orders", []):
        if o.get("side") != "buy" or o.get("company_id") == ME:
            continue
        have = (inv.get(o.get("node_id"), {}) or {}).get(o.get("commodity"), 0.0)
        q = round(min(have, o.get("quantity", 0)) * 0.98, 2)
        floor = {"structural_parts": 2000.0, "metals": 1500.0}.get(o.get("commodity"))
        if floor and o.get("limit_price", 0) >= floor and o.get("escrowed_cash", 0) > 0 and q >= 0.5:
            q = min(q, 20.0)
            act = [{"kind": "post_market_order", "node_id": o["node_id"], "commodity": o["commodity"], "side": "sell",
                    "quantity": q, "limit_price": o["limit_price"], "ttl_ticks": 30}]
            if st.setdefault("vsell_done", {}).get(o.get("id")):
                continue
            st["vsell_done"][o.get("id")] = tick
            ok, rec, _ = gate.send("4-VSELL", act, f"4-VSELL: {q} t {o['commodity']} into escrowed bid {o.get('id')} at ${o['limit_price']:,.0f}/t")
            log(tick, f"4-VSELL {'SENT' if ok else 'NOT SENT'}: {q} t {o['commodity']} into bid {o.get('id')} ${o['limit_price']:,.0f}/t at {o['node_id']} -> {[r.get('summary') for r in rec]}")
            continue
        if q >= 0.5 and o.get("limit_price", 0) > 0:
            val = q * o["limit_price"]
            out.append({"key": f"bid:{o.get('id')}", "title": f"sell {q} t {o['commodity']} into a ${o['limit_price']:,.0f}/t bid at {o['node_id']}",
                        "why": f"buy order {o.get('id')} from {o.get('company_id')} wants {o.get('quantity')} t; we hold {have:.2f} t there (booked at $0 if scrap)",
                        "value": val,
                        "batch": [{"kind": "post_market_order", "node_id": o["node_id"], "commodity": o["commodity"], "side": "sell",
                                   "quantity": q, "limit_price": o["limit_price"], "ttl_ticks": 60}]})
    # E. sector spikes
    sec = (ob.get("macro_economy") or {}).get("sectors", {})
    if sec:
        st["prices"].append([tick, {k: v.get("clearing_price_usd") for k, v in sec.items()}])
        st["prices"] = st["prices"][-60:]
        old = [p for t, p in st["prices"] if t <= tick - 100]
        if old:
            for k in ("beamed_energy", "orbital_compute"):
                a, b = old[-1].get(k), sec.get(k, {}).get("clearing_price_usd")
                if a and b and b > 1.25 * a:
                    out.append({"key": f"spike:{k}:{tick // 200}", "title": f"{k} price up {100 * (b / a - 1):.0f}% to ${b:,.0f}",
                                "why": "stations of that kind earn more now; guard redeploys pods when the node is clean",
                                "value": 0, "batch": None})
    # B. open RFPs
    try:
        rf = get("/v1/rfps")
    except Exception:
        rf = {}
    for r in rf.get("rfps", []):
        if r.get("bid_deadline_tick", 0) > (rf.get("tick") or tick) + 3 and not r.get("my_bid"):
            out.append({"key": f"rfp:{r['id']}", "title": f"RFP {r['id']} ({r.get('kind')}) pays ${r.get('payout', 0):,.0f}, {r.get('bid_count', 0)} bids so far",
                        "why": f"target {r.get('target_node')}, due tick {r.get('deadline_tick')}; a bid escrows a 10% bond, so this is PAID: only if we can deliver",
                        "value": r.get("payout", 0),
                        "batch": [{"kind": "submit_rfp_bid", "rfp_id": r["id"], "ask_payout": r.get("payout", 0)}]})
    # C. P2P proposals to us with real money
    for c in (d.get("p2p_contracts") or []) if d else []:
        if c.get("counterparty_id") == ME and c.get("status") in ("proposed", "pending", "open") and c.get("payment", 0) >= MIN_PAY:
            out.append({"key": f"p2p:{c['id']}", "title": f"accept {c['terms'].get('kind')} contract from {c.get('proposer_id')} paying ${c['payment']:,.0f}",
                        "why": f"terms {json.dumps(c.get('terms'))[:200]}; payment already escrowed; deadline tick {c.get('deadline_tick')}",
                        "value": c["payment"], "batch": [{"kind": "accept_p2p_contract", "contract_id": c["id"]}]})
    # D. DMs asking for business
    for t, raw in con.execute("SELECT tick, raw FROM packets WHERE type='dm_received' AND tick > ? ORDER BY seq", (tick - 120,)):
        m = json.loads(raw)["data"]
        body, sender = str(m.get("body", "")), m.get("sender_id") or m.get("from_company_id") or m.get("from")
        if not sender or sender == ME or "uzay seeks" in body:
            continue
        low = body.lower()
        if any(w in low for w in ("buy", "sell", "partner", "license", "rideshare", "deliver", "need", "offer")):
            if any(w in low for w in ("bank of", "reply now", "first access", "co-fund", "% cut")):
                continue  # pressure pitches: Claude said do not reply
            reply = ("uzay here: thanks. Our offers: flight-proven ascent + booster-landing programs at $3,000 each (software_license), "
                     "LOX/metals/structural parts in LEO via the order book, debris intel. Send an escrowed P2P proposal and we answer within minutes.")
            out.append({"key": f"dm:{m.get('id', t)}", "title": f"reply to {sender}: \"{body[:80]}\"",
                        "why": "inbound interest; reply is free", "value": 0,
                        "batch": [{"kind": "send_comms", "recipient_id": sender, "topic": "Re: your message", "body": reply}]})
    return out


def main():
    (RUN / "ventures.pid").write_text(str(os.getpid()))
    STOP.unlink(missing_ok=True)
    st = load()
    while not STOP.exists():
        try:
            con = db()
            tick, d = snap(con)
            events = []
            if tick is not None and not halt_reason():
                # send approved ventures
                for vid, v in st["v"].items():
                    if v["status"] == "proposed":
                        if tick - v["tick"] > EXPIRE:
                            v["status"] = "expired"
                            continue
                        if v.get("batch") and gate.fast_approval(vid) == "approved":
                            ok, datas, _ = gate.send(vid, v["batch"], f"venture {vid}: {v['title']}")
                            v["status"] = "sent" if ok else "failed"
                            v["result"] = [x.get("summary") for x in datas]
                            events.append(f"{vid} {v['status'].upper()}: {v['title']} -> {v['result']}")
                # draft new ones
                new = []
                for dr in scan(st, tick, d, con):
                    if dr["key"] in st["seen"]:
                        continue
                    st["seen"][dr["key"]] = tick
                    if dr["batch"] is None:
                        append(CLAUDE, f"\n### {utc()} from Ops (4) venture scanner: FYI\n- {dr['title']}. {dr['why']}.\n")
                        events.append("FYI " + dr["title"])
                        continue
                    vid = f"4-V{st['next']}"
                    st["next"] += 1
                    (gate.EXP_DIR / f"{vid}.json").write_text(json.dumps({"apply": dr["batch"], "rollback": dr["batch"]}, indent=1))
                    st["v"][vid] = {**dr, "id": vid, "tick": tick, "status": "proposed"}
                    append(REQS, f"\n## REQUEST {vid} (venture, auto-drafted tick {tick})\n- {dr['title']}. Why: {dr['why']}.\n"
                                 f"- Exact batch (sent once, only this): `{json.dumps(dr['batch'])}`\n- Value: ${dr['value']:,.0f}. Expires tick {tick + EXPIRE}.\n")
                    new.append((vid, dr))
                if new:
                    append(CLAUDE, f"\n### {utc()} from Ops (4) venture builder: {len(new)} new business(es), DECIDE NOW\n" +
                           "".join(f"- **{vid}**: {dr['title']} (value ${dr['value']:,.0f}). `APPROVED {vid}` sends it within a minute.\n"
                                   for vid, dr in new))
                    events += [f"{vid} PROPOSED: {dr['title']}" for vid, dr in new]
                STATE.write_text(json.dumps(st))
                if events:
                    for e in events:
                        append(LOG, f"- {utc()} tick {tick}: {e}\n")
                    print(utc(), git_push([REQS, CLAUDE, LOG, gate.EXP_DIR], f"4: ventures tick {tick}: {len(events)} event(s)"), flush=True)
        except Exception as e:
            print(utc(), "error", repr(e)[:300], flush=True)
        for _ in range(30):
            if STOP.exists():
                break
            time.sleep(2)
    (RUN / "ventures.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
