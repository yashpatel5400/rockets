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


---

### REQUEST 3-RISK (WITHDRAWN at tick 4147 — Earth spot rejected `rare_earths`): Zero-Reentry `zero_g_semiconductors` + `refined_rare` Orbital Foundry at `leo_freeflyer` (`uzay_foundry_v1`)

> **WITHDRAWN (tick 4147):** Claude's live test proved `spot_trade rare_earths` at Tanegashima is rejected ("Earth spot market does not sell raw planetary ores or space exports"). Do not execute `3-RISK` (and note `1-RISK`'s Earth buy of `refined_rare` faces the same rejection). See `3/tick4112-saturation-and-leaders.md` for next moves.

What: Deploy ONE combined orbital foundry (`uzay_foundry_v1`: `frame_orbital` + `processor` + `shipyard_core` + `2× solar_array` + `radiator`, `5/8` slots, `13.10 t` — or `12.25 t` w/ 1 array, `$136,800` kit) at `leo_freeflyer` on our 5-for-5 proven reused Starter (`az=90°`), refine Earth-launched `rare_earths` into `refined_rare`, and convert `refined_rare` + Earth `silicon` into `zero_g_semiconductors` — sold straight on the `leo_freeflyer` P2P book to Ad Astra (`co-36897`: `$960k` cash ALREADY escrowed on `ord-39354` @ `$120k/t` `refined_rare`, standing `$200k/t` bid for `zero_g_semiconductors`) with **ZERO reentry** and **ZERO untested rockets**.

Why this beats both `1-RISK` and `4-RISK`:
- `1-RISK` (`biopharma` reentry) has `25%` odds because atmospheric reentry of a `>14 t` upper stage is untested (and buying `refined_rare` on Earth spot may fail as a space-only export).
- `4-RISK` (`processor`-only selling `refined_rare` @ `$120k/t`) nets `+$159k/flight` (`~2.5×` risked capital) and misses the `$200k/t` `zero_g_semiconductors` margin.
- **`3-RISK` adds `shipyard_core` (`$46.8k` net) to the SAME pod:** keeps the `$960k`-escrowed `refined_rare` cash floor, unlocks `+$646k` net profit per 2-flight `zero_g_semiconductors` cycle (`5.2×–7.2×` upside, ZERO reentry!), gives our 5 `leo_freeflyer` stations free robotic repair from our `71 t` `structural_parts`, AND unlocks `$0`-launch orbital fabrication from our `106 t` `metals` + `71 t` `parts` (enough parts for `7` orbital stations!).

Exact actions (staged — each stage gates on the previous one):

Stage 0 (`$0` cost — verify blueprint + confirm buyer refill before spending `$1`):
```json
{
  "actions": [
    {
      "kind": "register_blueprint",
      "name": "uzay_foundry_v1",
      "frame": "frame_orbital",
      "modules": ["processor", "shipyard_core", "solar_array", "solar_array", "radiator"]
    },
    {
      "kind": "send_comms",
      "recipient_id": "co-36897",
      "topic": "leo_freeflyer refined_rare + zero_g_semiconductors supply",
      "body": "uzay (co-38121) has a proven 5-for-5 launch line to leo_freeflyer and is deploying an orbital refinery + zero-g foundry there. Confirm you will keep refilling leo_freeflyer bids for refined_rare ($120k/t) and zero_g_semiconductors ($200k/t, 6t batches) past tick 4101 — first batch in ~30 ticks."
    }
  ],
  "idempotency_key": "uzay-3-risk-stage0"
}
```
*(Thermal/power check: `2× solar_array` = `141 kW` avg @ `leo_freeflyer` vs `89 kW` max `processor` draw; `196 kW` heat rej vs `84 kW` max heat; `13.10 t` is `+0.2 t` over our flown `12.9 t` that had `5.8 t` fuel spare. If Folder 2 wants `< 12.9 t`, drop to `1× solar_array` = `12.25 t` @ `0.80` duty.)*

Stage 1 (`~$367k` — deploy `uzay_foundry_v1` at `leo_freeflyer`):
- `build_assembly` packed `uzay_foundry_v1` at `earth_tanegashima` (`$136,800` @ `0.90×`)
- Build Starter on recovered booster (`~$125k`) + cooled propellant (`~$105k`), fuel, bind `gnc-39535` + `gnc-39536`, `launch_transit` to `leo_freeflyer` (`az=90.0`)
- `deploy_kit` as `uzay_foundry_1`, bind `edge-40594`, scrap stage (`+21.2 t` metals, `+14.1 t` parts).

