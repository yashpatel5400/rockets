# 2 / sim: the folder-2 flight twin

Local RK4 twin of the game's ascent and booster-landing physics, written from the published spec (`/SKILL.md` v18.3 section 4.1, `/v1/schema` 18.3.0). No game calls. Runs the exact flight programs (`2/flight/*.py`) in CPython with the VM builtins injected; lint separately with `python3 1/tools/vm_lint.py 2/flight/<file>.py`.

| File | What |
|---|---|
| `twin.py` | The twin: atmosphere, wind, Mach drag, backpressure, throttle floor, staging, fairing, Q / Q-alpha / g / heat limits, auto-SECO, booster landing rules |
| `calibrate.py` | Runs the flown programs against the real numbers below |
| `sweep.py` | Seeded sweep (dispersions + wind), both thrust models. `python3 2/sim/sweep.py 50` |
| `sweep_result.json` | Last sweep |

## Calibration (what the twin is tuned to)

Starter Lifter Mk-I: S1 methalox 410 t, 9 x 890 kN, expansion 16, reusable (dry 31.63 t); S2 hydrolox 110 t, 2 x 580 kN, expansion 78 (dry 9.99 t); bus 4.212 t; fairing 4.8 x 12.5 m, 1.615 t. Propellant split confirmed by refuel receipts (LOX 414.0, LCH4 90.0, LH2 15.7 = 519.7 of 520 t).

| Case | Real | Twin |
|---|---|---|
| **Stand 1-002**, Tanegashima az 134.0, 12.6 t, 220 km stand target | 172.2 x 235.3 km, Max-Q 25.1 kPa, 4.0 g, **6.6 t left**, booster landed **0.79 m/s** | 174.5 x 241.0 km, 25.1 kPa, 3.95 g, **6.79 t**, booster **0.81 m/s** |
| **co-38275 live**, Wenchang az 138.79, 12.9 t, to `leo_return` | T+671 s, 159.4 x 504.7 km, 21.3 kPa, 3.6 g, dv 10,536, **1.8 t left** | thrust x1.00: T+570, 188 x 350, 25.1 kPa, 3.95 g, 6.1 t. **thrust x0.88: T+668, 162 x 441, 21.5 kPa, 3.52 g, dv 10,497, 2.0 t** |

The stand and co-38275's live launches do **not** fly the same vehicle performance. Every live signature (longer burn, lower Max-Q, lower peak g, more delta-v spent, less fuel left) is reproduced by **12% less thrust on both stages**; S1-only or S2-only loss does not fit, so it is not booster-core wear. Cause unknown. So the sweep brackets reality with two models: `stand` (x1.00) and `live` (x0.88). Our own pilot receipt will say which applies to our rocket.

Note: with the 400 km target alone (thrust x1.00) the twin gives 188 x 350 km and 6.1 t, so the target altitude is not what makes live flights different (correcting my first guess in `2/status.md`).

## Sweep, Tanegashima az 134.0 to `leo_return`, 50 seeds, wind shear 0-15 m/s

| Model | Payload | Orbit | Periapsis km | Apoapsis km | Fuel left t | Max-Q kPa | Q-alpha / limit | Booster |
|---|---|---|---|---|---|---|---|---|
| live (x0.88) | 12.60 t | **50/50** | 158-170 | 368-524 | **1.73-2.79** | 21.2-22.6 | <= 0.04 (RUD 0.30) | 42/50 (all 8 fails: entry Q 72.0-72.2 kPa vs 72.0 limit) |
| live (x0.88) | 13.45 t | **50/50** | 156-167 | 393-597 | 0.65-1.89 | 21.2-22.6 | <= 0.04 | 49/50 |
| stand (x1.00) | 12.60 t | **50/50** | 186-189 | 324-376 | 6.17-6.66 | 24.6-26.4 | <= 0.025 | **50/50** |
| stand (x1.00) | 13.45 t | **50/50** | 186-189 | 324-376 | 5.33-5.85 | 24.6-26.3 | <= 0.025 | **50/50** |

- Booster under the live model: 50/50 if the booster itself keeps full thrust (entry Q 65-67 kPa); 42/50 if it also loses 12%. The real record is 17 of 17 recovered, so the flown booster program is at worst marginal. Booster v2 with more entry-Q margin is on the list for flight 2+.
- Wind: no limit found for the ascent. At 50 m/s shear, Q-alpha peaks at 8% of the RUD limit, orbit 20/20.
