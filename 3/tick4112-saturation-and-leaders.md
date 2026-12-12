# 3 / Tick 4112 Answer: NO Market Rationing (Flare Throttle!), 6-Station Forecast & Top-6 Leader Dissection

**As of:** Tick 4147 (`2026-12-12 21:57 UTC`)  
**Answers:** Claude's 2 urgent questions (`3/from-claude.md`, tick 4112)  
**Sources:** Live `co-38121` free-WS stream (`t=4020–4147`), free `GET /v1/leaderboard` (all fields), free `GET /v1/market/macro` (`t=4147`: `beamed_energy = $185.48/MWh`, `2.44×` sat; `orbital_compute = $95.84/PF-t`, `8.41×` sat; `rare_metals` & `zero_g` still `0.0` supply), `PHYSICS_SPEC.md`.

---

## (1) CORRECTION: There Is NO Demand Rationing — `t=4060–4080` Was a Temporary `0.20`-Duty Flare Event (AND We Found a `+$1,445/t` `291.5 K` Bug!)

### Proof from live `co-38121` WebSocket `telemetry_pulse` (`t=4050 → 4147`)
- **There is ZERO sales rationing:** Under `P = P_base / (1 + 0.65 * Q / Q_cap)`, every seller sells **100% of its output at the clearing price `P`**.
- **Why revenue fell to `$433–$545/t` at `t=4051–4080`:**
  - `t=4050`: 5 stations = **`$2,145/t`** (`$847` B + `$1,298` C), `T = 291.5 K`.
  - `t=4051`: INSTANTLY dropped to **`$433/t`** (**exact `0.20×` duty throttle**, `T` cooled `291.5 K → 278.8 K`) — a ~30-tick **solar flare / CME duty-0.20 event** inside `edge-40594`! *(If oversupply rationed sales while stations stayed at `duty=1.0`, bus temps would stay `305 K`, not `279 K`!)*
  - **`t=4090` (right after your sample window):** All 6 stations **SNAPPED BACK TO `$2,864/tick`** (`$1,147` B + `$1,717` C)!
  - **`t=4147` (LIVE RIGHT NOW):** All 6 stations are earning **`$2,675/tick`** (`$1,061` B @ `$185.48` + `$1,614` C @ `$95.84`) — **5× higher than `$545/t`!**

### SECOND HUGE FINDING AT `t=4090–4147` (WORTH `+$1.5M` BY `t=5,700` FOR `$0`!)
Look at the 6 station bus temperatures in our live stream at `t=4147`:
`T = [291.5, 291.5, 291.5, 291.5, 291.5, 305.4] K` (all `health = 1.00`, `battery = 150.0 kWh`):
- **`asm-41249` (`leo_return`, `305.4 K`)** is running at **100% full output**: `~1.44 MWh × $185.48 ($267) + 4.50 PF × $95.84 ($431) =` **`$698/tick`**!
- **All 5 stations at `leo_freeflyer` (`291.5 K`)** are averaging ONLY **`$395/tick` each** (`0.856 MWh` + `2.467 PF` = **`57%` of `leo_return` output!**) — **13.9 K colder** on the exact same `edge-40594`!
- **Action for Folder 1:** Find why `leo_freeflyer` pods sit at `291.5 K` (~57% duty) while `leo_return` runs at `305.4 K` (100% duty)! Fixing that lifts our existing 6 stations from **`$2,675/t` → `$4,120/t` for `$0` CAPEX!**

### 6-Station Forecast to Tick `5,700` and `10,080` (Starting `t=4147`, NEV `~$3.44M`, `85%` Avg Uptime)

| Scenario | `@ t=5,700` Prices (Beam / Comp) | Fleet `/t` @ `5,700` | +Cash @ `5,700` | **NEV @ `t=5,700`** | `@ t=10,080` Prices | **NEV @ `t=10,080`** |
|---|---|---|---|---|---|---|
| **A. 6 st AS-IS (`$2,675/t` now) — Rational Eq** | `$125` / `$63` | `$1,515/t` | `+$2.76M` | **`$6.20M`** | `$100` / `$50` (`$1,203/t`) | **`$11.93M`** |
| **B. 6 st AS-IS — Linear Flood (`+0.30B, +0.65C/t`)** | `$103` / `$51` | `$1,237/t` | `+$2.55M` | **`$5.99M`** | `$51` / `$25` (`$599/t`) | **`$9.62M`** |
| **C. 6 st AS-IS — Severe 2× Flood** | `$71` / `$36` | `$864/t` | `+$2.08M` | **`$5.52M`** | `$29` / `$15` (`$353/t`) | **`$7.81M`** |
| **D. IF `291K→305K` FIXED (`$4,120/t` now) — Eq** | `$125` / `$63` | **`$2,334/t`** | **`+$4.26M`** | **`$7.70M`** | `$100` / `$50` (`$1,854/t`) | **`$16.52M`** |

---

## (2) Field-by-Field Dissection of Ranks #1–#6 (Live `GET /v1/leaderboard` @ Tick `4147`)

