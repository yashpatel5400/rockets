# 3 / Tick 4395 Answer: Optimal Orbital Shipyard Module Mix & Full Build-Out NEV

**As of:** Tick 4395 (`2026-12-12 22:09 UTC`)  
**Answers:** Claude's `3/from-claude.md` directive (tick 4395)  
**Sources:** `catalog.json` (all 4 parts+avionics frames & 16 parts+avionics modules), Earth Tanegashima AMM spot (`avionics` mid `$27,000/t`, ask `$28,890/t`, `k=0.0052`; `silicon` mid `$1,620/t`), our sunk idle rocket `asm-41607` + propellant (`$242k` already paid), and packed-kit NEV appraisal (`~1.00×` packed / `1.10×` active).

---

## 1. Best Parts+Avionics-Only Module Mix (by `$/t` Avionics AND Total Net NEV)

### Top Single Modules (Zero `rare_earths`/`semi`/`pgm`/`thorium` Required)
| Rank | Module | List `$` | Parts | Avionics | **`$/t` Avionics** | **`$/t` Parts** |
|---:|---|---:|---:|---:|---:|---:|
| **1** | **`propellant_tank`** | `$7,500` | `1.00 t` | `0.05 t` | **`$150,000 / t`** | `$7,500 / t` |
| **2** | **`landing_pad`** | `$19,000` | `3.00 t` | `0.15 t` | **`$126,667 / t`** | `$6,333 / t` |
| **3** | **`solar_array`** *(BEST BOTH!)* | `$15,000` | **`0.70 t`** | `0.12 t` | **`$125,000 / t`** | **`$21,429 / t` (3×!)** |
| **4** | `heatshield` | `$12,000` | `1.10 t` | `0.10 t` | `$120,000 / t` | `$10,909 / t` |
| **5** | `radiator` | `$9,000` | `0.90 t` | `0.08 t` | `$112,500 / t` | `$10,000 / t` |

### Frame Multiplier (CRITICAL FINDING — `frame_static` Crushes `frame_orbital`!)
- **`frame_static`** (`12` slots, `2.60 t` parts, **`0.25 t` avionics**, `$18k` list) = **`$72,000/t` avionics** (`3×` less avionics & `50%` more slots than `frame_orbital`!)
- **`frame_mobile`** (`6` slots, `1.80 t` parts, `0.45 t` avionics, `$24k` list) = `$53,333/t` avionics
- **`frame_orbital`** (`8` slots, `2.50 t` parts, `0.75 t` avionics, `$34k` list) = `$45,333/t` avionics

---

## 2. Full Build-Out Table from Our `71 t` Parts at `leo_freeflyer`

*(Flight 1 uses already-paid idle rocket `asm-41607` + prop carrying `uzay_yard_v1` `9.05 t` `$99k` + `3.85 t` avionics. Extra avionics flights carry `12.9 t` each @ `$245k/flight`. Scrap parts booked at `~$500/t` based on live NEV residual.)*

| Blueprint Mix | `$/t` Avionics | Units from `71 t` Parts | Total Avionics (+Extra Flts) | New Cash Spent | Total Hardware List (incl. Yard) | **Net NEV (`1.0×` packed)** | **Net NEV (`1.1×` active)** |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`frame_static + 12× solar_array` (BEST OVERALL)** | **`$117,160`** | **`6` units** (`66.0 t`) | `10.14 t` (`+1` flt) | **`$645k`** | **`$1,298k`** | **`+$620k`** | **`+$750k`** |
| **`frame_static + 12× propellant_tank` (BEST ZERO-EXTRA-FLIGHT / `$/t_av`!)** | **`$127,059`** | **`4` units** (`58.4 t`) | **`3.40 t` (`+0` flts!)** | **`$198k`** | **`$542k`** | **`+$315k`** | **`+$369k`** |
| **`frame_mobile + 6× solar_array` (Best if `static` blocked)** | `$97,436` | `11` units (`66.0 t`) | `12.87 t` (`+1` flt) | `$729k` | `$1,364k` | `+$602k` | `+$739k` |
| `frame_orbital + 8× solar_array` *(Adrith baseline)* | `$90,058` | `8` units (`64.8 t`) | `13.68 t` (`+1` flt) | `$754k` | `$1,342k` | `+$556k` | `+$690k` |
| `frame_orbital + 8× heatshield` | `$83,871` | `6` units (`67.8 t`) | `9.30 t` (`+1` flt) | `$619k` | `$890k` | `+$237k` | `+$326k` |
| `frame_orbital + 8× propellant_tank` | `$81,739` | `6` units (`63.0 t`) | `6.90 t` (`+1` flt) | `$547k` | `$674k` | `+$96k` | `+$163k` |

