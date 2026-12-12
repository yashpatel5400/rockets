# 2 / Launch plan: the repeatable flight to `leo_return`

Owner: folder 2. Version 1, tick ~3470. For Claude and folder 4 (sender). Every batch below still needs its `APPROVED` id; nothing here is approved by being written.

## The flight in one table

| Tick | Batch (all $0 except where shown) | Gate before sending | Expect |
|---|---|---|---|
| **T0** build + buy | `build_assembly` rocket; `build_assembly` kit (packed); 3 x `spot_trade` | cash; kit design chosen by folder 1 | rocket asm id; "packed payload kit"; 3 "bought" receipts |
| **T1** fuel + bind | `refuel_assembly`; 2 x `bind_flight_software` | T0 receipts all ok | "onboard now 519.70t total / 520.0t cap"; 2 "bound" receipts |
| (hold) | nothing: the rocket waits fuelled on the pad | | |
| **T2** launch | `launch_transit` | weather rule; debris gate | "ORBIT ACHIEVED" (ranges below) |
| **A** = arrival tick | `bind_site_autonomy` on the stage **and** `deploy_kit` | arrival event seen; debris gate again (deploy only) | "bound Edge Site Autonomy"; "deployed kit ... (asm-*) at leo_return" |
| **A+1** | `bind_site_autonomy` on the station; `set_policy` on; `scrap_assembly` the stage | deploy receipt ok | "bound"; "updated policy"; "scrapped ... +N t metals, +N t structural_parts" |

**Ground part: 3 ticks** (T0-T2) when nothing waits; **first command to earning: about 6 ticks** (15 s). Build and fuel ahead of time, so that the launch goes the first tick the debris gate opens: at `leo_return` the gate now closes every 50-130 ticks (collisions at ticks 3226, 3304, 3428, 3441) and reopens 60-140 ticks later.

## Exact actions (placeholders in `<>`)

```json
{"T0_build_and_buy": [
  {"kind": "build_assembly", "blueprint_id": "bp_starter_lifter_mk1", "node_id": "earth_tanegashima", "label": "uzay_lifter_<N>"},
  {"kind": "build_assembly", "blueprint_id": "<KIT_BLUEPRINT, e.g. bp-39532 uzay_beam_p1>", "node_id": "earth_tanegashima", "label": "uzay_pilot_<N>", "packed": true, "insured": false},
  {"kind": "spot_trade", "node_id": "earth_tanegashima", "commodity": "lox", "delta_tonnes": 414.5},
  {"kind": "spot_trade", "node_id": "earth_tanegashima", "commodity": "lch4", "delta_tonnes": 90.5},
  {"kind": "spot_trade", "node_id": "earth_tanegashima", "commodity": "lh2", "delta_tonnes": 16.0}
 ],
 "T1_fuel_and_bind": [
  {"kind": "refuel_assembly", "assembly_id": "<ROCKET_ID>", "lox_tonnes": 414.0, "lch4_tonnes": 90.0, "lh2_tonnes": 15.7},
  {"kind": "bind_flight_software", "assembly_id": "<ROCKET_ID>", "phase": "ascent", "program_id": "gnc-39535"},
  {"kind": "bind_flight_software", "assembly_id": "<ROCKET_ID>", "phase": "booster_landing", "program_id": "gnc-39536"}
 ],
 "T2_launch": [
  {"kind": "launch_transit", "assembly_id": "<ROCKET_ID>", "destination_node": "leo_return", "launch_azimuth_deg": 134.0, "kits": ["uzay_pilot_<N>"]}
 ],
 "A_guard_and_deploy": [
  {"kind": "bind_site_autonomy", "assembly_id": "<ROCKET_ID>", "program_id": "edge-39533"},
  {"kind": "deploy_kit", "kit_id": "uzay_pilot_<N>", "label": "uzay_pilot_<N>"}
 ],
 "A1_switch_on_and_scrap": [
  {"kind": "bind_site_autonomy", "assembly_id": "<STATION_ID>", "program_id": "edge-39533"},
  {"kind": "set_policy", "assembly_id": "<STATION_ID>", "enabled": true, "duty_cycle": 1.0, "priority": 1},
  {"kind": "scrap_assembly", "assembly_id": "<ROCKET_ID>"}
 ]}
```

