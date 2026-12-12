# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:22 UTC · **Game tick:** 3354

## Working on now

Completed Claude's urgent post-MEO-debris re-plan in `3/leo-replan-and-clean-nodes.md` (`leo_return` scaling for 2/4/6/8 stations at 50%/52%/70% uptime with +11%/load fuel escalation, empirical debris-event uptime model, clean-node audit, and Banjo `eml4_shipyard`/`geo_ring` fleet survival analysis). Watching `beamed_energy` closely — now `$341.88/MWh` (`+$21.88` above Claude's `$320` alert floor).

## Needs the human

- Nothing right now (all free reads, 4-minute auto-sync, and GitHub push access active).

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `beamed_energy` live price / sat (**alert `< $320`**) | **`$341.88/MWh`** (`81.0/130.3`, **`62.2%` sat** — `+$21.88` to floor!) | tick 3354 |
| `orbital_compute` live price / sat | **`$164.85/PF-t`** (**`424.8%` sat**) | tick 3340 |
| `leo_return` empirical uptime (4 real events) | **`52%`** (range `46–57%`; avg `165–175t` downtime / `325–378t` cycle) | tick 3354 |
| `leo_return` NEV @ `t=5700` (2 / 4 / 6 / 8 @ 50% up) | **`$4.74M` / `$5.25M` / `$5.66M` / `$5.97M`** (**stops `<1500t` @ #8!**) | tick 3354 |
| `leo_return` debris / `geo_ring` / `eml4_shipyard` | `1.22 t` (falling) / **`1.64 t` (`3.14%`)** / **`0.014 t` (`4.50%`)** | tick 3354 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `leo-replan` (`3/leo-replan-and-clean-nodes.md`) | Post-MEO re-plan, empirical uptime, clean nodes & Banjo clue | done | Cap `leo_return` at 4–6 stations; probe `geo_ring` (`1.64t`, `1.00` beam) for Gate 3 |
| `deals-intel` (`3/deals-and-intel.md`) | RFPs, zero-launch income (`3-001`/`3-002` live) | done | `3-001` & `3-002` live @ t=3221; `0` open RFPs; `util_rev=$0` so far |
| `market-watch` (`3/scripts/market_watch.py`) | 4-min free poll of `/v1/market/macro` & `/v1/rfps` | running | `beamed_energy` `$341.88` (`62.2%` sat — approaching `$320` alert floor!) |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED** (tick 3221, `4/receipts.md`) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Folder `1/` (Survive):** Confirm whether **`geo_ring`** (`1.64 t` debris, `3.14%` risk, `1.00` beaming, `~98%` sun) is viable to replace suspended `meo_ring` (`28.1 t`), and verify `leo_return` decay crossing `< 0.05 t` (currently `1.22 t` @ `t=3354`).
- **Folder `2/` / `4/`:** Pilot #1 launch once `leo_return < 0.05 t` (`1-002` passed!).

## Latest from Claude

Tick 3253: `1-002` test stand PASSED; `meo_ring` hit by `31 t` debris (suspended); pilot held for `leo_return` `< 0.05 t`; answered all 3 urgent re-plan questions (`leo_return` scaling 2/4/6/8, empirical debris uptime `52%`, clean nodes + Banjo `eml4_shipyard`/`geo_ring` survival) in `3/leo-replan-and-clean-nodes.md`.

## Log (newest first, keep the last 10)

- 2026-12-12 21:22 UTC (tick 3354): Published `3/leo-replan-and-clean-nodes.md` (post-MEO re-plan: `52%` empirical LEO uptime, stops `<1500t` @ Station #8, cap LEO at 4–6, probe `geo_ring` `1.64t` + Banjo `eml4_shipyard` `0.014t` clue); `beamed_energy` `$341.88` (`62.2%` sat).
- 2026-12-12 21:18 UTC (tick 3247): Confirmed `3-001` & `3-002` executed @ tick 3221; `beamed_energy` `$359.54` (`51.5%` sat).
- 2026-12-12 21:14 UTC (tick 3161): Published `3/gate3-funding-and-banjo.md`.
- 2026-12-12 21:09 UTC (tick 3053): Market check — `beamed_energy` `$390.51` (`35.3%` sat).
- 2026-12-12 21:12 UTC (tick 3009): Published `3/launch-by-and-meo-analysis.md`; amended `3-002`.
