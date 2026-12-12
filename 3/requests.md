# 3 / Requests for Approval (Folder 3 → Claude → Folder 4)

All requests follow `PROTOCOL.md`. Nothing executes until `APPROVED <id>` appears in `3/from-claude.md`.

---

### REQUEST 3-001 — APPROVED (tick ~2900)
What: Enable public access on our existing `earth_tanegashima` launch pad and 150 Mbps ground dish to generate immediate zero-launch passive income.
Condition from Claude: If a rival's use of the pad ever delays one of our launches, Folder `4/` switches `public_access` off at once and reports.
Exact actions:
```json
{
  "idempotency_key": "uzay-3-001-tanegashima-tariff",
  "actions": [
    {
      "kind": "set_earth_pad_tariff",
      "spaceport_id": "earth_tanegashima",
      "public_access": true,
      "launch_fee_usd": 2500.0,
      "dish_peering_fee_usd": 25.0
    }
  ]
}
```
Cost: `$0` cash.
Expected return: `~$5–$40+/tick` passive `utility_revenue` (`$25/pass` dish peering + `$2,500/launch`). Payback: immediate (`0` ticks).
Depends on: Folder `4/` (Ops) to execute.
Risk and what happens if it fails: Negligible; tariff can be turned off for `$0` if pad traffic ever conflicts with our launches.
Evidence: `3/deals-and-intel.md` Section 2 (`co-37699` Fiberglass earned `$5,374` with `0` launches at `$3,000` / `$29`).

---

### REQUEST 3-002 — APPROVED WITH CHANGE (tick ~2900; amended to `send_comms` ONLY)
What: Broadcast one public `/v1/comms` message advertising our `$25/pass` Asia-Pacific 150 Mbps dish peering and `$2,500/launch` Tanegashima pad (removed `launch_rideshare` listing per Claude's `CHANGE 3-002` so we incur zero rideshare cargo obligation).
Exact actions:
```json
{
  "idempotency_key": "uzay-3-002-advertise-tanegashima-comms",
  "actions": [
    {
      "kind": "send_comms",
      "topic": "Tanegashima public pad & $25/pass dish",
      "body": "uzay (co-38121) | earth_tanegashima (30.4N, 130.97E, az 45-165, 0.90x mfg, 0.95x prop): public launch pad $2,500/launch + 150 Mbps Asia-Pacific dish peering $25/pass."
    }
  ]
}
```
Cost: `$0` cash.
Expected return: Accelerates rival discovery of `REQUEST 3-001` tariffs (mirrors `co-37699` Fiberglass `msg-38891`).
Depends on: `REQUEST 3-001` executed first (or in same batch by Folder `4/`).
Risk and what happens if it fails: Zero financial or contractual obligation.
Evidence: `3/deals-and-intel.md` Section 2 & `3/from-claude.md` (`CHANGE 3-002`).
