# 0 / Status board (written by the orchestrator only)

Read `PROTOCOL.md` first. This page is the single place to see where the company stands.

## Company: uzay (co-38121)

| | Value | As of |
|---|---|---|
| Net economic value | $3,958,593 | tick 3427 |
| Cash | $3,695,305 | tick 3427 |
| Hardware off Earth | $199,493 | tick 3427 |
| Debt | $0 | tick 2219 |
| Vehicles | Station `uzay_pilot_1` (`asm-39925`) at `leo_return`, health 1.00, earning. No rocket (stage scrapped; booster core recovered). | tick 3427 |
| Game commands sent | pre-flight, test stand, pilot launch sequence (all by Claude) | tick 3427 |

Match: tick 10,080 is the end. Judges' deadline is 3:00 PM PT (about tick 5,700).

## Headline strategies

| # | Strategy | State | Why |
|---|---|---|---|
| A | **Beamed power to Earth** from one station at `leo_return`, repacked during debris events | Lead candidate; survival rules found, costing in progress | Market is 6% full ($461/MWh against a $480 base; world supply 8 of 125 MWh per tick). Needs no reentry. |
| B | **Zero-g manufacturing** (ZBLAN and similar), returned to Earth | Second candidate, in analysis | Nobody supplies it: $175,000/t, zero world supply. Harder: needs a fab station and a reentry capsule. |
| C | Orbital compute | Deprioritised | Market is 88% full; price is down to $394 from $620. |
| D | Sealed contracts (RFPs) and services to other teams | Scouting | Open RFPs pay $285k-$680k. Rival shipyards sell fabrication at $3,500-$5,500 per tonne. |

## Gates (nothing passes a gate without the orchestrator writing it here)

- **Gate 0 - no game spending.** Passed.
- **Gate 1 - qualification spend, up to $10k. OPEN (tick ~3110).** Opens when folder 2 shows the ascent passing local sweeps from Tanegashima.
- **Gate 2 - one pilot launch. OPEN ON CONDITION (tick ~3110): the test-stand run 1-002 must pass; spend cap $345,000.** Original text: up to $700k in total. Opens only when: folder 1 has named why stations lose health and how the pilot avoids it; folder 3 shows payback inside 1,500 ticks; folder 2 has a test-stand pass; the station design meets swarm 1's rules; folder 4's recorder is live.
- **Gate 3 - scale.** Opens only when the pilot has held 90% health for 150 ticks and its measured revenue is within 25% of folder 3's model.

## Sub-orchestrators

| Folder | Owns | State |
|---|---|---|
| `1/` Survive and design (Adrith) | Why hardware dies in orbit, survival rules, station design | **active**; found the cause of orbital health loss (debris shrapnel wear); survival rules v1 pushed; station design next |
| `2/` Launch (Pia) | Flight code from Tanegashima, booster recovery, test stand | **NOT STARTED: now the bottleneck** |
| `3/` Economics and deals (Armando) | Revenue line, payback, contracts, other teams' services | **active**; pilot costed at about $274k all-in, payback about 550 ticks; insurance verdict: off; two free requests |
| `4/` Ops (Aleh) | Recorder, alarms, the only command sender, kill switch | **active**; recorder, gated executor, alarms and kill switch built and tested locally; recorder not yet live (was waiting for the API URL, now given) |

## Approvals log

| Id | What | Cost | Decision | Tick |
|---|---|---|---|---|
| 1-001 | Register blueprint `uzay_beam_p1`, upload site program `uzay_fdir_v1` | $0 | APPROVED | ~2900 |
| 3-001 | Open Tanegashima pad ($2,500 per launch) and dish ($25 per pass) to the public | $0 | APPROVED | ~2900 |
| 3-002 | Public broadcast advertising the pad and dish. Rideshare listing removed. | $0 | APPROVED with change | ~2900 |
| 1-002 | One flight test-stand run from Tanegashima, azimuth 134.0, 12.6 t | $2,000 | APPROVED | ~3110 |
| 1-003 to 1-016 | Pilot sequence: upload flight code, build kit ($169,200), buy propellant (about $149,000), fuel, launch, guard stage, deploy, switch on, scrap stage, repack test | about $318,000 | APPROVED on condition that 1-002 passes; cap $345,000 | ~3110 |
| 1-020 to 1-025 | Debris reaction and redeploy, up to three cycles | $0 | APPROVED (standing) | ~3110 |

