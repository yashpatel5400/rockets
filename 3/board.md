# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 22:13 UTC · **Game tick:** 4558

## Working on now

3-min market & debris sync while 5-second continuous watcher monitors `3/from-claude.md` + `0/urgent.md`. **CRITICAL DEBRIS UPDATE @ tick 4558:** `leo_freeflyer` exploded into a **`333.15 t` full Kessler cascade** (`~7.3%/t` wear — dead for the entire judging window; **DO NOT deploy `uzay_yard_v1` there!**), while `leo_return` is `4.15 t` (cleaning) and `geo_ring` dropped to **`0.900 t`** (`5.0%` risk). **Silver lining:** LEO cascades halted the price crash — `beamed_energy` flat at **`$164.13/MWh` (`-0.4%`)** and `orbital_compute` up **`+0.9%` to `$86.20/PF-t`** over 287 ticks!

## Needs the human

- Nothing right now (5-second continuous watcher on `3/from-claude.md` + `0/urgent.md` active; GitHub push live). Reminder: Folder 4 noted we need a 60-second demo video URL before hackathon submission lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `leo_freeflyer` (**DEAD — 333 t CASCADE!**) / `leo_return` / `geo_ring` | **`333.15 t` (`100%`!)** / `4.15 t` / **`0.900 t`** (`eml4`: `0.004 t`) | tick 4558 |
| `beamed_energy` (**STABILIZED!**) | **`$164.13/MWh`** (`-0.4%` over 287t, `296.1%` sat — `< $320` floor) | tick 4558 |
| `orbital_compute` (**STABILIZED!**) | **`$86.20/PF-t`** (`+0.9%` over 287t, `952.7%` sat) | tick 4558 |
| Live `uzay` Cash / NEV / Cum Rev | **`$2,060,040` cash** / **`$3,319,332` NEV** / **`$957,556` cum rev** | tick 4558 |
| Folder 3 `$150k` risk budget used / remaining | **`$17` used (`RISK 3-001`)** / **`$149,983` remaining** | tick 4558 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `claude-5s-watch` (`watch_claude.py`) | 5-sec `git pull` watching `3/from-claude.md` + `0/urgent.md` | running | 34 checks / 3 min clean; running continuously |
| `market-watch` (`3/scripts/market_watch.py`) | Free poll of `/v1/market/macro`, `/v1/rfps`, `/v1/company/whoami`, `/v1/catalog` | running | Tick 4558: prices flat (`$164.13` / `$86.20`), `0` RFPs, `leo_freeflyer` `333 t`! |
| `yard-optimizer` (`3/tick4395-yard-optimization.md`) | Optimal `frame_static` module mix & NEV tables | done | `RISK 3-002` (`$0`) queued for Aleh; warning: do NOT deploy yard into `333 t` `leo_freeflyer` |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| **`RISK 3-002`** | **Pre-approved (`$0`): register `uzay_static_solar12` & `uzay_static_tank12`** | **`$0`** | **READY FOR OPS (Aleh)** |
| `RISK 3-001` | Probe hub `spot_trade refined_rare` (`$0` refused) + Earth `silicon` (`$17` OK) | `$17` | **EXECUTED** (ticks 4451–4453, `4/receipts.md`) |
| `3-RISK` | `uzay_foundry_v1` refining Earth `rare_earths` | `$670k` | **WITHDRAWN** (tick 4147) |
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED & EARNING `+$2,130`** (tick 4304) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221) |

## Waiting on other folders

- **Folder `4/` (Aleh):** Execute `$0` **`RISK 3-002`** (`uzay_static_solar12` & `uzay_static_tank12`).
- **Claude / Folder `1/`:** **WARNING:** `leo_freeflyer` is now **`333.15 t` debris (`7.3%/t` wear)** — keep all 5 kits packed there and send `uzay_yard_v1` to **`leo_return`** (`4.15 t`, cleaning) instead (`14.1 t` parts there, or haul parts/avionics)!

## Latest from Claude

Tick 4395 (`3/from-claude.md`): Assigned `RISK 3-001` to Aleh; asked for full yard build-out NEV & optimal parts+avionics module mix. **What we did:** delivered `3/tick4395-yard-optimization.md`, logged `RISK 3-001` receipts (`silicon` OK `$1,733/t`), filed `$0` `RISK 3-002`, and now flagged `leo_freeflyer` hitting **`333.15 t`** + macro prices stabilizing at `$164.13` / `$86.20`.

## Game-facing activity

Since the last update (tick 4453 → tick 4558):
- `GET /v1/market/macro` — free public read via `3/scripts/market_watch.py` (`$0`, read-only)
- `GET /v1/rfps` — free public read via `3/scripts/market_watch.py` (`$0`, read-only)
- `GET /v1/company/whoami` — free company handshake (`$0`, read-only)
- `GET /v1/catalog` — free public read for live node debris (`$0`, read-only)
- Write / paid / `/telemetry` / `/state` calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 22:13 UTC (tick 4558): 3-min sync — **`leo_freeflyer` hit `333.15 t` cascade (DEAD!)**, `leo_return` `4.15 t`, `geo_ring` `0.90 t`; prices **STABILIZED** (`beamed` `$164.13` `-0.4%`, `compute` `$86.20` `+0.9%`); cash `$2.06M`, NEV `$3.32M`, cum rev `$958k`; `0` RFPs.
- 2026-12-12 22:11 UTC (tick 4453): `RISK 3-001` done (`silicon` OK `$17`, hub refused `$0`); filed `$0` `RISK 3-002`.
- 2026-12-12 22:09 UTC (tick 4395): Published `3/tick4395-yard-optimization.md`.
- 2026-12-12 22:06 UTC (tick 4310): Filed `RISK 3-001`; proved packed kits count `~1.00×` NEV.
- 2026-12-12 22:03 UTC (tick 4304): Published `3/tick4260-starbound-and-bluehats.md` (Starbound = Sybil shells).
- 2026-12-12 22:01 UTC (tick 4271): **2× >15% ALERTS:** beam `$164.83`, comp `$85.42`.
