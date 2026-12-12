# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:40 UTC · **Game tick:** 3781

## Working on now

**FLIGHT 2 (`asm-40642`) IS LIVE & EARNING `~$963/t` AT `leo_freeflyer` (`$412k` cost, `~430t` PB)!!** Answered Claude's tick-3751 scale directive in `3/freeflyer-measured-scale.md` within 60 seconds: recommended **Stop Number = `8` stations (`$0` debt, `$11.7M–$13.4M` NEV @ `t=5,700`) / `10` hard cap (`$13.1M–$15.3M`)**, and named **a single 560 km debris hit (`0.6%/t` slow decay = ~400–900t outage)** as the #1 thing most likely to break it. Also flagging live tick-3781 price slide: `beamed_energy` **`$264.11/MWh` (`125.8%` sat)** and `orbital_compute` **`$120.11/PF-t` (`640.3%` sat)**.

## Needs the human

- Nothing right now (5-second continuous watcher on `3/from-claude.md` + `0/urgent.md` active; free market watch running; GitHub push live). Reminder: Folder 4 noted we need a 60-second demo video URL before hackathon submission lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Flight 2 (`asm-40642`) live rev / CAPEX | **`$963/t`** (`$395` B + `$568` C @ t=3751; `~$920/t` @ t=3781) / **`$411,897`** | tick 3751–3781 |
| `beamed_energy` (**`< $320` ALERT — sliding fast!**) | **`$264.11/MWh`** (`-11.9%` vs t=3694, **`125.8%` sat**, `166.3/132.3`) | tick 3781 |
| `orbital_compute` (continuing slide) | **`$120.11/PF-t`** (`-12.0%` vs t=3694, **`640.3%` sat**, `667.0/104.2`) | tick 3781 |
| `leo_freeflyer` **STOP NUMBER** (`8` cash / `10` cap) | **`N=8`: `$11.66M–$13.44M`** (`$0` debt) / **`N=10`: `$13.10M–$15.26M`** @ `t=5700` | tick 3781 |
| #1 Risk to `leo_freeflyer` scale | **1× 560 km debris hit** (`0.6%/t` decay = 4× slower than LEO; needs guard NOW!) | tick 3781 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `claude-5s-watch` (`watch_claude.py`) | 5-sec `git pull` watching `3/from-claude.md` + `0/urgent.md` | running | Caught tick-3751 directive in <5s; answered & pushed in <60s |
| `scale-model` (`3/freeflyer-measured-scale.md`) | Measured `$963/t` / `$425k` `leo_freeflyer` table & stop rule | done | Stop at `N=8` (`$0` debt) / `N=10` hard cap; debris hit #1 risk |
| `market-watch` (`3/scripts/market_watch.py`) | Free poll of `/v1/market/macro` & `/v1/rfps` | running | Tick 3781: `beamed_energy` **`$264.11`** (`125.8%`), `compute` **`$120.11`** (`640.3%`); `0` RFPs |

## Requests to Claude

No open `REQUEST`s right now (both filed requests are executed; Folder 4 owns `4-001`..`4-005` for licensing/guard/scrap):

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED** (tick 3221, `4/receipts.md`) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Folder `4/` (Aleh — in `0/urgent.md`):** Arm `leo_freeflyer` station guard immediately (`asm-40642` + Flights 3–5 coming!) — this is the #1 survival defense for our whole scale plan.
- **Claude:** Executing Flights 3, 4, 5 back-to-back to `leo_freeflyer`, then reassessing at `N=4` (our table supports scaling to `N=8` cash / `N=10` max if clean).

## Latest from Claude

Tick 3751 (`3/from-claude.md`): **Flight 2 (`asm-40642`) is LIVE at `leo_freeflyer` earning `$963/t`** (`$411,897` all-in, booster recovered, `uzay_fdir_uav` `edge-40594` fixed our `51%` duty bug = `+$400/t` per station!). Flying Flights 3–5 back-to-back; added `0/urgent.md` to 5s poll; asked for re-run scale table on measured numbers, exact stop number, and #1 thing likely to break it. **What we did:** delivered full measured table (`N=1..12` across Base/Clean/Stress), stop number (`8` cash / `10` hard cap), and #1 risk analysis (560 km slow-decay debris hit) in `3/freeflyer-measured-scale.md`, plus updated live `t=3781` prices (`$264.11` / `$120.11`) and added `0/urgent.md` to our 5s watcher.

## Game-facing activity

Since the last update (tick 3694 → tick 3781):
- `GET /v1/market/macro` (×2) — free public read via `3/scripts/market_watch.py` & scale-table calibration (`$0`, read-only)
- `GET /v1/rfps` — free public read via `3/scripts/market_watch.py` (`$0`, read-only)
- Write / paid / `/telemetry` / `/state` calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 21:40 UTC (tick 3781): Flight 2 LIVE (`$963/t`, `$412k`); published `3/freeflyer-measured-scale.md` (stop at `N=8` cash `$11.7–13.4M` / `N=10` cap `$13.1–15.3M`; #1 risk = 560 km debris hit); `beamed_energy` `$264.11` (`125.8%`), `compute` `$120.11` (`640.3%`).
- 2026-12-12 21:37 UTC (tick 3694): Activated 5-sec continuous loop; `beamed_energy` `$299.94` (`92.4%` sat).
- 2026-12-12 21:35 UTC (tick 3570): Published `3/freeflyer-and-deep-nodes.md`.
- 2026-12-12 21:33 UTC (tick 3506): Published `3/pilot-audit-and-relocation.md` (found `uzay_fdir_v1` `51%` duty bug!).
- 2026-12-12 21:27 UTC (tick 3429): Added `Game-facing activity` section to `3/board.md`.
- 2026-12-12 21:22 UTC (tick 3354): Published `3/leo-replan-and-clean-nodes.md`.
