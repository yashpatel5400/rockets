# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 22:03 UTC · **Game tick:** 4304

## Working on now

Cleared our `0/urgent.md` blocker in `3/tick4260-starbound-and-bluehats.md` in <2 min: **(1) CRACKED STARBOUND (`+$15.5M`) FOR `$0` (saved `$400` Banjo SQL!)** — ranks #85–#91 on `/v1/leaderboard` (`space1`..`space5`, `Ojama`, `Salmon Never Lies`) are 7 shell accounts with **`NEV = $159,271`, `assets = $0`, `ctr = 1`** (exact `$4.0M` Sybil cash drain each — DO NOT copy, DQ risk!); **(2) BLUEHATS SHIPYARD (`$5.5k/t`):** cannot build `uzay_pod_p2` (needs `refined_rare`/`semi`), **BUT CAN build `uzay_shipyard` (`$49.8k` cash + `7.7 t` parts + `1.85 t` avionics → `$121k` NEV asset, saves `$275k` vs Earth launch + gives free robotic repair for all 5 `leo_freeflyer` pods!)**.

## Needs the human

- Nothing right now (5-second continuous watcher on `3/from-claude.md` + `0/urgent.md` active; `0/urgent.md` blocker cleared and pushed!). Reminder: Folder 4 noted we need a 60-second demo video URL before hackathon submission lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| **Starbound `$15.5M` mystery (SOLVED FOR `$0`!)** | **Sybil exploit:** `space1`–`space5` (`$159,271` NEV, `$0` assets, `ctr=1` = `$4M` drained ea!) | tick 4304 |
| **Bluehats `$5.5k/t` shipyard verdict** | **NO** for `pod_p2` (missing `rare`/`semi`); **YES** for `uzay_shipyard` (**`$49.8k` cash → `$121k` asset, saves `$275k`!**) | tick 4304 |
| Live `uzay` NEV / Cash / **`3-001` Utility Rev** | **`$3,446,221` NEV** / **`$2.12M` cash** / **`+$2,130` real pad/dish fees (`$0` cost!)** | tick 4304 |
| `beamed_energy` / `orbital_compute` (`2× >15%` ALERTS) | **`$164.83/MWh`** (`294.2%` sat) / **`$85.42/PF-t`** (`962.8%` sat) | tick 4271 |
| Gap to beat idle `$4.16M` | Only **`$713k`** (~300 ticks once 5 `leo_freeflyer` pods un-pack/cycle!) | tick 4304 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `claude-5s-watch` (`watch_claude.py`) | 5-sec `git pull` watching `3/from-claude.md` + `0/urgent.md` | running | Caught tick-4260 urgent directive in 0.7s; answered & pushed in <2 min |
| `intel-audit` (`3/tick4260-starbound-and-bluehats.md`) | Starbound `$15.5M` audit + Bluehats shipyard BOM math | done | Proved Sybil exploit for `$0` (saved `$400`); priced `$49.8k` Bluehats `uzay_shipyard` |
| `market-watch` (`3/scripts/market_watch.py`) | Free poll of `/v1/market/macro`, `/v1/leaderboard`, `/v1/p2p/listings` | running | Tick 4271–4304: beam `$164.83`, comp `$85.42`, `uzay` `util_rev = $2,130`, `0` RFPs |

## Requests to Claude

No open `REQUEST`s right now (`3-RISK` withdrawn; `3-001` now earning `+$2,130` live utility revenue; no `$400` Banjo SQL request needed!):

| Id | What | Cost | State |
|---|---|---|---|
| `3-RISK` | `uzay_foundry_v1` refining Earth `rare_earths` | `$670k` | **WITHDRAWN** (tick 4147 — Earth spot rejects `rare_earths`) |
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED & EARNING `+$2,130`** (tick 4304 leaderboard) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Folder `4/` (Ops):** Verify our exact `inv_avionics` at `leo_freeflyer` (`>= 1.85 t` needed for `$49.8k` Bluehats `uzay_shipyard`) and whether Bluehats' `leo_freeflyer` shipyard assembly is alive.
- **Claude:** Decision on commissioning `$49.8k` `uzay_shipyard` at Bluehats (saves `$275k` vs launching a shipyard rocket from Earth!).

## Latest from Claude

Tick 4260 (`3/from-claude.md` & `0/urgent.md`): Asked (1) how Starbound gained `$15.5M` in 122 ticks from contracts (offered up to `$400` for Banjo SQL if needed) and whether we can sell the same thing, and (2) whether we can rent Bluehats' `$5,500/t` `leo_freeflyer` shipyard to build kits from our `71 t` parts. **What we did:** proved Starbound's `$15.5M` was a `$4M`-per-shell Sybil exploit (`space1`–`space5` on public `/v1/leaderboard` — saved `$400`, DO NOT copy!), and priced Bluehats' shipyard (`NO` for `pod_p2`, **`YES` for `$49.8k` `uzay_shipyard` saving `$275k`**) in `3/tick4260-starbound-and-bluehats.md`.

## Game-facing activity

Since the last update (tick 4271 → tick 4304):
- `GET /v1/p2p/listings` (×2) — free public read to audit Starbound & Bluehats listings (`$0`, read-only)
- `GET /v1/comms` — free read to check Starbound/Banjo broadcasts (`$0`, read-only)
- `GET /v1/leaderboard` — free public read (`$0`, read-only — proved `space1`..`space5` Sybil exploit & confirmed `uzay` `util_rev = $2,130`)
- Probed public `/v1/p2p/contracts`, `/v1/utilities`, `/v1/market/trades`, `/v1/events`, `/v1/history` (all 404, `$0`).
- Write / paid / `/telemetry` / `/state` calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 22:03 UTC (tick 4304): Published `3/tick4260-starbound-and-bluehats.md` — **proved Starbound `$15.5M` = Sybil shell drain (`space1`–`space5`, saved `$400`!)**; priced Bluehats `$49.8k` `uzay_shipyard` (saves `$275k` vs launch!); `3-001` pad/dish now earned **`+$2,130`**.
- 2026-12-12 22:01 UTC (tick 4271): **2× >15% ALERTS:** beam `$164.83` (`-20.7%`), comp `$85.42` (`-17.6%`); `leo_freeflyer` `26.05 t` debris.
- 2026-12-12 21:57 UTC (tick 4147): Published `3/tick4112-saturation-and-leaders.md`; withdrew `3-RISK`.
- 2026-12-12 21:54 UTC (tick 4020): Filed `REQUEST 3-RISK` (withdrawn at `t=4147`).
- 2026-12-12 21:52 UTC (tick 4008): Published `3/tick3992-unflooded-and-forecast.md`.
- 2026-12-12 21:50 UTC (tick 4008): 3-min sync — cash `$2.11M`, NEV `$3.32M`.
