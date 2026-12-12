"""Agent 3: scrap seller (4-005, max 2 batches). Posts sell limit orders for the scrap left at
leo_return by the scrapped stage, never below the floors, then re-posts once when they expire.
Only post_market_order, side sell, at leo_return. No buying, no cancelling of anyone's orders.

Start: nohup python3 4/ops/scrap_seller.py >> 4/run/logs/scrap.out 2>&1 < /dev/null &
Stop:  touch 4/run/scrap.stop
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
from common import RUN, db, utc  # noqa: E402
import gate  # noqa: E402

NODE = "leo_return"
TTL = 1000
# floor = never sell below; ask = what we post (just under the lowest competing ask seen at tick ~3640)
BOOK = {"metals": {"ask": 2150.0, "floor": 1500.0},
        "structural_parts": {"ask": 3800.0, "floor": 3000.0},
        "avionics": {"ask": 25000.0, "floor": 20000.0}}
STATE = RUN / "scrap_state.json"


def main():
    (RUN / "scrap.pid").write_text(str(os.getpid()))
    con = db()
    st = json.loads(STATE.read_text()) if STATE.exists() else {"posted_tick": None}
    while not (RUN / "scrap.stop").exists():
        row = con.execute("SELECT tick, raw FROM snapshots ORDER BY tick DESC LIMIT 1").fetchone()
        if row:
            tick, snap = row[0], json.loads(row[1])
            inv = (snap.get("inventories") or {}).get(NODE, {})
            resting = snap.get("resting_orders") or []
            due = st["posted_tick"] is None or tick >= st["posted_tick"] + TTL
            if due and not resting:
                acts = [{"kind": "post_market_order", "node_id": NODE, "commodity": k, "side": "sell",
                         "limit_price": max(v["ask"], v["floor"]), "quantity": round(float(inv[k]) - 0.001, 3),
                         "ttl_ticks": TTL}
                        for k, v in BOOK.items() if float(inv.get(k, 0)) > 0.05]
                if acts:
                    ok, datas, _ = gate.send("4-005", acts, f"sell scrap at {NODE}: " +
                                             ", ".join(f"{a['quantity']} t {a['commodity']} @ ${a['limit_price']:,.0f}" for a in acts))
                    st["posted_tick"] = tick
                    STATE.write_text(json.dumps(st))
                    if not ok:
                        print(utc(), "not ok; stopping", flush=True)
                        (RUN / "scrap.stop").touch()
        time.sleep(30)
    (RUN / "scrap.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
