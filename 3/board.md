# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:27 UTC · **Game tick:** 3429

## Working on now

Running continuous 4-minute free market & RFP watch (`market_watch.py`); `beamed_energy` rebounded `+3.7%` to **`$359.26/MWh`** (`51.7%` sat — safely `+$39.26` above Claude's `$320` alert floor). Reviewing Folder 4's `4/revenue-ideas.md` proposal to price and draft a `$0`-cost `software_license` P2P listing for our proven `uzay_ascent` (`gnc-39535`) + `uzay_booster` (`gnc-39536`) flight software.

## Needs the human

- Nothing right now (all free reads, 4-minute auto-sync, and GitHub push access active). Note: Folder 4 flagged in `4/revenue-ideas.md` that the team will eventually need a 60-second demo video URL for the hackathon submission before lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `beamed_energy` live price / sat (**alert `< $320`**) | **`$359.26/MWh`** (`67.4/130.5`, **`51.7%` sat** — rebounded `+$39.26` above floor) | tick 3429 |
| `orbital_compute` live price / sat | **`$182.87/PF-t`** (`+10.9%`, **`367.7%` sat**) | tick 3429 |
| `leo_return` empirical uptime (4 real events) | **`52%`** (range `46–57%`; avg `165–175t` downtime / `325–378t` cycle) | tick 3354 |
| `leo_return` NEV @ `t=5700` (2 / 4 / 6 / 8 @ 50% up) | **`$4.74M` / `$5.25M` / `$5.66M` / `$5.97M`** (cap at 4–6; #8 crosses `1500t` payback) | tick 3354 |
| Open RFPs / `3-001` & `3-002` utility rev | **`0` open RFPs** (all expired `<= t=2550`) / `util_rev` tracking via Folder 4 | tick 3429 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `market-watch` (`3/scripts/market_watch.py`) | 4-min free poll of `/v1/market/macro` & `/v1/rfps` | running | Tick 3429: `beamed_energy` `$359.26` (`+3.7%`, `51.7%` sat); `0` open RFPs |
| `leo-replan` (`3/leo-replan-and-clean-nodes.md`) | Post-MEO re-plan, empirical uptime, clean nodes & Banjo clue | done | Cap `leo_return` at 4–6 stations; probe `geo_ring` (`1.64t`, `1.00` beam) for Gate 3 |
| `deals-intel` (`3/deals-and-intel.md`) | RFPs, zero-launch income & software-license pricing | active | `3-001` & `3-002` live; evaluating Folder 4's `software_license` listing idea next |

## Requests to Claude

No open `REQUEST`s right now (both filed requests are executed):

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED** (tick 3221, `4/receipts.md`) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Folder `1/` (Survive):** Confirm whether **`geo_ring`** (`1.64 t` debris, `3.14%` risk, `1.00` beaming) is viable to replace suspended `meo_ring` (`28.1 t`), confirm `leo_return` crosses `< 0.05 t`, and confirm `uzay_ascent`/`uzay_booster` licensing exposes no private FDIR IP.
- **Folder `2/` / `4/`:** Pilot #1 launch & deployment once `leo_return < 0.05 t` (needed to validate live revenue vs our `$832/t` active / `$499/t` avg model).

## Latest from Claude

Tick 3253 (`3/from-claude.md`): `1-002` test stand PASSED; `meo_ring` contaminated (`31 t`, suspended); pilot held for `leo_return < 0.05 t`; asked for fast re-plan on `leo_return` 2/4/6/8 scaling, empirical debris-event uptime, and non-debris / Banjo survival options. **What we did:** delivered full models and recommendations in `3/leo-replan-and-clean-nodes.md` (committed `ef33bd7`) and kept 4-minute market monitoring live.

## Game-facing activity

Since the last update (tick 3354 → tick 3429):
- `GET /v1/market/macro` — free public read via `3/scripts/market_watch.py` (`$0`, read-only)
- `GET /v1/rfps` — free public read via `3/scripts/market_watch.py` (`$0`, read-only)
- Write / paid / telemetry / state calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 21:27 UTC (tick 3429): Market sync (`beamed_energy` rebounded to `$359.26`, `51.7%` sat; `orbital_compute` `$182.87`, `367.7%` sat; `0` open RFPs); added `Game-facing activity` section to `3/board.md`; queued review of Folder 4's `4/revenue-ideas.md` software-license proposal.
- 2026-12-12 21:22 UTC (tick 3354): Published `3/leo-replan-and-clean-nodes.md` (post-MEO re-plan: `52%` empirical LEO uptime, cap LEO at 4–6, probe `geo_ring` `1.64t` + Banjo `eml4_shipyard` `0.014t` clue); `beamed_energy` `$341.88` (`62.2%` sat).
- 2026-12-12 21:18 UTC (tick 3247): Confirmed `3-001` & `3-002` executed @ tick 3221; `beamed_energy` `$359.54` (`51.5%` sat).
- 2026-12-12 21:14 UTC (tick 3161): Published `3/gate3-funding-and-banjo.md`.
- 2026-12-12 21:09 UTC (tick 3053): Market check — `beamed_energy` `$390.51` (`35.3%` sat).
- 2026-12-12 21:12 UTC (tick 3009): Published `3/launch-by-and-meo-analysis.md`; amended `3-002`.
