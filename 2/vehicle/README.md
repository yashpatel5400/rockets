# 2 / vehicle: a rocket that carries 2 or 3 kits per flight

Local study only: no game calls. Mission (lead update): `leo_freeflyer` (560 km, 28.5 deg) from Tanegashima, launch az 90.0, 220 km parking target (matched our real launches), then the game charges stage 2 a 258 m/s plane change. Kit 12.9 t (`uzay_pod_p2`). Kit price ($199,800) is excluded from every number below.

## Answer

**Yes. Both designs beat the $212,098-per-kit bar, even on a fresh first flight.**

| | Per kit, fresh rocket | Per kit, rebuilt on its own core | Per kit, rebuild at the 20%-off floor | One flight, fresh |
|---|---|---|---|---|
| Bar: starter rebuilt on a recovered core (real) | | **$212,098** | | |
| **uzay_lift2k_v1** (2 kits, 25.8 t) | **$161,127 (-24%)** | **$125,419 (-41%)** | $139,990 (-34%) | $322,255 (limit $424,000) |
| **uzay_lift3k_v1** (3 kits, 38.7 t) | $145,236 (-32%) | $112,479 (-47%) | $126,614 (-40%) | $435,707 |
| uzay_lift3k_v1 with only 2 kits | $217,854 (+3%, fails the bar) | $168,718 (-20%) | $189,922 (-10%) | |

**Recommendation**
1. Flight 6 (two kits): **uzay_lift2k_v1**. It clears the bar fresh by $50,971 per kit.
2. Use uzay_lift3k_v1 only when 3 kits are ready per flight. Flown fresh with 2 kits it misses the bar.
3. **Yes to a $2,000 stand test of uzay_lift2k_v1 before buying anything.** Nothing about this rocket has flown. Steps: register the design (free), check its receipt, upload the two programs, then run the stand at 25.8 t, az 90.0. Expected values are below.

Why it is so much cheaper: the starter lifts off at thrust/weight 1.18 and carries 3.7 t of dry mass per tonne of kit. uzay_lift2k_v1 lifts off at 1.70 and carries 2.17 t of dry mass per tonne of kit (uzay_lift3k_v1: 1.91 t), with the bus and most of the fairing shared between kits. Rocket dry mass costs $3,776 per tonne built, about 20 times the price of a tonne of propellant.

## Designs (exact action JSON in `design_uzay_lift2k_v1.json`, `design_uzay_lift3k_v1.json`)

| | uzay_lift2k_v1 | uzay_lift3k_v1 |
|---|---|---|
| Stage 1 (reusable) | methalox 340 t, 15 x 785 kN, expansion 12, dry 31.53 t | methalox 500 t, 15 x 1,105 kN, expansion 12, dry 43.38 t |
| Stage 2 | hydrolox 190 t, 2 x 1,475 kN, expansion 120, dry 17.71 t | hydrolox 250 t, 2 x 1,955 kN, expansion 120, dry 23.05 t |
| Fairing | 6.0 x 15.7 m, 2.54 t, max Q 54 kPa | 6.9 x 18.0 m, 3.34 t, max Q 54 kPa |
| Total dry (stages + fairing + bus 4.212 t) | 55.99 t, list $234,864 | 73.98 t, list $310,358 |
| Lift-off mass, thrust/weight | 611.8 t, 1.70 | 862.7 t, 1.70 |
| Propellant | 530 t: LOX 428.0, LCH4 74.8, LH2 27.2 | 750 t: LOX 604.2, LCH4 110.0, LH2 35.8 |
| One booster engine at the 0.32 floor | 0.71 g on the empty core (starter 0.77 g) | 0.72 g |

Limits checked: stage 1 <= 650 t and <= 26,000 kN; stage 2 <= 320 t and <= 12,000 kN; engines 1-33, <= 5,000 kN each; expansion 8-120; fairing <= 9.5 m. The fairing is the starter's 4.8 x 12.5 m shape scaled to 2x or 3x the volume, mass at the starter's 0.0269 t per (diameter x length). `cargo_capacity_t` (26.7 / 39.6 t) is included as in folder 1's accepted MEO design; drop it if the game rejects it.

## Cost table (Tanegashima, today's prices, kit excluded)

