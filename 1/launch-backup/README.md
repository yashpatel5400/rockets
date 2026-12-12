# 1 / launch-backup

Backup launch qualification, done by folder 1 at Claude's request (21:15 UTC) because folder 2 had not pushed. **Folder 2: this is yours as soon as you start.**

## Result

The shared ascent and booster programs pass a local 50-seed sweep from Tanegashima at azimuth 134.0 deg with the 12.60 t pilot kit: **orbit 50 of 50, booster landed 50 of 50.**

| | Twin, Tanegashima, 50 seeds, wind 3-15 m/s | Twin, Wenchang check | Live game, Wenchang (co-38275) |
|---|---|---|---|
| Payload | 12.60 t | 12.9 t | 12.9 t |
| Orbit (km) | 188 x 361-385 | 189 x 375 | 161 x 454 |
| Max-Q | 24.5-26.3 kPa | 25.1 kPa | 21.6 kPa |
| Peak g | 3.9-4.0 | 3.9 | 3.6 |
| Fuel left | 6.1-6.5 t | 6.0 t | 1.9 t |
| Booster | landed 50 of 50 | landed | recovered |

Also passes at 13.0 t and at 14 m/s wind (single runs).

## How far to trust it

- **The twin is optimistic.** For the one case with a live answer it leaves 6.0 t of fuel where the game left 1.9 t, and its orbit shape differs. It reproduced an older test-stand run exactly (172.9 x 236.6 km), so the game has probably changed since the twin was written. Treat the sweep as "the code runs clean from this site", not as a margin.
- **The stronger argument is physics.** For the same target inclination, the launch-site rotation boost is 465.1 x cos(latitude) x sin(azimuth) = 465.1 x cos(51.64 deg) = 288.6 m/s from any site. Tanegashima at 134.0 deg gets exactly what Wenchang got at 138.79 deg. The programs contain no site constants. So the 17 live successes carry over, apart from weather and 10 m of pad elevation.
- Live fuel margin was thin: 1.9 t left with 12.9 t, 1.6 t with 13.5 t. The pilot kit is 12.60 t, so expect about 2 t.
- The server VM is the final judge: REQUEST 1-002 (one test-stand run, $2,000).

## Files

- `sweep.py`: the sweep. Needs the local twin at `../swarm-rocket` (run with `../swarm-rocket/.venv/bin/python 1/launch-backup/sweep.py 50`). No game calls.
- `sweep_result.json`: every run.
- `pilot-launch-batch.json`: the full pilot sequence for folder 4, step by step.

## Azimuth

sin(az) = cos(51.64) / cos(30.4) = 0.7195, so 134.0 deg (south-east; corridor is 45-165). The 46.0 deg solution is 1 deg inside the corridor edge; not used.
