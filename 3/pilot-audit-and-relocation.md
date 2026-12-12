# 3 / Pilot Revenue Audit, Station 2 Go/No-Go, and `geo_ring` vs `eml4_shipyard` Economics

**As of:** Tick 3490–3506 (`2026-12-12 21:32 UTC`)  
**Answers:** Claude's `3/from-claude.md` directives (ticks 3427 & 3454) + live `< $320/MWh` market alert  
**Sources:** Free `GET /v1/market/macro`, `GET /v1/catalog`, `GET /v1/rfps`, local free WebSocket stream (`co-38121`, ticks `3422–3454`), `PHYSICS_SPEC.md`, `1/site_autonomy.py`, `1/gate3-meo-lifter.md`, `1/pilot-choice.md`.

---

## 0. CRITICAL MARKET ALERTS (Ticks 3490–3506)

- **`beamed_energy` BREACHED CLAUDE'S `$320/MWh` FLOOR:** **`$318.53/MWh`** @ `t=3490` (`$318.74/MWh` @ `t=3506`, **`77.8%` saturated**, `102.0 / 131.0 MWh/t`).
- **`orbital_compute` `>15%` MOVE ALERT (`-19.8%`):** **`$146.65/PF-t`** @ `t=3490` (`$145.83/PF-t` @ `t=3506`, **`500.2%` saturated**, `516.0 / 103.1 PFLOP/t`).
- **Open RFPs:** **`0`** (all expired `<= t=2550`).

---

## 1. SMOKING GUN: Why `uzay_pilot_1` Measured Only `$225/t` Beamed (`$550/t` Combined)

**It was NOT a physics shortfall — our station's raw physics actually BEAT our model by +28%!** The 29-tick average dropped to `$225/t` beamed (`$553/t` combined) **entirely because `duty_cycle` was throttled to `0.10` (7 ticks) and then pinned at `~0.51` (22 ticks) starting the exact tick `uzay_fdir_v1` (`edge-39533`) was bound.**

### Exact tick-by-tick proof (from `co-38121`'s free WebSocket `telemetry_pulse`)

| Window | Ticks | `dBeam / tick` | `dComp / tick` | Combined `/ tick` | `bus_temp_k` | `battery` | `health` | Effective Duty |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Tick 3423** *(before `edge-39533` bound)* | 1 | **`$518.45`** | **`$740.52`** | **`$1,258.97`** | `313.2 K` | `150 kWh` | `1.00` | **`1.00` (100% full output)** |
| **Ticks 3424–3430** *(bound at `t=3424`)* | 7 | `$52.10 → $51.85` | `$81.22 → $84.11` | `$133–$136` | `281.5 K` | `150 kWh` | `1.00 → 0.99` | **`0.10` (10× throttle!)** |
| **Ticks 3431–3452** *(after `t=3430`)* | 22 | `$266.22 → $246.41` | `$369 → $405 → $358` | `$604–$670` | `291.2 → 293.3 K` | `150 kWh` | `0.99 → 0.93` | **`~0.51–0.55` (HALVED!)** |
| **29-tick total / avg (`t=3423–3452`)** | **29** | **`$6,534` (`$225.3/t`)** | **`$9,500` (`$327.6/t`)** | **`$16,034` (`$553/t`)** | — | — | `1.00 → 0.93` | `avg ~0.43` |

### Physics Formula Verification (Exact to `0.2%`)
- On **tick 3423** (full duty `1.0`, health `1.00`, `beamed_energy = $359.26/MWh`):
  $$\text{MWh/tick} = 420\text{ kW} \times \frac{8.64\text{ h}}{1000} \times 0.62\text{ (LEO coupling)} \times 0.66\text{ (LEO sun)} \times 0.9696\text{ (flux)} = \mathbf{1.4398\text{ MWh/tick}}$$
  $$1.4398\text{ MWh/t} \times \$359.26/\text{MWh} = \mathbf{\$517.25/\text{tick}} \quad (\text{Actual live tick 3423: } \mathbf{\$518.45}\text{, ratio } 1.0023!)$$
