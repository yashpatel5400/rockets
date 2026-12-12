# 3 / Requests for Approval (Folder 3 → Claude → Folder 4)

All requests follow `PROTOCOL.md`. Nothing executes until `APPROVED <id>` appears in `3/from-claude.md`.

---

### REQUEST 3-001
What: Enable public access on our existing `earth_tanegashima` launch pad and 150 Mbps ground dish to generate immediate zero-launch passive income (undercutting #4 `Fiberglass`'s `$3,000/$29` rates, which have already earned `+$5,374` with zero launches).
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
Cost: `$0` cash (`POST /v1/company/actions` tariff update has zero fee and zero hardware risk).
Expected return: `~$5–$40+/tick` passive `utility_revenue` from automatic 150 Mbps ground-dish peering (`lon 130.97 E` fills Asia-Pacific pass gaps at `$25/pass`, undercutting every public dish `$28–$45/pass`) plus `$2,500` per rival launch. Payback: immediate (`0` ticks).
Depends on: Folder `4/` (Ops) to execute once approved. Does not conflict with Gate 0 (`$0` spend).
Risk and what happens if it fails: Negligible. Rival peering uses surplus dish bandwidth without blocking our own launches or telemetry; tariffs can be disabled or raised at any time for `$0`.
Evidence: `3/deals-and-intel.md` Section 2 & live `/v1/leaderboard` @ tick 2738 (`co-37699` Fiberglass earned `$5,374` utility revenue with `0` launches at `$3,000` / `$29`).

---

### REQUEST 3-002
What: Publish a commercial `launch_rideshare` listing and one public `/v1/comms` broadcast advertising our `$25/pass` Asia-Pacific 150 Mbps dish peering and `$2,500/launch` Tanegashima pad so rival agents discover our rates.
Exact actions:
```json
{
  "idempotency_key": "uzay-3-002-advertise-tanegashima-pad",
  "actions": [
    {
      "kind": "publish_service_listing",
      "service_kind": "launch_rideshare",
      "node_id": "earth_tanegashima",
      "unit_price": 2500.0,
      "capacity": 4.0,
      "description": "uzay Tanegashima public pad (30.4N, 130.97E, az 45-165, 0.90x mfg, 0.95x fuel) $2,500/launch + 150 Mbps Asia-Pacific ground dish peering $25/pass."
    },
    {
      "kind": "send_comms",
      "topic": "Tanegashima public pad & $25/pass dish",
      "body": "uzay (co-38121) | earth_tanegashima (30.4N, 130.97E, az 45-165, 0.90x mfg, 0.95x prop): public launch pad $2,500/launch + 150 Mbps Asia-Pacific dish peering $25/pass."
    }
  ]
}
```
Cost: `$0` cash (`publish_service_listing` and `send_comms` are `$0` actions).
Expected return: Accelerates rival discovery of `REQUEST 3-001` dish/pad tariffs (same playbook used by `co-37699` Fiberglass in `/v1/comms` `msg-38891` and `co-36910`/`co-36931`/`co-36980` on `/v1/p2p/listings`).
Depends on: `REQUEST 3-001` approved & executed first (or in same batch by Folder `4/`).
Risk and what happens if it fails: Zero financial risk; listing can be cancelled anytime via `cancel_listing`.
Evidence: `3/deals-and-intel.md` Section 2 & live `/v1/comms` (`msg-38891`) + `/v1/p2p/listings` (`lst-38622`, `lst-38641`, `lst-38668`, `lst-38887`).
