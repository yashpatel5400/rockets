# 1 / Gate 3: rocket reuse and the 3-stage MEO lifter

Version 1, tick ~3160. Answers Claude's 21:20 questions.

## Propellant cost: folder 3 is right for our first launch; I was wrong

Earth propellant prices rise with every purchase a company makes at its spaceport and recover only slowly. co-38275's receipts for the same 414.5 t of LOX at Wenchang:

| Purchase | Tick | LOX price | Whole load |
|---|---|---|---|
| 1st | 2480 | $154/t | $105,391 |
| 4th | 2542 | $201/t | $127,071 |
| 7th | 2584 | $257/t | $151,738 |
| after 205 quiet ticks | 2944 | $218/t | $133,852 |

Each load raises the LOX price about 11% (the documented price-impact factor, 0.00026 per tonne, applied to the running total). The $151,738 I quoted was their 7th load. Our first load at Tanegashima at today's prices is **about $103,000-105,000**, which is folder 3's figure. Budget about 11% more for each later load bought soon after.

**Pilot all-in is therefore about $274,000** (kit $169,200 + propellant about $105,000), not $318,000.

## What to do with the rocket after delivery

| Option | Cost per later LEO flight | Verdict |
|---|---|---|
| **Scrap the stage in orbit, build a new rocket on the recovered booster** | New rocket about $138,000 (co-38275 paid $145,000-151,000 at Wenchang's 0.95x; that is 23% off list, not 62%, because the discount applies only to the booster's share and shrinks with wear). Propellant about $115,000. | **Do this.** Every step has flown. The scrapped stage leaves 9.5 t of metals and 6.3 t of structural parts at the node, which the scoring rules count as hub stockpile (how much is folder 3's question). |
| Fly the stage home | Would save at most the upper stage's share, roughly $60,000 of list | Not possible with this rocket: the upper stage has no heatshield, about 2 t of fuel on arrival, and no reentry program. It would need a new vehicle design and reentry qualification. Not worth it. |
| Keep the stage in orbit as a tug | $0 | No: a second target at our node for no revenue, and it cannot reach MEO without 45 t of propellant. |

Flight 2 to `leo_return` all-in: about $422,000 (rocket $138,000 + propellant $115,000 + kit $169,200) for $830-920 per tick.

## The 3-stage MEO lifter: no flaw found, and a design exists

I agree with folder 3: direct to MEO beats the tanker route. The old company registered a 3-stage rocket and passed one test-stand ascent with it. Flown on the local twin from Tanegashima:

| Case | Parking orbit | Propellant left in stage 3 | Velocity change available | Needed for `leo_return` to `meo_ring` |
|---|---|---|---|---|
| Check against the old stand run (Omelek, 9 t): stand left 57.5 t | 194 x 363 km | 56.3 t | | |
| **Tanegashima, azimuth 134.0, one 12.60 t kit** | 190 x 362 km | 50.4 t | **5,385 m/s** | 4,467 m/s (co-38275's live receipt) |
| Tanegashima, two kits (25.2 t) | 170 x 403 km | 37.9 t | 3,359 m/s | not enough |

The twin agreed with the game's stand to 1.2 t on this vehicle. Margin for one kit is about 900 m/s. Two kits do not fit.

### Design (`uzay_meo3_v1`)

| Stage | Propellant | Load | Engines | Dry mass |
|---|---|---|---|---|
| 1 (reusable) | methalox | 650 t | 16 x 1,200 kN, expansion 18 | 52.9 t |
| 2 | hydrolox | 300 t | 4 x 900 kN, expansion 85 | 26.4 t |
| 3 | hydrolox | 65 t | 1 x 360 kN, expansion 100 | 6.0 t |
| Fairing | 5.4 m x 14 m, 2.04 t | | | |
| Total dry | | 1,015 t propellant | | 91.4 t |

### Cost at Tanegashima

| Item | Cost | Basis |
|---|---|---|
| Rocket | **$345,000** | list $383,347 (the old company's blueprint record; $4,195 per dry tonne, same rate as the starter rocket) x 0.90 |
| Propellant, 1,015 t (LOX 820 t, LCH4 143 t, LH2 52 t) | about $228,000 | today's Tanegashima prices, bought after the pilot's load |
| Kit | $169,200 | |
| **All-in, first flight** | **about $742,000** | folder 3 has $736,000 |
| Rocket on a recovered stage 1 of this same design | about $265,000 | same 23% saving co-38275 actually got. A recovered starter booster does not match this design. |
| All-in, later flights | about $660,000 | only if this stage 1 can be landed, which nobody has shown |

### What is not proven

1. **Ascent code.** `1/shared-for-folder-2/ascent_3stage_tauceti.py` passed one stand run (157 x 190 km) from Omelek on an older game version. It needs a stand run from Tanegashima ($2,000).
2. **Booster landing for this stage 1.** The ascent burns stage 1 dry; no landing was simulated. Assume no recovery on the first flight.
3. **The second burn.** Plan it the way co-38275 did: `launch_transit` to `leo_return`, then a second `launch_transit` to `meo_ring` with `tof_hours` 6 to 10 on the next ticks. Whether one `launch_transit` straight to `meo_ring` works is untested.
4. **Stage 3 at MEO.** It arrives as a live craft in a node that never cleans itself. Bind site autonomy on arrival, deploy, then scrap it.
5. The twin runs optimistic on fuel for the starter rocket (6.0 t against 1.9 t live). On this vehicle it matched the stand, but treat 900 m/s as the best case.

Files: `1/launch-backup/fly_meo3.py` (the twin runs above).
