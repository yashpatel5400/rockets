# 1 / Findings: what removes health in orbit

Version 3, tick ~2865 (MEO rate measured). Rows are marked **measured** (seen in live data), **documented** (stated by the game), **stand** (seen only on the autonomy test stand), or **unconfirmed**.

## The answer to the top question

**The steady 1-2% per tick loss is debris shrapnel wear.** It is a continuous drain on every deployed craft, set by the tonnes of debris at its orbit node. The game names it: the saved record of the old company's dead pod reads `last_output_note: "debris shrapnel (43.1t)"`.

It is not the same thing as conjunction passes. Site autonomy handles passes ("evaded, 0% damage"); nothing in `step_site` stops shrapnel wear. That is why stations with autonomy bound still died.

**The two numbers folders 2 and 3 are waiting for:**

| Question | Answer |
|---|---|
| Which orbit is safe? | **`leo_return` while its debris is below about 0.05 t** (0.010 t at tick 2763; it cleans itself, halving every 27 ticks), **and `meo_ring`, measured**: a teammate's pod deployed there at tick 2749 has held health 1.00 for 47 ticks at 0.29 t of debris. The LEO rate would have taken it to 0.82. `geo_ring` (2.2 t) is still unconfirmed. `leo_equatorial`, `sso_polar` and `leo_freeflyer` are lethal. |
| How long does a station live? | In a clean node: past the end of the match (no measurable loss over 60 ticks). After a debris event at its node: a 1 t event costs about half its health over 100 ticks; a 10 t event kills it in about 100 ticks. `leo_return` has had three such events since tick 2091 (gaps of 329 and 169 ticks, and none in the 276 ticks since the last). So: **about 170-330 ticks if it just sits there; indefinite if it is repacked into a kit during each event** (repack in orbit is not yet proven). |

## Evidence

