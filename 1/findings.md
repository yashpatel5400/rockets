# 1 / Findings: what removes health in orbit

Version 4, tick 3320. **Version 4 corrects the wear law.** Rows are marked **measured**, **documented**, **stand**, or **unconfirmed**.

## CORRECTION (tick 3300): the wear law is linear and about 60 times gentler per tonne than I said

**Health lost per tick = 0.022% x tonnes of debris at the node.** Same number at 400 km and at MEO. No flat top at 1%.

My earlier "1.35% per tonne" was wrong. It divided real health loss by debris tonnes that I had back-calculated, not measured (the sampler did not exist yet). With debris now measured every 10 ticks:

| Where, when | Craft | Debris measured (t) | Loss per tick | Loss per tonne per tick |
|---|---|---|---|---|
| `leo_return`, ticks 3232-3240 | 12 co-38275 pods | 10.0 | 0.21% | 0.021% |
| `leo_return`, 3240-3250 | same | 7.4 | 0.16% | 0.022% |
| `leo_return`, 3250-3260 | same | 5.0 | 0.125% | 0.025% |
| `meo_ring`, 2956-3082 | co-38275 pod `uav_kit_9` | 31.4 to 27.8 | 0.66% | 0.022% |
| `meo_ring`, 2956-3052 | co-38275 rocket stage | 31.4 to 28.5 | 0.65% | 0.022% |
| old dead pod, game's own note "debris shrapnel (43.1t)" | 1 | 43.1 | 0.94% | 0.022% |

What this changes:
- The tick-2589 event at `leo_return` was therefore about 45-50 t (several hulks), not 0.8 t. It took stations to about half health. The tick-3226 event (13.6 t) cost the 12 pods there **6 to 7% each** with no reaction at all.
- Wear over 100 ticks = 2.2% x tonnes. At 1 t that is 2% per 100 ticks. **The 0.05 t deploy gate is far stricter than needed.** A 3 t gate costs under 1% of health.
- Still true: site autonomy, duty and temperature do not change this wear; packed kits take none.

## What happened at `meo_ring` (measured)

- Ticks 2932, 2937, 2949, 2950: four orbital collisions, +7.5, +8.7, +7.7, +7.8 t. Debris went from 0.25 t to 31.4 t in 20 ticks. They were **not** co-38275's craft (its pod and stage were alive and logged throughout), so other companies' hulks.
- co-38275's pod `uav_kit_9` then fell from 0.89 to 0.06 in 126 ticks (0.66% per tick). Below 40% health (tick 3030) its cooling failed; bus temperature climbed 5 K per 2 ticks from 358 K; **thermal runaway at 395.3 K on tick 3084; three ticks later it was hit as an "uncontrolled" hulk: +9.2 t more debris** (tick 3087).
- MEO debris falls 0.10% per tick. From 29.7 t at tick 3300: 17 t at tick 3850, 9 t at 4500, 2.7 t at 5700, 0.03 t at 10,080 if nothing else breaks up there.
- **MEO is dead for today.** A station deployed there now loses 0.65% per tick: half its health in 75 ticks, a hulk in about 140. It stays worse than 0.2% per tick until about tick 4500.

## `leo_return` events and cleaning (measured)

| Tick | Kind | Added (t) |
|---|---|---|
| 2091 | (before records) | ? |
| 2420 | (before records) | ? |
| 2589 | collisions | about 45-50 (inferred from wear) |
| 3039 | debris strike on a craft | 1.92 |
| 3226 | orbital collision (a hulk) | 13.62 |
| about 3302 | new, seen in the catalog at tick 3304 | about 12.6 |

- Gaps: 329, 169, 450, 187, 76 ticks. Mean 240; the last two are the shortest. Every collision the game has described to us reads "uncontrolled <craft> shattered": a craft that died (wear or thermal runaway) and was left in orbit. 69 companies are now registered. **Expect the rate to rise: plan on one 10-15 t event per 100-200 ticks.**
- Cleaning is faster than I said: about 2.6% per tick **plus a fixed 0.08 t per tick**. 12.4 t (tick 3229) reached 0.023 t at tick 3300: 71 ticks. A 13 t event is below 3 t after about 38 ticks and below 0.05 t after about 70.
- `collision_risk_pct` at `leo_return` was 49-60% before the newest event and 98% just after: it follows debris, it did not warn in advance.

## Node ranking (tick 3300, public catalog; wear = 0.022% x t)

| Node | Debris (t) | Cleans per tick | Wear per 100 ticks now | Verdict |
|---|---|---|---|---|
| `leo_return` | 0.02 to 13 (events) | 2.6% + 0.08 t | 0 between events; 6-7% per 13 t event | **Best. Only node that cleans itself.** Coupling 1x |
| `leo_freeflyer` | 0.26 | 0.6% | 0.6% | Quiet and cleaning. Not a market hub: whether a transmitter earns there is **unconfirmed** |
| `geo_ring` | 1.69 | 0.05% | 3.7% | Survivable (loses 37% per 1,000 ticks), but one collision there is permanent, and it needs the 3-stage rocket |
| `lunar_gateway` | 0.35 | 0.05% | 0.8% | Safe, far, revenue for Earth power unconfirmed |
| `llo_depot`, `eml2_halo`, `eml4_shipyard`, `sel1_sentinel` | 0.007 to 0.035 | 0.05-0.1% | under 0.1% | Safe, far |
| `meo_ring` | 29.7 | 0.1% | 65% | Dead today |
| `leo_equatorial` | 65.7 | 0.1% | dead in 70 ticks | Dead |
| `sso_polar` | 115.5 and rising (8 collisions, ticks 3177-3248) | none | dead in 40 ticks | Dead |

## Fleet at `leo_return`: pack away, or stay and repair

- **Cost of one 13 t event with no reaction: 6-7% of health** (measured on 12 pods). With a pack-away 2 ticks after the impact: about 0.6% (2 ticks x 13 t x 0.022%), but the station then earns nothing for the 40-70 ticks it stays packed: about $35,000-60,000 of revenue per station per event.
- `step_site` cannot do it. It sees `orbital_debris_t` but can only set duty, heater, evasion and repair flags; wear does not depend on duty, and repack is a company action. Folder 4's loop is the reaction path: impact appears in the public catalog `recent_impacts` on the tick it happens; action lands 1-2 ticks later.
- **Stay-and-repair looks better than pack-away for 10-15 t events.** co-38275 does this now (live receipts): a fabricator kit (`uav_tender`, 8.3 t, $89,300) at the node, then `robotic repair restored asm-38660 to 100% (+11%, 6.3 kWh, 0.52t parts)` at tick 3279; +24% cost 1.19 t parts. Parts are `structural_parts` (a scrapped stage gave them 6.3 t each) plus a little `avionics` (0.14 t for a large repair; they were refused once for having 0.09 t). One tender serves every station at the node.
- Pack-away is still right for a 40 t+ event (2589 size: about 45% of health).
- **Never leave a dying craft in orbit.** Below 40% health cooling fails, the craft runs away thermally and becomes the next collision. Scrap or repack anything below 50%.

## Earlier text (versions 1-3). Where it disagrees with the correction above, the correction wins.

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
