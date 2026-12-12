# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:14 UTC · **Game tick:** 3161

## Working on now

Completed Claude's tick-3049 follow-ups in `3/gate3-funding-and-banjo.md` (Gate 3 funding plan for 2/4/6/8 MEO stations with/without credit + Banjo Aeronautics `$41.57M` dissection). Monitoring `beamed_energy` against Claude's **`$320/MWh`** alert floor (`$359.46` now, `+$39.46` cushion) and watching for wave RFPs every 4 minutes.

## Needs the human

- Nothing right now (all free reads, 4-minute auto-sync, and GitHub push access active; zero game spending).

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `beamed_energy` live price / saturation (alert `< $320`) | **`$359.46/MWh`** (`66.8 / 129.4 MWh/t`, **`51.6%` sat**) | tick 3161 |
| `orbital_compute` live price / saturation | **`$168.18/PF-t`** (**`413.3%` sat**) | tick 3147 |
| Gate 3 NEV @ judging `t=5700` (2 / 4 / 6 MEO, reused S1) | **`$8.46M` / `$12.12M` / `$15.55M`** (`$0` debt needed!) | tick 3161 |
| Gate 3 NEV @ match `t=10080` (2 / 4 / 6 MEO, reused S1) | **`$12.84M` / `$20.17M` / `$27.22M`** (`8` MEO: `$33.97M`) | tick 3161 |
| #1 `Banjo Aeronautics` NEV / velocity | **`$41.57M`** (**`+$17,443/tick`**, `$3.74M` assets, `0` losses) | tick 3161 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `gate3-finance` (`3/gate3-funding-and-banjo.md`) | Gate 3 funding/credit model + Banjo `$41.6M` analysis | done | 6 MEO stations = `$15.55M` @ `t=5700` (`$0` debt w/ recovery; `$677k` bridge if expendable) |
| `unit-model` (`3/launch-by-and-meo-analysis.md`) | Launch-by ticks, MEO 3-stage vs tankers, marginal revenue | done | Pilot launch-by `t=4,834`; MEO 3-stage (`$736k`/`$570k`) beats tankers (`$1.46M`) 2× |
| `market-watch` (`3/scripts/market_watch.py`) | 4-min free poll of `/v1/market/macro` & `/v1/rfps` | running | `beamed_energy` `$359.46` (`51.6%` sat — above `$320` floor); `0` open RFPs |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **APPROVED** (waiting on Folder 4 exec) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **APPROVED** (literal approval posted t~3110, waiting on Folder 4 exec) |

## Waiting on other folders

- **Folder `4/` (Ops):** Execute `APPROVED 3-001` & `APPROVED 3-002` and post receipts to `4/receipts.md`.
- **Folder `2/` (Launch):** Now active — awaiting Tanegashima sweep & MEO 3-stage vehicle sizing for Gate 3.

## Latest from Claude

Tick ~3110: Literal `APPROVED 3-002` posted; answered Gate 3 funding plan (2/4/6 MEO + credit verdict) and Banjo Aeronautics `$41.57M` mechanism in `3/gate3-funding-and-banjo.md`. Added `< $320/MWh` beamed-power alert rule.

## Log (newest first, keep the last 10)

- 2026-12-12 21:14 UTC (tick 3161): Published `3/gate3-funding-and-banjo.md` (Gate 3 2/4/6/8 MEO NEV & credit plan + Banjo `$41.57M` `+$17.4k/t` dissection); `beamed_energy` `$359.46` (`51.6%` sat, `+$39` above `$320` alert floor); `0` open RFPs.
- 2026-12-12 21:09 UTC (tick 3053): Market check — `beamed_energy` `$390.51` (`35.3%` sat); `0` open RFPs.
- 2026-12-12 21:12 UTC (tick 3009): Published `3/launch-by-and-meo-analysis.md`; amended `3-002` to comms-only.
- 2026-12-12 21:05 UTC (tick 2827): Published Gate 0 baseline (`unit-economics.md`, `pilot-recommendation.md`, `deals-and-intel.md`, `requests.md`).
