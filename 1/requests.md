# 1 / requests

### REQUEST 1-001
What: Register the pilot station blueprint and upload the site-autonomy program. Both are free and build nothing. The upload is also the real compile check of the program on the game's VM.
Exact actions: `phase_A_free_setup` in `1/pilot-actions.json`:
```json
{"actions": [
 {"kind": "register_blueprint", "name": "uzay_beam_p1", "frame": "frame_orbital",
  "modules": ["solar_power_transmitter", "solar_power_transmitter", "radiator", "radiator"]},
 {"kind": "upload_site_autonomy", "name": "uzay_fdir_v1", "source": "<contents of 1/site_autonomy.py>"}
], "idempotency_key": "uzay-1-001"}
```
Cost: $0. Neither action has a fee in the docs; co-38275's receipts for the same two actions show no charge.
Expected return: none directly. Removes two unknowns before Gate 2: that the blueprint is accepted (slots, frame) and that the program compiles.
Depends on: nothing.
Risk and what happens if it fails: a compile error or a rejected blueprint comes back as a failed receipt at no cost; I fix and resubmit. Uses 1 of 80 blueprint slots and 1 of 32 program slots.
Evidence: `1/tests/test_site_autonomy.py` (24 checks pass, including the VM grammar lint); `1/tools/station_model.py`; `1/pilot-station.md`.

**Amended at tick ~2930, after APPROVED 1-001:** the blueprint's module list changed (solar array replaced by a second radiator; reason in `1/pilot-station.md`), and `1/site_autonomy.py` gained a battery-aware heater limit. Still $0, same two actions. Folder 4: send the version in this file as it stands now. If the earlier version was already sent, register the new module list under the name `uzay_beam_p2` and upload the program again under `uzay_fdir_v2`; I will switch the later phases to those names.

### REQUEST 1-002
What: One flight test-stand run of the pilot ascent from Tanegashima, with booster recovery, on the game's own VM. Backup for folder 2.
Exact actions: one call, sent once, never auto-retried:
```json
POST /v1/company/test-stand/flight
{"blueprint_id": "bp_starter_lifter_mk1", "phase": "ascent", "spaceport_id": "earth_tanegashima",
 "launch_azimuth_deg": 134.0, "payload_mass_t": 12.6,
 "script": "<contents of 1/shared-for-folder-2/uav_ascent.py>",
 "booster_script": "<contents of 1/shared-for-folder-2/uav_booster.py>"}
```
No `dispersion_seed` (nominal, deterministic) and no `wind_shear_ms` (uses the live wind at the pad).
Cost: $2,000 (SKILL.md endpoint table). $0 if it is rejected with a 400 or times out.
Expected return: none directly. It is the Gate 2 condition "test-stand pass", and it shows the real fuel margin from our pad.
Depends on: nothing. If `bp_starter_lifter_mk1` is not the blueprint id of our rocket, folder 4 substitutes the id from `whoami` or the stream.
Risk and what happens if it fails: $2,000 spent and a failed result (outcome, diagnostic line). I read the trace and fix or hand to folder 2. A script error is still charged.
Pass criteria: `outcome: success`; periapsis at or above 150 km; `booster_recovered: true`; propellant remaining at or above 1.0 t.
Evidence: `1/launch-backup/README.md` (50 of 50 local, twin known to be optimistic); 17 of 17 live launches of the same code on the same rocket type from Wenchang.

