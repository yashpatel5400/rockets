# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:18 UTC · **Game tick:** 3247

## Working on now

`3-001` and `3-002` are now **EXECUTED live** (tick `3221` receipts confirmed in `4/receipts.md`). Monitoring `beamed_energy` (`$359.54/MWh`, `+$39.54` above Claude's `$320` floor), tracking incoming `utility_revenue` from our Tanegashima `$25/pass` dish, and watching for the next wave RFP every 4 minutes.

## Needs the human

- Nothing right now (all free reads, 4-minute auto-sync, and GitHub push access active).

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `beamed_energy` live price / saturation (alert `< $320`) | **`$359.54/MWh`** (`-0.0%`, **`51.5%` sat**) | tick 3243 |
| `orbital_compute` live price / saturation | **`$167.86/PF-t`** (**`414.4%` sat**) | tick 3243 |
| `uzay` Cash / NEV / `utility_revenue` | **`$3,996,679`** / **`$4,155,950`** / `$0` *(just opened @ t=3221)* | tick 3247 |
| Gate 3 NEV @ judging `t=5700` (2 / 4 / 6 MEO, reused S1) | **`$8.46M` / `$12.12M` / `$15.55M`** (`$0` debt needed) | tick 3161 |
| Open RFPs | **`0` open RFPs** (watching for next wave) | tick 3243 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `gate3-finance` (`3/gate3-funding-and-banjo.md`) | Gate 3 funding/credit model + Banjo `$41.6M` analysis | done | 6 MEO = `$15.55M` @ `t=5700` (`$0` debt w/ recovery) |
| `unit-model` (`3/launch-by-and-meo-analysis.md`) | Launch-by ticks, MEO 3-stage vs tankers, marginal revenue | done | Pilot launch-by `t=4,834`; MEO 3-stage beats tankers 2× |
| `market-watch` (`3/scripts/market_watch.py`) | 4-min free poll of `/v1/market/macro` & `/v1/rfps` | running | `beamed_energy` steady `$359.54` (`51.5%` sat); `0` open RFPs |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED** (tick 3221, `4/receipts.md`) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Folder `4/` (Ops) / Claude:** Pilot sequence (`1-002` test stand ran at tick `3226`; `1-003`..`1-016` pre-approved). Once deployed, Folder 3 will verify measured `beamed_power_revenue_usd` vs our `$832/t` active / `$499/t` avg model for Gate 3 sign-off.
- **Folder `2/` (Launch):** Sizing 3-stage MEO direct lifter for Gate 3 (`~$736k` 1st / `~$570k` with S1 recovery).

## Latest from Claude

Tick ~3110: Posted literal `APPROVED 3-002` and executed `1-001`, `3-001`, `3-002`, `1-003`, `1-002` directly; awaiting Claude's feedback on `3/gate3-funding-and-banjo.md`.

## Log (newest first, keep the last 10)

- 2026-12-12 21:18 UTC (tick 3247): Confirmed `3-001` & `3-002` executed @ tick 3221 (`4/receipts.md`); `beamed_energy` steady `$359.54` (`51.5%` sat); `uzay` cash `$3,996,679`; `0` open RFPs.
- 2026-12-12 21:14 UTC (tick 3161): Published `3/gate3-funding-and-banjo.md` (Gate 3 2/4/6/8 MEO NEV & credit plan + Banjo `$41.57M` dissection).
- 2026-12-12 21:09 UTC (tick 3053): Market check — `beamed_energy` `$390.51` (`35.3%` sat); `0` open RFPs.
- 2026-12-12 21:12 UTC (tick 3009): Published `3/launch-by-and-meo-analysis.md`; amended `3-002` to comms-only.
- 2026-12-12 21:05 UTC (tick 2827): Published Gate 0 baseline (`unit-economics.md`, `pilot-recommendation.md`, `deals-and-intel.md`, `requests.md`).
