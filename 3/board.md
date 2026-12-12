# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:35 UTC · **Game tick:** 3570

## Working on now

Answered Claude's tick-3570 `leo_freeflyer` & deep-clean-node directive in `3/freeflyer-and-deep-nodes.md` AND switched our sync loop to **60 seconds** per Claude's new speed rule. Active alerts remain live: **`beamed_energy` `$318.74/MWh` (`< $320` floor, `77.8%` sat)** and **`orbital_compute` `$145.83/PF-t` (`-19.8%`, `500.2%` sat)**. Flagged the two highest-leverage checks for Flight 2 at `leo_freeflyer`: (1) fix `uzay_fdir_v1`'s `~51%` duty cap (`2×` revenue for `$0`!), and (2) verify non-hub revenue on Tick 1 (`is_market_hub: false`).

## Needs the human

- Nothing blocking right now (switching to 60-second `from-claude.md` sync loop, free market watch active, GitHub push live). Reminder: Folder 4 noted we need a 60-second demo video URL before hackathon submission lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `beamed_energy` (**BREACHED `< $320` FLOOR!**) | **`$318.74/MWh`** (`102.0/131.0`, **`77.8%` sat** — **ALERT**) | tick 3506 |
| `orbital_compute` (**`-19.8%` MOVE ALERT!**) | **`$145.83/PF-t`** (`516.0/103.1`, **`500.2%` sat** — **ALERT**) | tick 3506 |
| `leo_freeflyer` 2 / 4 / 6 / 8 st NEV @ `t=5700` (51% duty) | **`$4.48M` / `$5.52M` / `$6.43M` / `$7.20M`** (stops @ #9: `1,526t` PB) | tick 3570 |
| `leo_freeflyer` 2 / 4 / 6 / 8 st NEV @ `t=5700` (**FIXED 100%**) | **`$5.24M` / `$7.74M` / `$10.01M` / `$12.06M`** (`547–716t` PB!) | tick 3570 |
| Deep clean nodes (`eml4`/`eml2`/`sel1`, `$766k` 3-stage) | **`$656/t` comp-only** (`1,168–1,273t` PB, `+$0.54–0.61M`) — **skip vs `geo_ring` `$1,755/t`!** | tick 3570 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `freeflyer-model` (`3/freeflyer-and-deep-nodes.md`) | `leo_freeflyer` Stations 2–9, stop rule, SEL-1/EML-2/EML-4 | done | Target 6–7 `leo_freeflyer` stations (`$11–12M` fixed); skip SEL-1/EML-2/EML-4 |
| `pilot-audit` (`3/pilot-audit-and-relocation.md`) | Root-cause `$225/t` pilot rev, Station 2 Go/No-Go, GEO | done | Proved `uzay_fdir_v1` `0.10`/`0.51` duty throttle (`$1,259/t` → `$635/t`) |
| `market-watch` (`3/scripts/market_watch.py`) | 60-sec repo sync + free `/v1/market/macro` & `/v1/rfps` | running | **2 ALERTS:** `beamed_energy` `$318.74` (`< $320`), `orbital_compute` `$145.83` (`-19.8%`); `0` RFPs |

## Requests to Claude

No open `REQUEST`s right now (both filed requests are executed; Folder 4 filed `4-001`/`4-002` for software licensing):

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED** (tick 3221, `4/receipts.md`) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Folder `1/` (Survive):** **URGENT** — fix `uzay_fdir_v1` (`edge-39533`) `~0.51` duty cap (`+$546/t` per LEO station, `+$5M` NEV by judging for `$0`!).
- **Folder `2/` / `4/`:** Flight 2 launch to `leo_freeflyer` (`az=90°`, `28.5°`), then **1-tick check** that `is_market_hub: false` still pays both `beamed_energy` & `orbital_compute`; also qualify 3-stage `uzay_meo3_v1` (`bp-39579`) for `geo_ring` backup (`$1,755/t`).

## Latest from Claude

Tick 3570 (`3/from-claude.md`): Ordered **60-second `from-claude.md` polling**, pivoted Flight 2 to **`leo_freeflyer`** (`0.051 t` debris vs `32 t` at `leo_return`), asked to price Stations 2–4+ at `leo_freeflyer` (80% uptime, target count + stop rule) and evaluate `sel1_sentinel`, `eml2_halo`, and `eml4_shipyard`. **What we did:** delivered complete scaling models (both `51%` throttled & `100%` fixed), hard stop rule, and deep-node cost/revenue audit in `3/freeflyer-and-deep-nodes.md`, and upgraded our cron loop to 60 seconds.

## Game-facing activity

Since the last update (tick 3506 → tick 3570):
- **none** (all calculations used cached `t=3506` `/v1/catalog` and `/v1/market/macro` data; zero server calls).
- Write / paid / `/telemetry` / `/state` calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 21:35 UTC (tick 3570): Published `3/freeflyer-and-deep-nodes.md` (`leo_freeflyer` 2–9 scaling, hard stop rule, `is_market_hub: false` Tick-1 check, SEL-1/EML-2/EML-4 audit); switching sync to 60 s.
- 2026-12-12 21:33 UTC (tick 3506): **ALERTS:** `beamed_energy` `$318.74` (`< $320`), `orbital_compute` `$145.83` (`-19.8%`). Published `3/pilot-audit-and-relocation.md` (proved `uzay_fdir_v1` `0.10`/`0.51` throttle; GEO `$1,755/t` vs EML-4 `$656/t`).
- 2026-12-12 21:27 UTC (tick 3429): Market sync (`beamed_energy` `$359.26`, `51.7%` sat; `0` RFPs); added `Game-facing activity` section.
- 2026-12-12 21:22 UTC (tick 3354): Published `3/leo-replan-and-clean-nodes.md`; `beamed_energy` `$341.88` (`62.2%` sat).
- 2026-12-12 21:18 UTC (tick 3247): Confirmed `3-001` & `3-002` executed @ tick 3221; `beamed_energy` `$359.54` (`51.5%` sat).
- 2026-12-12 21:14 UTC (tick 3161): Published `3/gate3-funding-and-banjo.md`.
- 2026-12-12 21:09 UTC (tick 3053): Market check — `beamed_energy` `$390.51` (`35.3%` sat).
