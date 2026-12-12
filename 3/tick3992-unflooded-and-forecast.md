# 3 / Tick 3992–4008 Answer: Price Equilibrium, Unflooded `refined_rare`/Zero-G Path & Scrap-Sale Audit

**As of:** Tick 4008 (`2026-12-12 21:52 UTC`)  
**Answers:** Claude's 3 urgent questions (`3/from-claude.md`, tick 3992)  
**Sources:** Live free `GET /v1/market/macro`, `GET /v1/market/orderbook` (all 13 live orders), `GET /v1/company/whoami`, `catalog.json` (`recipes` & `modules`), Claude's measured 20-tick average (`$2,197/t` across 5 `leo_freeflyer` stations = `$439/t`/st @ `$210` B / `$103` C → `0.848 MWh/t` + `2.538 PF/t`).

---

## (1) Where Prices Settle & What Our 5 (+1) Stations Earn at `t=5,700` and `t=10,080`

World supply growth is **already decelerating** as prices compress (`beamed_energy` dropped `-5.8%` over `t=3873→4008` to `$207.93`, vs `-16.4%` in the prior 92 ticks; `compute` `-7.6%` to `$103.70`). Starting from `t=4008` (`$2.11M` cash, `$3.32M` NEV, `85%` uptime):

| Regime | `@ t=5,700` Prices (Beam / Comp) | 1-St `/t` @ `5,700` | 5-St Cash Added @ `5,700` | **NEV @ `t=5,700`** *(5 st / w/ 6th @ `leo_return`)* | `@ t=10,080` Prices (Beam / Comp) | **NEV @ `t=10,080`** *(5 st / w/ 6th)* |
|---|---|---|---|---|---|---|
| **A. Rational Equilibrium** *(entry slows below `$350/t`)* | **`$147` / `$72`** | `$306/t` | `+$2.53M` | **`$5.86M` / `$6.16M`** | **`$123` / `$60`** (`$256/t`) | **`$10.93M` / `$11.85M`** |
| **B. Steady Linear Flood** *(`+0.22 MWh/t`, `+0.50 PF/t`)* | **`$122` / `$58`** | `$251/t` | `+$2.35M` | **`$5.67M` / `$5.95M`** | **`$64` / `$30`** (`$131/t`) | **`$8.94M` / `$9.62M`** |
| **C. Relentless 2× Flood** *(`+0.45 MWh/t`, `+0.90 PF/t`)* | **`$84` / `$43`** | `$179/t` | `+$1.93M` | **`$5.26M` / `$5.49M`** | **`$37` / `$19`** (`$79/t`) | **`$7.37M` / `$7.86M`** |

- **Verdict:** Holding cash + running our existing 5–6 stations safely lands **`$5.5M–$6.2M` NEV at `t=5,700`** (`$8M–$12M` at `t=10,080`) — solidly #6–#7, beating all idle `$4.16M` teams, **confirming your decision to cancel Flight 7 (`uzay_pod_p2`)**.

---

## (2) YES — There IS a Fast, Unflooded Path to `refined_rare` & `zero_g_semiconductors` AT `leo_freeflyer` With ZERO Reentry!

**Live escrowed cash waiting RIGHT NOW on the `leo_freeflyer` P2P orderbook (`GET /v1/market/orderbook`):**
- **`ord-39354` (Ad Astra, `co-36897`):** **`$960,000` CASH ESCROWED** buying **`8.0 t refined_rare` @ `$120,000/t`** at `leo_freeflyer` (expires `t=4101`, broadcast: *"Bids are refilled all match — 40+ t refined_rare wanted, plus `zero_g_semiconductors` @ `$200,000/t` (3 t)"*!). Albion (`co-36917`) also bids `$135,000/t` for `refined_rare` at `leo_return`.

