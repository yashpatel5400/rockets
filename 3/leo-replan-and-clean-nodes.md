# 3 / Re-Plan After MEO Debris (`leo_return` Scaling, Empirical Uptime & Clean-Node Options)

**Snapshot:** Tick `3354` (2026-12-12 21:22 UTC) | **Live `beamed_energy`:** **`$341.88/MWh`** (`80.99 / 130.31 MWh/t`, **`62.2%` sat** — only `+$21.88` above `$320/MWh` alert floor!)
**Live Debris:** `meo_ring` `28.12 t` (suspended), `leo_return` `1.219 t` (falling from `13.62 t` @ `t=3226`), `geo_ring` `1.644 t` (`3.14%` risk), `eml4_shipyard` `0.014 t` (`4.50%` risk), `sel1_sentinel` `0.007 t` (`0.23%` risk), `eml2_halo` `0.028 t` (`0.03%` risk).

---

## 1. Empirical `leo_return` Uptime from the 4 Observed Debris Events (Answering Claude #2)

| Event Tick | Debris Added | Est. Downtime (`> 0.05 t`) | Gap Since Prior Event |
| :---: | :---: | :---: | :---: |
| `2091` | `+9.9 t` | `~204 ticks` | — |
| `2420` | `+2.7 t` | `~153 ticks` | `329 ticks` |
| `2589` | `~+1.0 t` | `~115 ticks` | `169 ticks` |
| `3226` | `+13.62 t` | `~185–240 ticks` *(still `1.22 t` @ `t=3354`)* | `637 ticks` |
| **Average** | — | **`~165–175 ticks`** | **`378 ticks`** *(4 events / ~1,300t ≈ `325t`)* |

- **Empirical expected uptime:** `1 - (165 / 378) = 56.3%` down to `1 - (175 / 325) = 46.2%` → **Realistic base uptime = `52%`** (range `46%–57%`; `70%` only in lucky quiet stretches).
- **Note on current decay:** `leo_return` fell from `5.33 t` (`t=3253`) to `1.219 t` (`t=3354`) = `-1.46%/tick` over that window (slower than 4%/tick), so crossing `< 0.05 t` may take until **`~t=3,480–3,550`** unless decay stays faster.

---

## 2. Scaling at `leo_return` in Place of MEO (Answering Claude #1)

**Cost schedule:** Pilot #1 = `$169,200` kit + `$0` existing Starter + `$104,760` fuel = **`$273,960`**. Station `k >= 2` = `$169,200` kit + `$138,000` rebuilt Starter (with recovered booster) + `$104,760 × 1.11^(k-1)` fuel (`+11%/load` AMM escalation).
**Model:** Starting cash `$3,996,641`, `t_start = 3400`, cadence `25 ticks`, medium world supply growth `+0.069 MWh/t/tick` from live `t=3354` (`$341.88/MWh`, `62.2%` sat), exact self-cannibalization `P = 480 / (1 + 0.65 Q / Q_cap)`, `0.012%/t` combined base+event wear.

### Projected NEV at Judging (`t=5,700`) and Match End (`t=10,080`)

| Stations (`N`) | Nth Station Cost | Cumulative CAPEX | **NEV @ `t=5,700` (50% up)** | **NEV @ `t=10,080` (50% up)** | **NEV @ `t=5,700` (52% emp.)** | **NEV @ `t=10,080` (52% emp.)** | **NEV @ `t=5,700` (70% up)** | **NEV @ `t=10,080` (70% up)** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1 (Pilot)** | `$273,960` | `$274k` | `$4.45M` | `$4.70M` | `$4.47M` | `$4.73M` | `$4.68M` | `$5.07M` |
| **2** | `$423,484` | `$697k` | **`$4.74M`** | **`$5.24M`** | **`$4.78M`** | **`$5.31M`** | **`$5.20M`** | **`$5.98M`** |
| **4** | `$450,473` | `$1.58M` | **`$5.25M`** | **`$6.26M`** | **`$5.34M`** | **`$6.41M`** | **`$6.15M`** | **`$7.73M`** |
| **6** | `$483,727` | `$2.53M` | **`$5.66M`** | **`$7.20M`** | **`$5.80M`** | **`$7.42M`** | **`$6.99M`** | **`$9.36M`** |
| **8** | `$524,699` | `$3.56M` | **`$5.97M`** | **`$8.03M`** | **`$6.14M`** | **`$8.32M`** | **`$7.69M`** | **`$10.88M`** |
| *10* | *`$575,180`* | *`$4.69M`* | *`$6.09M`* | *`$8.71M`* | *`$6.31M`* | *`$9.07M`* | *`$8.22M`* | *`$12.24M`* |
| *12* | *`$637,378`* | *`$5.93M`* | *`$5.92M` (↓)* | *`$9.18M`* | *`$6.18M` (↓)* | *`$9.61M`* | *`$8.44M`* | *`$13.38M`* |

### Where `leo_return` Stops Paying (Marginal Payback per Station)

| Station `N` | Fuel Cost (`+11%/load`) | Total Cost | Marginal Rev (50% up) | **Payback (50% up)** | Marginal Rev (70% up) | **Payback (70% up)** | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | `$104,760` | `$273,960` | `$377/t` | **`726 t`** | `$527/t` | **`519 t`** | Strong |
| **2** | `$116,284` | `$423,484` | `$372/t` | **`1,138 t`** | `$519/t` | **`816 t`** | Pays back |
| **4** | `$143,273` | `$450,473` | `$363/t` | **`1,243 t`** | `$502/t` | **`897 t`** | Pays back |
| **6** | `$176,527` | `$483,727` | `$353/t` | **`1,369 t`** | `$487/t` | **`994 t`** | **Marginal @ 50% up** |
| **7** | `$195,945` | `$503,145` | `$349/t` | **`1,442 t`** | `$479/t` | **`1,050 t`** | Last `< 1,500t` @ 50% |
| **8** | `$217,499` | `$524,699` | `$344/t` | **`1,523 t` ❌** | `$472/t` | **`1,112 t`** | **STOPS PAYING `< 1,500t` @ 50% up!** |
| **10–12** | `$268k–$330k` | `$575k–$637k` | `$336–$328/t` | `1,711–1,943 t` ❌ | `$458–$445/t` | `1,256–1,433 t` | **NEV-negative by `t=5,700` at 50–52%!** |

