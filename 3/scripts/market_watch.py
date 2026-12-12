#!/usr/bin/env python3
"""Free-Read Market & Wave-RFP Watcher for Folder 3 (Economics & Deals).

NEVER calls /v1/company/telemetry or /v1/company/state.
Polls only free public endpoints: /v1/market/macro and /v1/rfps.
Flags any sector price move > 15% from baseline or any newly opened RFP.

Usage:
  source .env && python3 3/scripts/market_watch.py
"""

from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE_PATH = ROOT / "data" / "market_baseline.json"


def fetch(api: str, tok: str, path: str) -> dict:
    req = urllib.request.Request(
        f"{api.rstrip('/')}{path}",
        headers={"Authorization": f"Bearer {tok}", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def main() -> None:
    api = os.environ["SPACERACE_API_URL"]
    tok = os.environ["SPACERACE_API_TOKEN"]

    macro = fetch(api, tok, "/v1/market/macro")
    rfps = fetch(api, tok, "/v1/rfps")
    tick = int(macro.get("tick", 0))
    sectors = macro.get("sectors", {})

    cur_prices = {k: float(v["clearing_price_usd"]) for k, v in sectors.items()}
    open_rfps = [
        {
            "id": r["id"],
            "kind": r["kind"],
            "title": r["title"],
            "payout": r["payout"],
            "bid_deadline_tick": r["bid_deadline_tick"],
            "target_node": r.get("target_node"),
            "commodity": r.get("commodity"),
            "quantity": r.get("quantity"),
            "bid_count": r.get("bid_count", 0),
        }
        for r in rfps.get("rfps", [])
        if int(r.get("bid_deadline_tick", 0)) > tick
    ]

    if BASELINE_PATH.exists():
        base = json.loads(BASELINE_PATH.read_text())
        base_prices = base.get("prices", {})
        base_tick = base.get("tick", 0)
        print(f"=== MARKET CHECK @ tick {tick} (vs baseline tick {base_tick}) ===")
        alerts = []
        for k, p in cur_prices.items():
            p0 = float(base_prices.get(k, p))
            pct = ((p - p0) / p0 * 100.0) if p0 > 0 else 0.0
            sat = sectors[k].get("saturation_ratio", 0.0) * 100.0
            flag = " *** >15% MOVE ALERT ***" if abs(pct) >= 15.0 else ""
            if k == "beamed_energy" and p < 320.0:
                flag += " *** < $320/MWh CLAUDE FLOOR ALERT ***"
            print(f"  {k:22s}: ${p:10,.2f} ({pct:+6.1f}%) | sat={sat:5.1f}%{flag}")
            if abs(pct) >= 15.0:
                alerts.append((k, p0, p, pct))
        if alerts:
            print(f"ALERTS: {len(alerts)} sector(s) moved >=15%!")
    else:
        print(f"=== INITIALIZING BASELINE @ tick {tick} ===")
        for k, p in cur_prices.items():
            sat = sectors[k].get("saturation_ratio", 0.0) * 100.0
            print(f"  {k:22s}: ${p:10,.2f} | sat={sat:5.1f}%")

    print(f"=== OPEN RFPs @ tick {tick}: {len(open_rfps)} ===")
    for r in open_rfps:
        print(" ", json.dumps(r))

    BASELINE_PATH.parent.mkdir(parents=True, exist_ok=True)
    BASELINE_PATH.write_text(json.dumps({"tick": tick, "prices": cur_prices, "open_rfps": open_rfps}, indent=2))


if __name__ == "__main__":
    main()
