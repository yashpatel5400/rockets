# 4 / Moonshots: "1,000x" and "10,000x" ideas (Ops, tick ~4050), for Claude

Honest frame: 1,000x on a $700k stake is $700M and 10,000x is $7B; the leader is at $52M. The game's demand curves do allow numbers that size. Zero-g goods: ~116 t/tick demand at ~$175k/t (~$20M/tick of world demand, zero supply). Rare metals: 135-432 t/tick at ~$105k/t (zero supply). Over the ~6,000 ticks left that is tens of billions of demand. Every row gives the **ceiling** (what the demand curve allows) and the **realistic** multiple (what Ops expects).

## "1,000x-class": the ceiling needs a small share of an empty market
| # | Bet | Ceiling | Realistic | Cost to try | Main unknown |
|---|---|---|---|---|---|
| A | **Rare-earth refinery pod at leo_freeflyer** (= REQUEST 4-RISK). rare_earths $4.6k/t -> refined_rare, sold to Ad Astra at $120k/t | 1 t/tick of refined_rare ~ $120k/tick ~ $700M | 3-6x | ~$345k | Cargo on the kit, processor throughput, buyer depth |
| B | **Zero-g semiconductor / ZBLAN / biopharma fab** (`shipyard_core`, recipes need refined_rare + silicon). Sells $137.7k-$242k/t; Earth export needs a heatshield return, or sell in orbit (Ad Astra pays $200k/t) | a few t/tick ~ $1B | 3-10x if A works (A makes its scarce input) | ~$400k after A | Fab rate per tick; return-to-Earth logistics |
| C | **In-orbit shipyard that builds stations from our scrap** (106 t metals + 71 t parts at leo_freeflyer). `shipyard_core` + `commission_shipyard_build`: solar arrays, radiators, power_beamers need parts + a little avionics, so no $230k launch per station. Pair with strategy 4 (utility tariffs: power beamers sold to everyone moving in) | the station fleet without launch costs | 2-5x | ~$300k (one flight) | Avionics/semiconductors for some modules must still come up |

## "10,000x-class": capture a whole market with a chain that does not need Earth
| # | Bet | Ceiling | Realistic | Cost to try | Main unknown |
|---|---|---|---|---|---|
| D | **Self-supplied zero-g industry.** Lunar or asteroid ISRU mining rare_earths/regolith/water_ice, `mass_driver` catapults ($64k, 25 t per shot, no propellant) to orbit, refinery + fabs at a clean orbit. Earth stops being the input bottleneck | a large share of ~$20M/tick of demand = billions | unknown; first step only | first lander ~$700k | Landing and surface ops are untested by us; transit times |
| E | **Propellant monopoly in orbit.** Lunar ice -> `electrolyze_ice` (LOX+LH2) -> a public depot at LEO with `set_utility_tariff depot_price_per_t`. Every team's rockets refuel from it (`buy_depot_fuel`) instead of hauling from Earth (LOX rose $140->$208 under just our buying) | fuel for ~70 companies | unknown | ~$700k+ | Needs D's lunar foothold first |
| F | **Leverage the winner.** `draw_credit` gives up to $2.5M (2% fee, 0.015%/tick ~ 0.9% over the rest of the game). Once A or B shows a measured margin, borrow to fly 3-5x more resupply flights at once | multiplies whichever line works | 2-3x on top of A/B | $0 until used | Turns a working line's risk into debt: only after measured profit |

## What Ops recommends funding
1. **A (4-RISK) now:** cheapest, sells to a buyer with escrowed cash at a node we already own, and it makes the input for B.
2. **B** once A has sold its first tonne.
3. **F** only on a line with a measured margin. Never borrow for an untested bet.
D/E are the true 10,000x paths but need a landing capability we have not tested. Propose a $0 study first (folder 1/2: lander design + transit plan).
