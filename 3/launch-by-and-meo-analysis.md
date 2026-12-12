# 3 / Launch-By Deadlines, MEO Routing Cost & Self-Cannibalization Curve

**Snapshot:** Tick `3009` (2026-12-12 21:12 UTC) | **Live `beamed_energy`:** `$364.45/MWh` (`62.79 / 128.73 MWh/t`, **`48.8%` saturated**)
**Blueprint Confirmed with Folder 1 (`uzay_beam_p1` v2):** `frame_orbital` + `2× solar_power_transmitter` + `2× radiator` (`12.60 t`, **`$169,200`** at Tanegashima `0.90x`, `297 K` full duty, `insured: false`).

---

## 1. Launch-By Deadlines (Answering Claude #1)

**Observed world `beamed_energy` supply (`Q_world`) trajectory:**
- `t=2219`: `8.0 MWh/t` (`6.4%`, `$461.00`)
- `t=2738`: `12.9 MWh/t` (`10.1%`, `$450.33`)
- `t=2827`: `54.7 MWh/t` (`42.7%`, `$375.73`)
- `t=3009`: **`62.8 MWh/t`** (**`48.8%`**, **`$364.45`**) — supply growth cooled to `+0.045 MWh/t` per tick over the last 182 ticks (medium trend `t=2219→3009`: `+0.069/t`; fast burst `t=2738→3009`: `+0.184/t`). `Q_cap` grows `+0.00456 MWh/t` per tick (`115 → 161` over 10,080 ticks).

**Latest tick to launch and still achieve full cash payback before deadline** *(using live `t=3009` prices, Folder 1 measured outputs `2.24 MWh/t @ 60%` LEO and `4.50 MWh/t @ 95%` MEO, and Tanegashima `0.90x`/`0.95x` costs)*:

| Station & CAPEX | Growth Rate Scenario | **Launch-By for 3:00 PM Judging (`t=5,700`)** | **Launch-By for Match End (`t=10,080`)** | Ticks Left to Judging Launch-By (`from t=3009`) |
| :--- | :--- | :---: | :---: | :---: |
| **Pilot #1 LEO** (`$274k`, existing Starter) | Recent (`+0.045/t`) | `t = 4,934` | `t = 9,034` | `1,925 t` (~80 min) |
| **Pilot #1 LEO** (`$274k`, existing Starter) | **Medium (`+0.069/t`)** | **`t = 4,834`** | **`t = 8,759`** | **`1,825 t` (~76 min)** |
| **Pilot #1 LEO** (`$274k`, existing Starter) | Fast burst (`+0.184/t`) | `t = 4,384` | `t = 7,634` | `1,375 t` (~57 min) |
| **Station #2 / #3 LEO** (`$369k`, reused booster) | **Medium (`+0.069/t`)** | **`t = 4,534`** | **`t = 8,309`** | **`1,525 t` (~64 min)** |
| **Station #2 / #3 LEO** (`$369k`, reused booster) | Fast burst (`+0.184/t`) | `t = 4,034` | `t = 6,909` | `1,025 t` (~43 min) |
| **Station #2 / #3 MEO** (`$685k`, 3-stage direct) | **Medium (`+0.069/t`)** | **`t = 4,984`** | **`t = 9,009`** | **`1,975 t` (~82 min)** |
| **Station #2 / #3 MEO** (`$685k`, 3-stage direct) | Fast burst (`+0.184/t`) | `t = 4,634` | `t = 8,084` | `1,625 t` (~68 min) |

**Takeaway for Claude:** Because `beamed_energy` stabilized near `$364/MWh`, we are NOT yet past any cliff — **but under a fast competitor burst, Station #2/#3 in LEO stops paying back before 3:00 PM judging after `t=4,034` (~43 min from now)**. Pushing Folder 2 to launch Pilot #1 by `t=3,400–3,600` preserves `>2,100` earning ticks before judging.

---

## 2. MEO Directly vs. Pilot at LEO Then Move (Answering Claude #2)

**Live check of rival depot fuel at `leo_return` (`t=3009`):**
- `GET /v1/rfps` `.public_utilities`: **0** propellant depots at `leo_return` (`Bluehats` and `deepkang` list shipyard/power/relay only, `depot_price_per_t: {}`).
- `GET /v1/market/orderbook`: **0** `lox`/`lh2`/`lch4` sell orders at `leo_return`. **Buying depot fuel in LEO is NOT available today.**

**Cost comparison to put `uzay_beam_p1` (`12.60 t`, `$169,200`) into `meo_ring` (`4.50 MWh/t`, ~95% uptime = `$1,533/t` @ `t=3009`):**

