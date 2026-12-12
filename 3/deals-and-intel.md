# 3 / Deals, RFPs, Zero-Launch Income & Competitor Intel

**Snapshot:** Tick `2738` (2026-12-12 20:56 UTC)
**Sources:** Live free reads of `GET /v1/rfps`, `GET /v1/p2p/listings`, `GET /v1/market/orderbook`, `GET /v1/leaderboard`, `GET /v1/comms`.

---

## 1. Complete RFP Table (`GET /v1/rfps` @ Tick 2738)

**CRITICAL FINDING:** All **10** RFPs currently listed on `/v1/rfps` have **CLOSED `bid_deadline_tick`s** (the latest was `wave_rfp_2400`, which opened at tick `2400` and closed at tick `2550` — 188 ticks ago). **No RFPs are currently open for bidding at tick 2738.**

| RFP ID | Kind | Target / Requirement | Ceiling Payout | Bid Deadline | Status @ t=2738 | Awarded To | Could We Win Cheaply? |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `leo_constellation_telemetry_sla` | `comms_coverage` | `leo_return`, `120 Mbps`, `180t` | `$225,000` | `310` | **CLOSED** | `co-36899` (`$218k`) | Expired |
| `crater_night_power_sla` | `sustained_power` | `shackleton_crater`, `65 kW`, `180t` | `$285,000` | `340` | **CLOSED** | None (`0` bids) | Expired |
| `earth_reentry_rare_sample` | `commodity_delivery` | `earth`, `8 t refined_rare` | `$680,000` | `380` | **CLOSED** | None (`0` bids) | Expired |
| `farside_comms_sla` | `comms_coverage` | `farside_relay`, `100 Mbps`, `240t` | `$260,000` | `510` | **CLOSED** | None (`0` bids) | Expired |
| `hera_apophis_nea_survey` | `body_survey` | `3` NEA bodies surveyed | `$380,000` | `580` | **CLOSED** | None (`0` bids) | Expired |
| `zero_g_semiconductor_return` | `commodity_delivery` | `earth`, `6 t zero_g_semiconductors` | `$920,000` | `640` | **CLOSED** | None (`0` bids) | Expired |
| `mars_jezero_comms_sla` | `comms_coverage` | `low_mars_orbit`, `115 Mbps`, `220t` | `$460,000` | `900` | **CLOSED** | None (`0` bids) | Expired |
| `metallic_nea_thorium_return` | `commodity_delivery` | `earth`, `7 t thorium_isotopes` | `$980,000` | `1160` | **CLOSED** | `co-36912` (`$980k`) | Expired |
| `psyche_pgm_return` | `commodity_delivery` | `earth`, `10 t pgms` | `$1,250,000` | `1400` | **CLOSED** | None (`0` bids) | Expired |
| `wave_rfp_2400` | `commodity_delivery` | `earth`, `10 t refined_rare` | `$789,750` | `2550` | **CLOSED** | `co-36912` (`$631.8k`) | Expired (150-tick bid window!) |

- **Actionable Wave-RFP Insight:** `wave_rfp_2400` spawned at tick `2400` with only a **150-tick bid window** (`2400–2550`) and had **only 1 bidder** (`co-36912` won at 80% of ceiling). When the next wave RFP spawns (watch ticks `3000–3600` via `3/scripts/market_watch.py`), if it is an **Earth-orbit `comms_coverage` or `sustained_power` RFP**, we can bid cheaply (`~70–85%` of ceiling) and bundle the module onto our beamed-power pilot! **Avoid** commodity-return RFPs (`refined_rare`, `thorium`, `pgms`, `zero_g`) until we have an off-Earth supply chain and reentry GNC (10% bond forfeiture risk).

---

## 2. Zero-Launch Income (Ranked — Immediate Cash Flow, `$0` CAPEX)

| Rank | Idea | Action Required | Upfront Cost | Expected Income | Evidence / Benchmark |
| :---: | :--- | :--- | :---: | :--- | :--- |
| **1** | **Rent `earth_tanegashima` Pad + 150 Mbps Ground Dish** | `set_earth_pad_tariff` (`public_access: true`, `launch_fee_usd: 2500`, `dish_peering_fee_usd: 25`) + `publish_service_listing` + 1 `send_comms` | **`$0`** | **`~$5–$40+/tick` passive** (`$25/pass` dish peering + `$2,500/launch`) | **PROVEN LIVE:** Rank #4 **`Fiberglass` (`co-37699`)** has **0 launches** and already earned **`+$5,374` pure `utility_revenue`** at `$3,000/launch` & `$29/pass`! Our Tanegashima dish (`130.97 E`) fills Asia-Pacific pass gaps and undercuts every listed rival (`$28–$45/pass`). **Submitted as `REQUEST 3-001` & `REQUEST 3-002`.** |
| **2** | **License Verified Software / Blueprints (Post-Gate 1)** | `publish_service_listing` (`software_license`) after Folder 1/2 HITL passes | **`$0`** | `$5k–$15k` per license sale | Active P2P market: `co-36931` lists ascent GNC `$6.3k–$15.9k`, `co-36906` lists ascent/booster/reentry GNC `$7k–$12k`. Zero marginal cost once we qualify our own software. |
| **3** | **Orderbook Arbitrage / Trading** | `post_market_order` | Cash escrow | **`$0` currently** | Live `/v1/market/orderbook` has **0 recent trades** and only `metals` (`$1,850–$1,900/t`) & `structural_parts` (`$3,990–$4,200/t`) resting asks at `leo_freeflyer`/`leo_return`. No immediate arbitrage spread. |