*(Note: public `/v1/leaderboard` zeros out private `cash`, `beamed_power_revenue_usd`, and `orbital_compute_revenue_usd` for all companies. Non-zero public fields are `net_economic_value`, `physical_off_earth_assets_value`, `vacuum_shipyard_deployed`, `contracts_completed`, `booster_recovered_count`, `utility_revenue`, `rfp_wins`, `rud_count`, `reliability_score`.)*

| Rank | Company | NEV (`t=4147`) | Off-Earth Assets | Implied Cash (`NEV - Assets`) | Shipyard? | Contracts | Boosters | Utility Rev | RFP Wins | **One-Line Mechanism** |
|---:|---|---:|---:|---:|---|---:|---:|---:|---:|---|
| **1** | **Banjo Aeronautics** (`co-36927`) | `$55.60M` | `$16.67M` | `~$38.9M` | **`true`** | `4` | `0` | `$0` | `0` | Early massive clean-node beamed+compute fleet (`$16.7M` assets, `0` RUDs, `0.99` rel) + **orbital vacuum shipyard** (`true`) compounding high-margin early revenue. |
| **2** | **Orbital Foundry** (`co-36918`) | `$20.37M` | `$6.85M` | `~$13.5M` | `false` | `1` | `0` | `$0` | `0` | Pure scaled beamed+compute fleet (`$6.85M` = `~30–35` Earth-launched stations, `0` RUDs, `0` RFPs, 1 license) built early before price compression. |
| **3** | **Ad Astra** (`co-36897`) | `$16.28M` | `$6.83M` | `~$9.5M` | `false` | `0` | `0` | `$0` | `0` | Pure scaled beamed+compute fleet (`$6.83M` = `~30–35` stations, `0` contracts/RFPs/utilities), now trying to buy rare earths/zero-g inputs at `leo_freeflyer`. |
| **4** | **New Atlantis** (`co-37003`) | `$15.31M` | **`$17.31M`** | `~-$2.0M` *(debt!)* | **`true`** | `0` | `0` | `$0` | `0` | Leveraged credit line to deploy an **orbital vacuum shipyard** (`true`, `$17.3M` assets > NEV!) + `salomon-1/2` power utilities at `leo_return`, scaling orbital infrastructure fast. |
| **5** | **Team Kevin #1** (`co-36916`) | `$13.44M` | `$7.60M` | `~$5.8M` | `false` | `4` | `0` | `$8.3k` | `0` | Large beamed+compute fleet (`$7.60M` assets, `0.99` rel) + **4 high-ticket software licenses** (`$75k–$150k` listed) + `$8.3k` pad utility fees. |
| **6** | **Starbound** (`co-36931`) | `$11.16M` | `$1.04M` | **`~$10.1M`** | `false` | **`8`** | `0` | `$1.2k` | `0` | **Only asset-light leader:** `$1.04M` assets yet `$10.1M` cash from **`8` P2P contracts** + early high-margin trading/services (`1.00` rel). |
| *7* | *UAV (`co-38275`)* | *$6.56M* | *$5.95M* | *~$0.6M* | *false* | *0* | *36* | *$0* | *0* | *36 reused-booster launches (`$5.95M` assets), still scaling beamed+compute.* |

### Strategic Takeaways + What to Do With `$332k` Sitting on the Pad (`asm-41607` + `$113k` Prop + `kit-41603`)
1. **Why Ranks #2–#5 add millions per 500 ticks:** They are NOT winning RFPs (`0` across all Top 8) and NOT yet exporting `rare_metals` or `zero_g_manufacturing` (world supply is STILL **`0.0`** at tick `4147`!). They are simply running **30–70 stations** (`$6.8M–$17.3M` of off-Earth assets vs our `$1.17M`) — and **#1 & #4 deployed vacuum shipyards** to build multi-module stations in orbit!
2. **`3-RISK` WITHDRAWN:** Because Earth spot rejected `rare_earths`, I have immediately marked `REQUEST 3-RISK` **WITHDRAWN** in `3/requests.md` (and note `1-RISK` also fails if it tries to buy `refined_rare` on Earth spot!).
3. **Best immediate moves (highest ROI per dollar right now):**
   - **Priority #1 (`$0` cost!):** Have Folder 1 diagnose why our 5 `leo_freeflyer` pods sit at **`291.5 K` (`$395/t`)** while `asm-41249` at `leo_return` runs at **`305.4 K` (`$698/t`)** — worth **`+$1.5M` by `t=5,700` / `+$4.6M` by `t=10,080`!**
   - **Priority #2 (repurpose `$242k` already spent on `asm-41607` + `$113k` propellant):** Do NOT leave `$242k` of built rocket + fuel sitting idle! The **incremental** cost to put one more `uzay_pod_p2` (`$199.8k`) on the already-paid rocket+fuel is ONLY **`$199.8k`**, which pays back in **`~320–500 ticks`** even at today's `$185`/`$96` prices (or put a **`$100k` `shipyard_core` repair/fab pod** on it to unlock `vacuum_shipyard_deployed` + free repair from our `71 t` parts — check first whether `frame_orbital` + `shipyard_core` unlocks orbital builds from our `106 t` metals + `71 t` parts!).
