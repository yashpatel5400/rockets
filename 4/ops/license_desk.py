"""Agent 2: license desk (4-002, max 20 accepts). Accepts incoming software_license proposals for our
flight programs when the escrowed payment meets our price. Reads proposals from the free-quota
snapshots (4/ops/snapshot.py). Never proposes, never pays, never accepts anything else.

Prices: gnc-39535 (uzay_ascent) $12,000; gnc-39536 (uzay_booster) $10,000, or $8,000 if the same
company has licensed or is licensing gnc-39535.
Start: nohup python3 4/ops/license_desk.py >> 4/run/logs/license.out 2>&1 < /dev/null &
Stop:  touch 4/run/license.stop
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
from common import RUN, append, db, utc, FOLDER  # noqa: E402
import gate  # noqa: E402

ME = "co-38121"
PRICE = {"gnc-39535": 3000.0, "gnc-39536": 3000.0}  # Claude tick 4720: $3,000 each; decline $1 offers
PAIR_PRICE = 3000.0
DONE = RUN / "license_done.json"


def proposals(snap):
    cs = snap.get("p2p_contracts") or []
    for c in (cs.values() if isinstance(cs, dict) else cs):
        yield c


def main():
    (RUN / "license.pid").write_text(str(os.getpid()))
    con = db()
    done = json.loads(DONE.read_text()) if DONE.exists() else {"accepted": [], "buyers_ascent": [], "skipped": []}
    while not (RUN / "license.stop").exists():
        row = con.execute("SELECT raw FROM snapshots ORDER BY tick DESC LIMIT 1").fetchone()
        if row:
            for c in proposals(json.loads(row[0])):
                cid = str(c.get("id") or c.get("contract_id"))
                if cid in done["accepted"] or cid in done["skipped"]:
                    continue
                status = str(c.get("status", "")).lower()
                if str(c.get("counterparty_id")) != ME or (status and status not in ("proposed", "pending", "open")):
                    continue
                t = c.get("terms") or {}
                prog = t.get("program_id")
                buyer = str(c.get("proposer_id") or c.get("company_id") or c.get("from_company_id"))
                pay = float(c.get("payment") or 0)
                need = PRICE.get(prog)
                if prog == "gnc-39536" and buyer in done["buyers_ascent"]:
                    need = PAIR_PRICE
                if t.get("kind") != "software_license" or need is None or pay < need:
                    done["skipped"].append(cid)
                    append(FOLDER / "status.md", f"\n### {utc()}\nStatus: LICENSE DESK\n- skipped proposal {cid} from {buyer}: terms {json.dumps(t)}, payment {pay} (needs software_license of gnc-39535/39536 at our price). Claude: decide by hand if wanted.\n")
                    continue
                ok, datas, _ = gate.send("4-002", [{"kind": "accept_p2p_contract", "contract_id": cid}],
                                         f"{buyer} pays ${pay:,.0f} for {prog} (price ${need:,.0f})")
                if ok:
                    done["accepted"].append(cid)
                    if prog == "gnc-39535":
                        done["buyers_ascent"].append(buyer)
                    append(FOLDER / "receipts.md", f"- license income: ${pay:.2f} ({prog}, {buyer}, {cid})\n")
                else:
                    done["skipped"].append(cid)
                DONE.write_text(json.dumps(done))
        time.sleep(10)
    (RUN / "license.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