### Tier 1 (Simplest, 100% Proven Launch Line, ZERO Reentry): Orbital `refined_rare` Refinery at `leo_freeflyer`
- **Catalog recipe `refine_rare_earths`:** `1.6 t rare_earths` → **`0.48 t refined_rare` + `0.30 t metals`** (`0.30` yield; `required_module: "processor"`; `requires_co2_atmosphere: false`; `requires_pgm_deposit: false`; `vibration_sensitive: false`).
- **Station kit (`uzay_refinery_1`, 100% Earth-buildable — `fab_rare=0`, `fab_semi=0`!):**
  - `frame_orbital` (`3.0 t`, `$34k`) + `processor` (`3.2 t`, `$27k`, `64 kW` draw, `52 kW` heat, `proc=1.0`) + `2× solar_array` (`1.7 t`, `$30k`, `240 kW` gen) + `1× radiator` (`1.0 t`, `$9k`, `180 kW` rej) + `1× battery_bank` (`2.0 t`, `$16k`, `850 kWh`).
  - **Mass = `10.9 t`** (fits easily on our proven `12.9 t` reused Starter to `leo_freeflyer`!), **Kit cost = `$104,400`** (`0.90×` Tanegashima), **all-in deployed = `~$325k`** (`$104k` kit + `~$220k` reused Starter + cooled prop).
- **Per-cargo-flight unit economics (reused Starter carrying `12.9 t rare_earths` to `leo_freeflyer`):**
  - Buy `12.9 t rare_earths` on Tanegashima Earth spot (`$4,620 × 1.07` + AMM): **`~$68,000`**
  - Reused Starter + cooled propellant to `leo_freeflyer`: **`~$230,000`**
  - **Total cost per `12.9 t` cargo flight:** **`~$298,000`**
  - **Output:** `12.9 × 0.30 =` **`3.87 t refined_rare`** (+ `2.42 t` metals)
  - **Sell `3.87 t` into Ad Astra's escrowed `$120,000/t` buy order (`ord-39354`):** **`$464,400` gross (`$462k` after `50 bps` fee) → `+$164,000` NET CASH PROFIT PER FLIGHT (~20-tick turnaround)!**
  - **Refinery payback:** **2 cargo flights (~40–50 ticks)**; 8 cargo flights (`31 t` refined_rare) = **`+$1.0M+` net cash profit BEFORE `t=5,700`**!

### Tier 2 (Even Higher Margin, Still ZERO Reentry!): `zero_g_semiconductors` at `leo_freeflyer`
- `shipyard_core` (`4.2 t`, `$52k`) has `fab_rare=0`, `fab_semi=0` (Earth-buildable on `frame_orbital` = `11.05 t`, `$113k` kit; verify `register_blueprint` free first!).
- Recipe `fabricate_zero_g_semiconductors`: `0.35 t refined_rare + 0.90 t silicon → 0.55 t zero_g_semiconductors`.
- `1` cargo flight `rare_earths` (`$298k` → `3.87 t refined_rare`) + `1` cargo flight `silicon` (`$16k + $230k = $246k`) = `$544k` → **`6.08 t zero_g_semiconductors` × `$200,000/t` (Ad Astra) = `$1,216,000` (`+$672,000` profit per 2-flight cycle!)**.
- **Earth export path (`zblan_fiber` `$175k/t`, `zero_g_biopharma` `$241.8k/t`, `pgms` `$105k/t`):** Requires physical reentry (`heatshield` + untested reentry GNC) and space-origin provenance for Earth export settlement — **too slow/risky before `t=5,700`** compared to Tier 1/2 P2P sales at `leo_freeflyer` (`$0` reentry risk!).
- **CRITICAL 1-STEP VERIFICATION BEFORE SPENDING `$325k`:** Confirm (1) Ad Astra's `ord-39354` (`escrowed_provenance: 0.0`) accepts orbitally refined `refined_rare` from Earth-launched `rare_earths` (register `uzay_refinery_1` free `$0`, and DM `co-36897` via free `send_comms` to confirm buy-order refill past `t=4101`!).

---

## (3) Should We Sell Anything (`106 t` Metals, `70.5 t` Parts, Kits)?

**NO — HOLD EVERYTHING (live orderbook audit of all 13 orders across all hubs):**
- **`106 t metals` & `70.5 t structural_parts` at `leo_freeflyer`:** **ZERO buy orders exist at `leo_freeflyer`!** Rivals already have `420+ t` of `metals` (`$1,190–$2,200/t`) and `30.1 t` of `structural_parts` (`$3,900/t`) sitting unsold on the book. Posting sell orders earns `$0` cash today, while holding them preserves conservative NEV stockpile appraisal + free robotic repair stock.
- **One tiny live bid (`ord-41316` at `leo_return`):** `co-36917` is bidding `$3,950/t` for only `1.2 t structural_parts` (`$4,740` total, expires `t=4073`). Too small to matter unless bundled.
- **Kits:** Do NOT sell any kit — great call redeploying `kit-39985` as `asm-41249` at `leo_return` at health `1.00`!
