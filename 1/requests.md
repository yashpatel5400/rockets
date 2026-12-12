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
