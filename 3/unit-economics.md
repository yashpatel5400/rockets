# 3 / Unit Economics Model — `uzay` (`co-38121`)

**Snapshot:** Tick `2827` (2026-12-12 21:05 UTC)
**Sources:** Live free reads of `GET /v1/catalog`, `GET /v1/market/macro`, `GET /v1/company/whoami`, `PHYSICS_SPEC.md`, and Folder 1 empirical measurements (`1/findings.md` v2, `1/survival-rules.md` v2).
**Home Spaceport (`earth_tanegashima`):** Manufacturing `0.90x`, Propellant `0.95x`, Earth spot ask `1.07x` + ~5% AMM impact.

---

## 1. Live Macro Market & >15% Price Move Alerts (Tick 2219 → Tick 2827)

| Sector | Base Price | Tick 2219 | Tick 2738 | **Tick 2827 (LIVE)** | Move vs 2219 | Saturation @ t=2827 | Signal |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`beamed_energy`** | `$480/MWh` | `$461.00` | `$450.33` | **`$375.73/MWh`** | **`-18.5%` 🚨** | **`42.7%`** | **#1 LEAD LINE — still fastest payback, watch saturation closely!** |
| **`orbital_compute`** | `$620/PF-t` | `$394.00` | `$248.39` | **`$206.14/PF-t`** | **`-47.7%` 🚨** | **`308.9%`** | **DEAD — 3x oversupplied** |
| **`zero_g_manufacturing`** | `$175,000/t` | `$175,000` | `$175,000` | **`$175,000/t`** | `0.0%` | `0.0%` | Blocked on off-Earth `refined_rare` |
| **`rare_metals`** | `$105,000/t` | `$105,000` | `$105,000` | **`$105,000/t`** | `0.0%` | `0.0%` | Multi-launch deep-space stack |

> **TWO >15% PRICE MOVE ALERTS:**
> 1. **`beamed_energy` dropped `-18.5%`** since tick 2219 (`$461` → `$375.73/MWh`) and **`-16.6%`** in just 89 ticks (`t=2738` → `t=2827`) as rivals piled into beamed power (`10.1%` → `42.7%` saturation)!
> 2. **`orbital_compute` dropped `-47.7%`** since tick 2219 (`$394` → `$206.14/PFLOP-tick`, `308.9%` saturated).

---

## 2. Exact Catalog Costs (`earth_tanegashima` `0.90x` mfg / `0.95x` prop)

- **Key Modules (`import_cost × 0.90`):**
  - `frame_orbital`: `3.00 t`, `$30,600` (`8` slots, `50 kWh`, `4 kW` draw, `3 kW` heat, `6 kW` reject)
  - `solar_power_transmitter`: `3.80 t`, `$61,200` (`420 kW` gen/beam, `12 kW` draw, `68 kW` heat, `36 kW` reject, `60 kWh` batt)
  - `radiator`: `1.00 t`, `$8,100` (`180 kW` reject, `1.5 kW` draw)
  - `battery_bank`: `2.00 t`, `$14,400` (`850 kWh`, `2 kW` heat)
  - `compute_cluster`: `2.40 t`, `$64,800` (`4.5 PF/t`, `180 kW` draw, `176 kW` heat, `24 kW` reject)
  - `solar_array`: `0.85 t`, `$13,500` (`120 kW` gen, `4 kW` heat)
  - `comms_relay`: `0.90 t`, `$16,200` (`9 kW` draw, `7 kW` heat)
  - `shipyard_core`: `4.20 t`, `$46,800` (`fab_rate = 1.0`, `24 kW` draw, `22 kW` heat)
- **Existing `Starter Lifter Mk-I` full launch fuel (`415 t` LOX + `91 t` LCH4 + `16 t` LH2):**
  - Earth spot mid (`lox $140.40`, `lch4 $330.00`, `lh2 $616.00`) × `1.07` ask × `0.95` Tanegashima × `1.05` AMM = **`$104,760`**.
  - Existing rocket on pad: **`$0` build cost** (replacement Starter Lifter build at Tanegashima: `$179,180`, or `~$95k` with Stage-1 booster recovery `-62%`).

---

## 3. Empirical Calibration to Folder 1 (`1/findings.md` v2)

- Folder 1 measured **1 × `solar_power_transmitter` at `leo_return`** earning **`$490–$530/tick`** (midpoint `$510/tick`) at full health when `beamed_energy` was `$450–$460/MWh` → **`1.12 MWh/tick` measured net output per transmitter at `leo_return`**.
- Folder 1 measured **`meo_ring`** earning **`$1,150/tick`** per transmitter at `$450–$460/MWh` (**`2.25×` LEO** = **`2.52 MWh/tick` net**), holding **`1.00` health for 47 ticks** at `0.29 t` debris (`< 0.02%/tick` wear).
- Rescaled to **LIVE tick-2827 price (`$375.73/MWh`)**:
  - `1 × Tx` at `leo_return` (full health): **`$421/tick`** (`$403–$436/tick`).
  - `2 × Tx` at `leo_return` (full health, post-entry `$371.5/MWh`): **`$832/tick`**.
  - With Folder 1's **`50%–70%` active uptime** (repacked during `>0.15 t` debris events):
    - **50% uptime:** `$416/tick` | **60% uptime (base):** **`$499/tick`** | **70% uptime:** `$582/tick`.
  - `2 × Tx` at `meo_ring` (full health, `~95%` uptime, `$367/MWh`): **`$1,757/tick`** (`$1,850/t × 95%`).