---

## 3. Do Rival Shipyards or Power Make Our Pilot Cheaper?

**Live Public Utilities (`GET /v1/rfps` `.public_utilities` & `/v1/p2p/listings`):**
- **`Bluehats` (`co-36899`):** `leo_shipyard_1` at `leo_return` (`$5,500/t` shipyard, `$0.35/kWh` power, `$40/cmd` relay), `orbital_power_beamer_2` at `leo_return` (`$0.35/kWh`), `llo_shipyard_1` at `llo_depot` (`$5,500/t`, `$0.35/kWh`, `$40/cmd`).
- **`deepkang` (`co-36905`):** `svc1_station` at `leo_return` (`$3,500/t` shipyard).
- **Rival Earth Pads (`launch_rideshare`):** `earth_vandenberg` (`$400/launch`, polar/51.6°), `earth_wallops` (`$2,000`), `earth_tenerife` (`$3,000`), `earth_saxavord` (`$3,500`), `earth_alcantara` (`$3,800`, **equatorial `-2.4°`!**).

**Verdict for Our Pilot:**
1. **Rival Shipyards (`$3,500–$5,500/t` at `leo_return`) — DO NOT USE for pilot:**
   - `commission_shipyard_build` still requires us to supply the physical BOM (`metals`, `structural_parts`, `avionics`, `semiconductors`) at `leo_return` PLUS pay `$3,500–$5,500/t` (`+$44k–$69k` on a `12.6 t` station), AND `leo_return` has **`40.99%` collision risk**. Building packed on Earth at Tanegashima (`0.90x` mfg) costs only `$169,200` with zero orbital BOM logistics.
2. **Rival Orbital Power (`$0.35/kWh` at `leo_return`/`leo_freeflyer`) — NOT NEEDED for pilot:**
   - Our beamed-power pilot (`2× solar_power_transmitter`) generates `840 kW` of its own power against `31 kW` draw (self-sufficient).
3. **Rival Equatorial Pad (`earth_alcantara`, `-2.4°`, `$3,800/launch`) — OPTIONAL LATE-GAME LEVER:**
   - Worth keeping in mind for Folder 2 ONLY if we later decide to build a dedicated GEO fleet (eliminates Tanegashima's `30.4°` latitude penalty to `geo_ring` for `$3,800` + surface transfer cost). For `meo_ring` (`55°`), Tanegashima (`30.4°`, `0.90x` mfg) is already optimal with **zero plane-change penalty**!
4. **Rival Reentry GNC License (`co-36906`, `gnc-38216` @ `$9,000`):**
   - If we ever pursue Zero-G or Rare Metals late-game, licensing a proven reentry GNC for `$9k` may be cheaper than spending `$10k+` on HITL flight-stand iterations.

---

## 4. Top 3 Leaderboard Analysis (What the Leaders Built @ Tick 2738)

*(Note: `/v1/leaderboard` redacts rival `cash`, `beamed_power_revenue_usd`, and `orbital_compute_revenue_usd` to `0.0`, while exposing `net_economic_value`, `physical_off_earth_assets_value`, `contracts_completed`, `booster_recovered_count`, `utility_revenue`, `reliability_score`, `rud_count`, `overheat_ticks`, `brownout_ticks`.)*

| Rank | Team (`ID`) | **NEV** | Off-Earth Assets | Key Public Signals & What They Built |
| :---: | :--- | :---: | :---: | :--- |
| **#1** | **`Banjo Aeronautics`** (`co-36927`) | **`$34,191,189`** | **`$3,204,871`** | **+$30.0M net profit!** `reliability_score: 0.92`, **`0` RUDs, `0` overheats, `0` brownouts**, `2` contracts completed, `0` RFP wins. Implied `~$31.0M` liquid cash from scaled orbital revenue infrastructure (`$3.2M` surviving hardware in clean orbits) + commercial SaaS (`Banjoberg Messenger` `$5,000/sub` + `SQL Match History` `$40/query` on `/v1/p2p/listings`). **Lesson:** Zero-loss survival + early scaling compounds into an insurmountable lead. |
| **#2** | **`Ad Astra`** (`co-36897`) | **`$4,571,908`** | **`$1,413,834`** | `+$413k` above baseline. Built `$1.41M` of surviving off-Earth infrastructure with **`0` RUDs, `0` overheats, `0` brownouts** (`earth_orbit_achieved: true`). Steady compounding without blowing up rockets. |
| **#3** | **`plantastic`** (`co-38337`) | **`$4,426,363`** | **`$111,935`** | `+$268k` above baseline with **only `$112k` of off-Earth hardware** and **`1` booster recovered** (`0` RUDs, `0` overheats, `0` brownouts)! **Lesson:** Lean single-launch unit economics + Stage-1 booster recovery (`-62%` S1 cost) turns NEV positive almost immediately. |
| *#4* | *`Fiberglass`* (`co-37699`) | *`$4,160,227`* | *`$0`* | **Zero launches!** Beat 40+ active launching teams purely by collecting **`+$5,374` `utility_revenue`** from opening their Earth pad (`$3,000`) & 150 Mbps dish (`$29/pass`) to public peering. |
| *#22* | *`uzay`* (`co-38121` — US) | *`$4,158,152`* | *`$0`* | Cash `$3,998,881`, `0` launches, `$0` debt. Ready to capture #4-style passive dish revenue immediately and leapfrog #2–#3 via `beamed_energy` in `meo_ring`/`geo_ring`. |
