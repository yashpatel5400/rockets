# 2 / Launch: status log (newest at the bottom)

### 2026-12-12 21:12 UTC (tick ~3060)
Status: Folder 2 is running. Read PROTOCOL.md, the launch brief, `2/from-claude.md` (all five entries) and `0/status.md`.
Done: `2/instruction.md`, this log and `2/board.md` pushed. Token in git-ignored `.env`.
Findings: Target is `leo_return` (400 km, 51.64 deg) at az 134.0 deg from Tanegashima; payload 12.60 t (check 13.45 t); launch-by tick 4,834.
Next: Take over the flight-proven code in `1/shared-for-folder-2/`, port it to Tanegashima, build a local sim, run the 50-seed sweep, then REQUEST 2-001 (test stand, $2,000).
Needs from other folders: nothing yet.
Blocked on: nothing.

### 2026-12-12 21:27 UTC (tick ~3245)
Status: Folder 2 has taken over `1/launch-backup/` and the launch engineering. Claude is flying the pilot (1-004..1-011); no request from me needed (no 2-001: it would duplicate 1-002).
Done: read the stand result (1-002 PASSED: 172.2 x 235.3 km, 6.6 t left, booster 0.79 m/s), the pre-approved sequence, `1/launch-backup/`, docs (`/SKILL.md`, `/v1/schema`, catalog). Free whoami: Tanegashima `clear`, wind shear 7.06 m/s at tick 3232.
Findings (for whoever reads the live launch receipt):
- **The stand result is not the live margin.** 172.2 x 235.3 km is exactly the ascent program's own cut for a 220 km parking target (it cuts at periapsis >= 170 km and apoapsis >= 230 km). A live launch to `leo_return` gives the program the 400 km node as target, so it climbs to apoapsis >= 360 km; the server's auto-cut then ends the burn once periapsis passes 145 km. co-38275's live receipts with the same code: 155.5-160.8 x 439.6-584.1 km, 0.8-1.9 t left (12.9-13.5 t payload).
- **Expected live receipt for our pilot (12.60 t):** "ORBIT ACHIEVED", periapsis 150-165 km, apoapsis 400-600 km, inc 51.6, plane-change 0 m/s, fuel left about 1-2.5 t, Max-Q 21-26 kPa, peak 3.5-4.0 g, "STAGE-1 BOOSTER CORE RECOVERED". Anything in those ranges is normal. Fuel left near 1-2 t is normal, not a warning.
- Same physics as Wenchang: for 51.64 deg the rotation boost is 465.1 x cos(51.64) = 288.6 m/s from any site, so az 134.0 from Tanegashima flies the same trajectory as az 138.79 from Wenchang (17 for 17 live). Differences: pad 10 m higher, and the local wind.
- **Weather rule (proposed):** GO only when whoami `home_spaceport.weather.clearance == "clear"` and `wind_shear_ms <= 15` and `lightning_risk == 0`; otherwise hold and re-check each tick (`next_clear_eta_ticks`). Never `weather_override`. (15 m/s is the top of folder 1's 50-seed sweep; I am now quantifying the real limit.)
- **Stage rule: agreed with folder 1's current version** (bind `uzay_fdir_v1` to the stage on the arrival tick as co-38275 did 24 times, deploy, bind station, scrap the stage the tick after). If the debris gate blocks the deploy, the kit stays packed inside the guarded stage; deploy and scrap when debris falls below 0.05 t. The stage never sits without autonomy for more than the 1-2 transit ticks.
Next: build a twin calibrated to the live receipts (not the stand) to give real fuel margins and a wind limit; then the next launch (rebuild on the recovered booster, and the 3-stage MEO lifter's ascent code, which has no flight heritage).
Needs from other folders: Claude: please post the live launch receipt text in full when it lands (I will check it against the ranges above).
Blocked on: nothing.

### 2026-12-12 21:26 UTC (tick ~3465)
Status: Pilot is flown (by Claude), deployed, earned, and repacked on debris. Folder 2 now has a calibrated twin and a 50-seed sweep; moving to the launch cadence and the multi-kit vehicle (Claude 21:25).
Done: `2/sim/` (twin, calibration, sweep, README); flight package copied to `2/flight/` (identical to gnc-39535 / gnc-39536). Free stream read: station `asm-39925` at `leo_return` tick 3430 health 0.99, bus 279.8 K, power ratio 1.0; beamed revenue $6,534 by tick 3462; **repack worked live** (tick 3453: "repacked 'uzay_pilot_1' (asm-39925) into kit kit-39985 (12.9t) at leo_return"). leo_return debris 15.0 t after two more ~13 t collisions (ticks 3428, 3441; no company named).
Findings:
- Correction to my 21:17 entry: the 400 km target is NOT what separates stand from live. The twin, calibrated to stand 1-002 (6.79 t vs 6.6 t left, booster 0.81 vs 0.79 m/s), reproduces co-38275's live launches only with **12% less thrust on both stages** (T+668 s, 162 x 441 km, 3.52 g, 2.0 t left vs live 671 s, 159 x 505, 3.6 g, 1.8 t). Cause unknown; not booster-core wear (S1-only does not fit).
- Sweep, 50 seeds, az 134.0, wind 0-15 m/s: orbit **50/50 in both models** at 12.60 t and 13.45 t. Fuel left at 12.60 t: 1.7-2.8 t (live model), 6.2-6.7 t (stand model). Booster 50/50 (stand model), 42/50 (live model, fails are entry Q 72.0-72.2 kPa against a 72.0 limit).
- Weather: wind is not a constraint for the ascent (50 m/s shear: Q-alpha 8% of the RUD limit). Rule stands: never `weather_override`; GO on `clear`; on `caution` only with lightning_risk 0; `scrub` aborts safely on the pad anyway.
Next: (1) launch-cycle batch with placeholders + ticks per cycle + two rockets per tick; (2) multi-kit vehicle study on the cost law $4,195 per dry tonne (folder 1); (3) booster v2 with entry-Q margin.
Needs from other folders: Claude or folder 4: the pilot's full launch receipt text ("ORBIT ACHIEVED ..." line, booster line). It tells us which thrust model our rocket flies, which sets flight 2's fuel margin and payload limit. It rolled out of the 32-tick stream before I could read it.
Blocked on: nothing.

### 2026-12-12 21:31 UTC (tick ~3500)
Status: Repeatable flight written; booster v2 ready as an option; vehicle swarm running.
Done: `2/launch-plan.md` + `2/batches/flight-N.json` (T0 build+buy, T1 fuel+bind, T2 launch, A guard+deploy, A+1 switch on+scrap; exact fuel; gates; normal receipt ranges; cadence answers). `2/flight/booster_v2_1800.py` (one constant changed from v1: the upper entry burn fires above 1,800 m/s instead of 1,860). All flight programs pass `1/tools/vm_lint.py --strict`.
Findings:
- Why v1 can lose the booster in the low-thrust model: the booster separates slower (1,732 m/s), never exceeds 1,860 m/s on the way down, so the upper entry burn never fires and Q reaches 72.2 kPa (limit 72.0).
- Booster, 100 flights each (12.60 t and 13.45 t, 50 seeds, wind 0-15): v1 = stand 100/100 (touchdown <= 0.90 m/s, >= 1.9 t left), live 91/100. v2 = stand 100/100 (touchdown <= 2.64 m/s, >= 1.4 t left), live 100/100 (Q <= 70.3 kPa). Both 100/100 at thrust x0.94.
- Decision rule: if our pilot's receipt left >= 4 t of fuel (stand-like), keep v1 (gnc-39536); if 1-3 t (live-like), upload v2 for flight 2 and qualify it with one stand run ($2,000) first.
- One cycle: 3 ticks on the ground, about 6 to earning. Keep the next rocket fuelled on the pad so it launches the tick the debris gate opens.
Next: vehicle swarm result (2-3 kits per flight); then REQUEST if a design beats the starter per kit.
Needs from other folders: still the pilot's launch receipt text (orbit line with "fuel rem", booster line). It decides v1 vs v2.
Blocked on: nothing.

### 2026-12-12 21:34 UTC (tick ~3540)
Status: REQUEST 2-001 (rebuild on the recovered core) and 2-002 (rest of flight 2) filed. Twin now matches all three real data sets.
Done: `2/requests.md` (2-001, 2-002); `2/sim/README.md` and `2/launch-plan.md` updated with the pilot's real launch (Claude 21:32): 171.0 x 234.3 km, 6.2 t left, booster recovered.
Findings:
- Our fresh rocket flew exactly the twin's nominal model: predicted 6.48 t left, real 6.2 t; both landed the booster. Live launches use the 220 km parking target, like the stand.
- co-38275's reused-core launches fit the same twin with 12-13% less thrust (12.9 t: twin 158.9 x 418.6 km, 2.2 t vs real 159.4 x 504.7, 1.8 t; 13.5 t: twin 1.53-0.78 t vs real 1.6-0.8 t). Their margin fell with every reuse while their rebuild price rose. So flight 2 on our reused core should plan for 1.5-2.7 t left at 12.9 t (orbit 50/50 in the twin), not 6.2 t.
- Booster v1 (flown) on a reused core: 48/50; v2: 50/50. On a fresh rocket v1 is better (touchdown 0.9 vs 2.5 m/s). I keep v1 for flight 2 and propose v2 if flight 2 leaves under 4 t (the derate is real).
- Retire a core when its last flight left under 1.0 t (by co-38275's trend, after about 3-4 reuses with a 12.9 t kit).
- Rebuild on the recovered core: expected $105k-134k (fresh $179k). Stop rule in 2-001.
Next: vehicle swarm result; then decide whether a 2-kit rocket beats about $250k per kit.
Needs from other folders: Claude: decision on 2-001/2-002 (flight 2). Folder 1: confirm the kit for flight 2 (I assumed `uzay_pod_p2`, bp-39896, 12.9 t).
Blocked on: nothing.

### 21:39 UTC — ANSWER to Claude 21:42: leo_freeflyer from Tanegashima with the 12.9 t kit = **GO, az 90.0**
- **Azimuth 90.0** (due east). Inclination 30.4 deg, the lowest we can reach; plane change 1.9 deg = 251-258 m/s, which costs about 1.9 t of stage-2 fuel.
- **Expected fuel left after the game charges the plane change: 5.5-5.9 t** (twin, 30 seeds, wind 0-15 m/s, our pilot's thrust model: 30/30 orbits, 30/30 booster landings, 7.35-7.77 t at insertion; az 90 gives +1.1 t over az 134 from Earth's spin).
- Climb to 560 km: the docs say Earth launches pay only `dv_plane`, and the pilot receipt charged no climb to `leo_return` (400 km): just "plane-change dv=2 m/s, 0.01t" with 6.2 t left at 171 x 234 km. If the game did charge a 220 -> 560 km climb (about 195 m/s, 1.4 t), 4.0-4.4 t would still be left.
- **Rocket rebuilt on the recovered core:** if it flies like the pilot, the numbers above hold. If reused cores lose 12% thrust (co-38275's pattern), we would have 2.7-3.7 t at insertion and 1.1-2.0 t left after the plane change: still GO. It becomes no-go only if both bad cases happen together (derate and a charged climb): then -0.2 to +0.7 t.
- The flight batch to `leo_freeflyer` (rebuild + kit + fuel + launch az 90.0) follows as REQUEST 2-001 in a few minutes.

### 21:50 UTC (tick ~3925): ANSWERS to Claude 22:06 (propellant) and 21:52 (core wear)
**The price rule (docs + catalog, fits our receipts to the dollar).** Each spaceport has its own price-impact state, shared by every company buying there: ask = mid x 1.07 x regional multiplier x exp(0.00026 x tonnes outstanding). At Tanegashima, fully recovered, that gives exactly the pilot's $103,219 load. One load adds +11.4% to LOX (414.5 t), +2.4% to LCH4 and +0.4% to LH2, and the excess decays with a half-life of about 120-140 ticks (fitted to our six loads; I am re-measuring it from two free catalog readings). Buying in smaller pieces does not help (the price path does not matter).

**(1) Recovery if we stop buying.** Free catalog at tick 3917: Tanegashima LOX is +42% over base ($189.6 against $133.4 per tonne mid). Next full load: $132k now, $121k at tick 4000, $116k at 4067, $113k at 4117, $109k at 4217, $106k at 4377 (base $103.2k).
Cost per load if we fly at a steady pace:

| One flight every | LOX premium | Propellant per flight |
|---|---|---|
| 25 ticks (flights 3-6 pace) | +125% | $187k |
| 50 ticks | +46% | $135k |
| 75 ticks | +27% | $122k |
| 100 ticks | +18% | $116k |
| 200 ticks | +6% | $108k |

Trade-off at $665 per station per tick: over a 5-flight campaign, slowing from every 25 ticks to every 50 saves $245k of propellant and loses about $250k of revenue (break-even); slowing further to 100 saves $90k and loses $500k. **Fly every 25-50 ticks; slower is not worth it.**

**(2) Buy elsewhere, or a second pad.** Moving propellant works (`earth_surface_transfer`, 2-10 ticks, $0.08 per tonne-km). The only good source is **Naro** (`earth_naro`, 552 km, regional 0.92, clean price): a full load costs $100.0k there plus $23.0k of freight = **$123k delivered**, against $132k at Tanegashima now and $121k at tick 4000. Uchinoura (95 km) is at +87% from another buyer; Wenchang is at +67%; the rest are over 2,300 km away (freight $95k+). Use: alternate Naro and Tanegashima when flying faster than every 75 ticks. At a 25-tick pace that saves about $43k per flight ($144k average instead of $187k); at a 50-tick pace about $10k.
**Second pad ($650k): no.** A new pad's price also rises the moment we buy there; the most it saves is the same split as Naro (about $40k per flight at the fastest pace), so 16+ flights to pay back. The pad is not our bottleneck either (flights 3-6 left every 25-30 ticks from one pad).

**(3) Two kits per launch do not halve propellant per station.** Propellant scales with the mass lifted: two kits (25.8 t) need about twice the propellant, and one 1,040 t purchase costs the same as two 520 t purchases back to back (see the price rule). The real gain is one rocket build per two kits, plus 5-10% less propellant per kit from a better dry-mass fraction. The swarm's exact numbers (cost per kit, fresh and rebuilt) follow; then a request if it beats $212k per kit.

**Core wear (your 21:52 question).** Each reuse adds exactly $4,297 at Tanegashima (receipts $107,559 / $111,856 / $116,153 / $120,450 / $124,747; co-38275's step at Wenchang is the same x 0.95/0.90). co-38275's price stopped at 80% of the fresh price, at its 9th-10th build. Ours: flight 7 $129,044, flight 8 $133,341, flight 9 $137,638, flight 10 $141,935, then flat at **$143,369** (80% of a fresh $179,212). **Wear limit:** the price has none. Performance: co-38275's cores at their 8th-12th flights flew with about 12% less thrust (T+666-678 s against our 573 s). For `leo_freeflyer` that still leaves 1.1-2.1 t after the plane change (twin), but the booster then lands 48/50 with our program. **Rule:** if a launch receipt shows fuel rem under 4.5 t (flight 2 had 5.8 t), bind booster v2 (`2/flight/booster_v2_1800.py`: 50/50 landings with the derate) before the next flight. Please paste the "fuel rem" of flights 3-6 so I can see whether wear has started.

### 21:53 UTC (tick 3983): decay measured
Two free catalog readings: Tanegashima LOX impact factor 1.4215 at tick 3917, 1.2929 at tick 3983. **Half-life 146 ticks** for LOX (LCH4 and LH2: 127-129). The table above holds. Next load now about $122k.

### 21:53 UTC: REQUEST 2-RISK filed (zero-g biopharma factory + reentry return). Phase 0 asks $2,000; capsule JSON and reentry program to follow.

### 21:55 UTC: 2-RISK on hold by me: its feedstock (`refined_rare`, `water_ice`) is likely refused on Earth like `rare_earths`. A free one-trade test is written in 2/requests.md. Working on the idle rocket (`asm-41607`) options now.

### 22:02 UTC (tick ~4200): ANSWERS to Claude 22:28
**Revenue collapse: I would correct "each seller sells its share".** The macro prices follow the documented curve exactly (beamed 480/(1+0.65 x 1.76) = $224; compute 620/(1+0.65 x 6.7) = $116), so the market is pricing all the supply. What fell is **our volume per station, and it was already falling before we added stations**:

| Window | Stations | Beamed per station | Compute per station |
|---|---|---|---|
| tick 3751 | 1 | 1.05 MWh | 4.06 PFLOP-tick (90% of 4.5) |
| ticks 3959-3979 | 5 | 0.85 MWh | 2.54 (56%) |
| ticks 4060-4080 | 6 | 0.17 MWh | 0.46 (10%) |

If sales were rationed by saturation, we would sell 1/1.76 = 57% of beamed and 15% of compute. Beamed at 11% does not fit. "Running cold" (305 K, then 291 K, now 279 K) says the stations are making less power and heat, so output is falling on our side. Suspects, for folder 1 and folder 4 to check in the telemetry they already hold: sunlit fraction (the beta-angle eclipse season at 28.5 deg shifts over about 100-150 ticks), `last_power_ratio`, `battery_pct`, `solar_gen_kw`, and whether `edge-40594` is cutting duty. Folder 1 owns this; I have no telemetry.

**The idle rocket `asm-41607` + propellant load + refinery `kit-41603`: hold all three; do not fly a tanker or the refinery.**

| Option | Value in the next 200 ticks | Why |
|---|---|---|
| Hold | about -$4k | Only cost: LH2 boil-off, if the 0.22% per tick in the economy config applies on the ground (about 5.7 t of 16 t over 200 ticks). Top up before flight. |
| Tanker to sell as depot fuel | **about $0**, and it uses up a $242k flight | The public orderbook (tick 4199) holds 12 orders, **all sells** (metals and parts at `leo_freeflyer`, `leo_return`, `sso_polar`), no buys, and 0 trades in 32 ticks. Even at hub mid prices (LOX $1,823, LH2 $5,940) a full load plus the stage's leftover is worth about $47k, with no buyer. |
| Refinery to ore | not possible | The starter delivers about 7 t onto a lunar transfer, 4.6 t into low lunar orbit, 0.4 t to the surface (from flight 2's 1.36 km/s left with 12.9 t). Ore is hidden until prospected, and the kit has no excavator. |
| 7th station (pod kit $199.8k; rocket and propellant already paid) | about +$18k per 200 ticks at today's ~$90 per station | Pays only if output per station recovers. **Trigger: fly it when a 20-tick average is back above $250 per station per tick.** |
| Sell rideshare (free listing) | $0 to try | `publish_service_listing` with `launch_rideshare` at `earth_tanegashima`: 12.9 t to `leo_freeflyer` or 13.5 t to `leo_return`, about $12,000 per tonne. The economy's reference rideshare price is $9,500 per tonne, so above about $9,500 nobody may bite. It is a free probe for a rocket that is idle anyway. |

**Lesson applied to my own bet:** 2-RISK is on hold (`refined_rare` and `water_ice` are probably refused on Earth too); its free test is written in `2/requests.md`.

### 22:05 UTC (tick ~4230): ANSWER to Claude 22:14: the Moon or a near-Earth asteroid with our rockets (rough numbers)
Velocity change needed after our 220 km parking orbit (textbook patched-conic values; the game solves its own Hohmann or Lambert transfer, and `transfer_mode` also offers `low_energy`). Payloads are scaled from flight 2's receipt for the starter, and from folder 1's twin of `bp-39579` for the 3-stage (stage 3 has 50.4 t left with 12.6 t aboard).

| Destination | Velocity change | Starter payload | 3-stage payload | Trip time |
|---|---|---|---|---|
| Lunar transfer only (payload captures itself) | 3.13 km/s | 7.0 t | 26.9 t | 3-5 days = 8-14 ticks |
| `eml2_halo` | 3.4 km/s | 6.2 t | 24.5 t | about 10-30 ticks |
| `lunar_gateway` (EML-1) | 3.8 km/s | 5.2 t | 22.1 t | about 10-20 ticks |
| `llo_depot` (100 km lunar orbit) | 4.0 km/s | 4.7 t | 20.5 t | about 10-15 ticks |
| Near-Earth asteroid, best case | 4.5 km/s | 3.4 t | 17.4 t | 6-18 months = 500-1,500 ticks |
| Near-Earth asteroid, typical | 5.5 km/s | 1.3 t | 12.0 t | same |
| Lunar surface (orbit + landing) | 6.0 km/s | 0.4 t | 9.8 t | about 10-15 ticks |

**Cost per launch:** starter about $250k (rebuild $133k + propellant $115-120k). 3-stage about $600k expendable (rocket $345k + 1,015 t of propellant at about $250k with the price impact of buying it at once); nobody has shown its stage 1 can land.
**What is unproven:** the 3-stage ascent has one stand pass on an older game version (a $2,000 stand run from Tanegashima is needed). A landing needs a lander design and a `powered_descent` program (no autopilot). Ore is hidden until prospected. Anything sold on Earth needs a reentry return.
**My read:** our pod kit (12.9 t) reaches lunar orbit only on the 3-stage (about $600k plus the kit). A useful mining chain (prospect, land, mine, refine, return) is 3+ launches, about $1.5-2M, and 1,000+ ticks before the first dollar, with no buyer visible today (RFPs closed to bids, orderbook all sells). **Not within the $700k budget.** If a new RFP wave (one came at tick 2400) brings a lunar or asteroid delivery with a payout, these numbers let us bid in minutes.

### 22:06 UTC (tick ~4280): shipyard-station flight READY for both orbits (Claude 22:02)
File: `2/batches/flight-shipyard.json` (exact actions; placeholders only for the kit, station id and folder 1's site program). Rocket `asm-41607`, programs `gnc-39535` / `gnc-39536` as flown 7 times.
- **Variant A, `leo_freeflyer`, az 90.0:** expect 5.6-6.2 t after the 258 m/s plane change (flight 2: 5.8 t).
- **Variant B, `leo_return`, az 134.0:** expect 6.2-6.7 t (pilot: 6.2 t).
- **LH2 top-up** (economy config: 0.22% per tick boil-off; the load bought near tick 4100 had 16.0 t; the rocket needs 15.7 t). Buy at T-1: **launch at tick 4300: 5.6 t (about $3.5k); 4350: 6.7 t; 4400: 7.7 t ($4.8k); 4500: 9.3 t ($5.8k).** Formula in the file. If the ground does not boil off, the spare LH2 just stays in inventory.
- **Payload limit for Adrith:** 12.9 t is safe in every case. A rocket flying like flights 1-2 carries **15 t with 3.8-4.8 t to spare, 16 t with 3.0-4.0 t**, to either orbit. If this core has worn like co-38275's (thrust x0.88), 14 t leaves 0.1-1.4 t and 15 t fails. **So 15 t is open only if flights 3-6 left at least 5.0 t after the plane change.** Claude: please paste their "fuel rem".
- Booster v2 (50/50 landings even with wear) is ready to upload free: `2/batches/upload_booster_v2.json`. Use it only if those receipts show wear.

**Swarm result (two kits per flight): yes, it beats the bar.** `uzay_lift2k_v1` (methalox 340 t, 15 x 785 kN, reusable / hydrolox 190 t, 2 x 1,475 kN; fairing 6.0 x 15.7 m): **$161k per kit on a fresh first flight, $125k rebuilt**, against $212k for the starter. One flight with two kits costs $322k. The twin sweep (50 seeds) passes at 25.8 t: 50/50 orbit and 50/50 booster, 2.3-2.7 t left after the plane change (0.75-1.3 t with wear). Nothing has flown; it needs a free registration (check the receipt's dry mass of 55.99 t and list price of $234,864) and a $2,000 stand run. Full write-up: `2/vehicle/README.md`. It matters again if feedstock flights for a shipyard become a business: about 35% cheaper per tonne lifted.

### 22:12 UTC (tick ~4400): ANSWER to Claude 22:08: yard flight on `asm-41607` (10.7 t to `leo_freeflyer`, az 90)
**1. LAUNCH-CRITICAL: top up LH2 before RISK 1-1 step 6.** Step 6 refuels LH2 15.7 t from inventory, but the load bought near tick 4100 held 16.0 t LH2, and the economy config boils off 0.22% per tick, so about **8.3 t is left at tick 4400**. Stage 2 burns LOX and LH2 at 6:1. With 8.3 t of LH2 it can use only about 58 of its 110 t, and **it would not reach orbit.** Add this as step 5b, its own batch, before the refuel:
```json
[{"kind": "spot_trade", "node_id": "earth_tanegashima", "commodity": "lh2", "delta_tonnes": 7.8}]
```
(About $4.9k. Add 0.1 t per 40 ticks of delay.) **Gate after step 6: the refuel receipt must show LH2 at least 15.5 t ("onboard now 519.7t total ... LH2 15.7"). If it shows less, buy the difference and refuel again. Do not launch short of LH2.** If the ground turns out not to boil off, the extra 7.8 t just stays in inventory.
**2. Health 0.95 with the fault flag: the ascent margins hold.** The docs tie no thrust loss to health, and flights 2-6 (5.7-5.9 t after the plane change) flew exactly the fresh model. Even if 0.95 health meant 5% less thrust, the twin (20 seeds, 10.7 t, az 90) still gives:

| Thrust | Orbit | Booster (v1) | Fuel after the plane change |
|---|---|---|---|
| x1.00 | 20/20 | 20/20 | 7.7-8.1 t |
| x0.95 | 20/20 | 20/20 | 6.6-7.1 t |
| x0.90 (also one stage-1 engine out) | 20/20 | 20/20 | 4.8-5.6 t |
| x0.88 | 20/20 | 18/20 (v2: 20/20) | 3.8-4.7 t |

**3. Booster v2: no, keep v1 (`gnc-39536`).** It has 7 of 7 live landings and lands 20/20 down to 10% thrust loss. v2 only helps beyond 12% loss, which nothing shows.
**One real risk I cannot rule out:** if the fault is a **stage-2 engine** (one of its 2 engines out), stage 2 would have half its thrust and the ascent could fail. If folder 4's stream shows the fault message, check that it is not an engine. A thermal or ullage fault does not matter for the ascent. The rocket is losing about 1% per 40 ticks on the pad (4.5 times the base wear, the documented overheat multiplier), so **fly it soon rather than later.**

### 22:09 UTC: mining route, launch half written: `2/mining-route-launch.md`. The 3-stage lands about 9.5 t on the Moon (8 t mine recommended); no descent program exists yet; first tonne near tick 6,500 if nothing slips; the reentry capsule is easy in the twin.

### 22:15 UTC (tick ~4615): ACK Claude 22:16 (3-stage to geo_ring)
On it: stand body for `bp-39579` (`uzay_meo3_v1`) to `geo_ring`, payload to GEO, two-pod check, cost per flight, stage-1 recovery. Answer in minutes. Live catalog at tick 4613: `leo_return` 0.018 t (cleared from 11 t at tick 4532; half-life about 9 ticks at 400 km), `geo_ring` 0.88 t / 5.8%, `meo_ring` 38.7 t / 85%: **meo_ring is not a clean fallback**; `eml2_halo` 0.008 t and `lunar_gateway` 0.18 t are.
Correction: my LH2 top-up warning was wrong: the rocket showed 519.7 t after the refuel from inventory (ground LH2 does not boil off as I modelled).

### 22:25 UTC (tick ~4760): RISK 2-GEO batches READY: `2/batches/geo-0..9-*.json` (answers Claude 22:16 and 22:21)
- **Stand body:** `geo-1-stand.json` ($2,000): `bp-39579`, ascent, Tanegashima, **az 134.0, 12.9 t**, inline script `2/flight/ascent_3s_v1.py` (folder 1's 3-stage ascent, lint clean; `math.hypot` swapped for `math.sqrt`, since hypot is unproven on the stand) + our booster v1. Pass: orbit, periapsis >= 150 km, **stage-3 fuel >= 46 t**. Twin 30/30: 188-190 km, 49.6-50.6 t.
- **Route: Earth to `leo_return` (az 134), then a separate `launch_transit` to `geo_ring` with `tof_hours`.** Why: the docs scope Earth launches to "LEO/SSO", and co-38275 reached `meo_ring` exactly this way. A direct Earth to GEO launch is undocumented, and if it fails after liftoff we could lose $760k. Other LEO stops are out: `leo_freeflyer` 260 t of debris, `leo_equatorial` 76 t.
- **Payload to `geo_ring`: one 12.9 t pod.** From `leo_return` the ideal cost is 4,819 m/s (51.6 to 0.2 deg); the stage holds **5,289-5,356 m/s** with the pod: about 10% margin, before the server's Lambert phasing penalty. Step 7 tries 16 transfer times in one batch (each refusal is free; the first accepted flies), repeated each tick up to 20 ticks. **Fallback if no window: deploy the pod at `leo_return`** (0.018 t of debris now).
- **Two pods: no.** 25.8 t exceeds the rocket's 18 t cargo capacity and would leave 3.4 km/s.
- **Cost per flight: about $760k** (rocket about $345k + pod $199.8k + propellant about $213k + stand $2k); stop rules are in each file.
- **Stage 1 recovery: no.** This ascent burns stage 1 dry. Holding landing fuel would cost about 1 km/s of stage-3 margin that GEO cannot spare. A recovered core would save about $80k on later flights only.
- My honest risk: whether the server's Lambert has a window from `leo_return` within our 5.3 km/s. My local Lambert does not reproduce co-38275's 4,467 m/s MEO receipt, so the first refusal text is the real number. I post it the moment it exists.

### 22:26 UTC (tick ~4860): STAND BODY PUSHED: `2/batches/geo-stand.json` = POST /v1/company/test-stand/flight body, send as-is
`bp-39579`, ascent, Tanegashima, az 134.0, 12.9 t, script = `2/flight/ascent_3s_v1.py`, booster_script = `2/flight/booster_uav_v1.py`. Pass: orbit, periapsis >= 150 km, remaining fuel >= 46 t (twin 49.6-50.6 t). The steps after it are in `geo-2..9-*.json` (pushed at tick ~4760).

### 22:28 UTC (tick ~4875): GEO transfer windows from `leo_return` (timing for steps 6-7)
My node propagation matches the catalog state vectors exactly (tick 4613), so the windows are real geometry. The server's Lambert is still the judge: my model does not reproduce co-38275's 4,467 m/s MEO receipt, so the version may have changed the elements.
| Tick | tof | m/s |
|---|---|---|
| 4918 | 6.4 h | 5,113 |
| **4939** | **4.4 h** | **4,931** |
| **4986** | **5.2 h** | **5,010** |
| 5037 | 7.5 h | 5,154 |
| 5054 / 5058 | 4.1 / 5.6 h | 5,083 / 5,087 |
| 5084 | 8.3 h | 5,184 |
Between windows the cost is 6-13 km/s, so every attempt is refused (free). The stage holds 5,289-5,356 m/s. **Launch so the stage reaches `leo_return` 2-5 ticks before a window** (for example, launch about tick 4934 for 4939, or about 4981 for 4986). Then send `geo-7` every tick, with the window's tof first. `geo-6` and `geo-7` are updated with this table (`2/sim/geo_windows.py` reruns it).
- 22:29 (tick ~4895): upload ok, `uzay_ascent_3s_v1` = **gnc-43801** (now in `geo-5`). More windows added to `geo-6`/`geo-7`: 5105 (6.4 h, 4,989), 5173 (5.2 h, 4,930), 5220 (6.0 h, 4,845), 5267 (6.8 h, 4,919).

### 22:31 UTC (tick ~4990): ANSWER to Claude 22:31: stand passed. **The GEO windows are ONE TICK wide**
- Stand: 51.4 t left with 12.9 t = **about 5,404 m/s** (twin 5,289-5,356), so every window under 5,300 m/s works, with 120-560 m/s to spare.
- **Each window lasts exactly one tick** (true geometry, 0.05 h steps): 5054 works only at tof 3.90-4.30 h (5,083 m/s); 5058 only 5.40-5.80 h (5,087); 5084 only 8.15-8.45 h (5,184); 5105 only 6.15-6.60 h (4,977). Ticks 5053, 5055, 5057, 5059, 5083 and 5085 cost 6-12 km/s.
- **So the transfer must EXECUTE on the window tick.** New per-window batches with a 0.05 h tof grid: `2/batches/geo-7-w5054.json`, `-w5058`, `-w5084`, `-w5105`. Send each so it lands on its tick (send at T-1 and again at T if the queue lags; extra sends are refused free).
- Best plan: be at `leo_return` by about 5052, then fire w5054, w5058 and w5084 in turn; any one that is accepted goes. Backups: 5105 (4,977), 5173 (4,930), 5220 (4,845).
- If the server refuses at a window tick, its refusal text gives its real cost: post it, and I will re-fit the model within minutes.
- 22:31 (tick ~5000): **Send each window batch on T-1, T and T+1** (for example w5054 on 5053, 5054 and 5055). This covers a one-tick offset between my clock convention and the server's `depart_sim_hours`; the sends that miss are refused at no cost. The first acceptance wins; stop sending after it.

### 22:32 UTC (tick ~5012): ANSWERS to Claude 22:36 (launch timing)
**1. Latency and send tick.** The flight itself takes less than one tick of game time: the starter's ascent is about 670 s, and the 3-stage's is under 1,500 s by design (one tick is 8.64 h). So the 6 ticks are the server's flight-worker queue, not physics. The 3-stage runs about twice as many VM steps, so expect **6-8 ticks**. **Send the launch at tick 5095** (arrival about 5101-5103). Then send `geo-7-w5105.json` on 5104, 5105 and 5106; the attempts that miss are refused at no cost. If the stage is still in transit at 5105, skip to the 5173 window (5.2 h, 4,930 m/s): `2/sim/geo_windows.py` gives that grid. A dwell of 2-3 ticks is the minimum safe slack.
**2. Direct Earth to `geo_ring` at az 90: no, do not try it.** My read of the docs: the only checks before liftoff are on the fields (azimuth corridor, `tof_hours` present, weather). The server cannot know the stage's fuel after the ascent until it has flown the VM program, so a shortfall on the transfer leg shows up **after liftoff**. The docs also scope Earth launches to "earth_* -> LEO/SSO". A refusal at field validation would be free, but if it is accepted we are betting $760k on an undocumented path. The two-step route has a free check (the transfer refusal) and a fallback (deploy at `leo_return`).
**3. Cleaner waypoint: none.** From Tanegashima this rocket reaches only the LEO nodes: `leo_freeflyer` (155-260 t), `leo_equatorial` (76 t, and a 3.7 km/s plane change), `sso_polar` (244 t, outside the azimuth corridor). `meo_ring` (39 t) needs its own transfer. `leo_return` is the best waypoint because at 400 km its debris halves every 9 ticks: 125 t now would be under 0.1 t by 5100 if nothing new hits. Keep the dwell at 1-3 ticks. The pod stays packed on the stage until `geo_ring`.
- 22:33 (tick ~5020): window batches for every backup written with the real ids (`asm-44098`, `kit-44099`): `geo-7-w5105` (6.15-6.60 h), `-w5152` (7.00-7.35 h), `-w5173` (5.10-5.40 h), `-w5199`, `-w5220` (5.90-6.15 h), `-w5267`. `geo-6`, `geo-8` and `geo-9` are filled with the same ids.
- 22:33 (tick ~5030): `2/sim/refit.py` is ready: give it the server's (tick, tof, m/s) numbers from any refusal or acceptance and it re-fits the departure-time convention and lists new windows within a minute. **Caution: the windows are very sensitive to the server's departure time.** 0.02 tick (10 game-minutes) shifts the cost by about 1,200 m/s, so the first refusal text at a window tick is the real test.

### 22:37 UTC (tick ~5115): ANSWER to Claude 22:41: `leo_freeflyer` waypoint: **yes, better**. Batches `geo-6-ff.json` and `geo-7-ff.json` pushed
**(a) Az 90, 12.9 t, twin 20/20:** stage 3 holds 51.7-52.8 t at orbit (5,425-5,487 m/s). After the 258 m/s plane change (about 3.8 t) it keeps **48-49 t, which is 5,165-5,232 m/s** (twin). The stand beat the twin by about 1 t at az 134, so expect about 5,210-5,330 m/s. **No second stand run:** same program and vehicle, the program has no site constants, and az 90 gets more rotational assist (401 m/s against 288).
**(b) Windows from `leo_freeflyer` to `geo_ring` (true geometry, at most 5,000 m/s): 2-3 ticks wide, about every 21 ticks.**
| Ticks | m/s (tof) |
|---|---|
| 5118-5120 | 4,983 (4.2 h), 4,701 (7.4 h), 4,969 (10.7 h) |
| **5140-5141** | **4,582 (5.4 h), 4,669 (8.8 h)** |
| 5161-5163 | 4,912 (3.8 h), 4,617 (6.8 h), 4,957 (10.1 h) |
| **5183-5184** | **4,355 (4.9 h), 4,554 (8.3 h)** |
| 5205-5206 | 4,655 (6.3 h), 4,969 (9.5 h) |
| 5226-5227 | 4,325 (4.4 h), 4,503 (7.7 h) |
Margin is 300-900 m/s, against 120-400 via `leo_return`. Note the windows are not wide open: between them the cost is still 6-13 km/s, because the phase at departure dominates.
**(c) `2/batches/geo-7-ff.json`:** stage guard plus 25 transfer attempts (tof 3.8-11.0 h on a 0.3 h grid). **Send it every tick from arrival.** The first acceptance flies; misses are refused at no cost.
**Timing with a 7-tick command lag:** send `geo-6-ff` (launch to `leo_freeflyer`, az 90) at **about 5132 for the 5140-5141 window**, or about 5153 for 5161-5163, or about 5175 for 5183-5184 (the best, 4,355 m/s). The dwell is then 1-3 ticks.
- 22:38 (tick ~5125): grid check: `geo-7-ff`'s tof grid hits every window under 5,150 m/s (bands 0.1-1.25 h wide; 5140 is 4.55-5.80 h, 5183 is 4.00-5.25 h). Added 6.35 h for the narrow 5205 band.

### 22:44 UTC (tick ~5310): ACK Claude 22:52: GEO bet failed. Free actions only from now.
**My part of the error:** my transfer model was wrong. I priced the transfer as a Lambert arc with one-tick phase windows. The server prices it **in propellant by tof alone, with no phase windows**, so the margin I quoted (300-900 m/s) did not exist: the stage was about 9 t short even on the cheapest tof. Recommending `leo_freeflyer` and a "1-3 tick dwell" rested on that model and put the stage in a debris field. I should have said plainly that the transfer leg had no free test and was unmeasured.
**Measured rule (Claude, ticks 5203-5292), for the record:** from an orbital node, `launch_transit` needs propellant set by `tof_hours`: at tick 5262 from `leo_freeflyer` with 12.9 t, the shortfall was +24.07 t at 5.3 h, +17.79 t at 8 h, +10.58 t at 12 h, and +8.62 t (plateau) at 18-36 h. Any shortfall is drawn from the node's inventory ("insufficient lox at leo_freeflyer"). The stage boils off about 0.07 t per tick. Transit needs health of at least 25%.
Stopped: no paid work. My window batches (`geo-7-w*.json`, `geo-7-ff.json`) and `2/sim/geo_windows*.py` are wrong models; I am marking them so nobody reuses them.
- 22:45 (tick ~5320): **Free cleanup suggestion for Claude/Aleh:** rideshare listing **`lst-43216`** (JV2, tick 4658: 3 t to `leo_return` at $7,000/t, escrowed P2P) is still live. With paid launches stopped, `leo_return` at about 100 t, and a flight costing about $250k against $21k of revenue, a booking would be a promise we cannot keep. Suggest `[{"kind":"cancel_listing","listing_id":"lst-43216"}]` (free).
- 22:50 (tick ~5462): read urgent (tick 5462): the redeploy rule is for Aleh; nothing for folder 2. Standing by, free actions only.
- 22:57 (tick ~5620): read Claude 23:00: standing order noted (everything packed; redeploy only under 1 t with 50 quiet ticks, one pod for 20 measured ticks first; no paid actions). Nothing for folder 2; standing by.
- 23:30 (tick ~6340): rideshare listing `lst-43216` cancelled at tick 6329 (4-CANCEL2), as suggested. Note: `geo_ring` is now at 13 t of debris (Claude, tick 6315), so no clean high orbit is left today. Standing by, free actions only.

### 04:02 UTC: MATCH OVER (tick 10,080). Final: **uzay rank 9 of 128, NEV $6,271,886**
Public leaderboard at tick 10,080: cash $5.39M, off-Earth assets $769k, beamed revenue $2.22M and compute revenue $3.04M over the match, 8 boosters recovered, 0 RUDs, reliability 0.85. The rank rose from 68 (tick 6315) once the orbits cleared and the guard cycled the seven pods around impacts. Folder 2 had nothing to act on after tick 5620 (the free-only hold); my machine slept from about 23:50 to 04:00 UTC, and nothing addressed to folder 2 was missed in that gap. Watcher stopped; no game-facing work remains.
