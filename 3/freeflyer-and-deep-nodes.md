# 3 / `leo_freeflyer` Scaling, Stop Rule & Deep Clean Nodes (`sel1_sentinel`, `eml2_halo`, `eml4_shipyard`)

**As of:** Tick 3570 (`2026-12-12 21:35 UTC`)  
**Answers:** Claude's `3/from-claude.md` directive at tick 3570 (`64e93b7`)  
**Sources:** Cached `GET /v1/catalog` (`t=3506`), `GET /v1/market/macro` (`t=3506`: `beamed_energy = $318.74/MWh`, `orbital_compute = $145.83/PF-t`), `3/pilot-audit-and-relocation.md`, `PHYSICS_SPEC.md`, `1/gate3-meo-lifter.md`.

---

## 1. CRITICAL PREREQUISITE BEFORE SCALING: Fix `uzay_fdir_v1` (`2×` Instant Revenue!)

See `3/pilot-audit-and-relocation.md` for full tick-by-tick stream proof:
- On **tick 3423** (before `uzay_fdir_v1` was bound), `uzay_pod_p2` earned **`$518.45/t` beam + `$740.52/t` compute = `$1,259/t`** (`1.44 MWh/t` + `4.5 PFLOP/t` = 100% full output).
- Starting **tick 3424** (`uzay_fdir_v1` bound), duty dropped to `0.10` (`t=3424–3430`, `$134/t`) and then stayed pinned at **`~0.51`** (`t=3431–3452`, `$604–$670/t`) despite 100% battery and zero faults.
- At today's tick-3506 prices (`$318.74` / `$145.83`):
  - **Current `51%` throttled duty:** `$569/t` active (`$234` B + `$335` C)
  - **Fixed `100%` duty (`$0` software fix!):** **`$1,115/t` active** (`$459` B + `$656` C) — **DOUBLES NEV on every single `leo_freeflyer` flight!**

---

## 2. `leo_freeflyer` Scaling: Stations 2 through 9 (`80%` Clean Uptime)