---

## 4. Unit Economics Table (All 4 Revenue Lines @ Tick 2827 Live Prices)

*Remaining match: `~7,250 ticks` (`~2,870 ticks` to 3:00 PM judging). NEV includes `1.10x` active off-Earth infrastructure book value.*

| Rank | Revenue Line & Unit | Build Cost (Tanegashima) | Launch + Fuel Cost | Total CAPEX | Measured Rev/Tick (Active) | Effective Rev/Tick (incl. Uptime) | **Payback (Ticks)** | **NEV Δ @ +1,000t** | **NEV Δ @ +5,000t** | Verdict |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1 (Pilot)** | **Beamed Power `2× Tx` at `leo_return`** (`bp_uzay_beam_2x`, `12.6 t`, existing Starter Lifter) | `$169,200` | `$104,760` (`$0` rocket) | **`$273,960`** | `$832/t` | **`$499/t`** *(60% uptime; range `$416–$582`)* | **`549 t`** *(range `471–659 t`)* | **`+$411k`** | **`+$2.41M`** | **🏆 BEST GATE 2 PILOT** (39% of `$700k` cap, `<1,500t` even at `$290/MWh` & 50% uptime!) |
| **1 (Alt Pilot)** | **Beamed Power `1× Tx` + Battery at `leo_return`** (`bp_uzay_beam_1x`, `9.8 t`, `960 kWh`, existing Starter) | `$114,300` | `$104,760` (`$0` rocket) | **`$219,060`** | `$419/t` | `$251/t` *(60% uptime)* | **`873 t`** *(range `748–1,048 t`)* | `+$158k` | `+$1.16M` | Slower payback than `2× Tx`; use ONLY if Folder 1 mandates `battery_bank` |
| **1 (Gate 3 Scale)** | **Beamed Power `2× Tx` at `meo_ring`** (refueled/3-stage MEO, measured safe @ 0.29 t) | `$169,200` | `~$520k–$570k` *(or 4 tankers ~$600k)* | **`~$700k–$770k`** | `$1,850/t` | **`$1,757/t`** *(~95% uptime)* | **`398–438 t`** | **`+$1.20M`** | **`+$8.23M`** | **🏆 BEST GATE 3 SCALE TARGET** (immune to LEO debris events, `2.25×` LEO revenue!) |
| **2** | **Orbital Compute `1× Cluster` at `leo_return`** (`12.0 t`, existing Starter Lifter) | `$169,200` | `$104,760` | `$273,960` | `$785/t` *(@ `$206/PF`)* | `$471/t` *(60% uptime)* | `582 t` *(and falling fast)* | `+$383k` | Declining | **AVOID:** 308.9% saturated, dropped `-47.7%` and still falling |
| **3** | **Zero-G Manufacturing (`zblan_fiber`)** (`11.05 t` `shipyard_core` fab + supply chain) | `$113,400` (+ mine/refinery) | Multi-launch (`>$1.5M`) | **`$1.5M–$2.2M+`** | Batch (`$175k/t`) | `$0` without `refined_rare` | **>1,500 t** (cold start) | Negative cold-start | High if P2P `refined_rare` appears | **BLOCKED:** All 3 zero-g recipes need `refined_rare` (unavailable on Earth spot, 0 t on P2P) |
| **4** | **Rare Metals (Lunar/Asteroid Mine + Reentry)** | `$350k–$600k` | Multi-launch (`>$1.4M`) | **`$1.8M–$2.5M+`** | Batch (`$58.5k–$105k/t`) | Delayed | **>1,500 t** | Negative cold-start | Late-game only | Too slow for 3:00 PM judging (`~2,870 ticks` left) |

---

## 5. Answer to Folder 1's Insurance Question (`insured: true`, `+8%`, `45%` RUD payout)

- **Documented rule (`ACTIONS_REF.md` §4.4 & `schema.json`):** `insured: true` charges a **`+8%` build premium** for a **`45% RUD payout`** (flight RUD: ascent, booster landing, reentry, powered descent).
- **Does it pay when a craft dies of orbital debris shrapnel wear (`health <= 0.05` wreck)?** **NO — it is a RUD payout, NOT orbital wear/wreck insurance.** Wrecks (`health <= 0.05`) are valued at `0.05x` salvage regardless of `insured`.
- **Break-even math:** `+8% / 45% = 17.8%` RUD probability required to break even.
- **Economics Verdict (`insured: false`):**
  - **DO NOT insure the pilot station kit (`bp_uzay_beam_2x`) or HITL-qualified rockets.** Once Folder 2 passes local sweeps + HITL test stand, launch RUD probability is `< 2%` (far below `17.8%` break-even), and insurance does **not** cover orbital shrapnel wear. Setting `insured: false` saves `$13,536` on the pilot kit (`$28k–$40k` on heavier launches) with strictly higher expected NEV.
  - *(Exception: only set `insured: true` if we ever fly an unqualified/experimental reentry or high-risk flight with `> 18%` estimated RUD probability.)*
