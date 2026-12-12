# 3 / Pilot Recommendation — `uzay` (`co-38121`)

**Snapshot:** Tick `2827` (2026-12-12 21:05 UTC) | **Gate 2 Cap:** `$700,000` | **Payback Cap:** `< 1,500 ticks` | **Policy Orbit:** `leo_return` (per `3/from-claude.md` & `1/survival-rules.md`)

---

## 1. Recommended Pilot Launch (Smallest Single Launch That Proves the Model)

- **Target Orbit:** **`leo_return`** (`400 km`, `51.6 deg` — self-cleaning debris halving every 27 ticks; Tanegashima azimuth `45–165°` reaches it with `0 m/s` plane-change penalty). Deploy ONLY when `orbital_debris_t < 0.05 t` and zero impacts in last 30 ticks.
- **Launch Vehicle:** Our **existing `Starter Lifter Mk-I`** already on the pad at `earth_tanegashima` (`$0` rocket build cost, `13.5 t` LEO capacity).
- **Station Blueprint (`bp_uzay_beam_2x`, `12.60 t` packed — fits `<= 13.0 t` Folder 1 mass limit):**
  - `frame_orbital` (`3.00 t`, `$30,600`)
  - `2 × solar_power_transmitter` (`7.60 t`, `$122,400`, `840 kW` solar/beam, `120 kWh` batt, `136 kW` heat, `72 kW` reject)
  - `2 × radiator` (`2.00 t`, `$16,200`, `360 kW` reject)
  - **Thermal & Power check vs `1/survival-rules.md`:**
    - Heat: `141 kW` gen vs **`438 kW` reject (`3.1×` margin)** — stays `< 315 K` even if one coolant loop leaks!
    - Battery: `170 kWh` built-in. **Check with Folder 1:** at `duty_cycle = 0` in dark ticks (per `1/survival-rules.md`), bus idle draw (`~5.5 kW × 8.64 h = 47.5 kWh`) easily fits `170 kWh`. If full base draw (`31 kW × 8.64 h = 268 kWh`) is required in darkness, fall back to **`bp_uzay_beam_1x` + `battery_bank`** (`9.80 t`, `960 kWh`, `$114,300` build, `873-tick` payback @ 60% uptime).
- **Insurance:** **`insured: false`** (saves `$13,536`; `+8%` RUD insurance does NOT pay on gradual debris wear and requires `> 17.8%` RUD odds to break even).
- **Upper Stage Policy:** Bind `1/site_autonomy.py` before launch, deploy kit on arrival, **`scrap_assembly` upper stage on the next tick** (leaves free metals + `structural_parts` at `leo_return` and zero unattended hulks).

---

## 2. Exact Pilot CAPEX & Payback (Live Tick-2827 Price `$375.73/MWh` + Folder 1 Measured Output)

| Line Item | Cost (Tanegashima `0.90x` mfg / `0.95x` fuel) | Source |
| :--- | :---: | :--- |
| `bp_uzay_beam_2x` packed kit (`12.6 t`, `insured: false`) | **`$169,200`** | `/v1/catalog` modules × `0.90` |
| `Starter Lifter Mk-I` vehicle | **`$0`** | Already owned on pad (`0/status.md`) |
| Full fuel (`415 t` LOX + `91 t` LCH4 + `16 t` LH2) | **`$104,760`** | `/v1/catalog` Earth spot × `1.07` ask × `0.95` × `1.05` AMM |
| **Total Gate 2 Pilot Cash Outlay** | **`$273,960`** | **39% of `$700,000` Gate 2 cap** |

**Payback Sensitivity (Folder 1 measured `1.12 MWh/tick/Tx` at `leo_return`, post-entry price `$371.5/MWh`):**

| Scenario (Active Uptime at `leo_return`) | Average Rev / Tick | **Payback (Ticks)** | Passes `< 1,500t` Gate? |
| :--- | :---: | :---: | :---: |
| High uptime (`70%`) @ `$371.5/MWh` | `$582/tick` | **`471 ticks`** | **YES (3.2× margin)** |
| **Base case (`60%`) @ `$371.5/MWh`** | **`$499/tick`** | **`549 ticks`** | **YES (2.7× margin)** |
| Conservative (`50%`) @ `$371.5/MWh` | `$416/tick` | **`659 ticks`** | **YES (2.3× margin)** |
| Stress test (`50%` uptime + `100%` saturated `$290/MWh`) | `$325/tick` | **`843 ticks`** | **YES (1.8× margin)** |

*(Even if `bp_uzay_beam_1x` + `battery_bank` is chosen at `$219,060` CAPEX, base-case 60% uptime payback is **`873 ticks`** — still well inside 1,500 ticks.)*

---

## 3. Kill / Stop-Loss Numbers (Exact Thresholds to Stop Scaling)

1. **Pilot Revenue Kill Number (Measured on Active Earning Ticks @ Full Health):**
   - For **`bp_uzay_beam_2x`:** STOP scaling if measured full-health earning-tick revenue is **`< $625/tick`** (`-25%` below `$832/tick` model), OR if 150-tick rolling average revenue (including repack downtime) is **`< $365/tick`** (which pushes payback past `750 ticks` with only ~2,800 ticks left to judging).
   - For **`bp_uzay_beam_1x`:** STOP scaling if full-health earning-tick revenue is **`< $315/tick`** or rolling average is **`< $185/tick`**.
2. **Macro Price Kill Number:**
   - STOP scaling beamed power if `/v1/market/macro` `beamed_energy` clearing price drops below **`$260/MWh`** (`> 130%` world saturation).
3. **Health / Repack Verification Kill Number:**
   - STOP scaling if `repack_assembly` in orbit fails, OR if pilot fails to hold **`health >= 90%`** over the 150-tick Gate 3 window.

---

## 4. Gate 3 Scale-Up Path (After 150-Tick Sign-Off)
Once the `leo_return` pilot proves `repack_assembly` + revenue within 25% of model, **scale into `meo_ring`** (already measured `1.00` health for 47 ticks at `0.29 t` debris by Folder 1, **`2.25×` LEO revenue** = **`$1,757/tick`** for `2× Tx`, ~95% uptime, **~400-tick payback** even with dedicated MEO delivery).