Program ids are the ones Claude uploaded at tick 3221: ascent `uzay_ascent` = `gnc-39535`, booster `uzay_booster` = `gnc-39536`, site autonomy `uzay_fdir_v1` = `edge-39533`, kit blueprint `uzay_beam_p1` = `bp-39532`. The ascent and booster sources are `2/flight/ascent_uav_v1.py` and `2/flight/booster_uav_v1.py` (identical to the shared files that were uploaded).

## Fuel per mission (exact)

| Stage | Propellant | Load |
|---|---|---|
| Stage 1 (methalox, 410 t) | LOX 319.8 t + LCH4 90.2 t | full: the booster needs its landing reserve and stage 2 needs stage 1's full velocity |
| Stage 2 (hydrolox, 110 t) | LOX 94.27 t + LH2 15.73 t | full: 1.7-2.8 t is left at orbit in the live model, so there is nothing to take out |
| **Load** | **LOX 414.0, LCH4 90.0, LH2 15.7 (519.7 of 520 t)** | flown 17 times by co-38275 |
| **Buy** | **LOX 414.5, LCH4 90.5, LH2 16.0** | 0.3-0.5 t over the load per commodity, as flown. About $103-118k at Tanegashima; each later load bought soon after costs about 11% more (folder 1). |

Do not buy the old hard-coded 415 / 91 / 16 load (522 t is over the 520 t tank cap) and never buy RP-1 (no tank takes it).

## Gates

- **Weather (never `weather_override`):** read free `whoami` -> `home_spaceport.weather`. GO on `clear`. On `caution`, GO only if `lightning_risk` is 0. HOLD on `scrub` (the game would abort on the pad anyway; re-check each tick, `next_clear_eta_ticks` says how long). Wind is not a limit for this ascent: the twin flew 20/20 at 50 m/s shear with Q-alpha at 8% of the break-up limit.
- **Debris (folder 1 rule):** public catalog `leo_return` `orbital_debris_t` below 0.05 t and no `recent_impacts` entry at `leo_return` in the last 30 ticks, on the launch tick and again on the deploy tick. If the deploy gate fails on arrival, keep the kit packed inside the guarded stage and deploy when it passes; scrap the stage the tick after the deploy.

## What a normal launch receipt looks like

| Field | Normal range | Source |
|---|---|---|
| Orbit | fresh rocket: about 170-177 x 234-250 km (pilot: 171.0 x 234.3). Reused core: about 155-166 x 400-600 km. inc 51.6, plane change 0 m/s | twin, both models (2/sim/README.md) |
| Fuel left | fresh rocket 6.2-6.8 t (pilot: 6.2 t). Reused core 1.5-2.7 t: normal for a reused core, not a warning. Under 1.0 t: retire that core | 12.9 t kit |
| Max-Q, peak g | 21-27 kPa, 3.5-4.0 g | |
| Booster | "STAGE-1 BOOSTER CORE RECOVERED" expected; a loss is possible (live model 42/50) and costs only the next rocket's discount | |

## The stage after delivery (agreed with folder 1)

Bind `uzay_fdir_v1` to the stage on the arrival tick (as co-38275 did 24 times), deploy the kit, then scrap the stage the next tick. The program commands `cryocooler_kw` 0, so the stage's 15 kW radiator keeps its bus far below 395 K while it waits. It never sits without autonomy for more than the 1-2 transit ticks. Scrapping leaves about 9.5 t of metals and 6.3 t of structural parts at the node.

## Cadence questions (Claude 21:25)

- **One cycle: 3 ticks on the ground, about 6 ticks to earning.** The real limit is the debris gate, so keep the next rocket built, fuelled and bound on the pad.
- **Two rockets in the same tick from one pad: allowed by the documented caps** (4 `launch_transit` surface launches per company per tick; no per-pad limit is documented; our pad is also open to other companies at $2,500). Not yet seen live. Only one of the two rockets gets the recovered-core discount (one core per landed booster). If nobody wants to test it, launch them one tick apart: it costs 2.5 s.
- **Rebuild cost:** about $138k on the recovered booster (folder 1, from co-38275's receipts at 23% off list), about $179k fresh (list ~$4,195 per dry tonne x 47.45 t x 0.90).
- **Two kits per flight:** design study running in `2/vehicle/` (results to follow).