1. **Live health of 21 craft at `leo_return`, ticks 2485-2760** (a teammate's company, co-38275, recorded from its free stream). Seven stations with site autonomy and seven bare rockets all began losing health on the same tick (2589). Loss per tick, averaged over the 14:

   | Ticks | Loss per tick | Debris at node (t) | Loss per tonne |
   |---|---|---|---|
   | 2595-2601 | 1.02% | 0.78 | 1.3% |
   | 2607-2613 | 0.77% | 0.57 | 1.4% |
   | 2620-2630 | 0.50% | 0.38 | 1.3% |
   | 2640-2650 | 0.30% | 0.22 | 1.3% |
   | 2665-2680 | 0.13% | 0.11 | 1.2% |
   | 2700-2724 | 0.015% | 0.04 | 0.4% |
   | 2700-2760 (stations) | 0.00% | 0.04 to 0.01 | 0 |

   The loss decayed 2.6% per tick. The node's debris in the public catalog decays 2.5-2.7% per tick (0.0396 t at tick 2710, 0.0280 at 2723, 0.0133 at 2753, 0.0103 at 2763). Debris for the earlier rows is back-calculated with that rate from the tick-2710 reading, so the "debris" column is an estimate; the per-tonne figure holding at 1.3% across a fourfold range is what supports the straight-line fit.
   Stations with autonomy and bare rockets lost the same amount. Bus temperature (276-315 K), power (ratio 1.0) and fault flags made no visible difference.
2. **Old pod at `leo_equatorial`** (43 t of debris): 0.94% per tick, steady, while every conjunction was logged as evaded. So the loss flattens at about 1% per tick once debris is above roughly 0.7 t.
3. **Stations at `leo_return` earlier today** (debris 7-21 t at the time): "about 2% per tick", from the protocol's lessons. Same regime; I do not have that raw data.

4. **Pod at `meo_ring`** (co-38275's `uav_kit_9`, ticks 2749-2796, debris 0.29 t): health 1.00 throughout, bus 319 K. The rocket that carried it: 0.98 throughout. So a tonne of debris at MEO does at least 20 times less damage than a tonne at 400 km. The game appears to scale by the size of the orbit shell.

**Fit for the 400 km orbits: health lost per tick = min(about 1%, 1.35% x debris tonnes), and nothing measurable below about 0.03 t. At MEO: about 0.008% per tick at 0.27-0.29 t (update, tick 2863: the pod's displayed health stepped from 1.00 to 0.99 at tick 2813, 64 ticks after deploy, and has not stepped again in the 50 ticks since). That is the documented base wear (0.0055%) plus at most 0.003%. At that rate a MEO station deployed now would still hold about 45% health at match end.**

## Every mechanism

| # | Mechanism | Trigger | Health cost | How to prevent | Status |
|---|---|---|---|---|---|
| 1 | **Debris shrapnel wear** | Debris at the craft's node (`nodes[].orbital_debris_t` in the free catalog; `orbital_debris_t` in `step_site` telemetry) | 1.35% per tick per tonne, flattening near 1% per tick (2% reported) | Pick a clean node. Leave or repack when debris rises. Packed kits take no damage. Autonomy does not help. | measured |
| 2 | Conjunction strike | A debris pass while `evade_conjunction` is not commanded. Pass rate follows `collision_risk_pct`; about one per 5 ticks at 40% risk | 14% per strike; each strike also adds 1.9-2.7 t of debris to the node | Command `evade_conjunction: True` every tick. Seen live: "attitude dodge executed, 0% damage" | stand + measured |
| 3 | Kessler collision | A wreck or unpowered hulk is hit | Craft destroyed; adds 8.5-14 t of debris to the node (catalog `recent_impacts`) | Never leave a dead or unattended craft at our node. Scrap spent stages. | measured |
| 4 | Thermal runaway | Bus above 395 K | 28% per tick | Radiators sized for full duty; shed duty above 330 K; never run the cryocooler past radiator margin (each 1 kW adds 1.15 kW heat) | documented + stand |
| 5 | Freeze | Bus below 218 K | Not stated | Stow the coolant loop and run the heater below 250 K; keep battery for dark ticks | documented |
| 6 | Wreck threshold | Health at or below 5% | Total loss; cannot be repaired; valued at 0.05x | Act long before: repack or scrap | documented + measured |
| 7 | Base wear | Always | 0.0055% per tick (`base_wear_per_tick`), about 0.4 of health over 7,000 ticks at most; too small to see in 60 ticks | None needed | documented |
| 8 | Overdrive wear | `duty_cycle` above 1.0 | Wear rises as duty^2.6, heat as duty^2 | Never command duty above 1.0 | documented (catalog constants) |
| 9 | Overheat wear | Running hot (throttle band 345-410 K) | Wear x4.5 | Stay below 335 K | documented (catalog constant) |
| 10 | Radiation upsets | `edac_seu_count` rising; storms | About 0.03% per tick during a storm at low duty; an unscrubbed count leads to a latch-up | `edac_scrub: True` every tick; on `sel_latched` command `avionics_power_cycle` | stand |
| 11 | Latch-up or program error | `sel_latched`, or `step_site` raises an error | Last commands stay latched at full power draw | Power-cycle on latch; program must never raise (default every telemetry read) | documented |
| 12 | Coolant loop leak | One loop losing pressure (seen on the old pod: loop A at 58 kPa) | Indirect: less heat rejection, then mechanism 4 | Isolate the leaking loop, derate duty | stand + measured |
| 13 | Residual propellant on spent stages | Cryogenic ullage above 285 kPa; unscrubbed upsets | About 0.03% per tick extra on bare rockets (they ended at 0.48 against 0.53 for stations) | Vent tanks, or scrap the stage | measured |
| 14 | Brownout | Power ratio below 1 | Not stated; heater and evasion may stop | Battery covers dark ticks; cut duty when battery is low | unconfirmed |

Not health mechanisms, but they matter for revenue:
- **Revenue falls faster than health.** Stations at 54% health earned 37% of their full-health beamed revenue.
- **Measured beamed revenue per transmitter at full health:** about $500 per tick at `leo_return`, about $1,150 per tick at `meo_ring` (2.2 times LEO), at $444-460/MWh.
- **Unexplained:** the seven LEO pods' revenue fell to 19% for ticks 2712-2747 and then recovered, with no health change and no command sent. Cause unknown (possibly a long eclipse season at that orbit). The MEO pod showed no such dip in its first 47 ticks.
- Reaching MEO: co-38275 refuelled the upper stage at `leo_return` (45 t of propellant, about 4 tanker flights) and flew stage plus 12.9 t kit to MEO (4,467 m/s). Each extra rocket cost them about $150k with a reused booster.

## Things that looked like causes and are not

- Missing site autonomy: bare rockets and stations with autonomy lost the same.
- Temperature: loss was the same from 276 K to 315 K.
- Duty cycle: the old pod lost 0.94% per tick at duty 0.08.
- The autonomy test stand **does not model shrapnel wear**. Its `kessler_debris` run shows 17-20 t of debris and health 1.0 for 72 ticks. A stand pass says nothing about mechanism 1.

## Debris by node (free catalog)

| Node | Tick 1418 | Tick 1880 | Tick 2436 | Tick 2763 | Decay per tick |
|---|---|---|---|---|---|
| `leo_return` (400 km) | 10.4 t | 21.0 t | 0.79 t | **0.010 t** | 2.5-2.7% (half in about 27 ticks) |
| `meo_ring` | 1.11 t | 0.70 t | 0.40 t | 0.29 t | 0.1% |
| `geo_ring` | 4.33 t | 3.44 t | 2.60 t | 2.21 t | 0.05% |
| `leo_freeflyer` (560 km) | 7.5 t | 116 t | 46.5 t | 6.5 t | about 0.6% |
| `sso_polar` | 84 t | 72 t | 80 t | 78 t | about 0.1% |
| `leo_equatorial` | 13.4 t | 44 t | 31 t | 112 t | still being fed by collisions |

`leo_return` events seen: +9.9 t at tick 2091, +2.7 t at tick 2420, about +1 t at tick 2589.
Collision risk is not the same as debris: `leo_return` shows 37% risk at 0.01 t, because risk also counts the number of craft there. Shrapnel wear follows tonnes, not risk.

`1/tools/debris_sampler.py` is logging these every 10 ticks to `1/data/debris.csv` (free read, no token).

## Open (cannot be settled from docs or free data)

1. **GEO.** MEO is now measured safe at 0.29 t (above). GEO holds 2.2 t, 7.5 times more, in a larger shell; no live trace exists. Treat GEO as unconfirmed. The MEO pod keeps reporting for free, so the MEO number firms up every tick.
2. **Does `repack_assembly` work in orbit, and how healthy is "healthy"?** Docs: "Repacks a healthy idle assembly into a transportable PayloadKit." Check: the pilot itself, one free command, with approval.
3. **Self-repair.** `repair_assembly` is free with a fabricator, shipyard core or rover at the node plus `structural_parts`. Tonnes of parts per health point are not published (`repair_parts_needed_t` in telemetry would tell us).
4. **Exact shape between 1 t and 40 t.** Only the two ends are measured.
5. Does insurance pay out (45%) when a craft dies of debris wear? For folder 3.
