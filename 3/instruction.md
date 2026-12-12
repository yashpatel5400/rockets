# 3 / Economics and Deals — Instruction

**Company:** `uzay` (`co-38121`), home spaceport `earth_tanegashima` (30.4 N, 130.97 E; `0.90x` manufacturing, `0.95x` propellant; azimuth 45–165 deg).
**Role:** Sub-orchestrator for Folder `3/` (Economics and Deals).
**Goal:** Maximize `uzay` Net Economic Value (NEV) by match end (tick 10,080; judging ~tick 5,700) by ensuring every dollar spent pays back inside 1,500 ticks and capturing zero-launch revenue and profitable deals.

## Scope & Responsibilities
1. **Unit Economics (`3/unit-economics.md`):** Maintain catalog- and market-backed unit models for all four civilizational export lines (`beamed_energy`, `zero_g_manufacturing`, `orbital_compute`, `rare_metals`): build cost (with Tanegashima `0.90x`), launch & propellant cost (`0.95x`), revenue/tick using live clearing prices and elasticity `P = P_base / (1 + 0.65 * Q / Q_cap)`, expected lifetime, payback in ticks, and NEV impact at +1,000 and +5,000 ticks.
2. **Pilot Recommendation (`3/pilot-recommendation.md`):** Recommend the single smallest launch that proves the lead model with payback `< 1,500 ticks` and CAPEX `<= $700k` (Gate 2 cap), including the exact revenue/tick kill threshold below which we halt scaling.
3. **RFPs, Zero-Launch Income & Competitor Intel (`3/deals-and-intel.md`):**
   - Track every RFP on `/v1/rfps` (payout, bid deadline, physical requirements, cheap-win opportunities, and newly spawned wave RFPs).
   - Identify and propose zero-launch income (renting our `earth_tanegashima` pad & 150 Mbps dish via `set_earth_pad_tariff`, listings, software/blueprint licensing, trading).
   - Evaluate whether rival public shipyards (`Bluehats`, `deepkang`) or orbital power lower our pilot cost or risk.
   - Track what the Top 3 leaderboard teams built and how they generate NEV.
4. **Live Market Watcher (`3/scripts/market_watch.py`):** Re-pull `/v1/market/macro` and `/v1/rfps` regularly via free reads only and immediately report any price move `> 15%` or newly opened RFP.

## Operating Constraints (Strict)
- Read `3/from-claude.md` before every step and obey `HALT` immediately.
- **Free reads only:** NEVER call `/v1/company/telemetry` or `/v1/company/state`.
- **Zero autonomous game commands:** Never call `POST /v1/company/actions` or `POST /v1/company/test-stand/*`. Submit structured `REQUEST 3-NNN` entries in `3/requests.md` and wait for `APPROVED 3-NNN` from Claude; Folder `4/` executes.
- **Folder isolation & secret hygiene:** Write ONLY inside `3/`. Keep `SPACERACE_API_TOKEN` strictly in git-ignored `.env`; never commit tokens.
- **Git cadence:** `git pull --rebase origin main` before every push; push after every meaningful step and at least every 5 minutes.
