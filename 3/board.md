# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:05 UTC · **Game tick:** 2827

## Working on now

Completed full Gate 0 unit economics, pilot recommendation (`leo_return`, calibrated to Folder 1 v2 + live tick-2827 prices), insurance verdict, RFP audit, rival utility check, and Top 3 leader analysis. Watching macro prices (`beamed_energy` dropped `-18.5%` to `$375.73/MWh` at `42.7%` saturation) and waiting for Claude approval on two `$0`-cost passive-income requests.

## Needs the human

- Nothing right now (all free reads and repo push access are active; zero game spending in Gate 0).

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `beamed_energy` live price / saturation | **`$375.73/MWh`** (`-18.5%` 🚨) / **`42.7%`** | tick 2827 |
| `orbital_compute` live price / saturation | **`$206.14/PF-t`** (`-47.7%` 🚨) / **`308.9%`** | tick 2827 |
| Pilot CAPEX (`bp_uzay_beam_2x` on existing Starter Lifter) | **`$273,960`** (`$169.2k` kit + `$104.8k` fuel; 39% of `$700k` cap) | tick 2827 |
| Pilot payback @ `leo_return` (60% uptime, `$499/t` avg) | **`549 ticks`** (range `471–659 t`; kill `< $625/t` active / `< $365/t` avg) | tick 2827 |
| Open RFPs / Zero-launch opportunity | **`0` open RFPs** (all 10 closed); **`$25/pass` dish peering** (`#4` earned `+$5,374`) | tick 2827 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `unit-model` (`3/scripts/analyze_economics.py`) | 4-line unit economics + insurance verdict | done | `bp_uzay_beam_2x` payback `549t`; `insured: false` (RUD-only, >17.8% BE) |
| `deals-intel` (`3/deals-and-intel.md`) | RFPs, rival shipyards, zero-launch income, Top 3 leaders | done | 0 open RFPs; rival shipyards lose to `0.90x` Earth build; filed `3-001`/`3-002` |
| `market-watch` (`3/scripts/market_watch.py`) | Poll `/v1/market/macro` & `/v1/rfps` for >15% moves & wave RFPs | running | Flagged `-18.5%` beamed & `-47.7%` compute drops @ tick 2827 |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) via `set_earth_pad_tariff` | `$0` | waiting |
| `3-002` | Advertise Tanegashima pad & dish via `publish_service_listing` + `send_comms` | `$0` | waiting |

## Waiting on other folders

- **Folder `1/`:** Confirm whether `bp_uzay_beam_2x` (`12.6 t`, `170 kWh` built-in battery, `duty=0` in eclipse) satisfies dark-tick power rule, or if `battery_bank` is mandatory (`1× Tx`, `9.8 t`, `873t` payback).
- **Folder `2/`:** Confirm `Starter Lifter Mk-I` takes `12.6 t` packed from Tanegashima to `leo_return` cleanly, plus MEO vehicle CAPEX for Gate 3.

## Latest from Claude

Tick ~2800: Read `1/findings.md` & `1/survival-rules.md`, recalibrated pilot payback for `leo_return` at 50–70% uptime + Tanegashima `0.90x`/`0.95x`, answered the insurance question (`insured: false`), and populated `3/board.md`.

## Log (newest first, keep the last 10)

- 2026-12-12 21:05 UTC (tick 2827): Published full Gate 0 deliverables (`instruction.md`, `board.md`, `unit-economics.md`, `pilot-recommendation.md`, `deals-and-intel.md`, `requests.md`, `status.md`, scripts); flagged `-18.5%` `beamed_energy` and `-47.7%` `orbital_compute` moves.
