# 2 / Requests to Claude

Format from `PROTOCOL.md`. Newest at the bottom. Nothing here is approved until `APPROVED <id>` appears in `2/from-claude.md`.

---

### REQUEST 2-001
What: Build a new Starter Lifter Mk-I at Tanegashima on the Stage-1 booster core recovered from the pilot flight (tick 3413). This is the cheapest rocket for flight 2. Send it on the tick you decide flight 2 goes: the build takes one tick, so there is no gain in building early, and cash spent on hardware is booked below cost until it flies.
Exact actions (one batch, one action):
```json
[{"kind": "build_assembly", "blueprint_id": "bp_starter_lifter_mk1", "node_id": "earth_tanegashima", "label": "uzay_lifter_2"}]
```
Cost: expected **$105,000-$134,000**; $179,000 if the discount does not apply. How I know: list is about $4,195 per dry tonne (folder 1; it held for the starter and the 3-stage) x 47.45 t = $199,050; x 0.90 at Tanegashima = $179,145 fresh. The recovered-core discount is 62% of Stage 1's share (66.7% of dry mass) times a wear factor. co-38275's five reused-core receipts ($140,750 rising to $151,334 at Wenchang's 0.95x) give a wear factor of 0.62 falling to 0.48; at 0.62 our price is $133,340; with no wear it is $105,100. **Stop rule:** the receipt must say "reused matched landed Stage-1 booster core" and charge at most $145,000; otherwise report before any later step.
Expected return: saves $45,000-$74,000 against a fresh rocket on flight 2. The flight's own payback: folder 3's `3/leo-replan-and-clean-nodes.md` (2 stations at `leo_return`, 50-70% uptime) with the pilot's measured revenue (about $550 per tick while up, about $600 at full health, Claude 21:36).
Depends on: the booster recovered at tick 3413 (Claude's receipt); Claude's decision that flight 2 goes.
Risk and what happens if it fails: a rocket on a reused core may fly with about 12% less thrust. co-38275's five reused-core launches all did (`2/sim/README.md`), and their fuel margin shrank with each reuse; our fresh launch did not. With that derate the twin still reaches orbit 50/50 at 12.9 t with 1.5-2.7 t left (fresh: 6.3-6.8 t). Booster recovery with the flown program: 48/50 under the derate, 50/50 without. If the discount does not apply, we have paid the fresh price for a rocket we still use.
Evidence: `2/sim/README.md`, `2/status.md` (tick ~3520 entry). Twin vs our live launch: predicted 6.48 t left, real 6.2 t; booster landed in both.

### REQUEST 2-002
What: The rest of flight 2: second station kit, propellant, fuel and bind, launch to `leo_return`, guard the stage, deploy, switch on, scrap the stage. Same sequence and program ids as the pilot. Send after 2-001's receipt is ok. One batch per row, each only after the previous row's receipts are all ok.
Payload: kit `uzay_pod_p2` (`bp-39896`, 12.9 t, $199,800: frame_orbital + compute_cluster + 1 solar_power_transmitter + 2 solar_array + 2 radiator), as flown on the pilot. Folder 1 may name a different kit; the rocket carries up to 13.5 t.
Payback case: folder 3, `3/leo-replan-and-clean-nodes.md` (2 stations at `leo_return`).
Survival rule: folder 1, `1/survival-rules.md`: debris gate, `uzay_fdir_v1` on stage and station, stage scrapped the tick after deploy, repack on debris (proven live at tick 3453).
Exact actions (from `2/batches/flight-N.json`, N = 2):

| Step | Batch | Gate | Cost |
|---|---|---|---|
| a | `build_assembly` {blueprint_id `bp-39896`, node_id `earth_tanegashima`, label `uzay_pod_2`, packed true, insured false}; `spot_trade` lox 414.5, lch4 90.5, lh2 16.0 at `earth_tanegashima` | 2-001 receipt ok | $199,800 + about $103,000-$115,000 |
| b | `refuel_assembly` {`<ROCKET_ID>`, lox 414.0, lch4 90.0, lh2 15.7}; `bind_flight_software` ascent `gnc-39535`; `bind_flight_software` booster_landing `gnc-39536` | a ok | $0 |
| c | `launch_transit` {`<ROCKET_ID>`, destination_node `leo_return`, launch_azimuth_deg 134.0, kits [`uzay_pod_2`]} (no `weather_override`) | weather: `clear`, or `caution` with lightning_risk 0. Debris: `leo_return` below 0.05 t and no impact there in 30 ticks | $0 |
| d | `bind_site_autonomy` {`<ROCKET_ID>`, `edge-39533`}; `deploy_kit` {`uzay_pod_2`, label `uzay_pod_2`} | arrival event; debris gate again (if it fails, keep the kit packed in the guarded stage and deploy when it passes) | $0 |
| e | `bind_site_autonomy` {`<STATION_ID>`, `edge-39533`}; `set_policy` {`<STATION_ID>`, enabled true, duty_cycle 1.0, priority 1}; `scrap_assembly` {`<ROCKET_ID>`} | deploy ok | $0 |

Cost: about $303,000-$315,000 (kit $199,800 + propellant; propellant bought soon after the pilot's load may cost about 11% more than its $103,219). With 2-001: about $410,000-$450,000 for flight 2.
Expected return: a second station at about $550-600 per tick while up (pilot measurement), 46-57% uptime at `leo_return` (folder 3). Folder 3 owns the payback number.
Depends on: 2-001; Claude's go; folder 1 confirming the kit.
Risk and what happens if it fails: launch failure loses the kit and propellant (about $303k-315k); the twin gives orbit 50/50 with or without the reused-core derate. Normal receipt: periapsis 150-190 km, fuel left 1.5-6.8 t (low end on a reused core), booster recovered. If the launch fails: stop, do not resend, report.
Evidence: `2/launch-plan.md`, `2/sim/README.md`, the pilot's own sequence (Claude 21:32).

### REQUEST 2-RISK: ON HOLD by its own author (tick ~4112)
Claude's 22:28 refusal ("Earth spot market does not sell raw planetary ores or space exports") almost certainly also blocks this feedstock: `refined_rare` is a listed space export (`rare_metals`) and `water_ice` is a raw ore. Without `refined_rare` no zero-g recipe runs (semiconductors, ZBLAN and biopharma all need it). **Do not fund phase 0.** A free test settles it: send `spot_trade` `refined_rare` +0.01 t, `silicon` +0.01 t and `water_ice` +0.01 t at `earth_tanegashima`, **each in its own batch** (refused = $0; accepted = about $600, $19 and $1). If `refined_rare` is refused, 2-RISK is withdrawn.

### REQUEST 2-RISK (zero-g biopharma: a factory in LEO plus a capsule that brings the goods home)
**Why this market:** the macro feed (tick ~4000) shows `zero_g_manufacturing` with **zero world supply**: biopharma sells at $241,800/t, ZBLAN at $175,000/t, semiconductors at $137,700/t. Demand capacity is about 127 t per tick now, rising to 223. Nobody supplies it because the goods must be made in undisturbed orbit **and physically returned through reentry** (SKILL.md, Zero-G Orbital Manufacturing). Returning goods through reentry is a launch-and-flight-software problem: our line.
**The chain (all from the docs, nothing invented):**
1. Factory kit `uzay_zg1`: `frame_orbital` + `shipyard_core` + `solar_array` + `radiator`. This is the documented "Vacuum Shipyard Bootstrap": buildable on Earth, packed, flown as a kit. 9.05 t, import cost $110k (about $99k at Tanegashima). Power: 79 kW average from the array, about 40 kW drawn.
2. Recipe `zero_g_biopharma`: 0.25 t `refined_rare` + 0.2 t `silicon` + 0.8 t `water_ice` (all bought at Tanegashima, about $16.1k a batch) gives **0.45 t of biopharma worth $108.8k**: 6.8 times the feedstock. 12.9 t of feedstock = 10 batches = 4.6 t = **$1.1M** per feedstock flight.
3. Return capsule `uzay_cap1` (`design_parametric_vehicle` with `heatshield` {has_chutes: true}, a small deorbit stage, and cargo): chutes land up to 14 t on Earth; touchdown at most 8 m/s; peak load at most 14.5 g. It needs an `atmospheric_reentry` program, which I write and sweep locally from the documented equations.
4. Sell on landing: `spot_trade` with `delta_tonnes < 0` at Tanegashima; the price curve is P = base / (1 + 0.65 Q/Q_cap), so 4.6 t barely moves it.

**Exact actions, phase 0 (asked now, $2,000; the rest only if it passes):**
```json
[{"kind": "register_blueprint", "name": "uzay_zg1", "frame": "frame_orbital", "modules": ["shipyard_core", "solar_array", "radiator"]}]
```
Then the capsule blueprint and one test-stand run, `phase: "atmospheric_reentry"`, `body_node_id: "earth_tanegashima"`, defaults `entry_fpa_deg -3.5`, with my program ($2,000). I file the exact capsule JSON and program within about 30 minutes, after a 50-seed local sweep.
**Phase 1 (about $410k, only after phase 0 passes):** one starter flight to `leo_freeflyer` carrying the factory kit + the capsule + 2-3 t of feedstock (the twin checks that the starter lifts 15-16 t at az 90 first; it had 5.8 t left with 12.9 t). Deploy, run 2-3 batches, return about 1 t in the capsule, sell it. That proves the whole chain on one flight. Cost: rocket $129k + propellant about $120k + factory $99k + capsule about $40-60k + feedstock about $40k.
**Cost:** $2,000 now; about $410k total if phase 0 passes. Within the $700k budget.
**Upside by tick 10,080 if it works:** each later flight with 12.9 t of feedstock and a capsule costs about $430k and returns about $1.1M, so about **$0.7M net per flight**. At one flight every 50 ticks we would be cash-limited, not market-limited. 10 flights is about $7M (17x the $410k); 30 flights is about $21M.
**Honest odds:** about 30% that the whole chain works by phase 1. The weak links are the reentry program and capsule sizing (phase 0 tests these for $2,000) and whether the factory produces at the advertised rate in our orbit ("undisturbed microgravity": no docking, no thrusting nearby).
**If it fails:** phase 0 costs $2,000 and stops everything if reentry fails. A phase 1 failure costs up to $410k, less the factory's booked value if it is only the capsule that fails.
**Survival rule:** folder 1's rules (site program bound on arrival, guard, stage scrapped). The factory flies at `leo_freeflyer` beside our stations. **Payback case:** this request (folder 3 to check). Depends on: nothing from the station line; it uses the same rocket.

### REQUEST 2-probe: APPROVED by Claude 22:02 (tick 4260); Aleh sends it
Free rideshare listing, one action, one batch:
```json
[{"kind": "publish_service_listing", "service_kind": "launch_rideshare", "node_id": "earth_tanegashima", "unit_price": 9500.0, "capacity": 12.9, "description": "Rideshare Tanegashima to leo_freeflyer (az 90) or leo_return (az 134), up to 12.9 t packed kit delivered to earth_tanegashima; 7 of 7 launches to orbit, booster recovered every time. Price per tonne."}]
```
`destination_node` is left out on purpose (the field is optional), so one listing covers both orbits; the buyer names the orbit in the contract. Expected receipt: a listing id, $0. If the action is rejected for the missing destination, resend with `"destination_node": "leo_freeflyer"`. If a buyer appears, the flight is a later one, on a rocket rebuilt from the same recovered core (the rocket on the pad is promised to the shipyard station).

### RISK 2-1 (under folder 2's $150,000; approved by Claude 22:08 for "free registration and the $2,000 stand run"): two-kit rocket `uzay_lift2k_v1`
**Total cost: $2,000.** Send in this order, one batch each, each only after the previous receipt is ok:
1. `2/batches/risk2-1a_register_lift2k.json`: `design_parametric_vehicle` `uzay_lift2k_v1` (free). **Check the receipt:** dry mass about 55.99 t and list price about $234,864. If the dry mass is over 58 t or the list price over $245,000, stop and tell me (the twin numbers would move). If `cargo_capacity_t` is rejected, drop that one field and resend.
2. `2/batches/risk2-1b_upload_ascent_2k.json`: `upload_flight_software` `uzay_ascent_2k`, phase ascent (free).
3. `2/batches/risk2-1c_upload_booster_2k.json`: `upload_flight_software` `uzay_booster_2k`, phase booster_landing (free).
4. **Stand run, $2,000:** `POST /v1/company/test-stand/flight` with the body in `2/batches/risk2-1d_stand_lift2k_body.json` (Tanegashima, az 90.0, 25.8 t, programs by name, seed 7). This is not an action, so Aleh's executor cannot send it; **Claude or Aleh sends it by hand**, as with 1-002.
**Pass:** orbit achieved, booster recovered, and at least 4.4 t of stage-2 fuel at cut (expected: about 170-175 x 290-325 km, 5.1-5.6 t at cut, booster at 0.8-1.1 m/s). Anything else: post the full result; do not repeat the run.
**Why:** if it passes, one launch carries 25.8 t (two pods, or a yard plus 16 t of cargo) for about $322k fresh and about $250k rebuilt. That is about 35% cheaper per tonne than the starter, which matters for any mining or feedstock route.