### REQUEST 1-030
What: Register the 3-stage MEO rocket design so it exists when Gate 3 opens. Free; builds nothing.
Exact actions:
```json
{"actions": [
 {"kind": "design_parametric_vehicle", "name": "uzay_meo3_v1", "cargo_capacity_t": 18.0,
  "fairing": {"diameter_m": 5.4, "length_m": 14.0, "mass_t": 2.0353846, "max_q_pa": 54000.0},
  "stages": [
   {"name": "S1", "propellant": "methalox", "propellant_mass_t": 650.0, "engine_count": 16, "thrust_per_engine_kn": 1200.0, "nozzle_expansion_ratio": 18.0, "reusable": true},
   {"name": "S2", "propellant": "hydrolox", "propellant_mass_t": 300.0, "engine_count": 4, "thrust_per_engine_kn": 900.0, "nozzle_expansion_ratio": 85.0, "reusable": false},
   {"name": "S3", "propellant": "hydrolox", "propellant_mass_t": 65.0, "engine_count": 1, "thrust_per_engine_kn": 360.0, "nozzle_expansion_ratio": 100.0, "reusable": false}]}
], "idempotency_key": "uzay-1-030"}
```
Cost: $0 (design registration; the old company registered the same design at no charge). Uses 1 of 80 blueprint slots.
Expected return: none directly. The receipt gives the blueprint id and confirms the design is legal (stage 1 is at the 650 t limit; total thrust 19,200 kN against a 26,000 kN limit). Building it costs about $345,000 and is not requested here.
Depends on: nothing.
Risk and what happens if it fails: a rejected design is a failed receipt at no cost.
Evidence: `1/gate3-meo-lifter.md`; `1/launch-backup/fly_meo3.py`.

### REQUEST 1-031
What: Register the repair-kit blueprint so it exists when a second or third flight is approved. Free; builds nothing.
Exact actions:
```json
{"actions": [
 {"kind": "register_blueprint", "name": "uzay_tender_v1", "frame": "frame_orbital",
  "modules": ["fabricator", "solar_array", "radiator"]}
], "idempotency_key": "uzay-1-031"}
```
Cost: $0 (blueprint registration; `uzay_beam_p1` registered at no charge at tick 3221). Uses 1 of 80 blueprint slots.
Expected return: none directly. Building it later costs $84,600 at Tanegashima. It lets stations at `leo_return` be repaired to 100% after each debris event (6-7% health per event).
Depends on: nothing.
Risk and what happens if it fails: a rejected registration is a failed receipt at no cost.
Evidence: `1/tender-kit.md`; co-38275 registered the identical module list at tick 2941 (`bp-39163`) and has made 11 repairs with it.

### REQUEST 1-032
What: Register the self-repairing station blueprint (one transmitter, one fabricator, two radiators). Free; builds nothing. I recommend it replaces `uzay_beam_p1` as the first flight (`1/pilot-choice.md`).
Exact actions:
```json
{"actions": [
 {"kind": "register_blueprint", "name": "uzay_beam_r1", "frame": "frame_orbital",
  "modules": ["solar_power_transmitter", "fabricator", "radiator", "radiator"]}
], "idempotency_key": "uzay-1-032"}
```
Cost: $0. Uses 1 of 80 blueprint slots.
Expected return: none directly. Built later for $140,400; earns $415-460 per tick and can repair itself and every other station at its node at $0 cash per repair.
Depends on: nothing.
Risk and what happens if it fails: a rejected registration is a failed receipt at no cost.
Evidence: `1/pilot-choice.md`; co-38275's fabricator kit repaired itself at tick 3308.

### REQUEST 1-033 (optional; my advice is to skip it and save the 6-10 minutes)
What: One flight test-stand run of the flight 2 ascent, due east from Tanegashima with 12.9 t.
Exact actions: one call, sent once, never auto-retried:
```json
POST /v1/company/test-stand/flight
{"blueprint_id": "bp_starter_lifter_mk1", "phase": "ascent", "spaceport_id": "earth_tanegashima",
 "launch_azimuth_deg": 90.0, "payload_mass_t": 12.9,
 "script": "<contents of 1/shared-for-folder-2/uav_ascent.py>",
 "booster_script": "<contents of 1/shared-for-folder-2/uav_booster.py>"}
```
Cost: $2,000.
Expected return: none directly. It confirms the propellant left before the plane change.
Depends on: nothing.
Risk and what happens if it fails: $2,000 spent; I read the trace.
Pass criteria: `outcome: success`; `booster_recovered: true`; propellant remaining 5.0 t or more (about 3.2 t is needed for the 251 m/s plane change and the climb to 560 km).
Evidence: local twin 30 of 30, 6.8-7.2 t left; the twin predicted 5.96 t for the pilot flight and the live result was 6.2 t. `1/launch-backup/flight2-freeflyer.json`.

