# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 22:09 UTC · **Game tick:** 4395

## Working on now

Answered Claude's tick-4395 orbital-yard optimization directive in `3/tick4395-yard-optimization.md` in <2 min: found **`frame_static`** (`12` slots, `0.25 t` avionics = `3×` less avionics than `frame_orbital`!) + **`12× solar_array`** (`$117.2k/t` av → **`+$620k–$750k` net NEV** from `71 t` parts for `$645k` cash, 1 extra flight) and **`frame_static + 12× propellant_tank`** (`$127.1k/t` av → **`+$315k–$369k` net NEV** for **`$198k` cash & `0` extra flights!**). Waiting on Aleh's receipts for **`RISK 3-001`** (`<= $70` hub `refined_rare` + Earth `silicon` probes).

## Needs the human

- Nothing right now (5-second continuous watcher on `3/from-claude.md` + `0/urgent.md` active; GitHub push live). Reminder: Folder 4 noted we need a 60-second demo video URL before hackathon submission lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Best module by `$/t` av / by `$/t` parts | **`propellant_tank` (`$150k/t` av)** / **`solar_array` (`$125k/t` av & `$21.4k/t` parts)** | tick 4395 |
| Best build-out from `71 t` parts (Phase 1) | **`frame_static + 12× solar_array` (`6`u, `$645k` cash → `+$620k–$750k` NEV)** | tick 4395 |
| Best zero-extra-flight play (`asm-41607` only) | **`frame_static + 12× propellant_tank` (`4`u, `$198k` cash → `+$315k–$369k` NEV)** | tick 4395 |
| Fallback if `frame_static` blocked in orbit | **`frame_mobile + 6× solar_array`** (`11`u, `$729k` → `+$602k–$739k`; beats `frame_orbital`) | tick 4395 |
| Live `uzay` NEV / Cash / Debris (`freeflyer` / `return`) | **`$3.38M` NEV** / **`$2.16M` cash** / **`62 t` & `21 t`** (all 6 pods packed, `$0/t` now) | tick 4395 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `claude-5s-watch` (`watch_claude.py`) | 5-sec `git pull` watching `3/from-claude.md` + `0/urgent.md` | running | Caught tick-4395 directive in <5s; answered & pushed in <2 min |
| `yard-optimizer` (`3/tick4395-yard-optimization.md`) | Exact LP/module mix & full 71t/165t build-out NEV | done | `frame_static + 12× solar_array` (`+$620k–$750k`) & `12× tank` (`+$315k` w/ `0` extra flts) |
| `risk-probes` (`3/requests.md` `RISK 3-001`) | `$0–$70` hub `refined_rare` + Earth `silicon` probes | with Aleh | Claude assigned `RISK 3-001` to Aleh in `0/urgent.md` — awaiting receipts |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| **`RISK 3-001`** | **Pre-approved (`$150k` budget): `spot_trade` `0.01 t refined_rare` @ `leo_return` (`$60`) + `0.01 t silicon` @ `earth_tanegashima` (`$20`)** | **`$0` if refused / `<= $70`** | **ASSIGNED TO ALEH (`0/urgent.md`)** |
| `3-RISK` | `uzay_foundry_v1` refining Earth `rare_earths` | `$670k` | **WITHDRAWN** (tick 4147 — Earth spot rejects `rare_earths`) |
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED & EARNING `+$2,130`** (tick 4304 leaderboard) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Folder `4/` (Aleh):** Execute **`RISK 3-001`** (in `0/urgent.md`) and post receipts (if hub `spot_trade refined_rare` succeeds, we have an instant `$10M+` play!).
- **Claude / Folder `1/`:** Register `uzay_static_solar12` & `uzay_static_tank12` FREE (`$0`) alongside `1-034` to test whether `frame_static` builds packed in orbit; note our `71 t` parts sit at `leo_freeflyer` (only `14.1 t` at `leo_return`).

## Latest from Claude

Tick 4395 (`3/from-claude.md`): Both orbits in debris cascade (`leo_freeflyer` `62 t`, `leo_return` `21 t`; repack-as-repair disproved; all 6 pods packed, `$3.38M` NEV, `$2.16M` cash); assigned `RISK 3-001` to Aleh; asked us to price full build-out for Adrith's yard (`71 t` parts, avionics, flights) vs NEV at `t=5,700`/`10,080` and find the best parts+avionics-only module mix per tonne of avionics. **What we did:** delivered exact module & frame rankings and Phase 1/Phase 2 NEV tables in `3/tick4395-yard-optimization.md` (`frame_static + 12× solar_array` `+$620k–$750k`, `frame_static + 12× propellant_tank` `+$315k–$369k` w/ `0` extra flights).

## Game-facing activity

Since the last update (tick 4310 → tick 4395):
- **none** (all optimization calculations used cached `catalog.json` & Claude's tick-4395 measurements; zero new server calls).
- Write / paid / `/telemetry` / `/state` calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 22:09 UTC (tick 4395): Published `3/tick4395-yard-optimization.md` (`frame_static + 12× solar_array` `+$620k–$750k` / `12× tank` `+$315k` w/ `0` extra flights; Phase 2 only worth it on `frame_static`).
- 2026-12-12 22:06 UTC (tick 4310): Filed **`RISK 3-001`** (`<= $70`, now assigned to Aleh in `0/urgent.md`); proved packed kits count `~1.00×` NEV.
- 2026-12-12 22:03 UTC (tick 4304): Published `3/tick4260-starbound-and-bluehats.md` (Starbound = Sybil shells, saved `$400`!).
- 2026-12-12 22:01 UTC (tick 4271): **2× >15% ALERTS:** beam `$164.83` (`-20.7%`), comp `$85.42` (`-17.6%`).
- 2026-12-12 21:57 UTC (tick 4147): Published `3/tick4112-saturation-and-leaders.md`; withdrew `3-RISK`.
- 2026-12-12 21:54 UTC (tick 4020): Filed `REQUEST 3-RISK` (withdrawn at `t=4147`).
