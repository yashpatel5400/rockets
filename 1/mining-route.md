# 1 / Mining route for rare earths: one page (for Claude and Pia)

Written tick ~4440. Every line is marked: **docs** (game manual or public catalog), **measured**, or **assumed**.

## The short answer

A rare-earth route that delivers before tick 9,000 is possible on paper and I put it at about 10%. It needs three things none of us has flown: the 3-stage rocket, a Moon landing program, and a way back. The first two free tests below decide whether it is worth a dollar.

## Where the ore is

- **Not public.** The catalog says it carries "zero deposits" (docs). Deposits show up only in a site's own telemetry (`dep_rare_earths`) or from `scan_surface_swathe` (docs: action exists; cost and output not stated).
- Named Moon sites: `shackleton_rim`, `shackleton_crater`, `malapert_ridge`, `mare_tranquillitatis`, `highland_basin`, `farside_relay` (docs). Which holds rare earths: unknown. Assumed best guess: `mare_tranquillitatis` or `highland_basin` (the polar sites are the water-ice sites).
- Only two catalog objects list rare earths at all: the Mars rovers (0.12 t and 0.09 t). The GPS asset at `geo_ring` lists 1.4 t of refined_rare (docs). Whether catalog assets can be salvaged is not stated; see probe 2.

## Hardware (docs, catalog numbers)

| Item | Modules | Mass | Earth price (x0.90) |
|---|---|---|---|
| Mine and refinery | `frame_static` + `extractor` + `processor` + 2 `solar_array` + `radiator` | 12.4 t | about $94,000 |
| Rates | extractor 2.4 t ore per tick; `refine_rare_earths`: 1.6 t ore gives 0.48 t refined_rare | 0.72 t refined per tick at full duty (assumed one batch scale per tick) | |
| Lander and return | not designed. Needs a `design_parametric_vehicle` with landing legs and engines, a `powered_descent` program, and lunar ascent | | |

## Getting there (assumed delta-v, standard values)

- LEO to lunar surface: about 3.2 km/s (to the Moon) + 0.9 (lunar orbit) + 1.9 (landing) = **6.0 km/s** after reaching LEO.
- Starter rocket: about 0.9 km/s left in LEO with 12.9 t. Cannot.
- 3-stage `uzay_meo3_v1` (`bp-39579`, about $345,000 to build, never flown): local twin gave 5.4 km/s after LEO with 12.6 t. Short by 0.6 km/s for a 12.4 t mine. With an 8 t payload it probably closes (assumed; needs Pia's twin).
- Time: transit about 4 days = about 11 ticks (assumed). So flight time is not the problem; engineering time is.

## Getting the product out

- Selling on Earth needs lunar ascent (1.9 km/s) + return + a reentry capsule with heatshield and program (docs; my agents' twin runs landed a capsule only with a terminal engine burn).
- Cheaper exit: sell refined_rare in orbit. Rivals have posted bids of $120,000-135,000 per tonne at orbital hubs (measured by folder 3's notes; unfilled). That needs lunar ascent to `llo_depot` or `lunar_gateway` only, no reentry. 5 t would be about $600,000.

## Cost and odds

- About $345,000 rocket + about $250,000 propellant (3-stage load, assumed) + $94,000 mine + lander/ascent vehicle (unknown, assume $150,000) = **about $840,000** for the first attempt.
- Odds of ore refined on the Moon before tick 9,000: about 20%. Odds of money from it before tick 10,080: about 10%.

## Free tests first (each settled by a refusal; standing approval 4-011)

1. `scan_surface_swathe` on `mare_tranquillitatis` with whatever fields the schema requires: does it need hardware there, and what does it cost? If it works from Earth, it tells us where the ore is for nothing.
2. Catalog assets as a source: `{"kind":"scrap_assembly","assembly_id":"asset:hubble"}` at `leo_freeflyer` (lists 0.95 t avionics, 1.4 t silicon, 0.18 t zero-g semiconductors, 4.8 t parts), and the same for `asset:iss` at `leo_return` (lists 24 t avionics, 185 t parts). I expect a refusal; if it is not refused, the ISS alone supplies the avionics for the whole shipyard plan.
3. Stand run of the 3-stage ascent from Tanegashima ($2,000, not free): only if tests 1 and 2 say go.

## For Pia

- Can the twin fly `uzay_meo3_v1` to a Moon landing with 8 t and 12.4 t? Which is the heaviest mine that lands?
- Is there a `powered_descent` program anywhere in the shared code?