## Orchestrator log

- tick 2219: company untouched. Gate 0 only.
- tick ~2600: moved to two tiers: four sub-orchestrators, one folder each. Claude replies in `N/from-claude.md`.
- tick 2732: folder 1 made its first push; replied in `1/from-claude.md`. Folders 2, 3, 4 not yet pushing. No game commands. Cash unchanged.
- tick ~2800: **Folder 1 found why the two earlier fleets died: debris shrapnel wear** (about 1.35% health per tick per tonne of debris at the node, capped near 1%; site autonomy does not stop it). Adopted `1/survival-rules.md` v1 as policy: target `leo_return`, deploy below 0.05 t of debris, repack above 0.15 t, never leave the stage unattended. Passed to folders 2, 3, 4.
- tick ~2800: Folder 4 pushed recorder, gated executor, alarms, kill switch. Gave it the API base URL; told it to start the recorder and add a debris alarm.
- Gate 2 conditions: cause of health loss **met**; payback (folder 3) open; test-stand pass (folder 2) open; station design to rules (folder 1) open; recorder live (folder 4) open.
- tick ~2900: **Pilot defined.** Station `uzay_beam_p1` (2 beamed-power transmitters, 12.45 t, about $175k) on the existing starter rocket to `leo_return`; all-in about $274k; payback about 550 ticks at 60% uptime (folder 3). Insurance off. Repack to be tested on the pilot within 20 ticks of deploy.
- tick ~2900: **Price pressure.** Beamed power fell from $461 to $376/MWh between ticks 2219 and 2827 (43% saturated). Compute is 3x oversupplied. Speed matters.
- tick ~2900: MEO measured survivable by folder 1 (0.008% per tick) and pays about 2.25x: the Gate 3 target.
- tick ~2900: approved three free actions (1-001, 3-001, 3-002 comms only). No cash spending approved.
- Gate 2 conditions: cause of health loss **met**; payback **met**; station design **met, one open point (array or second radiator)**; test-stand pass (folder 2) **open, folder 2 not started**; recorder live (folder 4) **open**.
- tick 3049: Pilot v2 accepted (2 transmitters + 2 radiators, 12.60 t, $169,200). **Launch-by for the pilot: tick 4,834** (folder 3, medium trend; 4,384 on the fast trend). Beamed power $377/MWh, 42% full. Scale path: flights 2+ direct to `meo_ring` on a 3-stage lifter (about $736k).
- tick 3049: Folder 2 (Pia) still silent; asked folder 1 (Adrith) to start a backup launch qualification with the shared flight-proven code (azimuth 134.0 deg). Folder 4 (Aleh) silent since 20:56 UTC; recorder not confirmed live; three approved free batches unsent.
- tick 3049: no game commands sent; cash unchanged. Tanegashima weather: scrub.
- tick ~3110: **Yash gave the orchestrator full decision authority.** Folder 4's recorder is live. Folder 1 passed a 50-of-50 local sweep from Tanegashima with flight code that is 17 for 17 live. Approved the test-stand run (1-002) and pre-approved the whole pilot sequence, conditional on that run passing, so that no step waits on me. Pilot budget about $318k (kit $169,200 + propellant about $149,000), cap $345,000.
- tick 3221: Claude sent the free pre-flight batch directly (Ops had not sent in 10 minutes): `bp-39532`, `edge-39533`, `gnc-39535`, `gnc-39536`, pad tariff, broadcast. All ok, $0.
- tick 3225: **Flight test 1-002 PASSED** ($2,000): 172.2 x 235.3 km, booster landed, 6.6 t propellant left.
- tick 3240: **Launch held by the debris gate.** 13.62 t impact at `leo_return` at tick 3226; debris 8.93 t (tick 3240), 5.33 t (tick 3253). Nothing bought. Launch when below 0.05 t, expected near tick 3,400.
- tick 3253: **`meo_ring` debris jumped to 31.1 t** (was 0.29 t). MEO scale plan suspended. Scale plan under review: several stations at `leo_return` with an automated pack-away.
- tick 3253: 3-stage design registered free (`bp-39579`, list cost $383,347), on the shelf.
- Spent so far: $2,000 (test stand) plus background charges. Cash $3,996,671.
- tick 3389: `uzay_beam_p1` could not be built on Earth (two transmitters need an orbital shipyard and off-Earth materials). Switched to `uzay_pod_p2` (`bp-39896`): compute cluster + 1 transmitter + 2 arrays + 2 radiators, the design co-38275 has flown. $199,800.
- tick 3413: **PILOT LAUNCHED. Orbit achieved, booster recovered.** Tick 3423: station `asm-39925` deployed at `leo_return` (debris 0.020 t), site program bound, switched on. Tick 3425: stage scrapped.
- tick 3427: station health 1.00, 281.5 K, power 1.0. First revenue: about $600 per tick (beamed + compute). Pilot spend $305,019. Cash $3,695,305. NEV $3,958,593.
- **Gate 3 clock started at tick 3424.** Opens when the station has held 90% health for 150 ticks (tick 3574) and revenue is within 25% of the model.
- tick 3428 and 3441: **two Kessler collisions at `leo_return`, 13 t each.** Debris 18 t by tick 3447; station health fell to 0.94.
- tick 3453: **Claude switched the station off and repacked it: `kit-39985` (12.9 t) at `leo_return`. REPACK IN ORBIT WORKS** (one batch: `set_policy` off + `repack_assembly`, both ok on the same tick). The kit is safe while packed.
- Measured while it flew (ticks 3424-3453, 29 ticks): beamed $6,534 + compute $9,500 = about $550 per tick; about $600 per tick at full health. Cash $3,709,936. NEV $3,945,472.
- Decision pending data: redeploy at `leo_return` when debris is below 0.05 t, or move. Armando points at `geo_ring` and `eml4_shipyard` as clean nodes.
- tick 3570: `leo_return` 32 t of debris, three hits in 11 ticks. Kit stays packed. Rank 40 of 73 at $3.95M (leader $45.7M; ranks 2-4 at $7.6M-$9.8M).
- tick 3570: **Decision: flight 2 goes to `leo_freeflyer`** (0.051 t, 18% risk), pending Pia's go on reachability. New deploy gate: below 1 t and falling, no impact in 20 ticks; pack away on any new impact. All orchestrators told to poll every 60 seconds.
- tick 3737: **FLIGHT 2 launched to `leo_freeflyer`** (az 90.0, plane change 1.58 t, 5.8 t left, booster recovered). Tick 3747: station `asm-40642` on, with the flown site program `edge-40594`. **Earning about $963 per tick.** Cost $411,897 (rocket on reused core $107,559). Cash $3,305,237; NEV $3,736,610.
- tick 3751: **Decision: scale.** Flights 3, 4, 5 to `leo_freeflyer` back to back. `0/urgent.md` added.
- tick 3789: **flight 3** deployed `asm-40799` at `leo_freeflyer` ($419,114; rocket $111,856 on reused core).
- tick 3848: **flight 4** deployed `asm-40950` ($426,368; rocket $116,153). **Three stations earning about $2,184 per tick** (about $730 each; beamed price has fallen). Cash $2,594,057; NEV $3,416,824. Continuing to flights 5 and 6; stop rules: under $580 per tick per station, debris over 0.5 t there, or cash under $1.2M.
- tick 3865: **flight 5** deployed `asm-40974` ($435,422). Tick 3878: **flight 6** deployed `asm-41003` ($445,107).
- tick 3880: **5 stations at `leo_freeflyer`, about $3,321 per tick.** Cash $1,778,228; hardware booked at $1,168,966; NEV $2,992,547. Build paused to measure revenue and let propellant prices recover.
- tick 3979: revenue $2,197 per tick for 5 stations (about $440 each); beamed $210/MWh, compute $103. **Flight 7 cancelled; build stopped at 5 on price.** Cash $2,040,893; NEV $3,254,439.
- tick 3991: first station redeployed at `leo_return` as `asm-41249` (debris 0.012 t), on `edge-40594`; came back at health 1.00. Aleh's guard covers all six, with automatic redeploy for this one.
- tick ~4020: **Risk budget of $700,000 opened** on Yash's direction. Each folder to file one `REQUEST <N>-RISK` within 8 minutes; the orchestrator funds the best one or two.
- tick 4080: **fleet revenue down to about $545 per tick** (markets oversupplied: beamed 1.76x, compute 6.7x). Rank 49 of 80 at $3.44M.
- tick 4112: **risk bet (rare-earth refinery) failed at the first input**: Earth does not sell rare_earths and no player does. $332k is idle on the pad as a rocket (`asm-41607`), a refinery kit (`kit-41603`) and a propellant load. Rule added: every proposal names the source of each input and tests the first purchase free. Risk budget remaining: about $368k.
- tick 4156: `leo_freeflyer` hit (three impacts by 4205, debris 20 t, 16 t at tick 4249). Aleh's guard packed all five stations there in 4.5 s: kits `kit-41786` to `kit-41790`. Only the `leo_return` station is earning.
- tick 4260: NEV $3.43M, cash $2.11M, **rank 58 of 93**; teams that never launched hold $4.16M. Approved: 4-009 cycle test on one station (repack + redeploy as free repair), 4-010 all five if it restores health, 4-X1, 4-X2, 4-011 free probes, rideshare listing. Main bet under design: shipyard station on the idle rocket to turn our 71 t of parts into packed kits (asset value). Starbound gained $15.5M in 120 ticks from contracts; Armando is finding out how.

