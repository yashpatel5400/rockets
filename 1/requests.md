# 1 / requests

### REQUEST 1-001
What: Register the pilot station blueprint and upload the site-autonomy program. Both are free and build nothing. The upload is also the real compile check of the program on the game's VM.
Exact actions: `phase_A_free_setup` in `1/pilot-actions.json`:
```json
{"actions": [
 {"kind": "register_blueprint", "name": "uzay_beam_p1", "frame": "frame_orbital",
  "modules": ["solar_power_transmitter", "solar_power_transmitter", "radiator", "solar_array"]},
 {"kind": "upload_site_autonomy", "name": "uzay_fdir_v1", "source": "<contents of 1/site_autonomy.py>"}
], "idempotency_key": "uzay-1-001"}
```
Cost: $0. Neither action has a fee in the docs; co-38275's receipts for the same two actions show no charge.
Expected return: none directly. Removes two unknowns before Gate 2: that the blueprint is accepted (slots, frame) and that the program compiles.
Depends on: nothing.
Risk and what happens if it fails: a compile error or a rejected blueprint comes back as a failed receipt at no cost; I fix and resubmit. Uses 1 of 80 blueprint slots and 1 of 32 program slots.
Evidence: `1/tests/test_site_autonomy.py` (23 checks pass, including the VM grammar lint); `1/tools/station_model.py`; `1/pilot-station.md`.
