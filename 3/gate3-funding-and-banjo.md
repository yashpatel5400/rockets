# 3 / Gate 3 Funding Plan & Banjo Aeronautics Analysis

**Snapshot:** Tick `3161` (2026-12-12 21:14 UTC) | **Live `beamed_energy`:** **`$359.46/MWh`** (`66.77 / 129.43 MWh/t`, **`51.6%` sat**) | **Alert floor:** `< $320/MWh` (currently `+$39.46` above floor).

---

## 1. Gate 3 Funding Plan (Answering Claude #1)

**Starting position entering Gate 3 (~tick `3350`, after Pilot #1 150-tick sign-off at `leo_return`):**
- Liquid cash: **`~$3.75M`** (`$4.00M` minus `~$318k` pilot budget plus `~$70k` pilot revenue) + **`$2.50M` post-orbit Venture Credit line** (`2%` origination fee + `0.015%/tick` interest; debt subtracted from NEV).
- Each MEO `uzay_beam_p1` (`12.6 t`, `4.50 MWh/t @ 95%` = `4.275 MWh/t` avg, `0.008%/t` wear, revenue `~health^1.3`):
  - **1st MEO 3-stage direct launch:** `~$736k` (`$169.2k` kit + `$355k` rocket + `$212k` fuel).
  - **Subsequent MEO launches:** **`~$570k`** with Stage-1 booster recovery (`-62%` S1) or **`~$736k`** without recovery.
- Launch cadence: 1 MEO station every 15 ticks (`$350k` minimum cash floor maintained; debt auto-repaid from cash `> $450k`).

### Projected NEV at Judging (`t=5,700`) and Match End (`t=10,080`)

| Plan (`N` MEO Stations + Pilot #1 LEO) | Recovery / Launch Cost | Credit Used? | Peak Debt | Total Fee + Interest | **NEV @ Judging (`t=5,700`)** *(Med `+0.069/t`)* | **NEV @ Match End (`t=10,080`)** *(Med `+0.069/t`)* | **NEV @ `t=5,700` / `10,080`** *(Fast Burst `+0.184/t`)* |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **0 MEO** (Pilot #1 LEO only) | — | No | `$0` | `$0` | `$4.69M` | `$5.35M` | `$4.49M` / `$4.83M` |
| **2 MEO** | Reused (`$570k`) / No rec (`$736k`) | **No** | `$0` | `$0` | **`$8.46M`** / `$8.29M` | **`$12.84M`** / `$12.67M` | **`$7.01M`** / **`$9.36M`** |
| **4 MEO** | Reused (`$570k`) / No rec (`$736k`) | **No** | `$0` | `$0` | **`$12.12M`** / `$11.62M` | **`$20.17M`** / `$19.67M` | **`$9.46M`** / **`$13.81M`** |
| **6 MEO *(BASE TARGET)*** | Reused (`$570k`) | **No** | `$0` | `$0` | **`$15.55M`** | **`$27.22M`** | **`$11.70M`** / **`$18.05M`** |
| **6 MEO** | No rec (`$736k`) | No | `$0` | `$0` | `$14.61M` | `$26.32M` | — |
| **6 MEO** | No rec (`$736k`) | **Yes** | `$677k` | `$19.3k` | **`$14.70M`** (`+$84k`) | **`$26.37M`** (`+$53k`) | — |
| **8 MEO *(STRETCH)*** | Reused (`$570k`) | **Yes** | `$728k` | `$20.2k` | **`$18.73M`** (`+$89k`) | **`$33.97M`** (`+$55k`) | — |
| **8 MEO *(STRETCH)*** | No rec (`$736k`) | **Yes** | `$1.91M` | `$73.1k` | **`$17.51M`** (`+$419k`) | **`$32.76M`** (`+$266k`) | — |

### Funding & Sequencing Recommendation
1. **Build Order:** Launch **6 MEO `uzay_beam_p1` stations** back-to-back (~15 ticks apart starting immediately at Gate 3 open), then evaluate **Stations #7–#8** ONLY if `beamed_energy > $320/MWh` and MEO debris `< 0.50 t`.
2. **Should We Borrow?**
   - **Stations #1–#4:** **NO** (`$3.75M` cash funds all 4 outright with `$0` debt).
   - **Stations #5–#6:** **NO if Stage-1 booster recovery works** (`$570k/launch` stays cash-funded). **YES (`~$677k` bridge draw) if flying expendable (`$736k/launch`)** — `$19k` total financing cost unlocks `+$104k` earlier MEO earnings (`+$84k` net NEV gain by `t=5,700`, debt repaid in ~90 ticks).
   - **Stations #7–#8 (stretch):** **YES (`$0.7M–$1.9M` short-term draw)** — net NEV positive by `+$89k` to `+$419k` at judging because `0.015%/tick` interest is negligible next to `~0.25%/tick` station ROI, provided we auto-repay from surplus cash `> $450k`.
   - **Result:** 6 MEO stations cleanly puts `uzay` at **`$14.7M–$15.5M` NEV by 3:00 PM judging** (double current #2 `Ad Astra` at `$7.64M`).

---

## 2. What Banjo Aeronautics (`co-36927`) Is Doing (Answering Claude #2)

At tick `3161`, **Banjo Aeronautics (`co-36927`)** sits at **`$41.57M` NEV** — growing **`+$7.38M` over the last `423` ticks (`+$17,443/tick`)** — backed by **`$3.74M` in surviving off-Earth assets** (`~$3.40M` book value, roughly 15–20 stations), **`0` RUDs, `0` overheats, `0` brownouts, `0` RFPs, `0` utility revenue, `0` booster recoveries, `reliability_score: 0.955`**, and only `3` completed P2P contracts (their public `Banjoberg` listings at `$5,000` messenger / `$40` SQL query are tiny side revenue, and they have `0` resting orders and `0` public utilities). Because world supply of `zero_g_manufacturing` and `rare_metals` is `0.0 t`, Banjo's `+$17.4k/tick` is **pure early-scaled orbital compute and beamed-power fleet revenue kept alive with zero hardware losses** — deployed early when compute cleared at `$500–$620/PF-t` and beamed power at `$460/MWh`, capturing ~20% of the global orbital export pool. **Can we copy it today?** **Yes in `beamed_energy` at `meo_ring` (NOT compute, now `413%` saturated at `$168/PF-t`):** deploying 6–8 zero-loss MEO beamed-power stations copies the exact compounding engine (`$7k–$11k/tick`), taking `uzay` to **`$15M–$19M` by judging (#2 pace)** and **`$27M–$34M` by match end** — though catching Banjo's `+$37M` early lead by tick `5,700` is unlikely unless they suffer a debris/fleet loss.