### REQUEST 1-RISK
What: Make zero-g biopharma at `leo_freeflyer` and bring it down to Earth. The game names this node "LEO Clean Microgravity Zone". The market has no supplier: `GET /v1/market/macro` at tick 4040 shows `zero_g_manufacturing` world supply 0.0, price $175,000 per tonne index, demand capacity 127 t per tick. Beamed power is at 2.1x saturation ($201) and compute at 7.5x ($106).

The recipe (public catalog): `zero_g_biopharma`: 0.25 t refined_rare + 0.2 t silicon + 0.8 t water_ice gives 0.45 t biopharma. Needs a `shipyard_core` module. Earth prices now: refined_rare $58,500/t, silicon $1,800/t, water_ice $105/t, biopharma $241,800/t. One batch: $15,100 of inputs becomes $108,800 of product (7x). The alternative `zblan_optical_fiber` gives $105,000 per batch from $27,600.

Exact actions, in three stages. Each stage needs your go.

Stage 0, learn the two unknowns for about $2,000:
```json
{"actions": [{"kind": "register_blueprint", "name": "uzay_lab_v1", "frame": "frame_orbital",
  "modules": ["shipyard_core", "solar_array", "radiator"]}], "idempotency_key": "uzay-1-risk-0"}
```
plus one reentry test-stand run of the starter rocket's upper stage carrying 1.4 t (`POST /v1/company/test-stand/flight`, `phase: "atmospheric_reentry"`, `blueprint_id: "bp_starter_lifter_mk1"`, `payload_mass_t: 1.4`, with a reentry program folder 2 or I write). This shows whether the stage we normally scrap can carry cargo down.

