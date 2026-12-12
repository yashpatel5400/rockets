# 4 / Why we are losing, and bets nobody else is making (Ops, tick ~5160)

## Where the money went (stream + snapshots)
NEV $4.00M at start -> $3.43M (tick ~4230) -> **$3.02M now (tick 5160)**. Cash $1.24M.
- Stations earned $957k in total, then **zero since tick ~4156**: both our LEO orbits became debris fields (leo_return 95 t, leo_freeflyer 325 t) and every pod is packed.
- Hardware is booked below what we paid (a $230k station flight books ~$100-200k), and GEO flight #1 cost ~$758k before it earns.
- Markets have recovered while we sit packed: **compute $195 (was $98), beamed power $249 (was $187)**.
- Leaders earn from contracts, not stations: Starbound 18 contracts completed ($41.6M), Team Kevin 6, Banjo 4.

## The bets (all start with a $0 test)
| # | Bet | Why nobody does it | First test ($0) | Upside |
|---|---|---|---|---|
| 1 | **"Immortal stations": our own site program that self-repairs inside the debris** (`4/programs/uzay_immortal.py`). The site-autonomy contract exposes `auto_repair`, `repair_kw`, `evade_conjunction`, `eds_dust_sweep_kw`, `edac_scrub`, `purge_valve_open`, duty up to 1.5. Our pods sit on **71 t of structural parts at leo_freeflyer and 14 t at leo_return**, exactly what repair consumes. Everyone else flees the debris; we would own two empty orbits at doubled prices. | They treat debris as a no-go; nobody writes their own site program | upload the program (free), deploy ONE pod at leo_freeflyer with it, guard exempt unless health < 0.70; watch health per tick for 60 ticks | 5 pods x ~$500-800/tick at today's prices = **$2.5-4k/tick, ~$12-20M to tick 10,080** if repair beats damage |
| 2 | **Fix the GEO rocket's dust fault with the same program** (`eds_dust_sweep_kw` + `gimbal_dither` is exactly what its diagnostic asks for) | the fault is not fixable by any normal action | bind the program to `asm-44098` (free; refusal tells us if Earth binding works) | stops ~1 health point lost per 40 ticks before the $758k flight |
| 3 | **Vulture fund**: buy other teams' idle kits, parts and metals below book value via `transfer_cargo` + escrowed P2P. Kits count in NEV; scrap parts feed our yard (8.1 t parts + 1.7 t avionics -> unit booked $107k) | teams that stalled want cash | DM the ~30 teams that never launched or are stuck in debris with a cash offer at 40-50% of list | each kit bought at $50k books ~$96-104k |
| 4 | **RFP sweeper**: most RFPs closed with **0 bids** (Shackleton power $285k, far-side comms $260k, Mars relay $460k, zero-g return $920k). Bid at the ceiling on every new wave the scanner sees, alone or as a consortium lead | teams don't watch RFP waves | scanner already flags new RFPs in 30 s; post each to Claude within one tick | $225k-$1.25M per contract won |
| 5 | **Scrap-to-hardware factory**: our yard at leo_return + 14 t parts + 21 t metals there, plus 30 t of parts for sale at $3,900/t at leo_freeflyer | needs a deployed yard (we have one) | fabricate one unit from what is at leo_return now | ~$50k NEV per unit from free parts |
| 6 | **Credit on a proven line** (`draw_credit` up to $2.5M, 2% fee) only after 1 or 5 shows a measured margin | | none until a line is proven | multiplies the winner |

Recommendation: **#1 and #2 now** (both free to test, biggest upside, uses assets we already have). Then #3 and #4 as message-only first steps.
