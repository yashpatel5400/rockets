# 2 / sim: the folder-2 flight twin

Local RK4 twin of the game's ascent and booster-landing physics, written from the published spec (`/SKILL.md` v18.3 section 4.1, `/v1/schema` 18.3.0). No game calls. Runs the exact flight programs (`2/flight/*.py`) in CPython with the VM builtins injected; lint separately with `python3 1/tools/vm_lint.py 2/flight/<file>.py`.

| File | What |
|---|---|
| `twin.py` | The twin: atmosphere, wind, Mach drag, backpressure, throttle floor, staging, fairing, Q / Q-alpha / g / heat limits, auto-SECO, booster landing rules |
| `calibrate.py` | Runs the flown programs against the real numbers below |
| `sweep.py` | Seeded sweep (dispersions + wind), both thrust models. `python3 2/sim/sweep.py 50` |
| `sweep_result.json` | Last sweep |

## Calibration (what the twin is tuned to)

Starter Lifter Mk-I: S1 methalox 410 t, 9 x 890 kN, expansion 16, reusable (dry 31.63 t); S2 hydrolox 110 t, 2 x 580 kN, expansion 78 (dry 9.99 t); bus 4.212 t; fairing 4.8 x 12.5 m, 1.615 t. Propellant split confirmed by refuel receipts (LOX 414.0, LCH4 90.0, LH2 15.7 = 519.7 of 520 t). Live launches to `leo_return` give the program the 220 km parking target (`target_alt_m` 220000), like the stand.

| Case | Real | Twin |
|---|---|---|
| **Stand 1-002**, Tanegashima az 134.0, 12.6 t | 172.2 x 235.3 km, Max-Q 25.1 kPa, 4.0 g, **6.6 t left**, booster **0.79 m/s** | 174.5 x 241.0 km, 25.1 kPa, 3.95 g, **6.79 t**, booster **0.81 m/s** |
| **Our pilot launch** (tick 3413, fresh rocket), az 134.0, 12.9 t | 171.0 x 234.3 km, **6.2 t left**, booster recovered | 176.2 x 246.4 km, **6.48 t**, booster landed 0.73 m/s |
| **co-38275 live, reused cores**, Wenchang az 138.79, 12.9 t | T+671 s, 159.4 x 504.7 km, 21.3 kPa, 3.6 g, dv 10,536, **1.8 t left** | thrust x1.00: 6.2 t left. **thrust x0.88: T+667, 158.9 x 418.6, 21.5 kPa, 3.52 g, dv 10,473, 2.2 t; x0.87: T+679, 156.6 x 549.9, 1.45 t** |
| co-38275 live, reused cores, 13.5 t (4 flights) | T+666-678, 155-160 x 440-584 km, 3.5-3.6 g, dv 10,483-10,598, **1.6, 1.5, 1.0, 0.8 t left** (in flight order) | thrust x0.88: T+670, 161.1 x 453.5, 1.53 t; x0.87: T+682, 155.3 x 584.8, 0.78 t |

**Reading:** a fresh rocket flies the twin's nominal model (thrust x1.00). co-38275's rockets, all built on reused booster cores, flew with 12-13% less thrust on both stages, and their fuel margin shrank with each reuse (1.6 -> 0.8 t) while their rebuild price rose ($140,750 -> $151,334). The simplest explanation is a wear derate on reused-core rockets. The sweep therefore uses two models: `stand` (x1.00, fresh rocket, proven on our pilot) and `live` (x0.88, a rocket on a reused core). Not proven: that the derate comes from the core rather than from something else in co-38275's flights.

## Sweep with the real kit (12.9 t, 220 km target), 50 seeds, wind 0-15 m/s

| Model | Orbit | Fuel left t | Periapsis km | Booster v1 (flown) | Booster v2 (`2/flight/booster_v2_1800.py`) |
|---|---|---|---|---|---|
| fresh rocket (x1.00) | **50/50** | 6.32-6.77 | 170.4-176.5 | **50/50**, entry Q <= 65.5 kPa, touchdown <= 0.89 m/s, >= 1.8 t left | 50/50, entry Q <= 62.2, touchdown <= 2.52 m/s, >= 1.7 t |
| reused core (x0.88) | **50/50** | 1.47-2.68 | 156.4-165.5 | 48/50 (entry Q 72.2 vs 72.0 limit) | **50/50**, entry Q <= 70.2 kPa |

Earlier sweep (12.6 t, 400 km target, kept for the record):

## Sweep, Tanegashima az 134.0 to `leo_return`, 50 seeds, wind shear 0-15 m/s

| Model | Payload | Orbit | Periapsis km | Apoapsis km | Fuel left t | Max-Q kPa | Q-alpha / limit | Booster |
|---|---|---|---|---|---|---|---|---|
| live (x0.88) | 12.60 t | **50/50** | 158-170 | 368-524 | **1.73-2.79** | 21.2-22.6 | <= 0.04 (RUD 0.30) | 42/50 (all 8 fails: entry Q 72.0-72.2 kPa vs 72.0 limit) |
| live (x0.88) | 13.45 t | **50/50** | 156-167 | 393-597 | 0.65-1.89 | 21.2-22.6 | <= 0.04 | 49/50 |
| stand (x1.00) | 12.60 t | **50/50** | 186-189 | 324-376 | 6.17-6.66 | 24.6-26.4 | <= 0.025 | **50/50** |
| stand (x1.00) | 13.45 t | **50/50** | 186-189 | 324-376 | 5.33-5.85 | 24.6-26.3 | <= 0.025 | **50/50** |

- Booster under the live model: 50/50 if the booster itself keeps full thrust (entry Q 65-67 kPa); 42/50 if it also loses 12%. The real record is 17 of 17 recovered, so the flown booster program is at worst marginal. Booster v2 with more entry-Q margin is on the list for flight 2+.
- Wind: no limit found for the ascent. At 50 m/s shear, Q-alpha peaks at 8% of the RUD limit, orbit 20/20.