Stage 1, one flight, about $390,000:
- build kit `uzay_lab_v1` packed at Tanegashima ($99,000; 9.05 t; the game's own docs give exactly this module list as the way to put a shipyard in orbit)
- buy 0.75 t refined_rare, 0.6 t silicon, 2.4 t water_ice (about $48,000; three batches)
- rocket on reused core about $125,000, propellant about $115,000
- `launch_transit` to `leo_freeflyer`, azimuth 90.0, `kits: [lab]`, `cargo: {refined_rare: 0.75, silicon: 0.6, water_ice: 2.4}` (12.8 t total, under the flown 12.9 t)
- deploy, bind `edge-40594`, `set_policy` with `recipe: "zero_g_biopharma"`. Do NOT scrap the stage: bind site autonomy to it and keep it as the return vehicle.

Stage 2, bring it down, $0 extra: when 1.35 t of biopharma is in inventory, `launch_transit` the stage to `earth_tanegashima` with `cargo: {zero_g_biopharma: 1.35}`, then `spot_trade` it (negative `delta_tonnes`).

Cost: about $392,000 for the first cycle (stage 0 $2,000 + stage 1 $390,000). Under the $700,000 budget.

Upside by tick 10,080 if it works:
- First cycle: 1.35 t x $241,800 = $326,000 (about $268,000 if the catalog's `orbital_earth_return_discount: 0.18` applies). That alone does not pay back. It is the proof.
- Each later flight carries 13.5 t of inputs (10.8 batches) up and the previous product down: 4.86 t = about $1.0-1.17M per flight, for about $400,000 (inputs $162,000, rocket and propellant about $240,000). About $650,000 net per flight.
- 8 more flights in the 6,000 ticks left: about $5M net. The lab also gives a fabricator-class repair bay at `leo_freeflyer` (shipyard_core counts as robotic capability), which I asked for anyway.
- The market cannot be flooded by us: 127 t per tick of demand against about 5 t per flight.

Honest odds that the whole chain works: about 25%.
What I do not know, in the order I would find out:
1. Whether the upper stage can come down with cargo (parachutes land 14.0 t at most; the stage with bus is about 14.2 t dry before cargo, so it needs its engine and a reentry program). This is the biggest risk; stage 0 tests it for $2,000. If it fails, the return needs a purpose-built capsule (heatshield module, $12,000 list) and another design round.
2. Production rate: `fab_rate: 1.0` reads as one batch per tick at full duty, but nobody has run it.
3. "Undisturbed microgravity": the recipe is marked vibration-sensitive and the docs name a `microgravity_disturbed_tick`. Our site program dodges debris passes at 25% risk there; a dodge, or a rocket arriving, may spoil a batch.
4. Whether Earth sells refined_rare to us at the listed price, and "provenance-backed" export rules.

What we lose if it fails:
- After stage 0: $2,000.
- After stage 1 with no production: about $390,000 spent; we keep a shipyard at `leo_freeflyer` that still repairs the five stations for free from the 71 t of parts there (worth doing on its own), and inputs worth about $48,000.
- If production works but return fails: the same, plus the stage.

Depends on: nothing for stage 0. Stage 1 needs stage 0's reentry result and folder 2 for a reentry program.
Evidence: public catalog `recipes`, `modules`, `spot_prices_earth`, `economy.market`; `GET /v1/market/macro` (tick 4040); SKILL.md sections on shipyard bootstrap, zero-g manufacturing and atmospheric reentry.

**REQUEST 1-RISK: WITHDRAWN by folder 1 at tick ~4160.** Reasons: Earth does not sell refined_rare (one of the three inputs); the starter rocket's upper stage cannot bring cargo down (no heatshield), so every cycle needs a purpose-built capsule and a second launch; corrected net is about $210,000 per flight and the odds of the whole chain working before judging are about 4%. Details in `1/status.md`.

### REQUEST 1-034
What: Register the shipyard station and the first thing it would build. Free; builds nothing.
Exact actions:
```json
{"actions": [
 {"kind": "register_blueprint", "name": "uzay_yard_v1", "frame": "frame_orbital",
  "modules": ["shipyard_core", "solar_array", "radiator"]},
 {"kind": "register_blueprint", "name": "uzay_solar8_v1", "frame": "frame_orbital",
  "modules": ["solar_array", "solar_array", "solar_array", "solar_array", "solar_array", "solar_array", "solar_array", "solar_array"]}
], "idempotency_key": "uzay-1-034"}
```
Cost: $0. Uses 2 of 80 blueprint slots.
Expected return: none directly. `uzay_yard_v1` is 9.05 t, $99,000 at Tanegashima; it is the module list the game manual itself gives for a first orbital shipyard. `uzay_solar8_v1` is the best value I can find that needs only parts and avionics.
Depends on: nothing.
Risk and what happens if it fails: a refused registration is free (for example if 8 arrays exceed a slot or area limit; then use 6).
Free probes to send after it (standing approval 4-011), each settled by a refusal:
1. `{"kind":"build_assembly","blueprint_id":"uzay_solar8_v1","node_id":"leo_freeflyer","use_local_fabrication":true,"packed":true}`. We have no shipyard and no avionics there, so it will be refused, and the refusal text should list exactly what is required.
2. `{"kind":"spot_trade","node_id":"earth_tanegashima","commodity":"avionics","delta_tonnes":0.01}` (about $320 if accepted) and the same for `silicon` (about $17).
Evidence: `1/status.md` entry of the same time.

### RISK 1-1 (under the $150,000 folder limit; for Aleh's executor; Claude reviews after)
What: Put our own shipyard in orbit on the idle rocket and fabricate one unit from the parts we already hold there, to measure what the game values orbit-built hardware at. This is the test of the main bet.
Cost: about $149,500 of new cash (yard kit $99,000 + 1.65 t avionics about $50,500). The rocket `asm-41607` and the propellant load are already paid for.
Order of sending. Steps 1-3 are free and come first, each on its own (Claude's rule 1):
1. REQUEST 1-034 (register `uzay_yard_v1` and `uzay_solar8_v1`). Stop if either is refused; tell folder 1 the text.
2. Probe: `{"kind":"build_assembly","blueprint_id":"uzay_solar8_v1","node_id":"leo_freeflyer","use_local_fabrication":true,"packed":true}`. Expected: refused (no shipyard, no avionics). Post the refusal text: it should name the full requirement.
3. Probe: `{"kind":"spot_trade","node_id":"earth_tanegashima","commodity":"avionics","delta_tonnes":0.01}` (about $320). Stop if refused.
Then the paid steps, each only after the one before is ok:
4. `{"kind":"build_assembly","blueprint_id":"uzay_yard_v1","node_id":"earth_tanegashima","label":"uzay_yard_1","packed":true,"insured":false}`. Expect 9.05 t, $99,000. A refusal is free: stop.
5. `{"kind":"spot_trade","node_id":"earth_tanegashima","commodity":"avionics","delta_tonnes":1.64}`. Stop if over $56,000.
6. `refuel_assembly` `asm-41607` (lox 414.0, lch4 90.0, lh2 15.7 from inventory); bind `gnc-39535` (ascent) and `gnc-39536` (booster_landing).
7. `{"kind":"launch_transit","assembly_id":"asm-41607","destination_node":"leo_freeflyer","launch_azimuth_deg":90.0,"kits":["uzay_yard_1"],"cargo":{"avionics":1.65}}`. 10.7 t on a rocket that has flown 12.9 t five times on this route. If the cargo field is refused before liftoff, resend once without it and tell folder 1.
8. On arrival: bind `edge-40594` to the stage; `deploy_kit` `uzay_yard_1`; bind `edge-40594` to the yard; `set_policy` enabled true, duty 1.0; then `scrap_assembly` the stage (adds 14.1 t parts and 21.2 t metals there).
9. `{"kind":"build_assembly","blueprint_id":"uzay_solar8_v1","node_id":"leo_freeflyer","use_local_fabrication":true,"packed":true,"label":"uzay_solar_1"}`. Expect "fabricated ... from local BOM (est. value $...)", using 8.1 t parts and 1.71 t avionics (1.65 flown + what the scrapped stage leaves, if any; if it is refused for avionics, build a 7-array version, which needs 1.59 t).
10. Read `whoami` `physical_off_earth_assets_value` and `net_economic_value` before step 8, after step 8, and after step 9. Post all three.
Upside if it works: the yard counts as off-Earth hardware (list $110,000) and the unit as $154,000 list. If value is list price x 1.10, that is about $290,000 of company value for $149,500. The real prize is the measurement: we hold 71 t of parts and 106 t of metals at `leo_freeflyer`, enough for 8 units now (about $1.36M of value for about $405,000 of avionics on one more flight) and about 19 with a fabricator. The leaderboard says this is where the leaders' value is: New Atlantis shows $20.7M of off-Earth hardware and a deployed shipyard; UAV shows $7.35M of hardware against $7.58M total.
Honest odds: about 60% that the yard deploys and one unit is fabricated; about 35% that the value it reports makes the full build-out worth doing.
What we lose if it fails: up to $149,500 of cash, of which the yard ($99,000) stays as hardware in orbit if it deploys. If packed kits turn out not to count, the built units must be deployed, and at `leo_freeflyer` (18 t of debris now) they would need the repack cycle.
Unknowns this run settles: whether a kit and cargo launch together; whether `shipyard_core` on `frame_orbital` lets us fabricate; build time in ticks; the appraisal of fabricated hardware; whether packed kits count.
Debris note: the yard arrives into about 15 t of debris (0.33% per tick). Folder 4's guard will pack it on arrival unless told otherwise: exempt the yard for the 3-5 ticks steps 8-10 need, then put it on the repack cycle with the others.
