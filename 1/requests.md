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