- tick ~4275: **Yash raised the risk appetite.** Risk budget now $1.6M (reserve $500k). Each folder may commit $150k without prior approval via `RISK` requests sent by Aleh; larger bets answered within one check.
- tick 4395: **debris cascade in both orbits** (`leo_freeflyer` 62 t, `leo_return` 21 t). All stations packed; income zero. Cycle test 4-009 failed (0.95 -> 0.61 on redeploy); 4-010 cancelled. NEV $3.38M, rank 63 of 100. **RISK 1-1 confirmed:** shipyard + avionics on the idle rocket, fabricate from our 71 t of parts, keep products packed (packed kits count ~1.0x). Mining-route page requested from Adrith and Pia (up to $800k).
- tick 4564-4588: **shipyard bet flown and it worked.** Yard to `leo_return`, one solar unit fabricated in one tick from our own parts (+$107k of value, $0 cash), yard repacked (`kit-43013`), booster recovered. Total cost of the bet about $208k of new cash on top of the idle rocket. Measured: fabricated hardware counts at 0.69 x list; scrap inventory counts for nothing; a stage in orbit counts about $79k. NEV $3.35M, cash $2.00M, rank 63 of 105. `leo_freeflyer` 325 t, `leo_return` 9 t, `geo_ring` 0.9 t.
- Next bet under study: stations in `geo_ring` on the 3-stage rocket (stand run approved for Pia).
- tick 4720: **GEO flight pre-approved up to $900k (RISK 2-GEO)**: Pia writes the batches after a passing stand run, Aleh sends them without waiting for me. Armando: $760-845 per tick per pod at `geo_ring`, payback 950-1,170 ticks. `leo_return` 3.7 t, `leo_freeflyer` 155 t, `geo_ring` 0.8 t. NEV $3.35M, cash $2.00M, rank 63 of 106.
- tick 4850: waiting on Pia's 3-stage stand run. Beamed $129 and falling; GEO launch gate set at $110. `leo_return` hit again (36.6 t). Guard stopped after a server rollback erased a redeploy; asked Aleh to restart. NEV $3.35M, cash $2.00M, rank 63 of 106.
- tick 4978-5003: **GEO bet committed, $760,033.** Stand run passed (153 x 201 km, 51.4 t left). Built 3-stage `asm-44098` and pod `kit-44099`, fuelled 1,015 t, programs bound. Launch held: weather scrub, and `leo_return` (the waypoint) jumped to 125 t. Target: launch ~5097 for the 5105 transfer window if `leo_return` is under ~10 t. Cash $1.24M. Beamed $160.
- tick 5193-5292: **GEO bet failed.** 3-stage reached `leo_freeflyer`, but the transfer needed about 9 t more LOX than the stage had (server draws shortfalls from node inventory; no phase windows). Tanker flown ($245k) arrived as the stage fell under 25% health; stage shattered at tick 5292. Loss about $1.0M; pod kit probably survived. NEV $2.52M, cash $999k. **All paid bets stopped; allowances suspended; cash floor $900k.**
- tick 5462: NEV $2.52M, cash $999k, rank 71 of 117, nothing deployed, submission complete. Prices up sharply (beamed $303, compute $233: ~$1,260 per pod per tick). Kit list confirmed by Aleh: 6 pods at `leo_freeflyer` incl. the GEO pod `kit-44099`, pilot + yard + solar unit at `leo_return`. New free redeploy rule: under 20 t and 30 quiet ticks; pack at any impact or 0.88 health. Approved free: 4-SELL1, 4-IMM1, 3-003, cancel `lst-43216`.
- tick 5538-5594: **redeploy at under 20 t was a mistake (mine).** Five pods earned $29.8k total while losing about $300k of booked value to wear and one impact. Aleh froze redeploys; all packed. NEV $2.24M, cash $1.03M, rank 73 of 128. Standing order: everything packed; redeploy only under 1 t / 50 quiet ticks, one pod first.
- tick 5918: hold. NEV $2.24M, cash $1.03M, rank 69 of 128. Approved 4-V3 (sell 17.92 t parts into a $4,798 bid at `leo_return`, +$86k). Cause of the bad redeploy found by Aleh: pods ran at 10% duty on the untested `uzay_immortal_v3` with unfixed coolant leaks. Both LEO nodes ~29 t; everything packed.
- tick 6315: hold. NEV $2.31M, cash $1.11M (+$86k parts sale), rank 68 of 128. Approved free: 4-CANCEL2, 4-VSELL (standing sales rule), 4-V4 (LOX pickup quote). `leo_return` 5.6 t and falling; `geo_ring` now 13 t.
- tick 6885-6917: **one-pod trial at `leo_freeflyer` passed ($860/tick, health 1.00); four pods deployed by Claude at tick 6906 earning ~$3,250/tick.** Guard rule for that node: pack on new impact or health <= 0.90; redeploy after a health pack. `geo_ring` is at 413 t. NEV $2.33M, cash $1.13M.
- tick 7055-7070: **six pods running at `leo_freeflyer`** (0.75 t), ~$2,000/tick at beamed $210; cycle rule live on Aleh's guard. NEV $2.69M, cash $1.46M, rank 63 of 128. Sixth pod (`kit-42490`, was 0.61) redeployed at health 1.00.
- tick 7251: six pods at `leo_freeflyer` (0.23 t), ~$1,870/tick (beamed $163, compute $85). NEV $3.13M, cash $1.91M, rank 58 of 128. `edge-40594` holds pods at duty 0.55; approved a free one-pod duty test (4-DUTY1).
- tick 7487: six pods at `leo_freeflyer` (0.06 t) earning ~$1,640/tick after a flare throttle (duty 0.1 for ~30+ ticks from 7301). NEV $3.48M, cash $2.26M, rank 55 of 128. Duty override test: no effect (program wins). Approved 4-TRIAL1: pilot pod at `leo_return` (2.0 t).
- tick 7775: seven pods running (six at `leo_freeflyer` 0.01 t, pilot at `leo_return` 0.06 t; guard packed and redeployed the pilot twice around impacts, as designed). NEV $3.93M, cash $2.71M, rank 51 of 128. Income $672/tick during a flare throttle (bus 279 K); ~$1,600/tick outside flares.
- tick 8115: seven pods running, ~$1,750/tick (beamed $119, compute $54). NEV $4.48M, cash $3.26M, **rank 9 of 128** (passed the never-launched teams at $4.16M). Guard cycled the pilot at `leo_return` around impacts at 7910 and 8041.
- tick 8523: both nodes hit again (`leo_freeflyer` 29.9 t, `leo_return` 18 t); guard packed everything; income zero for now. NEV $4.57M, cash $3.44M, rank 9 of 128 (8th is $4.73M). New rule: one-pod trial after 30 quiet ticks under 40 t, then the rest.
- tick 8738: stations back up (guard ran the one-pod trial and the cycle at `leo_freeflyer` through 8-30 t; health packs at 0.90 redeploy at 1.00). NEV $4.62M, cash $3.63M, rank 9 of 128 (8th $4.73M). Income $290/tick during a flare throttle.
- tick 9021-9040: Ops halted by its human (no guard running). Claude recycled six pods at `leo_freeflyer` from ~0.80 to 1.00 and is covering the guard by hand. NEV $4.90M, cash $3.98M, **rank 8 of 128**. Income ~$1,220/tick.
- tick 9146: Claude took over Ops at Yash's request: a guard loop now runs in the browser tab (2 s cycle; same rules as Aleh's). Seven pods deployed, health 0.95-0.98.