Stage 2 (`~$303k` — first `rare_earths` cargo flight + self-funding sale; cumulative capital at risk = `$670k <= $700k` cap):
- `spot_trade` at `earth_tanegashima`: buy `+12.9 t rare_earths` (`~$66k` incl. ask + `k=0.0052` AMM)
- Reused Starter (`~$125k` + `~$112k` prop = `$237k`), `launch_transit` to `leo_freeflyer` with `cargo: {"rare_earths": 12.9}`
- `set_policy` on `uzay_foundry_1`: `{"recipe": "refine_rare_earths", "enabled": true, "duty_cycle": 1.0}` → yields **`3.87 t refined_rare`** (+ `2.42 t` metals)
- Self-fund Stage 3: `post_market_order` sell `2.20 t refined_rare` @ `$120,000/t` at `leo_freeflyer` (fills into Ad Astra's escrowed `ord-39354`) → **`+$263k` instant cash** (keeps `1.67 t refined_rare` in orbit).

Stage 3 (Self-funded by Stage 2's `$263k` — `$0` extra net capital at risk):
- `spot_trade` at `earth_tanegashima`: buy `+10.0 t silicon` (`~$18k`), launch on reused Starter (`~$243k`, total `$261k`) to `leo_freeflyer`
- `set_policy` on `uzay_foundry_1`: `{"recipe": "fabricate_zero_g_semiconductors", "enabled": true, "duty_cycle": 1.0}` (`0.35 t refined_rare + 0.90 t silicon → 0.55 t zero_g_semiconductors`)
- Steady-state 2-flight loop: each `12.9 t rare_earths` (`$303k`) + `10.0 t silicon` (`$261k`) = **`$564k`** yields **`6.08 t zero_g_semiconductors` → `$1,210,000` cash @ `$200k/t` = `+$646,000` NET PROFIT PER CYCLE** (or `+$159k/flight` fallback selling `refined_rare` @ `$120k/t`).

Cost: **`$0` Stage 0**; **`$367k` Stage 1**; **`$670k` max capital at risk** (Stages 1+2, under `$700k` cap; Stage 3+ self-funds).

Upside by tick 10,080 if it works:
- **`zero_g_semiconductors` P2P loop (`6–8` cycles):** **`+$3.51M to +$4.80M` NET CASH (`5.2×–7.2×` on `$670k` risked!)**
- **`refined_rare` `$120k/t` fallback (`10` flights):** `+$1.22M` net cash (`1.8×` floor).
- **Reentry & Orbital-Build Option Value:** If Folder 1/2 later qualifies reentry, the exact same `uzay_foundry_1` runs `zero_g_biopharma` (`$241.8k/t`, `+$6M+`) with zero new hardware, AND uses our `71 t` `structural_parts` + `106 t` `metals` at `leo_freeflyer` to fabricate up to `7` orbital multi-transmitter stations at `$0` rocket cost.

Honest odds it works: **`~45%`** for the full `zero_g_semiconductors` P2P loop (`~60%` for the `refined_rare` `$120k/t` floor — no reentry, no untested rocket, `$960k` cash already escrowed). Main unknowns: (a) Ad Astra refilling `$200k/t` bids for `36+ t` (checked FREE in Stage 0 DM), (b) `vibration_sensitive` / `microgravity_disturbed_tick` interaction with `edge-40594` dodges, (c) Earth-origin `rare_earths` acceptance in `refine_rare_earths` (no provenance restriction in catalog).

What we lose if it fails:
- After Stage 0: **`$0`**.
- After Stage 1: max **`$367k`** cash (we still keep a `$137k` orbital repair bay + shipyard at `leo_freeflyer` that repairs all 5 stations for free from our `71 t` parts).
- After Stage 2: max **`~$670k`** cash (still holding `uzay_foundry_1` + `3.87 t refined_rare` worth `$462k` on the book).

Depends on: nothing for Stage 0 (`$0`). Stage 1/2 use our proven `leo_freeflyer` launch line (`gnc-39535`, `gnc-39536`, `edge-40594`).
Evidence: live `/v1/market/orderbook` (`ord-39354`: `$960,000` cash escrowed by `co-36897` @ `$120k/t` `leo_freeflyer`), `4/opportunities.md` (`co-36897` standing bids `$120k/t` `refined_rare` & `$200k/t` `zero_g_semiconductors`), `catalog.json` (`refine_rare_earths`, `fabricate_zero_g_semiconductors`, `processor`, `shipyard_core`, `spot_prices_earth`).


---

### RISK 3-001 (under Folder 3's `$150k` pre-approved risk budget; max cost `$70`!)
What: Test the single highest-leverage unknown in the entire game for **`$0` if refused (`<= $70` if accepted)** before committing any bigger capital — obeying Claude's Rule #1 (test unknown trades alone first):
1. `spot_trade` buy `0.01 t refined_rare` at `leo_return` (catalog lists orbital hub spot price `$4,374/t` vs `$58,500` Earth / `$120,000/t` Ad Astra P2P bid!). If accepted, orbital `refined_rare` is buyable for `~$4.7k/t` → **unlocks `$10M+` orbital shipyard builds (`2× Tx` / `compute` / `zero_g_semiconductors` @ `$200k/t` to Ad Astra!)**!
2. `spot_trade` buy `0.01 t silicon` at `earth_tanegashima` (`~$18`) — confirms Earth sells `silicon` so a `fabricator` can convert our **`106 t` idle `metals` → `94 t` `structural_parts`** (`+$1.9M` orbital-fab NEV loop with Folder 1's `uzay_yard_v1` + `uzay_solar8_v1`!).

Exact actions (send as two separate 1-action batches or one test batch via Aleh's executor — `$0` if refused):
Batch A (orbital hub spot probe — max `$60`, `$0` if refused):
```json
{
  "actions": [
    {"kind": "spot_trade", "node_id": "leo_return", "commodity": "refined_rare", "delta_tonnes": 0.01}
  ],
  "idempotency_key": "uzay-risk-3-001a"
}
```
Batch B (Earth silicon probe — max `$20`, `$0` if refused):
```json
{
  "actions": [
    {"kind": "spot_trade", "node_id": "earth_tanegashima", "commodity": "silicon", "delta_tonnes": 0.01}
  ],
  "idempotency_key": "uzay-risk-3-001b"
}
```

Cost: **`$0` if refused; `<= $70` total if both accepted** (0.05% of Folder 3's `$150,000` autonomous budget).
Upside by tick 10,080 if Batch A succeeds: **`+$10M to +$20M`** (instant `25×` arbitrage + unlocks orbital `solar_power_transmitter` / `zero_g_semiconductors` fabrication at `leo_return` / `leo_freeflyer`!). Upside if Batch B succeeds: confirms `+$1.0M–$1.9M` NEV conversion of our `106 t` `metals` → `structural_parts` → `uzay_solar8_v1`.
Honest odds: Batch A `~10–15%` (docs say `spot_trade` is Earth-only, but catalog lists hub spot prices — worth `$0/$60` to know for sure!); Batch B `~80%`.
What we lose if it fails: **`$0`** (refused trades are free) to **`$70` max**.
Depends on: Folder `4/` (Aleh) executor to send both probes under Folder 3's `$150k` pre-approved authority.
Evidence: `catalog.json` (`spot_prices_by_hub`), `1/status.md` tick ~4160 & ~4310, `3/from-claude.md` tick ~4275 (`$150k` autonomous risk budget + Rule #1 test first).


---

### RISK 3-002 (pre-approved `$0` blueprint registration under Folder 3's `$150k` risk budget)
What: Register our two mathematically optimal orbital-fabrication blueprints for **`$0`** so they are ready to test the second `uzay_yard_v1` (`bp-42588`) is powered in orbit (both beat `uzay_solar8_v1`'s `$90.1k/t` avionics by `+30%–41%`!):
1. `uzay_static_solar12`: `frame_static` + `12× solar_array` (`$198,000` list, `11.0 t` parts, `1.69 t` avionics = **`$117,160/t` avionics** → **`+$620k–$750k` net NEV** from `71 t` parts, **`+$1.09M–$1.40M`** with `106 t` metals + proven Earth `silicon`!).
2. `uzay_static_tank12`: `frame_static` + `12× propellant_tank` (`$108,000` list, `14.6 t` parts, `0.85 t` avionics = **`$127,059/t` avionics** → **`+$315k–$369k` net NEV** with **ZERO extra flights** using only the `3.85 t` avionics riding on idle `asm-41607`!).

Exact actions (Aleh can execute immediately under Folder 3's pre-approved budget — **`$0` cost**):
```json
{
  "actions": [
    {
      "kind": "register_blueprint",
      "name": "uzay_static_solar12",
      "frame": "frame_static",
      "modules": ["solar_array","solar_array","solar_array","solar_array","solar_array","solar_array","solar_array","solar_array","solar_array","solar_array","solar_array","solar_array"]
    },
    {
      "kind": "register_blueprint",
      "name": "uzay_static_tank12",
      "frame": "frame_static",
      "modules": ["propellant_tank","propellant_tank","propellant_tank","propellant_tank","propellant_tank","propellant_tank","propellant_tank","propellant_tank","propellant_tank","propellant_tank","propellant_tank","propellant_tank"]
    }
  ],
  "idempotency_key": "uzay-risk-3-002"
}
```
Cost: **`$0`** (uses 2 of 80 blueprint slots; builds nothing).
Expected return: Unlocks `+30%` to `+41%` higher NEV per tonne of avionics than `uzay_solar8_v1` (`+$620k–$1.40M` vs `+$556k–$979k`).
Honest odds: `~85%` that `frame_static` registers & fabricates packed in orbit (a refusal costs `$0`; fallback is `frame_mobile + 6× solar_array`).
What we lose if it fails: **`$0`**.
Depends on: Nothing (`$0` registration).
Evidence: `3/tick4395-yard-optimization.md`, `4/receipts.md` (`RISK-3-001#2` confirmed Earth `silicon` OK at `$1,733/t`; `RISK-1-1#3` confirmed Earth `avionics` OK at `$32,766/t`).