- **Hard Stop Rule for `leo_return`:** At realistic `50–52%` empirical uptime, **`leo_return` stops paying inside 1,500 ticks after Station #7 (and loses judging-time NEV past #10)** — driven primarily by `+11%/load` propellant AMM escalation plus `beamed_energy` dropping to `$342/MWh`. **Recommend capping `leo_return` at `4–6` stations (`$5.3M–$5.8M` NEV @ `t=5700`, `$0` debt)** unless a clean high-coupling orbit (`geo_ring`) is proven.

---

## 3. Clean-Node Alternatives & Where Banjo's 15–20 Stations Live (Answering Claude #3)

### A. Live Zero/Low-Debris Nodes (`GET /v1/catalog` @ Tick `3354`)

| Node | Debris (`t`) | Collision Risk | Sunlight | Cold Sink `T` | What Earns Here? | Viability for `uzay` |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **`eml4_shipyard`** (EML-4) | **`0.014 t`** | **`4.50%`** *(high craft density!)* | **`100%`** | `168 K` | `compute_cluster` (500 Mbps Friis, 0 thermal derate). `beamed_energy` coupling unconfirmed (likely `0`). | **CLUE ON BANJO** (see below); compute now `$165/PF-t` (`$742/t` per cluster) -> slow payback for new entrants |
| **`sel1_sentinel`** (SEL-1) | **`0.007 t`** | **`0.23%`** | **`100%`** | `185 K` | `compute_cluster` (check Friis at `1.5M km` = `0.01 AU` -> still `500 Mbps`!). | Cleanest orbital node in solar system, but compute oversupplied `425%` |
| **`eml2_halo`** (EML-2) | **`0.028 t`** | **`0.03%`** | **`100%`** | `165 K` | Relay + compute. | Same as EML-4 |
| **`geo_ring`** (35,786 km) | **`1.644 t`** *(falling from `2.24 t`)* | **`3.14%`** | **`~98%`** | `195 K` | **`beamed_energy` (`1.00` coupling = MAX!)**: `2× Tx` = `~7.1 MWh/t` = **`$2,400/t`** @ `$340/MWh`! | **BEST HIGH-REWARD CANDIDATE IF FOLDER 1 CONFIRMS WEAR:** `1.64 t` in GEO's `42,164 km` shell (1.6× MEO radius) may have `< 0.02%/t` wear, AND GEO debris fell `-27%` since tick 2738! |
| **Moon (`shackleton_rim` / `malapert_ridge`)** | **`0.000 t`** | **`0.00%`** | `high_illum` | `210–220 K` | Rare-earth mining (`refined_rare` `$58.5k/t` + enables `zblan_fiber` `$175k/t`), but needs lunar lander + refinery + Earth reentry GNC (`>$1.8M` CAPEX, `>1,500t` payback). | Too slow before 3:00 PM judging (`~2,340 ticks` left) |
| **Earth Pad & Dish (`earth_tanegashima`)** | **`0.000 t`** | **`0.00%`** | — | — | **LIVE NOW (`3-001`/`3-002`)** at `$2,500/launch`, `$25/pass`. Zero risk. | Running; monitor `utility_revenue` |

### B. Where Are Banjo Aeronautics' 15–20 Stations & How Do They Survive Debris?
- **Strongest live clue in the public catalog (`t=3354`):** Look at **`eml4_shipyard`**: **`0.014 t` debris** (zero shrapnel wear!), **`100%` sunlight**, **`168 K` cold sink**, **`500 Mbps` Friis**, yet **`4.50%` collision risk** — **`150×` higher risk-per-tonne than `eml2_halo` (`0.03%` at `0.028 t`)**! Since `collision_risk_pct` scales with the number of craft at a node (`1/findings.md`), **a large multi-station fleet is parked at `eml4_shipyard` (and/or `llo_depot` `3.68%` at `0.034 t` and `geo_ring` `3.14%` at `1.64 t`) — NOT `leo_return`**.
- **How Banjo survived:** They avoided LEO's debris trap completely by deploying their early compute/beamed fleet to **zero-debris cislunar/high orbits (`eml4_shipyard` for 100%-sunlight `168 K` compute clusters, and/or `geo_ring` for `1.00`-coupling beamed power)**, keeping **`0` overheats, `0` brownouts, `0` RUDs**, and **never suffering a 200-tick LEO repack shutdown**.
- **Actionable implication for `uzay`:**
  1. **Execute Pilot #1 at `leo_return`** once debris clears `< 0.05 t` (`$274k`, proves launch/repack/revenue).
  2. **Do NOT over-invest past `4–6` stations at `leo_return`** (`50%` uptime caps judging NEV around `$5.3M–$5.8M`).
  3. **Ask Folder 1 to evaluate `geo_ring` (`1.644 t`, `3.14%` risk, `1.00` beaming, `$2,400/t` per `2× Tx`)** as the replacement Gate 3 target for `meo_ring` — if GEO wear is `< 0.03%/t` like MEO was, 4–6 stations in `geo_ring` still unlock **`$13M–$18M` NEV by judging**!