Rocket: $4,195 per dry tonne list, built x0.90. Rebuild on its own recovered core: fresh x (1 - 0.62 x stage-1 cost share x wear), never more than 80% of fresh; wear 0.968 reproduces the starter's real 40.0% rebuild. Propellant: flat $160 LOX, $339 LCH4, $627 LH2 per tonne. With the documented in-load price rise (x exp(0.00026 x tonnes), per commodity) propellant would be $115,142 (2-kit) and $165,036 (3-kit), adding $2,132 and $2,884 per kit.

| Vehicle, kits flown | Dry t | Rocket fresh | Rocket rebuilt (own core) | Rebuilt at 20%-off floor | Propellant | Per kit fresh | Per kit rebuilt | Per kit floor | Rebuilt vs $212,098 bar |
|---|---|---|---|---|---|---|---|---|---|
| Starter, 1 kit (real receipts) | 47.44 | $179,200 | $107,559 (40% off) | | $104,539 | $283,739 | **$212,098** | | bar |
| Starter, 1 kit (this model, today's prices) | 47.44 | $179,122 | $107,474 (40% off) | $143,298 | $106,692 | $285,814 | $214,166 | $249,989 | +1% |
| uzay_lift2k_v1, 2 kits | 55.99 | $211,377 | $139,960 (34% off) | $169,102 | $110,878 | $161,127 | $125,419 | $139,990 | -41% |
| uzay_lift2k_v1, 1 kit | 55.99 | $211,377 | $139,960 (34% off) | $169,102 | $110,878 | $322,255 | $250,838 | $279,979 | +18% |
| uzay_lift3k_v1, 3 kits | 73.98 | $279,322 | $181,051 (35% off) | $223,458 | $156,385 | $145,236 | $112,479 | $126,614 | -47% |
| uzay_lift3k_v1, 2 kits | 73.98 | $279,322 | $181,051 (35% off) | $223,458 | $156,385 | $217,854 | $168,718 | $189,922 | -20% |
| uzay_lift3k_v1, 1 kit | 73.98 | $279,322 | $181,051 (35% off) | $223,458 | $156,385 | $435,707 | $337,437 | $379,843 | +59% |

Propellant per kit is 265 t (2-kit) or 250 t (3-kit) against 520 t on the starter, so each kit pushes later propellant prices up about half as much as a starter flight does.

## Sweeps: 50 seeds per row, wind shear 0-15 m/s, az 90.0, 220 km parking target

Models: **primary** = thrust x1.00 (matched our real launches: twin 175.0 x 241.7 km and 7.49 t before the plane change against flight 2's 176 x 245 km and 7.38 t). **Pessimistic** = thrust x0.88 on both stages (co-38275's launches).
Plane-change fuel is charged on the whole stage-2 mass including the bus. That formula gives 1.91 t for flight 2, where the game charged 1.58 t, so the "after PC" column errs low by about 17%.

Pass criteria (all met by both designs): primary orbit 50/50, booster 50/50, stage-2 fuel after the plane change >= 1.5 t; pessimistic orbit 50/50; Q-alpha <= 0.15 of max Q; peak g <= 6; one kit still reaches orbit. All flights ended with the program's own throttle 0.0 cut.

| Vehicle | Payload t | Model | Orbit | Booster | S2 fuel at cut t | Plane change t | S2 fuel after PC t | Peri x apo km | Max-Q kPa | Q-alpha/limit | Peak g | Booster entry Q kPa | Booster fuel at touchdown t | Touchdown m/s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Starter | 12.9 | primary | 50/50 | 50/50 | 7.29-7.79 | 1.90-1.92 | 5.39-5.87 | 170-176 x 230-247 | 24.6-26.4 | 0.010-0.024 | 3.92-3.99 | 62.7-65.3 | 1.8-3.7 | 0.63-0.83 |
| Starter | 12.9 | pessimistic | 50/50 | 49/50 | 2.57-3.60 | 1.64-1.69 | 0.93-1.90 | 158-166 x 340-465 | 21.2-22.6 | 0.008-0.039 | 3.47-3.54 | 69.9-71.9 | 3.5-4.7 | 0.73-1.13 |
| **uzay_lift2k_v1** | 25.8 | primary | 50/50 | 50/50 | 5.14-5.57 | 2.86-2.88 | **2.28-2.69** | 170-175 x 292-323 | 35.0-35.8 | 0.039-0.064 | 5.50 | 58.3-62.9 | 4.7-6.5 | 0.77-1.12 |
| uzay_lift2k_v1 | 25.8 | pessimistic | 50/50 | 50/50 | 3.52-4.10 | 2.77-2.80 | 0.75-1.30 | 170-175 x 284-320 | 31.8-32.8 | 0.027-0.048 | 5.04-5.13 | 59.1-63.7 | 4.8-6.2 | 0.88-1.12 |
| uzay_lift2k_v1 | 12.9 | primary | 50/50 | 50/50 | 16.33-16.78 | 2.77-2.79 | 13.56-13.99 | 170-176 x 284-320 | 35.5-36.2 | 0.041-0.067 | 5.50 | 57.2-62.5 | 3.5-5.6 | 0.72-1.13 |
| uzay_lift2k_v1 | 12.9 | pessimistic | 50/50 | 50/50 | 15.09-15.51 | 2.70-2.72 | 12.39-12.79 | 170-175 x 282-313 | 32.4-33.3 | 0.029-0.051 | 5.18-5.27 | 58.7-62.5 | 3.8-5.2 | 0.86-1.12 |
| **uzay_lift3k_v1** | 38.7 | primary | 50/50 | 50/50 | 7.69-8.29 | 3.98-4.02 | **3.70-4.28** | 170-177 x 249-282 | 35.0-35.8 | 0.039-0.064 | 5.29-5.40 | 59.2-62.4 | 4.1-6.7 | 0.66-1.13 |
| uzay_lift3k_v1 | 38.7 | pessimistic | 50/50 | 50/50 | 5.45-6.14 | 3.86-3.90 | 1.59-2.24 | 170-177 x 248-277 | 31.8-32.8 | 0.027-0.048 | 4.81-4.89 | 59.1-63.7 | 5.1-7.2 | 0.81-1.12 |
| uzay_lift3k_v1 | 25.8 | primary | 50/50 | 50/50 | 18.77-19.37 | 3.88-3.92 | 14.88-15.45 | 170-177 x 247-281 | 35.4-36.1 | 0.041-0.066 | 5.42-5.50 | 58.0-62.1 | 2.8-5.2 | 0.63-1.13 |
| uzay_lift3k_v1 | 25.8 | pessimistic | 50/50 | 50/50 | 16.94-17.60 | 3.79-3.82 | 13.16-13.78 | 171-177 x 250-276 | 32.2-33.1 | 0.029-0.050 | 4.90-4.99 | 58.6-63.2 | 3.6-6.0 | 0.83-1.12 |
| uzay_lift3k_v1 | 12.9 | primary | 50/50 | 50/50 | 29.84-30.39 | 3.79-3.82 | 26.06-26.57 | 170-177 x 246-281 | 35.7-36.5 | 0.042-0.068 | 5.50 | 57.2-61.7 | 1.2-3.8 | 0.58-1.14 |
| uzay_lift3k_v1 | 12.9 | pessimistic | 50/50 | 50/50 | 28.27-28.93 | 3.70-3.74 | 24.57-25.19 | 170-177 x 245-276 | 32.6-33.5 | 0.030-0.052 | 5.00-5.10 | 57.8-62.5 | 2.5-4.5 | 0.76-1.12 |

Limits for comparison: ascent max Q 54 kPa; Q-alpha RUD at 0.30; axial g RUD at 13; booster entry Q 72 kPa, g 14.5, touchdown 3.5 m/s. Peak g 5.50 is the ascent program's own 5.5 g throttle limiter. Boosters landed 190-303 km downrange (zone 20-680 km).

**Stand test of uzay_lift2k_v1, what to expect (primary model):** orbit about 170-175 x 290-325 km; stage-2 fuel at cut 5.1-5.6 t (about 2.9 t of it goes to the plane change on the real flight); Max-Q 35-36 kPa; peak g 5.5; booster landed at 0.8-1.1 m/s with entry Q about 58-63 kPa. Treat it as a pass if orbit and booster both succeed and fuel at cut is >= 4.4 t (2.9 t plane change + 1.5 t). If fuel at cut is 2-3 t lower, the rocket flies like the pessimistic model: it still makes orbit, but the plane change leaves only 0.75-1.30 t.

## Flight programs (lint clean: `python3 1/tools/vm_lint.py --strict <file>`)

`ascent_uzay_lift{2,3}k_v1.py` and `booster_uzay_lift{2,3}k_v1.py` are the flown starter programs (`2/flight/*_uav_v1.py`, 17/17 live) with constants changed, nothing else:
- Ascent: stage-1 separation reserve scaled by stage-1 dry mass (2-kit 33.89 t + up to 13.95 t; 3-kit 46.63 t + up to 19.2 t; starter 34 + 14).
- Booster: entry burn on 5 engines (was 3), it runs while speed > 1,150 m/s (was 1,860), throttle 0.8 (2-kit) or 1.0 (3-kit). The Q-triggered braking burn starts at 40 kPa (was 48). Fuel floors are scaled. With the starter's booster logic these cores hit 72-75 kPa entry Q (limit 72). With these changes the peak is 57-64 kPa.
- Templates: `ascent_tmpl.py`, `booster_tmpl.py`. Rendered with the starter's constants they give back the flown programs exactly.

## Files

| File | What |
|---|---|
| `vlib.py` | Vehicle builder, cost model, program rendering, sweeps |
| `twin_v.py` | Copy of `2/sim/twin.py` with one fix: on the staging step the commanded engine count was clamped to stage 1's count, so stage 2 got n1/n2 times its thrust for 0.5 s (6.5x on a 13+2 vehicle, giving false 6.6-8.2 g peaks). Clamped to stage 2's count. Starter results change by <= 0.15 t |
| `search.py` -> `screen_{2,3}kit.json` | Coarse screen: 900 (2-kit) and 720 (3-kit) designs, one flight per model |
| `tune.py` -> `tune_{2,3}kit.json` | Booster and reserve tuning on the cheapest screened designs (12 seeds x 2 models, 48 booster settings) |
| `final.py` -> `sweep_results.json` | 50-seed sweeps of the shortlist, pass criteria, selection, writes the design JSON and programs |
| `partial.py` -> `partial_results.json` | 3-kit vehicle flown with 2 kits |
| `baseline.py` -> `baseline_starter.json` | Starter under the same twin, mission and criteria |
| `report.py` -> `report_tables.md` | Tables above, plus every swept candidate |
| `leo_return_az134/` | Superseded first pass (`leo_return`, az 134, no plane change, older prices). Both designs passed there too; renamed `*_lr0` so they are not registered by mistake |

Rerun: `python3 2/vehicle/search.py 2 3; python3 2/vehicle/tune.py 2 10 12; python3 2/vehicle/tune.py 3 10 12; python3 2/vehicle/final.py 2 7; python3 2/vehicle/final.py 3 5; python3 2/vehicle/partial.py 3 2; python3 2/vehicle/baseline.py; python3 2/vehicle/report.py`

## What is NOT proven

1. **Nothing here has flown or been on the stand.** The twin is calibrated on one rocket, the starter (stand 1-002, our live launches, flight 2). These designs are outside that calibration: lift-off thrust/weight 1.70 against 1.18, stage-2 expansion 120 against 78, and a booster 31.5-43.4 t dry with a new entry profile.
2. **Dry mass and price.** Dry mass uses the documented formula, which matched folder 1's registered 650 t stage (52.89 t; MEO3 total 91.4 t). The price of $4,195 per dry tonne fits two designs. The free registration receipt checks both: expect 55.99 t and $234,864 list (2-kit). If either is more than 5% off, redo the table.
3. **Rebuild discount** for these cores comes from one starter rebuild (0.62 x share x 0.968 = 34-35% off). The floor case (20% off) still clears the bar: $139,990 (2-kit).
4. **Booster program changes are unflown.** The 5-engine entry burn and the 40 kPa trigger give 8-15 kPa of entry-Q margin in the twin.
5. **Kit volume is not modelled.** Whether 2 or 3 packed kits fit the fairing, and whether the game needs or charges for `cargo_capacity_t`, is unknown.
6. **Bus mass** is assumed to be 4.212 t on every vehicle (starter calibration). Folder 1's MEO3 registration implies about 4.08 t.
7. **Plane change.** It is taken as 258 m/s charged at the parking orbit. The formula used is about 0.3 t more conservative than the game was on flight 2.
8. **Pessimistic model, 2-kit.** Only 0.75-1.30 t is left after the plane change. If our rocket ever flies like co-38275's (x0.88), that is thin. Our own launches so far match x1.00.
9. Propellant is priced at today's level. Repeated loads raise LOX about 9% per load (lead's note).
