"""RISK-2-GEO runner (Claude tick 4850: "APPROVED RISK-2-GEO"): send Pia's 2/batches/geo-*.json in name order the
moment they appear, one batch per file, through the normal gate. Stops on any refused or missing receipt.
Limits: total cash spent across these sends <= $900,000; cash never below $500,000 (checked before each send
against the file's declared cost); any batch containing launch_transit is held while beamed_energy clears
below $110 (public orderbook macro). Stop: touch 4/run/geo.stop (halt.sh does it)."""
import json
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(__file__))
import gate  # noqa: E402
from common import FOLDER, RUN, append, db, git_pull, git_push, latest_cash, utc  # noqa: E402

STATE, STOP = RUN / "geo.json", RUN / "geo.stop"
BUDGET, FLOOR, MIN_BEAM = 900_000, 500_000, 110.0
DIR = FOLDER.parent / "2" / "batches"


def note(t):
    append(FOLDER / "status.md", f"\n### {utc()}\nStatus: GEO RUNNER\n- {t}\n")
    print(utc(), t, flush=True)
    git_push([FOLDER / "status.md", FOLDER / "risk-ledger.md"], "4: geo runner")


def beam_price():
    d = requests.get("https://space-race.durableintel.com/v1/market/orderbook", timeout=15).json()
    return d["macro_economy"]["sectors"]["beamed_energy"]["clearing_price_usd"]


def main():
    (RUN / "geo.pid").write_text(str(os.getpid()))
    st = json.loads(STATE.read_text()) if STATE.exists() else {"sent": [], "spent": 0.0}
    last_pull, held = 0, None
    while not STOP.exists():
        if time.time() - last_pull > 10:
            git_pull()
            last_pull = time.time()
        files = sorted(f for f in DIR.glob("geo-*.json") if f.name not in st["sent"]) if DIR.exists() else []
        if files:
            f = files[0]
            try:
                body = json.loads(f.read_text())
            except ValueError:
                time.sleep(5)
                continue
            acts = body["actions"] if isinstance(body, dict) else body
            declared = 0.0
            if isinstance(body, dict):
                for k in ("max_cost_usd", "cost_usd", "max_cost", "cost"):
                    if isinstance(body.get(k), (int, float)):
                        declared = float(body[k])
                        break
            if any(a.get("kind") == "launch_transit" for a in acts):
                p = beam_price()
                if p < MIN_BEAM:
                    if held != f.name:
                        note(f"HOLD {f.name}: beamed_energy ${p:.0f} < $110 (Claude's launch floor). Rechecking every 30 s.")
                        held = f.name
                    time.sleep(30)
                    continue
            _, cash0 = latest_cash(db())
            if cash0 - declared < FLOOR or st["spent"] + declared > BUDGET:
                note(f"GEO STOPPED before {f.name}: cash {cash0:,.0f}, declared {declared:,.0f}, spent so far "
                     f"{st['spent']:,.0f} (floor $500k, budget $900k). Waiting for Claude.")
                break
            ok, datas, created = gate.send("RISK-2-GEO", acts, f"RISK-2-GEO {f.name}")
            time.sleep(2)
            _, cash1 = latest_cash(db())
            spent = max(0.0, cash0 - cash1)
            st["spent"] += spent
            st["sent"].append(f.name)
            STATE.write_text(json.dumps(st))
            append(FOLDER / "risk-ledger.md", f"| 2 | RISK-2-GEO {f.name} | {declared:,.0f} | {spent:,.0f} | {st['spent']:,.0f} | ok={ok} |\n")
            note(f"{f.name}: ok={ok}; receipts {[d.get('summary') for d in datas]}; created {created}; "
                 f"cash spent {spent:,.0f}; GEO total {st['spent']:,.0f} of $900k")
            if not ok:
                note(f"GEO STOPPED: {f.name} refused or receipt missing. Waiting for Claude.")
                break
            if st["spent"] >= BUDGET:
                note("GEO STOPPED: $900k budget used.")
                break
        time.sleep(5)
    (RUN / "geo.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