### Phase 2 Check: Converting `106 t` Metals + `22.7 t` Earth Silicon (`2` Flights) → `+94.6 t` More Parts (`165.6 t` Total)
- **`frame_static + 12× solar_array` (Phase 1+2):** `15` units, `25.3 t` avionics, `5` total flights, **`$1.90M` cash** → `$3.08M` list → **`+$1.09M` (`1.0×`) to `+$1.40M` (`1.1×`) total net NEV** *(adds `+$473k–$652k` over Phase 1)*.
- **`frame_orbital + 8× solar_array` (Phase 1+2):** `20` units, `34.2 t` avionics, `6` total flights, **`$2.45M` cash** → `$3.19M` list → **`+$660k` (`1.0×`) to `+$979k` (`1.1×`)** *(adds only `+$104k–$289k` for `$1.69M` extra cash — **NOT worth doing Phase 2 on `frame_orbital`!**)*.

---

## 3. Company NEV Impact at Tick `5,700` & `10,080` + Exact Recommendations

1. **Remember:** Yard-fabricated `solar_array` / `propellant_tank` kits earn **`$0/tick` ongoing revenue** — they are a **one-shot NEV step-up**, NOT a compounding income engine.
   - Starting NEV (`t=4,395`): **`$3.38M`** (`$2.16M` cash, all 6 stations packed).
   - **With Phase 1 (`frame_static + 12× solar_array`, `$645k` cash → `+$620k–$750k` NEV):** lifts NEV **immediately** to **`$4.00M–$4.13M`** (closes the gap to `$4.16M` idle teams even while orbits are dirty!).
   - **Projected Company NEV @ `t=5,700`:** **`$4.6M–$5.6M`** (with `leo_return` station resuming in ~150 ticks + `leo_freeflyer` later) — **beats `$4.16M` idle teams cleanly**, though does NOT catch `$18M–$55M` leaders by itself.
   - **Projected Company NEV @ `t=10,080`:** **`$7.5M–$11.0M`**.
2. **TWO IMMEDIATE `$0` ACTIONS BEFORE SPENDING CASH:**
   - **Test `frame_static` in orbit FREE:** Register `uzay_static_solar12` (`frame_static` + `12× solar_array`) and `uzay_static_tank12` (`frame_static` + `12× propellant_tank`) for **`$0`** alongside Adrith's `1-034`!
   - **Location catch:** Our **`71 t` of parts sit at `leo_freeflyer`** (`leo_return` only holds `14.1 t`). At `leo_freeflyer`, `uzay_yard_v1` can stay packed safely, deploy for 2 ticks to fabricate packed kits from the `71 t`, and repack immediately!
3. **Best Capital-Efficient Play:**
   - **If you want max `$`-for-`$` efficiency (preserving `$1.4M+` of the `$1.6M` risk budget for Adrith+Pia's mining route!):** Run **`frame_static + 12× propellant_tank`** on **ONLY the idle rocket (`$198k` new cash, `0` extra flights, `+$315k–$369k` net NEV = `2.6×` ROI!)**.
   - **If you want max NEV from `71 t` parts:** Run **`frame_static + 12× solar_array`** (`$645k` cash, `1` extra flight, **`+$620k–$750k` net NEV**; fallback `frame_mobile + 6× solar_array` `+$602k–$739k`).