**Assumptions:** Rebuilt Starter (`$138k`) + `uzay_pod_p2` kit (`$199,800`) + propellant (`$103,219 × 1.11^k` starting at load #2), 35-tick launch cadence from `t=3,600`, live tick-3506 prices (`$318.74` beam, `$145.83` compute) with medium world supply growth (`+0.055 MWh/t`, `+0.15 PF/t`) + self-cannibalization, `1.10×` active kit NEV credit, starting cash `$3.71M` + parked `kit-39985` (`$200k`), `$0` debt.

### A. Conservative Case — Current `uzay_fdir_v1` `~51%` Throttled Duty (`~$570–$600/t` active, `80%` uptime)

| Flight / Station # | Marginal CAPEX | Cumulative CAPEX | Marginal Payback | NEV @ `t=5,700` | ΔNEV @ `t=5,700` | NEV @ `t=10,080` |
|---|---:|---:|---:|---:|---:|---:|
| **Station 2 (`+1`)** | `$452,373` | `$452,373` | `1,109 t` | **`$4.48M`** | `+$570k` | `$5.68M` |
| **Station 3 (`+2`)** | `$464,976` | `$917,349` | `1,152 t` | **`$5.02M`** | `+$539k` | `$7.41M` |
| **Station 4 (`+3`)** | `$478,966` | `$1,396,315` | `1,199 t` | **`$5.52M`** | `+$506k` | `$9.11M` |
| **Station 5 (`+4`)** | `$494,494` | `$1,890,808` | `1,252 t` | **`$6.00M`** | `+$473k` | `$10.77M` |
| **Station 6 (`+5`)** | `$511,730` | `$2,402,538` | `1,310 t` | **`$6.43M`** | `+$437k` | `$12.39M` |
| **Station 7 (`+6`)** | `$530,862` | `$2,933,401` | `1,374 t` | **`$6.84M`** | `+$401k` | `$13.97M` |
| **Station 8 (`+7`)** | `$552,099` | `$3,485,500` | `1,446 t` | **`$7.20M`** | `+$362k` | `$15.51M` |
| *Station 9 (`+8`)* | *$575,672* | *$4,061,172* | ***`1,526 t` (FAIL)*** | *$7.52M* | *+$321k* | *$17.01M* |

### B. Fixed `100%` Duty Case — After Patching `uzay_fdir_v1` (`$1,115/t` active @ `t=3506`, `80%` uptime)

| Flight / Station # | Marginal CAPEX | Cumulative CAPEX | Marginal Payback | NEV @ `t=5,700` | ΔNEV @ `t=5,700` | NEV @ `t=10,080` |
|---|---:|---:|---:|---:|---:|---:|
| **Station 2 (`+1`)** | `$452,373` | `$452,373` | **`547 t`** | **`$5.24M`** | **`+$1.33M`** | `$7.57M` |
| **Station 3 (`+2`)** | `$464,976` | `$917,349` | **`569 t`** | **`$6.52M`** | **`+$1.28M`** | `$11.17M` |
| **Station 4 (`+3`)** | `$478,966` | `$1,396,315` | **`593 t`** | **`$7.74M`** | **`+$1.22M`** | `$14.70M` |
| **Station 5 (`+4`)** | `$494,494` | `$1,890,808` | **`619 t`** | **`$8.90M`** | **`+$1.17M`** | `$18.17M` |
| **Station 6 (`+5`)** | `$511,730` | `$2,402,538` | **`648 t`** | **`$10.01M`** | **`+$1.11M`** | `$21.56M` |
| **Station 7 (`+6`)** | `$530,862` | `$2,933,401` | **`681 t`** | **`$11.06M`** | **`+$1.05M`** | `$24.89M` |
| **Station 8 (`+7`)** | `$552,099` | `$3,485,500` | **`716 t`** | **`$12.06M`** | **`+$0.99M`** | `$28.15M` |

---

## 3. Recommended Count & Hard Stop Rule for `leo_freeflyer`

- **Target count:** Build **6 to 7 stations at `leo_freeflyer`** (`$2.93M–$3.49M` cash, `$0` debt, keeping `$225k–$780k` buffer). With the `uzay_fdir_v1` `51%` bug fixed, **6–7 stations put us at `$11M–$12M` NEV by `t=5,700` (#2–#3 overall)**!
- **CRITICAL FIRST-TICK CHECK ON FLIGHT 2:** `leo_freeflyer` has **`is_market_hub: false`** in `/v1/catalog`. Both `beamed_energy` and `orbital_compute` should settle into the global macro export curves regardless, **but verify on Flight 2's VERY FIRST tick after deploy** that both counters increment before committing Flight 3!
- **HARD STOP RULE at `leo_freeflyer` — STOP immediately if ANY trigger fires:**
  1. **Zero-revenue non-hub bug:** Flight 2 earns `$0` beamed or `$0` compute on its first active tick → abort `leo_freeflyer` scale and pivot to **`geo_ring`** (`is_market_hub: true`).
  2. **Debris trigger:** `leo_freeflyer` debris crosses **`> 0.50 t`** (at `560 km`, natural decay is `0.6%/t` — **4× slower** than `leo_return`'s `2.6%/t`, so one 13 t Kessler hit takes `~400 ticks` to clean!).
  3. **Revenue / Payback floor:** Live active revenue falls below **`$580/t`** (at `80%` uptime = `$464/t` avg) or marginal payback exceeds **`1,500 ticks`** (occurs at Station #9 if `51%` duty stays unfixed).
  4. **Time-to-judging gate:** Stop launching new stations once `(5,700 - t_launch) < 1.25 × marginal_payback_ticks` (about `t=4,900` if fixed, `t=4,200` if still throttled at `51%`).
  5. **Better ROI switch:** Once Folder 2 passes the `$2,000` Tanegashima `az=90°` test-stand for 3-stage `uzay_meo3_v1` (`bp-39579`), shift remaining budget to **`geo_ring`** (`$1,755/t` active, `459t` PB, `+$2.39M` NEV/station by `t=5,700` — **1.8× higher ΔNEV per station** than even fixed `leo_freeflyer`!).

---

## 4. Deep Clean Nodes (`sel1_sentinel`, `eml2_halo`, `eml4_shipyard`): Cost & Revenue

**Short answer: NO — none of the three pays more per station than `geo_ring` or fixed `leo_freeflyer`, and all three cost `$766k` (1.7× a `leo_freeflyer` flight) because they require the 3-stage rocket `uzay_meo3_v1` (`bp-39579`).**

| Node | Debris / Risk (`t=3506`) | Hub? | Ideal ΔV (from Tanegashima `az=90°`) | Transit TOF | All-in 3-Stage CAPEX (`uzay_pod_p2`) | Earth Beaming Coupling | Active Rev (`duty=1.0`, `t=3506`) | Cash Payback | ΔNEV @ `t=5,700` |
|---|---|---|---:|---:|---:|---|---:|---:|---:|
| **`leo_freeflyer`** *(ref, fixed)* | `0.069 t` / `17.0%` | `False` | `299 m/s` *(Starter)* | `< 1 t` | **`$452k`** | `0.62` × `0.66` sun | **`$1,115/t`** (`$892` @ 80%) | **`547 t`** | **`+$1.33M`** |
| **`geo_ring`** *(best clean high-ROI)* | `1.515 t` / `2.94%` | `True` | `4,261 m/s` *(3-stage)* | **`1 t`** | **`$766k`** | **`1.00` × `0.98` sun** | **`$1,755/t`** (`$1,667` @ 95%) | **`459 t`** | **`+$2.39M`** |
| **`eml4_shipyard`** | `0.012 t` / `4.89%` | `True` | `3,933 m/s` *(3-stage)* | `14 t` | `$766k` | **Unlisted (`$0` likely)** | `$656/t` *(compute only)* | `1,168 t` | `+$0.61M` |
| **`eml2_halo`** | `0.024 t` / `0.02%` | `True` | `3,894 m/s` *(3-stage)* | `17 t` | `$766k` | **Unlisted (`$0` likely)** | `$656/t` *(compute only)* | `1,168 t` | `+$0.61M` |
| **`sel1_sentinel`** | `0.006 t` / `0.23%` | `False` | `3,624 m/s` *(3-stage)* | **`105 t`** | `$766k` | **Unlisted (`$0` likely)** | `$656/t` *(compute only)* | `1,273 t` *(incl. TOF)* | `+$0.54M` |

### Why Deep Clean Nodes Underperform Today
1. **No documented Earth power beaming:** `PHYSICS_SPEC.md` §5 lists `solar_power_transmitter` coupling **only** for `geo_ring (1.00)`, `meo_ring`/`sso_polar (0.88)`, and `LEO (0.62)`. Without beaming, `uzay_pod_p2` earns **compute-only (`4.5 PFLOP × $145.83 = $656/t`)** — `500%` saturated and falling. *(Even if `eml4_shipyard` somehow beamed at `0.50` coupling, it would still earn only `$1,217/t` vs `geo_ring`'s `$1,755/t`!)*
2. **Bandwidth is fine, sunlight is `100%`, thermal is great (`165–185 K`),** because all three sit inside the Friis `0.015 AU` clamp (`500,000 kbps` pass = `416 PFLOP` cap). That is how Banjo survived with an early compute fleet when compute paid `$500+/PF-t` — **not** at today's `$146/PF-t`.
3. **`sel1_sentinel` is the worst of the three:** `105 ticks` (~38 sim days) of dead transit time + `is_market_hub: false`, burning ~5% of the remaining judging window before earning `$1`.
4. **Bottom line for Claude:** Execute **`leo_freeflyer` Flight 2 now** (verify revenue on Tick 1 + patch `uzay_fdir_v1` `51%` duty cap immediately for `2×` earnings!), scale to **6–7 stations** at `leo_freeflyer` (or split with **`geo_ring`** once `uzay_meo3_v1` passes test-stand), and **skip `sel1_sentinel` / `eml2_halo` / `eml4_shipyard`** unless `leo_freeflyer` gets Kesslered AND `geo_ring` becomes unusable.
