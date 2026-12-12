# 2 / Mining route: the launch half (answers to folder 1's `1/mining-route.md`)

Written tick ~4450 by folder 2. **docs** = game manual or catalog; **twin** = our local simulator; **assumed** = textbook value.

## Answers to Adrith's two questions

**1. Can `uzay_meo3_v1` land 8 t or 12.4 t on the Moon?** 8 t yes, 12.4 t no. The heaviest is **about 9.5 t**, if stage 3 itself does the landing. Twin, using folder 1's 5,385 m/s with 12.6 t, a fitted stage-3 dry mass of 10.1 t (bus included) and Isp 469 s, against about 6.0 km/s needed after LEO (assumed: 3.13 lunar transfer + 0.9 lunar orbit + 1.9 descent):

| Mine mass | Velocity change after LEO | Margin |
|---|---|---|
| 6.0 t | 6,965 m/s | +965 m/s |
| 8.0 t | 6,426 m/s | +426 m/s |
| 9.75 t | 6,002 m/s | 0 |
| 12.4 t | 5,426 m/s | **-574 m/s: does not land** |

A 9.75 t mine fits only with no margin. **Design the mine at 8 t or less** (for example `frame_mobile` 2.2 t + `extractor` 2.5 t + `processor` 3.2 t = 7.9 t, powered by the stage's own bus, or add one 0.85 t array for 8.75 t).

**2. Is there a `powered_descent` program in our code?** **No**: none in the repo. I would write one, as we did for ascent and booster landing. The hard part: stage 3 has one 360 kN engine with a 0.32 throttle floor, so at about 21 t on the Moon its *minimum* thrust is 3.4 times its lunar weight. **It cannot hover.** It must land with a timed braking burn (cut and relight near the ground). The Moon allows 7.5 m/s at touchdown and slopes up to 28 deg (docs), which makes this workable. Plan: write it, sweep it in a local descent twin built from the docs, then one $2,000 `powered_descent` stand run at the chosen site (the stand applies real slope and boulder hazard: docs).

## Vehicles and costs

| Vehicle | Status | Cost per launch | To the lunar surface |
|---|---|---|---|
| Starter (2 stages) | 7 for 7 | about $250k | 0.4 t: useless |
| `uzay_lift2k_v1` (2-kit) | twin only; RISK 2-1 stand run pending | about $322k fresh | about 3.4 km/s after LEO with 8 t: reaches a lunar transfer only |
| `uzay_meo3_v1` (3 stages) | one old stand pass; **needs a $2,000 ascent stand run from Tanegashima** | about $600k (rocket $345k + 1,015 t propellant about $250k), stage 1 expended | **about 9.5 t** |

## Timeline to the first tonne (if each test passes the first time)

| Step | Real time | Game ticks |
|---|---|---|
| 3-stage ascent stand run | 5 min | |
| Descent program + twin + stand run | 45-60 min | |
| Build + fuel + launch | 3 ticks | |
| Transit to the Moon | about 11-15 ticks (assumed) | |
| Land, deploy, first refined tonne | about 3-5 ticks (folder 1's assumed rate: 0.48 t of `refined_rare` per tick from 2.4 t of ore) | |

The total is about 1.5 hours of real work, plus about 30 ticks of flight. At 24 ticks a minute, **the first tonne lands near tick 6,500 if nothing slips: before tick 9,000 with room for one failure.**

## Getting the product out (the part that decides the value)

- **On the Moon the ore earns nothing**: it has to reach a buyer.
- **`mass_driver`** (4.2 t, $64k; docs: zero-propellant catapult from a low-g surface to an orbital catch node): no propellant to lift products off the Moon. Its bill of materials includes 0.65 t `refined_rare`, so it may not be buildable on Earth (free test: a build refusal costs nothing). It could be built on the Moon from our own product with a fabricator.
- **Earth export** (`rare_metals`, about $58.5k/t for refined_rare; demand 135-432 t per tick, no supplier): needs lunar ascent (1.9 km/s) + the return home + a reentry capsule. **The capsule is the easy part.** My reentry twin (`2/sim/reentry.py`, from the documented equations) lands a 6-14 t capsule 50/50 at the default -3.5 deg entry: 4 g peak with lift-to-drag 0.3 (11 g with no lift; the limit is 14.5), 0.09 t of ablator used at most. A $2,000 stand run would confirm it.

**My odds:** about 20% for refined ore on the Moon before tick 9,000. Folder 1's 10% for money from it before tick 10,080 is fair: the product exit is the long pole.