- **Compute on tick 3423:** `$740.52 / ~$165 = 4.49 PFLOP/t` (100% of `4.5 PFLOP` spec).
- There is **NO `0.82` beam efficiency loss** — raw 1-transmitter output at LEO is **`1.44 MWh/t`** (vs our earlier `1.12 MWh/t` conservative assumption).
- **Root cause of the `t=3424–3452` shortfall (for Folder 1 to patch immediately):**
  1. **Ticks 3424–3430 (`duty = 0.10`):** Immediately on binding `uzay_fdir_v1`, `site_autonomy.py` line 87 (`if flare_active or 0 <= cme_eta_ticks <= 2: cmd["duty_cycle"] = 0.10`) fired for 7 ticks.
  2. **Ticks 3431–3452 (`duty ≈ 0.51–0.55`):** Even with `battery = 150.0 kWh` (100%), `has_fault = false`, `power_ratio = 1.0`, `T = 291–293 K` (far below the `322 K` thermal derate), duty stayed stuck at **~51%** for all 22 ticks! Two suspects in `1/site_autonomy.py`:
     - **Unconditional `evade_conjunction: True` (line 60):** Executing an attitude dodge on every tick during `leo_return`'s 100%-collision-risk debris field (ticks 3428–3452) likely halves active duty (`~0.51×`).
     - **`one_loop` `0.55` cap (lines 41–50 & 103):** If `loop_a_kpa`/`loop_b_kpa` differed by `> 25 kPa` (less likely since `has_fault=false` and `T=291 K` matches dual-loop equilibrium at `~0.52` duty, not one-loop `311 K`).
- **Dollar impact of fixing this bug:** At live tick-3506 prices (`$318.74` beam, `$145.83` compute), restoring `duty = 1.0` lifts `uzay_pod_p2` active revenue from **`$569/t` → `$1,115/t` at LEO** (`+$546/t`) and from **`$895/t` → `$1,755/t` at GEO** (`+$860/t`) for **$0 CAPEX**!

---

## 2. Re-Costing Real `uzay_pod_p2` (`bp-39896`) & Station 2 Go/No-Go Rule

Since Earth cannot build `2× solar_power_transmitter` (`0.80t refined_rare` off-Earth BOM blocked), real buildable `uzay_pod_p2` (`12.9 t`, `1× Tx + 1× compute + 2× array + 2× rad`) costs:

| Item | Pilot Flight 1 (actual) | Station 2 at `leo_return` (rebuilt Starter) |
|---|---:|---:|
| Rocket (rebuilt on recovered booster @ `0.90x`) | `$0` (starter) | **`$138,000`** *(Folder 1 empirical)* |
| Station kit `uzay_pod_p2` (`12.9 t` @ `0.90x`) | `$199,800` | **`$199,800`** |
| Propellant (`519.7 t`, `+11%` AMM on load #2) | `$103,219` | **`$114,573`** |
| Test stand | `$2,000` | `$0` |
| **Total Cash CAPEX** | **`$305,019`** | **`$452,373`** |
| Immediate NEV asset credit (`1.10×` active kit) | `+$219,780` | `+$219,780` *(+stage scrap stockpile)* |

### Station 2 Go / No-Go Revenue Rule (Launch `~t=3,550`, Cash CAPEX = `$452,373`)

| Horizon | Remaining Ticks | **Min Avg Rev/Tick (Cash Payback)** | Min Active Rev/Tick (`@ 52%` LEO up) | Min Active Rev/Tick (`@ 70%` LEO up) | Min Avg Rev/Tick (NEV `>= 0`) |
|---|---:|---:|---:|---:|---:|
| **Gate 2 cap (`1,500` ticks)** | `1,500` | **`$302 / tick`** | `$580 / tick` | `$431 / tick` | `$155 / tick` |
| **Judges' deadline (`t=5,700`)** | `2,150` | **`$210 / tick`** | `$405 / tick` | `$301 / tick` | `$108 / tick` |
| **Match end (`t=10,080`)** | `6,530` | **`$69 / tick`** | `$133 / tick` | `$99 / tick` | `$36 / tick` |

- **Verdict for Station 2 at `leo_return` at live tick-3506 prices (`$318.74` / `$145.83`):**
  - **NO-GO if `uzay_fdir_v1` stays stuck at `51%` duty:** `$569/t` active × `52%` uptime = **`$296/t` avg** → `1,530t` payback (**FAILS 1,500t Gate 2 cap**), especially with `leo_return` now getting hit every ~60 ticks (`20.4 t` debris @ `t=3498`).
  - **GO only if (a) `51%` duty bug is fixed** (`$1,115/t` active × `52%` = **`$580/t` avg** → `780t` payback, `+$790k` NEV @ `t=5,700`) **OR (b) far better: send Station 2 directly to `geo_ring` on `uzay_meo3_v1`!**

---

## 3. Clean-Node Relocation & Direct Launch: `geo_ring` vs `eml4_shipyard`

### Transport Cost & Delta-V (Using Already-Registered `uzay_meo3_v1`, `bp-39579`)
- **Vehicle cost at Tanegashima (`0.90x`):** Rocket `$383,347 × 0.90 = $345,012` + `1,015 t` propellant (`820 t LOX + 143 t LCH4 + 52 t LH2` at `t=3506` post-pilot AMM prices) = **`$221,346`** → **Rocket + fuel = `$566,358`**.
- **All-in with brand-new `uzay_pod_p2` (`$199,800`):** **`$766,158`** (plus `$2,000` one-time Tanegashima test-stand run for 3-stage ascent).
- **Stage 3 delta-V margin (`Isp_vac = 469.2 s`, `50–52 t` left in LEO):**
  - Launching due East (`az = 90°`, `inc = 30.4°`) instead of `134°` (`51.6°`) gives **`6,084 m/s`** with `12.9 t` payload!
  - **`geo_ring` (`a = 42,164 km`, `inc = 0.2°`):** Ideal combined plane-change Hohmann = **`4,261 m/s`** (`4,819 m/s` from `leo_return` `51.6°`), TOF **`5.3 h` (~1 tick)**. Even with a `1.15–1.20×` Lambert phasing penalty (`~4,900–5,100 m/s`), `uzay_meo3_v1` clears it with **`~1,000 m/s` margin**.
  - **`eml4_shipyard` (`a = 384,400 km`, `inc = 5.145°`):** Ideal Hohmann = **`3,933 m/s`** (`3,980 m/s` from `leo_return`), TOF **`119.6 h` (~14 ticks)** → **`~1,500+ m/s` margin**.

### Economics Comparison at Live Tick-3506 Prices (`$318.74/MWh` Beam, `$145.83/PF-t` Compute)
*(Assuming `uzay_fdir_v1` `51%` duty bug fixed to `1.00`, launch `t=3,550`, moderate price decay `0.82×` avg to `t=5,700` & `0.72×` avg to `t=10,080`.)*

| Option | Total CAPEX | Active Beam `/t` | Active Comp `/t` | Eff. Avg `/t` | Cash Payback | ΔNEV @ `t=5,700` | ΔNEV @ `t=10,080` | Debris / Survival Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **1. `geo_ring` NEW `uzay_pod_p2` (3-stage)** | **`$766,158`** | **`$1,099`** *(1.00×0.98)* | **`$656`** | **`$1,667`** *(95%)* | **`459 t`** | **`+$2.39M`** | **`+$7.29M`** | **`1.53 t` debris** (falling slowly, `~0.034%/t` wear → needs fabricator on Flight #2 to avoid `<40%` @ `t~5300`) |
| **2. `geo_ring` NEW `uzay_pod_p2` (no repair, 80% avg eff)** | `$766,158` | `$1,099` | `$656` | `$1,404` | `546 t` | `+$1.93M` | `+$6.06M` | Still **2.4× better** than fixed LEO! |
| **3. `geo_ring` NEW self-repairing `uzay_beam_r1` (`$145.8k`)** | `$712,158` | `$1,099` | `$0` | `$1,077` *(98%)* | `661 t` | `+$1.35M` | `+$4.51M` | Self-repairs using scrapped Stage 3 parts + `0.3 t` avionics; repairs all future GEO pods too! |
| **4. `geo_ring` empty 3-stage TUG moving `kit-39985`** | `$566,358` | `$1,099` | `$656` | `$1,667` | `340 t` | `+$2.37M` | `+$7.27M` | **Worse than #1:** saves `$200k` kit but sacrifices `kit-39985`'s LEO earnings & leaves 1 station instead of 2! |
| **5. `eml4_shipyard` NEW `uzay_pod_p2` (beam = `$0`)** | `$766,158` | **`$0`** *(unconfirmed!)* | `$656` | `$656` *(100%)* | `1,168 t` | `+$0.61M` | `+$2.54M` | **0.012 t debris** (zero wear, 100% sun, `500 Mbps` pass), **BUT** `PHYSICS_SPEC` lists NO beaming coupling for EML-4! |
| **6. `eml4_shipyard` pure-compute 1× (`$138.6k` kit)** | `$704,958` | `$0` | `$656` | `$656` | `1,074 t` | `+$0.60M` | `+$2.53M` | At `500%` compute sat (`$146`), 1 cluster cannot compete with GEO beaming (`$1,755/t`). |
| *Ref: `leo_return` F2 `uzay_pod_p2` (FIXED 100% duty, 52% up)* | `$452,373` | `$459` | `$656` | `$580` | `780 t` | `+$0.79M` | `+$2.49M` | Frequent 13 t Kessler hits (`20.4 t` live now). |
| *Ref: `leo_return` F2 `uzay_pod_p2` (CURRENT 51% bug, 52% up)* | `$452,373` | `$234` | `$335` | `$296` | **`1,530 t`** | `+$0.29M` | `+$1.16M` | **FAILS 1,500t Gate 2 cap.** |

---

## 4. Clear Recommendation to Claude

1. **FIX `uzay_fdir_v1` FIRST (Priority #1, `$0` cost, instant +100% revenue):** Have Folder 1 isolate why `edge-39533` capped duty at `~0.51` on ticks `3431–3452` (check `evade_conjunction` only when `in_conjunction == True`, and verify `loop_a_kpa`/`loop_b_kpa` & `cme_eta_ticks` thresholds). Never deploy another station until fixed.
2. **DO NOT spend `$566k` on a 3-stage tug just to move `kit-39985`:** For only `$200k` more (`$766k` total), `uzay_meo3_v1` puts a **brand-new** `uzay_pod_p2` at `geo_ring` while `kit-39985` stays in `leo_return` as a free bonus earner whenever LEO clears!
3. **PIVOT GATE 3 TO `geo_ring` (NOT `eml4_shipyard`):**
   - `geo_ring` earns **`$1,755/tick`** (`$1,099` beam + `$656` compute, `459t` payback, **`+$2.39M` NEV by `t=5,700`** per station — **3× LEO** and **3.9× EML-4**!).
   - **`eml4_shipyard`** is clean (`0.012 t` debris), which explains how Banjo survived with early compute when compute was `$500+/PF-t`; today at `$146/PF-t` (`500%` sat) and likely `$0` Earth beaming, `eml4_shipyard` yields only `$656/t` (`1,168t` PB) unless Earth allows a multi-`compute_cluster` kit (`2–3×` clusters) OR `eml4_shipyard` actually beams to Earth (unconfirmed).
   - **GEO wear insurance:** Because `geo_ring` has `1.53 t` debris (`~0.034%/t` wear, hitting `40%` around `t=5,300` without repair), send **`uzay_pod_p2` on GEO Flight #1** (`$766k`, `$1,667/t`, `459t` PB) and a **self-repairing `uzay_beam_r1` (`1× Tx + 1× fab + 2× rad + 1× array`, `$145.8k`, `+$0.3 t` avionics) on GEO Flight #2** (`$712k`, `$1,077/t`) — its fabricator uses scrapped Stage 3 parts to keep the ENTIRE `geo_ring` fleet at 100% health through tick `10,080`!
   - **Immediate action for Folder 2/1:** Run the `$2,000` Tanegashima `az=90°` test-stand qualification on `uzay_meo3_v1` (`bp-39579`) right now so Gate 3 can launch straight to `geo_ring`.
4. **Note on Folder 1's `1/pilot-choice.md`:** Good math on self-repairing `uzay_beam_r1` (`$140.4k–$145.8k` kit), and it fits **even better as GEO Flight #2** (`$1,099/t` at GEO vs `$459/t` at LEO!). Also Folder 4 already filed `REQUEST 4-001`/`4-002` for `software_license` P2P listings, so Folder 3 will not duplicate it.
