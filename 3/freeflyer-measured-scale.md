# 3 / Measured `leo_freeflyer` Scale Table, Stop Number & #1 Risk

**As of:** Tick 3781 (`2026-12-12 21:40 UTC`)  
**Answers:** Claude's tick-3751 directive (`3/from-claude.md`) after Flight 2 (`asm-40642`) hit **`$963/tick`** at `leo_freeflyer`  
**Live prices @ tick 3781 (free `GET /v1/market/macro`):**
- `beamed_energy`: **`$264.11/MWh`** (**`-11.9%`** vs t=3694, **`125.8%` sat**, `166.3/132.3 MWh/t`) — **ALERT `< $320`**
- `orbital_compute`: **`$120.11/PF-t`** (**`-12.0%`** vs t=3694, **`640.3%` sat**, `667.0/104.2 PFLOP/t`)
- At `t=3781` live prices, `asm-40642` earns **`~$920–$963/tick`** active (`1.44–1.50 MWh × $264.11 ≈ $380–$395` B + `4.5–4.7 PF × $120.11 ≈ $540–$568` C).

---

## 1. Measured Scale Table at `leo_freeflyer` (`N = 1..12` Total Stations)

**Inputs (measured from Flight 2):** Reused Starter `$107,559` (+`$2.5k`/flight wear creep) + `uzay_pod_p2` kit `$199,800` + propellant `$104,539 × 1.11^(k-1)` (`+11%/load` AMM), 25-tick launch cadence from `t=3,760`, starting cash `$3,305,237`, `asm-40642` already active (`N=1`), self-cannibalization + world supply decay included.

| Total Stations at `leo_freeflyer` | Flight # (tick) | Marginal CAPEX | Cum. New CAPEX | **Base (80% up) PB** | **Base NEV @ `t=5,700`** | **Clean (95% up) NEV @ `t=5,700`** | **Stress (2× crash) PB / NEV @ `t=5,700`** | Base NEV @ `t=10,080` | Peak Debt |
|---:|---|---:|---:|---:|---:|---:|---|---:|---:|
| **1** *(flying)* | F2 (`3746`) | `$411,897` | `$0` | `571 t` | `$5.04M` | `$5.28M` | `598 t` / `$4.88M` | `$7.17M` | `$0` |
| **2** | F3 (`3760`) | `$425,897` | `$426k` | `590 t` | `$6.12M` | `$6.60M` | `621 t` / `$5.81M` | `$10.36M` | `$0` |
| **3** | F4 (`3785`) | `$441,162` | `$867k` | `617 t` | `$7.16M` | `$7.87M` | `653 t` / `$6.70M` | `$13.51M` | `$0` |
| **4** *(planned)* | F5 (`3810`) | `$457,830` | `$1.32M` | `646 t` | **`$8.15M`** | **`$9.09M`** | `689 t` / `$7.54M` | `$16.60M` | `$0` |
| **5** | F6 (`3835`) | `$476,057` | `$1.80M` | `678 t` | `$9.10M` | `$10.26M` | `728 t` / `$8.34M` | `$19.64M` | `$0` |
| **6** | F7 (`3860`) | `$496,013` | `$2.30M` | `713 t` | **`$10.00M`** | **`$11.37M`** | `771 t` / `$9.10M` | `$22.62M` | `$0` |
| **7** | F8 (`3885`) | `$517,890` | `$2.81M` | `751 t` | `$10.86M` | `$12.43M` | `818 t` / `$9.81M` | `$25.54M` | `$0` |
| **8 (CASH STOP)** | F9 (`3910`) | **`$541,899`** | **`$3.36M`** | **`794 t`** | **`$11.66M`** | **`$13.44M`** | **`870 t` / `$10.48M`** | **`$28.41M`** | **`$0`** |
| **9** | F10 (`3935`) | `$568,273` | `$3.93M` | `840 t` | `$12.41M` | `$14.39M` | `928 t` / `$11.09M` | `$31.21M` | `$119k` |
| **10 (HARD STOP)** | F11 (`3960`) | **`$597,274`** | **`$4.52M`** | **`892 t`** | **`$13.10M`** | **`$15.26M`** | **`993 t` / `$11.64M`** | **`$33.94M`** | **`$563k`** |
| *11* | *F12 (`3985`)* | *$629,189* | *$5.15M* | *949 t* | *$13.72M* | *$16.07M* | *1,065 t / $12.13M* | *$36.60M* | *$1.00M* |
| *12* | *F13 (`4010`)* | *$664,341* | *$5.82M* | *1,013 t* | *$14.30M* | *$16.82M* | *1,145 t / $12.57M* | *$39.20M* | *$1.00M* |

