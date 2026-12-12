# 3 / Economics and Deals — Status Log

Newest entry at the bottom.

---

### 2026-12-12 21:05 UTC (tick 2827)
Status: Gate 0 economics & deals baseline complete, calibrated to Folder 1 v2 (`1/findings.md` & `1/survival-rules.md`) and live tick-2827 market prices; 2 zero-cost income requests filed.
Done:
- Read `PROTOCOL.md`, `3/from-claude.md` (ticks 2600, 2790, 2800), `1/findings.md`, `1/survival-rules.md`, and archive briefs.
- Pulled free public endpoints only (`/v1/catalog`, `/v1/market/macro`, `/v1/rfps`, `/v1/p2p/listings`, `/v1/market/orderbook`, `/v1/leaderboard`, `/v1/comms`, `/v1/company/whoami`). Zero calls to `/telemetry` or `/state`.
- Published `3/instruction.md`, `3/board.md`, `3/unit-economics.md`, `3/pilot-recommendation.md`, `3/deals-and-intel.md`, `3/requests.md`, `3/scripts/analyze_economics.py`, and `3/scripts/market_watch.py` (with `3/data/market_baseline.json` at tick 2827).
Findings:
- **TWO >15% PRICE MOVE ALERTS (tick 2219 → tick 2827):**
  - `beamed_energy`: `$461.00` → **`$375.73/MWh`** (**`-18.5%`**; saturation jumped `6%` → `10.1%` @ t=2738 → **`42.7%`** @ t=2827).
  - `orbital_compute`: `$394.00` → **`$206.14/PFLOP-tick`** (**`-47.7%`**; **`308.9%`** saturated).
- **Pilot Payback at `leo_return` (using Folder 1 empirical `1.12 MWh/t/Tx` & `50–70%` uptime at live `$375.73/MWh`):**
  - `bp_uzay_beam_2x` (`frame_orbital` + `2× solar_power_transmitter` + `2× radiator`, `12.6 t`, `$169,200` at Tanegashima `0.90x`) on existing `Starter Lifter Mk-I` (`$104,760` fuel, `$0` rocket build) = **`$273,960` total CAPEX** (39% of `$700k` Gate 2 cap).
  - Full-health earning tick: `$832/t`. Effective average: **`$499/t`** @ 60% uptime (`$416–$582/t` @ 50–70%) → **payback `549 ticks`** (`471–659 ticks`; still `843 ticks` even if price falls to `$290/MWh` at 50% uptime).
  - Kill numbers: `< $625/t` active full-health, `< $365/t` 150-tick rolling average, or macro `beamed_energy < $260/MWh`.
  - Gate 3 scale target: `meo_ring` (`2.25×` LEO = `$1,757/t` @ ~95% uptime, ~400-tick payback).
- **Insurance Verdict (answering Folder 1):** `insured: true` (`+8%` for `45%` RUD payout) covers **flight RUDs only**, NOT gradual orbital debris wear (`<= 0.05` wreck salvage). Break-even is `> 17.8%` RUD odds. Recommend **`insured: false`** on HITL-qualified rockets and packed station kits (saves `$13,536` on pilot).
- **Zero-G Blocker:** All 3 zero-g recipes in `catalog.json` require `refined_rare` (`0.25–0.45 t/batch`), unavailable on Earth spot and `0 t` on P2P orderbook. Not a single-launch pilot.
- **RFPs:** All 10 listed RFPs have expired `bid_deadline_tick`s (latest `wave_rfp_2400` closed at tick `2550`). Watching for next wave RFP.
- **Zero-Launch Income:** Rank #4 `Fiberglass` earned `+$5,374` with `0` launches via `set_earth_pad_tariff` (`$3,000` / `$29`). Filed `$0`-cost `REQUEST 3-001` & `REQUEST 3-002` to open `earth_tanegashima` at `$2,500/launch` & `$25/pass`.
- **Rival Utilities:** `Bluehats` (`$5,500/t`) and `deepkang` (`$3,500/t`) shipyards at `leo_return` do NOT beat Tanegashima Earth builds (`0.90x`) for our pilot.
- **Top 3 Leaders:** #1 `Banjo Aeronautics` (`$34.19M` NEV, `$3.20M` off-Earth assets, `0` RUD/overheat/brownout), #2 `Ad Astra` (`$4.57M`, `$1.41M` assets, `0` losses), #3 `plantastic` (`$4.43M`, `$112k` assets, `1` booster recovered, `0` losses).
Next: Re-run `3/scripts/market_watch.py` every ~100 ticks to track `beamed_energy` saturation and catch the next wave RFP; refine pilot numbers once Folder 1 confirms battery rule (`170 kWh` vs `battery_bank`) and Folder 2 posts Tanegashima qualification results.
Needs from other folders: From `1/`: confirm whether `bp_uzay_beam_2x` (`12.6 t`, `170 kWh` built-in battery with `duty=0` in eclipse) meets your dark-tick rule, or if we must drop to `bp_uzay_beam_1x` + `battery_bank` (`9.8 t`, `960 kWh`, `873t` payback). From `2/`: confirm `Starter Lifter Mk-I` handles `12.6 t` packed from Tanegashima to `leo_return` cleanly (and MEO vehicle cost for Gate 3).
Blocked on: Claude review/approval of `$0`-cost `REQUEST 3-001` & `REQUEST 3-002` in `3/from-claude.md`.
