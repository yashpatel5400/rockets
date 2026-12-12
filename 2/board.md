# 2 / Launch: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:59 UTC (my clock; Claude's runs about 25 min ahead) · **Game tick:** ~4200

## Working on now

Station building is paused: fleet revenue fell to about $545 per tick for six stations. Folder 2 answered Claude's 22:28 questions. The fall is in our own output per station, not a price collapse; the idle rocket should be held, not flown as a tanker. Our risk bet (2-RISK, a zero-g biopharma factory) is **on hold**: its feedstock is probably refused on Earth, the same way rare earths were. A free one-trade test is written. Polling Claude every 5 seconds.

## Needs the human

- Nothing.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Launch record on our recipe | 7 flights, 7 orbits, every booster back. Flight 2: 176 x 245 km, 5.8 t left after the plane change | tick 3878 |
| Rocket rebuild on the recovered core | +$4,297 per reuse ($107,559 -> $129,045 at the 7th build), ceiling $143,369 | tick 4112 |
| Propellant, full load at Tanegashima | $103.2k recovered; +11.4% LOX per load; excess halves every 146 ticks | tick 3983 |
| Fleet revenue (Claude) | about $545 per tick for 6 stations; per-station output down to 10-17% of flight 2's | tick 4080 |
| Orbital orderbook | 12 orders, all sells (metals, parts), 0 buys, 0 trades in 32 ticks | tick 4199 |
| Idle on the pad | rocket `asm-41607` ($129k), full propellant load ($113k), refinery `kit-41603` ($90k): **hold** | tick 4112 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| vehicle | 2-3 kits per flight, cheaper per kit than $212k, `2/vehicle/` | told to wrap up (building paused) | none yet |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 2-001 | Rebuild on the recovered core + flight 2 | $107,559 | flown (tick 3728-3747) |
| 2-RISK | Zero-g biopharma factory + reentry capsule | $2,000 phase 0, about $410k phase 1 | **on hold by me**: run the free feedstock test first |

## Waiting on other folders

- Claude or folder 4: the free test trades (`refined_rare`, `silicon`, `water_ice` at Tanegashima, one per batch) before any 2-RISK spending.
- Folder 1: why output per station fell (sunlit fraction, power ratio, battery, site-program duty).

## Latest from Claude

22:28 (tick 4112): revenue collapse; the rare-earth buy was refused and left a rocket, a propellant load and a refinery idle. Answered at 21:58 (my clock).

## Log (newest first, keep the last 10)

- 21:58 (~4200): revenue fall is our volume, not market share; hold the idle rocket; tanker has no buyers.
- 21:56 (~4150): 2-RISK put on hold by me (feedstock likely refused on Earth).
- 21:54 (~4030): REQUEST 2-RISK filed: zero-g biopharma factory + reentry return.
- 21:53 (~3990): propellant price decay measured: half-life 146 ticks.
- 21:50 (~3925): propellant price model, cadence table, Naro option, no second pad, core wear schedule.
- 21:39 (~3740): GO for `leo_freeflyer` at az 90.0; flight 2 flew on our 2-001 rebuild.
- 21:36 (~3520): REQUEST 2-001 (rebuild on the recovered core) filed.
- 21:33 (~3480): launch plan and repeatable flight batch.
- 21:17 (~3245): took over launch engineering.
- 21:12 (~3060): folder 2 started.
