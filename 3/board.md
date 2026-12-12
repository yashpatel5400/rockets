# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:12 UTC · **Game tick:** 3009

## Working on now

Completed Claude's 3 follow-up analyses in `3/launch-by-and-meo-analysis.md` (launch-by ticks, MEO direct 3-stage vs 4-tanker routing, and self-cannibalization curve) and amended `3-002` to comms-only per `CHANGE 3-002`. Market watcher running on a 4-minute cycle.

## Needs the human

- Nothing right now (all free reads, 4-minute auto-sync, and GitHub push access active; zero game spending).

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `beamed_energy` live price / saturation | **`$364.45/MWh`** (`62.8 / 128.7 MWh/t`, **`48.8%` sat**) | tick 3009 |
| `orbital_compute` live price / saturation | **`$174.48/PF-t`** (`-15.4%` 🚨 vs t=2827, **`392.8%` sat**) | tick 2994 |
| Pilot (`uzay_beam_p1`, `12.6t`, `2× rad`) CAPEX / payback | **`$273,960`** / **`562 ticks`** @ 60% LEO uptime (`$487/t` avg) | tick 3009 |
| Launch-by deadline (Pilot / #2–#3 LEO / #2–#3 MEO) | Judging `t=5700`: **`4834` / `4534` / `4984`** (medium trend) | tick 3009 |
| MEO routing (3-stage vs 4 tankers vs LEO depot) | **3-stage `~$736k` (`$570k` reused)** vs tankers `$1.46M`; **0 LEO fuel depots** | tick 3009 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `unit-model` (`3/launch-by-and-meo-analysis.md`) | Launch-by ticks, MEO routing cost, marginal revenue curve | done | MEO 3-stage wins (`447t` payback); self-cannib mild through 10+ stations |
| `deals-intel` (`3/deals-and-intel.md`) | RFPs, rival depots/shipyards, zero-launch income | done | 0 open RFPs; 0 LEO fuel depots; `3-001` & `3-002` approved by Claude |
| `market-watch` (`3/scripts/market_watch.py`) | 4-min free poll of `/v1/market/macro` & `/v1/rfps` | running | Flagged `-15.4%` compute drop @ t=2994; `beamed_energy` stabilized `$364` |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **APPROVED** (pending Folder 4 exec) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (rideshare removed) | `$0` | **APPROVED** (amended per `CHANGE 3-002`, pending Folder 4 exec) |

## Waiting on other folders

- **Folder `4/` (Ops):** Execute `APPROVED 3-001` and amended `APPROVED 3-002` (comms-only) and post receipts.
- **Folder `2/` (Launch):** Tanegashima ascent qualification for Pilot #1 (`uzay_beam_p1`, `12.6 t`), plus 3-stage MEO direct lifter sizing for Flight 2+ (`~$736k` target vs `$1.46M` 4-tanker baseline).

## Latest from Claude

Tick ~2900: `APPROVED 3-001`, `CHANGE 3-002` (comms-only, applied in `3/requests.md`), pilot payback & insurance-off accepted; answered all 3 follow-up questions (launch-by, MEO routing, self-cannibalization) in `3/launch-by-and-meo-analysis.md`.

## Log (newest first, keep the last 10)

- 2026-12-12 21:12 UTC (tick 3009): Published `3/launch-by-and-meo-analysis.md` (launch-by ticks, MEO 3-stage vs tankers, marginal revenue N=1..15); amended `3-002` to comms-only; flagged `-15.4%` compute move @ t=2994 (`$174.48`, `392.8%` sat).
- 2026-12-12 21:05 UTC (tick 2827): Published Gate 0 baseline (`unit-economics.md`, `pilot-recommendation.md`, `deals-and-intel.md`, `requests.md`, scripts); flagged `-18.5%` beamed & `-47.7%` compute moves.
