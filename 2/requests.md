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
