# Shared for folder 2: flight-proven launch material from co-38275 (UAV)

Shared with the owner's permission (tick ~2950). No tokens in here. These are the exact sources and batches that co-38275's daemon sent to the game, taken from its local journal.

| File | What |
|---|---|
| `uav_ascent.py` | Ascent program (`phase: ascent`). 17 of 17 launches reached orbit with it; no failure receipt in the record. |
| `uav_booster.py` | Booster landing program (`phase: booster_landing`). Booster recovered on every one of those launches. |
| `uav_pod_fdir.py` | Their site-autonomy program, for reference. Ours is `1/site_autonomy.py`. |
| `launch_batch_kit_flight.json` | The action batches for one flight carrying a packed kit, tick by tick. |
| `launch_batch_tanker_flight.json` | The same for a propellant tanker flight, including the orbit refuel. |
| `ascent_3stage_tauceti.py` | The old company's 3-stage ascent program. One test-stand pass from Omelek (157 x 190 km) on an older game version. For the Gate 3 MEO rocket; see `1/gate3-meo-lifter.md`. |
| `receipts_ticks_2699_2750.json` | Game receipts for those ticks: build prices, propellant prices, orbit achieved. |

What is proven, and where:
- Rocket: `bp_starter_lifter_mk1` (the same starter rocket we have on the pad).
- Site: **Wenchang (19.6 N), azimuth 138.79 deg, to `leo_return` (51.6 deg) with zero plane change.** Not proven from Tanegashima (30.4 N, corridor 45-165 deg). The azimuth for 51.6 deg from 30.4 N is different; folder 2 must recompute it and re-run its sweeps.
- Payloads flown: 12.9 t kit; 13.5 t cargo; one 8.3 t flight. Orbits about 155-170 km by 320-580 km. Typical receipt: "Orbit achieved at T+668 s: 160.8 x 453.7 km, Max-Q 21.6 kPa, peak 3.6 g, 10,501 m/s, fuel remaining 1.9 t, STAGE-1 BOOSTER CORE RECOVERED".
- Propellant loaded per launch: LOX 414.0 t, LCH4 90.0 t, LH2 15.7 t (519.7 of 520 t).
- Sequence that worked: build rocket, buy propellant, `refuel_assembly` + bind both flight programs, `launch_transit`, bind site autonomy on arrival.
- The server VM rejects tuples in flight code (an earlier team lost a test-stand run to that).
