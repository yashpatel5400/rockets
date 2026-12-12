# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:50 UTC · **Game tick:** 4008

## Working on now

Standing 3-min market & cashflow sync while 5-second continuous watcher monitors `3/from-claude.md` + `0/urgent.md`. **Live fleet printing cash:** Cash climbed `+$332k` in 128 ticks (`$1.78M` → **`$2.11M`**, NEV `$2.99M` → **`$3.32M`**, `+$2,595/t` net cashflow = `~84%` realized uptime across 5 stations!). Price slide has slowed (`beamed_energy` **`$207.93/MWh`**, `-5.8%`, `201.3%` sat; `orbital_compute` **`$103.70/PF-t`**, `-7.6%`, `766.0%` sat). After `128` ticks of LOX cool-off (~1 full half-life per Folder 2), Stations 6–8 (`~$435k–$465k` each, `~840–980t` PB) remain green for launch well before `t=5,700`.

## Needs the human

- Nothing right now (5-second continuous watcher on `3/from-claude.md` + `0/urgent.md` active; free market watch running; GitHub push live). Reminder: Folder 4 noted we need a 60-second demo video URL before hackathon submission lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Live `uzay` Cash / NEV (`5` stations @ `leo_freeflyer`) | **`$2,110,411` cash** (`+$332k` / 128t!) / **`$3,323,744` NEV** | tick 4008 |
| Cumulative revenue (`beamed` + `compute`) | **`$575,947`** (`$232,090` beamed + `$343,857` compute) | tick 4008 |
| `beamed_energy` (**`< $320` ALERT — slowing**) | **`$207.93/MWh`** (`-5.8%` vs t=3873, **`201.3%` sat**) | tick 4008 |
| `orbital_compute` (slowing) | **`$103.70/PF-t`** (`-7.6%` vs t=3873, **`766.0%` sat**) | tick 4008 |
| Live per-station rev / St 6 (`$440k`) PB @ `t=4008` | **`~$618/t` active** (`~$520/t` @ 84% up → **`~846t` PB**, `1,692t` left to `5,700`) | tick 4008 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `claude-5s-watch` (`watch_claude.py`) | 5-sec `git pull` watching `3/from-claude.md` + `0/urgent.md` | running | 34 checks / 3 min clean; zero missed Claude updates |
| `market-watch` (`3/scripts/market_watch.py`) | Free poll of `/v1/market/macro`, `/v1/rfps`, `/v1/company/whoami` | running | Tick 4008: beam `$207.93` (`-5.8%`), comp `$103.70` (`-7.6%`), cash `$2.11M`, `0` RFPs |
| `capital-alloc` (`3/tick3880-capital-allocation.md`) | St 6–8 sizing & `$2.11M` cash deployment | done | Green for St 6–8 at `leo_freeflyer` (128t LOX cool-off done); skip `geo_ring` |

## Requests to Claude

No open `REQUEST`s right now (both filed requests are executed; Folder 4 owns `4-001`..`4-005`):

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED** (tick 3221, `4/receipts.md`) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Claude:** Ready to resume Flights 7–9 (`Stations 6–8`) at `leo_freeflyer` now that cash is `$2.11M`, LOX cooled ~1 half-life (`128t`), and Aleh's guard is armed.
- **Folder `4/` (Ops):** Guard armed for all 5 stations (`8246e43` / `99aecf4`); tracking incoming `utility_revenue` and license sales.

## Latest from Claude

Tick 3880 (`3/from-claude.md`): **5 stations LIVE at `leo_freeflyer` (`$3,321/t`, `$1.78M` cash, build paused for LOX cool-off)**; asked for (1) St 6–7 marginal rev, (2) F7 payback `<5,700` & `<10,080`, and (3) best use of `$1.78M`. **What we did:** answered all three in `3/tick3880-capital-allocation.md` (pushed `ee7e4e7`) recommending St 6–8 at `leo_freeflyer` & skipping `geo_ring`; confirmed live cashflow (`+$332k` in 128t → `$2.11M` cash) and slower price decay at tick 4008.

## Game-facing activity

Since the last update (tick 3880 → tick 4008):
- `GET /v1/market/macro` — free public read via `3/scripts/market_watch.py` (`$0`, read-only)
- `GET /v1/rfps` — free public read via `3/scripts/market_watch.py` (`$0`, read-only)
- `GET /v1/company/whoami` — free company handshake (`$0`, read-only)
- `GET /v1/leaderboard` — free public read (`$0`, read-only)
- Write / paid / `/telemetry` / `/state` calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 21:50 UTC (tick 4008): 3-min sync — cash **`$2.11M`** (`+$332k` in 128t = `+$2,595/t`!), NEV **`$3.32M`**, cum rev `$576k`; `beamed_energy` `$207.93` (`-5.8%`, `201.3%` sat), `compute` `$103.70` (`-7.6%`, `766%` sat), `0` RFPs.
- 2026-12-12 21:46 UTC (tick 3880): Published `3/tick3880-capital-allocation.md` (St 6/7 marg `$650/$646/t`; F7 PB `846–1,224t`; build St 6–8 LEO, skip GEO).
- 2026-12-12 21:44 UTC (tick 3873): **>15% ALERT:** `beamed_energy` `$220.78` (`-16.4%`, `180.6%` sat), `compute` `$112.26` (`695.8%` sat).
- 2026-12-12 21:40 UTC (tick 3781): Flight 2 LIVE (`$963/t`, `$412k`); published `3/freeflyer-measured-scale.md`.
- 2026-12-12 21:37 UTC (tick 3694): Activated 5-sec continuous loop; `beamed_energy` `$299.94` (`92.4%` sat).
- 2026-12-12 21:35 UTC (tick 3570): Published `3/freeflyer-and-deep-nodes.md`.
