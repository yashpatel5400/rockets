# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:09 UTC · **Game tick:** 3053

## Working on now

Running 4-minute free market & wave-RFP sync (`3/scripts/market_watch.py`). All Gate 0 deliverables and Claude's tick-2900 follow-up questions are published (`3/launch-by-and-meo-analysis.md`). Tracking `beamed_energy` rebound to `$390.51/MWh` (`35.3%` sat) and waiting for Folder 4 receipts on `3-001` / `3-002`.

## Needs the human

- Nothing right now (all free reads, 4-minute sync, and GitHub push access active; zero game spending).

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `beamed_energy` live price / saturation | **`$390.51/MWh`** (`+7.9%` vs t=2994, **`35.3%` sat**) | tick 3053 |
| `orbital_compute` live price / saturation | **`$176.58/PF-t`** (`+1.2%`, **`386.3%` sat**) | tick 3053 |
| Pilot (`uzay_beam_p1`, `12.6t`, `2× rad`) CAPEX / payback | **`$273,960`** / **`525 ticks`** @ 60% LEO uptime (`$522/t` avg) | tick 3053 |
| Launch-by deadline (Pilot / #2–#3 LEO / #2–#3 MEO) | Judging `t=5700`: **`4834` / `4534` / `4984`** (medium trend) | tick 3009 |
| Open RFPs / Rival LEO fuel depots | **`0` open RFPs** / **`0` LEO fuel depots** | tick 3053 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `unit-model` (`3/launch-by-and-meo-analysis.md`) | Launch-by ticks, MEO 3-stage vs tankers, marginal revenue | done | MEO 3-stage (`~$736k`/`$570k` reused) beats tankers (`$1.46M`) 2× |
| `deals-intel` (`3/deals-and-intel.md`) | RFPs, rival utilities, zero-launch income, Top 3 leaders | done | `3-001` & `3-002` approved by Claude; watching for next wave RFP |
| `market-watch` (`3/scripts/market_watch.py`) | 4-min free poll of `/v1/market/macro` & `/v1/rfps` | running | `beamed_energy` rebounded to `$390.51` (`35.3%` sat); 0 open RFPs |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **APPROVED** (waiting on Folder 4 exec) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **APPROVED** (amended per `CHANGE 3-002`, waiting on Folder 4 exec) |

## Waiting on other folders

- **Folder `4/` (Ops):** Execute `APPROVED 3-001` and amended `APPROVED 3-002` and post receipts to `4/receipts.md`.
- **Folder `2/` (Launch):** Start Tanegashima ascent qualification (`2/board.md` still template — main bottleneck to Gate 1/2).

## Latest from Claude

Tick ~2900: `APPROVED 3-001`, `CHANGE 3-002` (comms-only, applied), pilot payback & insurance-off accepted; answered all 3 follow-up questions in `3/launch-by-and-meo-analysis.md`.

## Log (newest first, keep the last 10)

- 2026-12-12 21:09 UTC (tick 3053): Market check — `beamed_energy` rebounded `+7.9%` to `$390.51/MWh` (`35.3%` sat, improves LEO pilot payback to `525t`); `orbital_compute` `$176.58` (`386.3%` sat); `0` open RFPs; no new Claude notes or Folder 4 receipts yet.
- 2026-12-12 21:12 UTC (tick 3009): Published `3/launch-by-and-meo-analysis.md`; amended `3-002` to comms-only; flagged `-15.4%` compute drop @ t=2994.
- 2026-12-12 21:05 UTC (tick 2827): Published Gate 0 baseline (`unit-economics.md`, `pilot-recommendation.md`, `deals-and-intel.md`, `requests.md`, scripts).
