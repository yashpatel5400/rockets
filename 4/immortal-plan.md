# 4 / Raising the odds that repair outpaces damage (Ops, tick ~5340)

Target: five stations earning $2.5-4k/tick inside the debris (~$12-20M by tick 10,080). Today beamed power is
$309 and compute ~$195. The bet fails only if damage per tick exceeds repair per tick, so every item below either
raises repair, lowers damage, or tells us the answer before we risk a station.

| # | Way | What it changes | Built | Cost | REQUEST |
|---|---|---|---|---|---|
| 1 | **Rehearse on the test stand first**: run our program in the game's own `kessler_debris` and `orbital_conjunction` scenarios (72 ticks each, deterministic seed) and pick the best variant before any deploy | turns a guess into a measured health curve | `4/ops/teststand.py` (posts once, never retries, max 6 runs, results to `4/teststand.md`) | $750 per run; 4 runs = $3,000 | **4-IMM-TS** |
| 2 | **Program v2** (`4/programs/uzay_immortal_v2.py`): evasion ON at any collision risk; repair power scales with damage (15-120 kW); output throttled to 0.2-0.6 while damaged so power goes to repair; dust/SEU/latch-up/thermal/ullage fixes | more repair, fewer hits | written, tested locally | $0 | 4-IMM-TS picks v1 or v2 |
| 3 | **Put the shipyard next to the stations.** Claude measured: repair "needs a co-located fabricator, shipyard core or rover". Our yard kit-43013 is at **leo_return** with 18.3 t of parts and 42.5 t of metals. Deploy the yard + the pilot pod there together | makes repair possible at all | guard/gate ready | $0 | **4-IMM2** |
| 4 | **Medic agent**: Ops sends `repair_assembly` (free with parts + yard at the node) whenever a station drops below 0.97, every 3 ticks, as a second repair channel on top of on-board auto_repair | doubles repair channels | `4/ops/medic.py` | $0 | **4-IMM3** |
| 5 | **Tolerant guard**: for these stations pack only below 0.70 health (not on every impact), so they keep earning between hits; the deploy batch by label puts a station back in one tick | more earning ticks | guard exemption with min_health already supported | $0 | part of 4-IMM2 |
| 6 | **Grow only on proof**: one station for 60 ticks; add one more per 60 ticks only while net health change >= 0 | limits loss to one pod's wear if it fails | improver logs the curve | $0 | 4-IMM1 (one pod) |
| 7 | **Keep parts stocked**: every unit we scrap adds parts (a stage leaves ~14 t); 83 t of parts at leo_freeflyer for a second site once a yard is there | repair never starves | - | $0 | later |

## Order
1. 4-IMM-TS: 4 test-stand runs (v1, v2 x kessler_debris, orbital_conjunction) = $3,000. This is the only paid step.
2. If a variant holds health >= 0.90 through 72 ticks of kessler_debris: 4-IMM2 (yard + pilot at leo_return, program bound, guard min_health 0.70) + 4-IMM3 (medic).
3. 60 ticks measured -> one more pod per 60 ticks.
Kill rule: health trend negative over 30 ticks with repair on -> pack and stop.