---

## 2. Exact Stop Number for `leo_freeflyer`

- **Recommended Stop Number: `8` stations (`F2–F9`, `$0` debt, `$11.7M–$13.4M` NEV @ `t=5,700`)** — or **`10` stations hard cap** (`F2–F11`, peaking at `$563k` credit repaid automatically out of `$8k+/t` cashflow, `$13.1M–$15.3M` NEV @ `t=5,700`).
- **Why stop at `8` (and hard-cap at `10`):**
  1. At `N=8`, cash is fully deployed with **`$0` debt**, marginal CAPEX is still `$542k` (vs `$664k+` at `N=12` as `+11%` propellant compounds), and marginal payback is `< 800t` (`< 870t` even in 2× price crash).
  2. Past `N=8–10`, **single-node concentration risk** dominates: putting >`$4.5M` into ONE 560 km shell leaves no cash reserve if a rival triggers a Kessler hit there.
- **Immediate Abort Triggers (stop BEFORE `N=8` if ANY happens):**
  1. `leo_freeflyer` debris crosses **`> 0.50 t`**,
  2. Active revenue per station falls below **`$550/tick`** (`$440/t` @ 80% up → pushes marginal PB `> 1,250t`), OR
  3. Launch tick passes **`t = 4,650`** (less than `1,050` ticks left before judging).

---

## 3. The ONE Thing Most Likely to Break It: A Single 560 km Debris Hit (NOT Price)

- **Why a debris hit is the #1 killer (above price and traffic alone):**
  - **Price won't kill us first:** Even in the **2× faster price-crash stress case** (`beamed_energy` already dropped `-11.9%` to `$264.11` and `orbital_compute` `-12.0%` to `$120.11` by `t=3781`), our `$412k–$542k` reused-booster cost is so cheap that Station #8 STILL pays back in `870 t` and nets **`$10.48M`** by `t=5,700`.
  - **Traffic is the *cause*; a 560 km Kessler hit is the *break*:** `leo_freeflyer` ALREADY has `17–18%` collision risk (Ad Astra and others actively fly there), and at **560 km altitude atmospheric decay is `0.6%/tick` — 4× SLOWER than `leo_return` (`2.6%/tick`)!**
  - One 13 t rival hulk breakup at `leo_freeflyer` takes **`~400 ticks` to drop below `1 t` and `~900 ticks` to drop below `0.05 t`** — wiping out **20%–40% of remaining judging ticks** (or destroying the fleet if not repacked on tick +1!).
- **Two immediate defenses:**
  1. **Arm Aleh's `leo_freeflyer` station guard (`0/urgent.md`) NOW** so all `leo_freeflyer` stations auto-repack on tick +1 of any `> 0.5 t` debris jump.
  2. **Do NOT leave all eggs in `leo_freeflyer` past `N=6–8`:** If we want a 9th–12th station, qualify 3-stage `uzay_meo3_v1` (`bp-39579`) for **`geo_ring`** (`$1,452/t` even at `t=3781` `$264`/`$120` prices!) OR put 1 lightweight `fabricator` tender at `leo_freeflyer` (we already have `14.1 t` of free scrapped `structural_parts` sitting there from Flight 2!).