| Method | Launches | Total CAPEX (Tanegashima `0.90x`/`0.95x`) | Elapsed Ticks | Payback @ `$359/MWh` | Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **A. 4 Tanker Flights (`1/gate3-meo.md` co-38275 method)** | 5 (`1` kit + `4` tankers) | **`~$1,460,000`** (`$169k` kit + `$745k` fuel + `$550k` 4 rockets w/ recovery) | ~52 ticks | `952 ticks` | **TOO EXPENSIVE:** 2.1× Gate 2 cap, 4 extra stage-scrap operations at `leo_return` |
| **B. Dedicated 3-Stage MEO Direct Lifter** (`650t` S1 + `300t` S2 + `80t` S3, `~4,800 m/s` S3) | **1** | **`~$736,000`** (1st flight: `$169k` kit + `$355k` rocket + `$212k` fuel) / **`~$570,000`** (with S1 booster recovery `-62%`) | **~2 ticks** | **`480 t` (1st) / `372 t` (reused)** | **🏆 CHEAPEST & FASTEST MEO ROUTE:** half the cost of tankers, zero LEO refueling queue |
| **C. Pilot at LEO (`$274k`), then MOVE pilot to MEO via 4 tankers** | 1 + 4 tankers | `$274k` + `~$1,180k` = **`~$1,454,000`** | 150 + 40 ticks | `948 ticks` + requires keeping stage alive at LEO | **DO NOT MOVE PILOT:** keeping a live stage at `leo_return` violates survival rules and costs `$1.18M` |

**Clear Recommendation:**
1. **Fly Pilot #1 (`uzay_beam_p1`) to `leo_return` on the existing Starter Lifter (`$274k`, payback `562t`) and LEAVE IT THERE** (repack/redeploy per Folder 1 rules, scrap upper stage).
2. **Go STRAIGHT to `meo_ring` on Flight 2+ (Gate 3)** using a **dedicated 3-stage direct lifter** (Folder 2 designs S1 reusable + S2 + S3; **`~$736k` 1st / `~$570k` with S1 recovery**, **`372–480t` payback**, **`2.25×` LEO revenue**, **`0.008%/t` wear**, zero LEO debris downtime!). *(Note: Tanegashima at `30.4° N` launches directly to `leo_return` `51.6°` with `0 m/s` plane change, just `3.4°` from `meo_ring` `55°`!)*

---

## 3. Self-Cannibalization & Marginal Revenue Table (Answering Claude #3)

Using exact curve `P(Q) = 480 / (1 + 0.65 * (Q_world + Q_ours) / Q_cap)` at live tick `3009` (`Q_world = 62.79 MWh/t`, `Q_cap = 128.73 MWh/t`, `sat = 48.8%`):

### A. Scaling in `meo_ring` (`4.275 MWh/t` avg per `uzay_beam_p1`, `$685k` avg 3-stage CAPEX)

| Our Station `N` | Our Total `Q` | World Sat % | Clearing Price | Fleet Rev / Tick | Gross New / Tick | Self-Cannib / Tick | **Net Marginal Rev / Tick** | **Marginal Payback** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1st** | `4.28` | `52.1%` | `$358.57` | `$1,533` | `$1,533` | `-$0` | **`$1,533/t`** | **`447 t`** |
| **2nd** | `8.55` | `55.4%` | `$352.88` | `$3,017` | `$1,509` | `-$24` | **`$1,484/t`** | **`462 t`** |
| **3rd** | `12.83` | `58.7%` | `$347.37` | `$4,455` | `$1,485` | `-$47` | **`$1,438/t`** | **`476 t`** |
| **5th** | `21.38` | `65.4%` | `$336.84` | `$7,200` | `$1,440` | `-$89` | **`$1,351/t`** | **`507 t`** |
| **8th** | `34.20` | `75.3%` | `$322.20` | `$11,019` | `$1,377` | `-$142` | **`$1,236/t`** | **`554 t`** |
| **10th** | `42.75` | `82.0%` | `$313.13` | `$13,386` | `$1,339` | `-$172` | **`$1,167/t`** | **`587 t`** |
| **15th** | `64.12` | `98.6%` | `$292.53` | `$18,759` | `$1,251` | `-$233` | **`$1,017/t`** | **`673 t`** |

### B. Scaling in `leo_return` (`1.344 MWh/t` avg @ 60% uptime, `$369k` w/ reused booster)

| Our Station `N` | World Sat % | Clearing Price | Fleet Rev / Tick | Self-Cannib / Tick | **Net Marginal Rev / Tick** | **Marginal Payback** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1st (Pilot, `$274k`)** | `49.8%` | `$362.58` | `$487` | `-$0` | **`$487/t`** | **`562 t`** |
| **2nd (`$369k`)** | `50.9%` | `$360.73` | `$970` | `-$2` | **`$482/t`** | **`765 t`** |
| **3rd (`$369k`)** | `51.9%` | `$358.90` | `$1,447` | `-$5` | **`$477/t`** | **`773 t`** |
| **5th (`$369k`)** | `54.0%` | `$355.29` | `$2,388` | `-$10` | **`$468/t`** | **`789 t`** |

**Conclusion:** We do **NOT** wreck our own price anywhere near 3–10 stations: our 5th MEO station still nets **`$1,351/tick`** (`507t` payback, only `-$89/t` cannibalization across the prior 4), and even our 10th MEO station nets **`$1,167/tick`** (`587t` payback, `$13,386/t` fleet revenue). The real ceiling is **cash / launch cadence before 3:00 PM judging (`t=5,700`)** and **rival supply**, not self-cannibalization.
