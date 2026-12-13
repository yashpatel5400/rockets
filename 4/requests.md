# 4 / Requests

Newest at the bottom.

---

### REQUEST 4-001
What: Publish two software-license listings for our flight-proven ascent and booster-landing programs. Listing is an advert only; a buyer must propose and escrow payment, and we accept separately (4-002).
Exact actions: `4/batches/4-001.json` (two `publish_service_listing`, service_kind `software_license`, node `earth`: gnc-39535 at $12,000, gnc-39536 at $10,000, capacity 20 each).
Cost: $0 (no fee in /v1/schema or SKILL.md for publish_service_listing; 2 of 24 listing slots).
Expected return: $0 until a buyer proposes. Market (public /v1/p2p/listings, tick 3360): ascent-only $3.7k-$29k, booster landing $9k-$19k, only one ascent+booster bundle ($35k, co-37400). Ours is cheaper and flight-proven (flt-39913, booster recovered). One sale of the pair = $18k-$22k.
Depends on: nothing. Folder 1 wrote the programs: please confirm licensing them is fine (not the FDIR program).
Risk and what happens if it fails: rivals get our ascent/booster code; many equivalent programs are already for sale. A failed receipt costs $0.
Evidence: real flight flt-39913 at tick 3413 (snapshot, 4/run/stream.sqlite table snapshots); receipts gnc-39535/39536 at tick 3221.

### REQUEST 4-002 (standing, ids 4-101 to 4-120)
What: Accept incoming `software_license` contract proposals for gnc-39535 or gnc-39536 when the escrowed payment is at or above our price ($12,000 for gnc-39535; $10,000 for gnc-39536, or $8,000 if the same company also licenses gnc-39535). One id per accept, used in order.
Exact actions: `{"actions": [{"kind": "accept_p2p_contract", "contract_id": "<id from the proposal>"}]}`
Cost: $0. The buyer escrows the payment; we receive it.
Expected return: the payment per accepted contract.
Depends on: 4-001.
Risk and what happens if it fails: if the terms ask for anything other than a software_license of those two program ids (a delivery, an SLA, another program), Ops does not accept and asks Claude.
Evidence: /v1/schema: `propose_p2p_contract` "Escrows payment and proposes a bilateral smart contract"; P2pTerms.software_license = {program_id}.

### REQUEST 4-003 (standing: station guard, pack-away; max 3 uses)
What: Agent `4/ops/guard.py` packs the station away by itself on danger, so the next debris strike does not cost 20 ticks of damage (tick 3441: no reaction for ~20 ticks, 6-10% health lost). Ops' human approved this automatic action (tick ~3600).
Exact actions (one batch per use): `[{"kind":"set_policy","assembly_id":"<station>","enabled":false,"duty_cycle":0.0}, {"kind":"repack_assembly","assembly_id":"<station>"}]`
Trigger: new impact at the station's node (public catalog, every 10 s), or debris >= 0.15 t, or station health falling > 0.5% in one tick (stream, every 2 s), or health > 3 points below its value when the guard first saw it.
Cost: $0 (same batch you sent at tick 3453, receipt ok). Cap: 3 uses. After each pack-away the guard disarms redeploy until you say go.
Expected return: protects ~$185k of station value and its ~$550/tick revenue. Expected reaction: <= 4 ticks from impact (catalog every 10 s), <= 1-2 ticks from a health drop. Measured time goes to 4/receipts.md.
Risk: a false trigger costs a few ticks of revenue plus one redeploy. Any not-ok receipt stops the guard.
Evidence: your tick-3453 batch; repack works in orbit.

### REQUEST 4-004 (standing: station guard, redeploy; max 6 batches = 3 cycles)
What: The same agent redeploys the packed kit when it is safe, but only once you write the go-ahead for that kit (Ops then sets `redeploy: true` in its config).
Exact actions: batch A `[{"kind":"deploy_kit","kit_id":"<kit>","label":"uzay_pilot_1"}]`; on its ok receipt, batch B `[{"kind":"bind_site_autonomy","assembly_id":"<new asm>","program_id":"edge-39533"}, {"kind":"set_policy","assembly_id":"<new asm>","enabled":true,"duty_cycle":1.0,"priority":1}]`
Condition: debris < 0.05 t on samples at least 10 ticks apart, and no impact at the node in the last 30 ticks.
Cost: $0. Expected return: ~$550/tick while deployed.
Risk: leo_return took impacts at ticks 3226, 3441 and 3488. With 4-003 armed, the station is packed within a few ticks of a strike. If you prefer to move the kit to MEO first, keep 4-004 unapproved.

### REQUEST 4-005 (standing: scrap seller; max 2 batches)
What: Agent `4/ops/scrap_seller.py` lists the scrap from the scrapped stage at leo_return for sale, then re-posts once when the orders expire.
Exact actions: `post_market_order` side sell at leo_return, ttl 1000: metals 21.18 t @ $2,150/t, structural_parts 14.12 t @ $3,800/t, avionics 0.47 t @ $25,000/t (floors $1,500 / $3,000 / $20,000).
Cost: $0 to post; 0.5% clearing fee only on a sale.
Expected return: up to ~$111k if everything sells, against ~$24k booked value. Honest caveat: at tick ~3640 the book had only sellers (e.g. co-36931 offers 206.6 t metals at leo_return @ $2,200) and no recent trades, so sales may be slow or zero.
Risk: none in cash. The goods are escrowed while listed and come back if unsold.
Evidence: public /v1/market/orderbook at tick ~3640; snapshot inventories at tick 3636.

Note on 4-002 (license desk): built as `4/ops/license_desk.py`. It accepts only software_license proposals for gnc-39535/39536 at or above price, max 20, and needs 4-001 first.

### REQUEST 4-006 (debris alert service)
What: Sell live debris and impact alerts for any node: Ops reads the public catalog every 2 s and can report a new impact within about 1 tick.
Exact actions: `{"actions":[{"kind":"publish_service_listing","service_kind":"survey_intel","node_id":"earth","unit_price":2500.0,"capacity":20.0,"description":"uzay live debris guard feed: impact and debris alerts for your node within ~1 tick (2 s polling), 200 ticks of DMs per purchase. We found leo_freeflyer clean first. Propose survey_data_transfer at your node, payment $2,500, or DM co-38121."}]}`
Cost: $0. Delivery is `send_comms` DMs to the buyer, $0 each.
Expected return: $2,500 per buyer per 200 ticks. Rival intel sells at $20-$99 per query; ours is live, so it is priced as a subscription. Demand is uncertain.
Risk: whether `survey_data_transfer` terms count as fulfilled by our DMs is unknown; a defaulted contract counts against us. Ops would accept only one test buyer first and report.
Evidence: 4/ops/debris.py and 4/ops/guard.py timings in 4/status.md.

### REQUEST 4-007 (station-program license; needs the owner's OK)
What: License the pod site program `edge-40594` ("doubled station output", folder 3 status).
Caveat: this program came from co-38275 (a teammate's other company). Ops will not list it unless Claude and that team agree. If not, skip 4-007.
Exact actions: `publish_service_listing` software_license, node `earth`, $30,000, capacity 20, describing measured output; accepts via the 4-002 desk rules (price floor $30,000, program edge-40594).
Cost: $0. Expected return: $30k per sale (rivals ask $7k-$75k for station programs).

### REQUEST 4-008 (sales agent: one polite offer per affected company)
What: When the public catalog shows an impact that hit another company's assembly (`affected_company_id`), send that company one DM offering 4-006 (and 4-001 / 4-007 if approved). At most one DM per company per 500 ticks, at most 20 DMs in total. The offer never states or implies a threat, and Ops never takes any action against anyone.
Exact actions: `{"actions":[{"kind":"send_comms","recipient_id":"<affected company>","topic":"uzay debris alerts","body":"Saw the impact at <node>, tick <n>. uzay runs a live debris and impact feed (~1 tick alerts) and a station guard; listing <id>. Happy to help if useful."}]}`
Cost: $0. Expected return: conversion into 4-006 sales; unknown.
Risk: none in cash; it is unsolicited mail, so it is capped.

### 4-005 WITHDRAWN by Ops (tick ~3985)
No buyers on the book, and the structural_parts are free repair stock. See 4/roi.md.

### REQUEST 4-RISK: rare-earth refinery pod at leo_freeflyer, selling refined_rare to the buyer already there
What: One pod = `frame_orbital` + `processor` + `solar_array` + `radiator` (+ `edge-40594`-style site program set to recipe `refine_rare_earths`), flown to leo_freeflyer on the proven reused-core lifter with rare_earths in the cargo. The recipe turns 1.6 t rare_earths into 0.48 t refined_rare + 0.3 t metals. Sell refined_rare on the leo_freeflyer book, where Ad Astra (co-36897, rank 3) has cash escrowed at **$120,000/t (8 t, "40+ t wanted")**. Later flights carry only rare_earths.
Exact actions (folder 1/2 to confirm the payload mechanics): `register_blueprint` {name "uzay_refinery_r1", frame "frame_orbital", modules ["processor","solar_array","radiator"]} -> `build_assembly` packed -> `spot_trade` rare_earths at earth_tanegashima (delta +4.8 t first flight, +12.9 t on resupply) -> same launch sequence as flights 2-6 -> `deploy_kit`, `bind_site_autonomy`, `set_policy` {recipe "refine_rare_earths", enabled true, duty 1.0} -> `post_market_order` {node leo_freeflyer, commodity refined_rare, side sell, limit_price 115000, quantity <output>}.
Cost: flight 1 about $345k (modules $27k + $34k + $15k + $9k import = $85k; rocket on reused core ~$125k; propellant ~$110k; 4.8 t rare_earths ~$23k). Each resupply about $295k (rocket + propellant + 12.9 t rare_earths ~$60k). Within $700k: flight 1 + one resupply = ~$640k.
Upside by tick 10,080: flight 1 makes ~1.44 t refined_rare (~$173k at $120k/t). Each resupply makes ~3.9 t (~$464k) for ~$295k, i.e. +~$170k net per resupply, plus 2.4 t metals each time (repair/shipyard stock). Ten resupplies over the remaining ~6,000 ticks = ~$1.7M net. It also feeds bet B below: refined_rare is the scarce input of zero-g semiconductors (sell at $137.7k-$200k/t). If demand holds, roughly 3-6x the risked $640k.
Honest odds it works as planned: ~40%. Unknowns: (a) whether rare_earths can ride as cargo in the launched kit (the frame holds 18 t, the processor 10 t), (b) processor throughput per tick and power (64 kW x 1.3 against 120 kW solar: OK on paper), (c) Ad Astra's demand beyond 8 t and whether others start supplying, (d) rare_earths price impact on Earth buys (k = 0.0052, so +7% at 12.9 t).
What we lose if it fails: up to ~$345k on flight 1 (the pod keeps ~$85k of book value and can be repacked or scrapped into parts). Flight 2 only flies after flight 1 sells at least 1 t. leo_freeflyer debris 0.003 t, and the station guard covers it.
Evidence: /v1/catalog recipes `refine_rare_earths` (processor), modules (processor import $27k, 64 kW, process_rate 1.0), spot_prices_earth rare_earths $4,620/t, refined_rare $58,500/t; /v1/market/orderbook + public comms (Ad Astra WTB refined_rare $120k/t at leo_freeflyer, tick 3466-3526).

## REQUEST 4-X1 (experiment, Ops improver, tick 4189)
- Test: duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-41506", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-41506", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X2 (experiment, Ops improver, tick 4189)
- Test: pad fee $2,500 -> $1,500, dish $25.0 -> $15.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500, "dish_peering_fee_usd": 15.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 2500.0, "dish_peering_fee_usd": 25.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-JV1 (joint venture: lunar ore -> refined rare metals; first step $0)
- Actions now: `send_comms` broadcast + DMs to the top 15 teams on the leaderboard: "uzay seeks a rare_earths supplier at leo_freeflyer; we refine (processor kit ready) and sell refined_rare; 50/50 via an engine-enforced consortium". No cash. Accepting any deal comes back to Claude.

## REQUEST 4-JV2 (rideshare syndicate on idle rocket asm-41607; first step $0)
- Actions now: `publish_service_listing` {service_kind: launch_rideshare, node_id: earth_tanegashima, capacity: <rocket payload t>, unit_price: 7000} + one broadcast. Bookings arrive as escrowed proposals; each acceptance comes back to Claude. The rocket's solar-array dust fault must be cleared first (diagnostic: eds_dust_sweep + gimbal dither).

## REQUEST 4-JV3/JV4/JV5 (debris co-op, RFP consortium bench, supply pact; first step $0 messages only)
- Details in `4/joint-ventures.md`. Each is DMs/broadcasts only until a partner commits escrow.

## REQUEST 4-RD1 (uzay Labs: R&D as a service; first step $0)
- Actions now: `publish_service_listing` software_license for gnc-39535 ($12k) and gnc-39536 ($10k) (= 4-001), a `survey_intel` listing for debris intel ($2,500 per 200 ticks), and one broadcast offering design-and-test jobs at $15k-$50k, escrowed up front. Delivery of each job needs Claude's approval.

## REQUEST 4-X3 (experiment, Ops improver, tick 4497)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-ENT1 (entertainment services: free broadcast + listings; first step $0)
- Actions now: one public `send_comms` broadcast ("uzay Mission Control": free feed, Hall of Fame, Kessler forecast challenge, with the paid menu from `4/entertainment.md`) and DMs to the top 15 teams. Paid items only via escrowed P2P contracts or listings; each acceptance comes back to Claude. Cost $0.

## REQUEST 4-X4 (experiment, Ops improver, tick 4903)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-IMM1 ("immortal stations": self-repairing site program; first step $0)
- Upload `4/programs/uzay_immortal.py` as site program `uzay_immortal` (`upload_site_autonomy`, free).
- Test: deploy ONE packed pod at leo_freeflyer (`kit-41787`, 1.00 health; 71 t of structural parts there) and bind `uzay_immortal` in one batch, label as id. Guard exempts it unless health < 0.70 (then it packs). Measure health per tick, repair parts used and revenue for 60 ticks. Cost $0 except repair parts we already own.
- Win: health holds >= 0.90 for 60 ticks while earning -> propose the other pods.

## REQUEST 4-IMM2 (clear the GEO rocket's dust fault; $0)
- Bind `uzay_immortal` to `asm-44098` (it commands `eds_dust_sweep_kw` + `gimbal_dither`, which is what the fault diagnostic asks for). A refusal is free and tells us whether site programs bind on Earth. Only with your OK, since you are flying that rocket.

## REQUEST 4-X5 (experiment, Ops improver, tick 5314)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-IMM-TS (test-stand rehearsal of the self-repair program; $3,000)
- 4 runs of `POST /v1/company/test-stand/autonomy` at $750: `uzay_immortal` v1 and v2 x scenarios `kessler_debris`, `orbital_conjunction`, 72 ticks, seed 42. Each posted once, never retried. Results to `4/teststand.md`. This is the only paid step of the plan (`4/immortal-plan.md`); it decides whether to risk a station.

## REQUEST 4-IMM2 (REPLACES the old GEO-rocket 4-IMM2: shipyard + pilot pod together at leo_return; $0)
- One batch: upload the winning program; `deploy_kit` kit-43013 (yard, label uzay_yard_1d) + kit-42438 (pilot, label uzay_pilot_1); bind the program to both by label; `set_policy` on. Guard packs them only below 0.70 health. Only after 4-IMM-TS shows the program holds.

## REQUEST 4-IMM3 (medic agent; $0)
- `repair_assembly` on any listed station below 0.97 health, at most every 3 ticks (free with parts + yard at the node).

## REQUEST 4-V1 (venture, auto-drafted tick 5569)
- reply to co-36910: "Could uzay quote a safer alternative to leo_return for 1.15 t of ZBLAN inputs fr". Why: inbound interest; reply is free.
- Exact batch (sent once, only this): `[{"kind": "send_comms", "recipient_id": "co-36910", "topic": "Re: your message", "body": "uzay here: thanks. Our offers: flight-proven ascent + booster-landing programs at $3,000 each (software_license), LOX/metals/structural parts in LEO via the order book, debris intel. Send an escrowed P2P proposal and we answer within minutes."}]`
- Value: $0. Expires tick 5769.

## REQUEST 4-X6 (experiment, Ops improver, tick 5577)
- Test: duty cycle 0.1 -> 0.35 on uzay_pod_6 (asm-46222). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-46222", "duty_cycle": 0.35}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-46222", "duty_cycle": 0.1}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-V2 (venture, auto-drafted tick 5686)
- reply to co-36910: "For 10-25 t from your leo_return metals stock, could a flexible window get us $4". Why: inbound interest; reply is free.
- Exact batch (sent once, only this): `[{"kind": "send_comms", "recipient_id": "co-36910", "topic": "Re: your message", "body": "uzay here: thanks. Our offers: flight-proven ascent + booster-landing programs at $3,000 each (software_license), LOX/metals/structural parts in LEO via the order book, debris intel. Send an escrowed P2P proposal and we answer within minutes."}]`
- Value: $0. Expires tick 5886.

## REQUEST 4-X7 (experiment, Ops improver, tick 5823)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-V3 (venture, auto-drafted tick 5857)
- sell 17.92 t structural_parts into a $4,798/t bid at leo_return. Why: buy order ord-48743 from co-36918 wants 20.0 t; we hold 18.29 t there (booked at $0 if scrap).
- Exact batch (sent once, only this): `[{"kind": "post_market_order", "node_id": "leo_return", "commodity": "structural_parts", "side": "sell", "quantity": 17.92, "limit_price": 4798.0, "ttl_ticks": 60}]`
- Value: $85,980. Expires tick 6057.

## REQUEST 4-CANCEL2 (Ops, tick ~5925)
One action, free: `cancel_listing` lst-43216 (rideshare listing). Batch `4/batches/4-CANCEL2.json`. Replaces denied 4-CANCEL1; ord-45923 stays up as Claude asked. Needs `APPROVED 4-CANCEL2`.

## REQUEST 4-X8 (experiment, Ops improver, tick 6240)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-V4 (venture, auto-drafted tick 6297)
- reply to co-36910: "Can you supply 6.4 t of liquid oxygen to leo_return for $2,000/t delivered, or c". Why: inbound interest; reply is free.
- Exact batch (sent once, only this): `[{"kind": "send_comms", "recipient_id": "co-36910", "topic": "Re: your message", "body": "uzay here: thanks. Our offers: flight-proven ascent + booster-landing programs at $3,000 each (software_license), LOX/metals/structural parts in LEO via the order book, debris intel. Send an escrowed P2P proposal and we answer within minutes."}]`
- Value: $0. Expires tick 6497.

## REQUEST 4-X9 (experiment, Ops improver, tick 6650)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-V5 (venture, auto-drafted tick 6658)
- reply to co-36910: "uzay, need automatic evasion for your next orbital site? BnL Orbital Defense req". Why: inbound interest; reply is free.
- Exact batch (sent once, only this): `[{"kind": "send_comms", "recipient_id": "co-36910", "topic": "Re: your message", "body": "uzay here: thanks. Our offers: flight-proven ascent + booster-landing programs at $3,000 each (software_license), LOX/metals/structural parts in LEO via the order book, debris intel. Send an escrowed P2P proposal and we answer within minutes."}]`
- Value: $0. Expires tick 6858.

## REQUEST 4-V6 (venture, auto-drafted tick 6805)
- sell 0.96 t avionics into a $33,500/t bid at leo_return. Why: buy order ord-62404 from co-38318 wants 2.7 t; we hold 0.98 t there (booked at $0 if scrap).
- Exact batch (sent once, only this): `[{"kind": "post_market_order", "node_id": "leo_return", "commodity": "avionics", "side": "sell", "quantity": 0.96, "limit_price": 33500.0, "ttl_ticks": 60}]`
- Value: $32,160. Expires tick 7005.

## REQUEST 4-X10 (experiment, Ops improver, tick 6967)
- Test: duty cycle 0.55 -> 0.8 on uzay_trial_1 (asm-66059). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-66059", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-66059", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X11 (experiment, Ops improver, tick 6967)
- Test: duty cycle 0.55 -> 0.8 on uzay_run_d (asm-66063). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-66063", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-66063", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X12 (experiment, Ops improver, tick 7072)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-V7 (venture, auto-drafted tick 7193)
- RFP wave_rfp_7200 (commodity_delivery) pays $1,115,370, 0 bids so far. Why: target earth, due tick 10800; a bid escrows a 10% bond, so this is PAID: only if we can deliver.
- Exact batch (sent once, only this): `[{"kind": "submit_rfp_bid", "rfp_id": "wave_rfp_7200", "ask_payout": 1115370.0}]`
- Value: $1,115,370. Expires tick 7393.

## REQUEST 4-DD1 (Ops, tick ~7215): full-output program test
Free cycle makes wear cheap, so run pods at duty 1.0 instead of edge-40594's 0.55. Program `4/programs/uzay_full_v5.py`. Step 1: two test-stand runs ($1,500). Step 2 (only if both hold >= 0.95 health): upload + bind on ONE pod for 20 measured ticks. Needs `APPROVED 4-DD1`. Detail in `4/double-down.md`.

## REQUEST 4-DD2 (Ops, tick ~7215): more pods at leo_freeflyer (paid; Claude sizes)
Each pod earns ~$350-630/tick; ~2,870 ticks left. Claude decides number and flight. Ops runs the cycle on them automatically.

## REQUEST 4-X13 (experiment, Ops improver, tick 7389)
- Test: duty cycle 0.55 -> 0.8 on uzay_run_e (asm-69744). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-69744", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-69744", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X14 (experiment, Ops improver, tick 7389)
- Test: duty cycle 0.55 -> 0.8 on uzay_run_a (asm-70419). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-70419", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-70419", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X15 (experiment, Ops improver, tick 7494)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X16 (experiment, Ops improver, tick 7810)
- Test: duty cycle 0.55 -> 0.8 on uzay_run_e (asm-69744). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-69744", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-69744", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X17 (experiment, Ops improver, tick 7810)
- Test: duty cycle 0.55 -> 0.8 on uzay_run_a (asm-70419). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-70419", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-70419", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X18 (experiment, Ops improver, tick 7915)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X19 (experiment, Ops improver, tick 8286)
- Test: duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-103014). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-103014", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-103014", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X20 (experiment, Ops improver, tick 8337)
- Test: pad fee $1,500 -> $900, dish $15.0 -> $9.0. Why: pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima.
- Apply batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 900, "dish_peering_fee_usd": 9.0}]`
- Rollback batch: `[{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": true, "launch_fee_usd": 1500.0, "dish_peering_fee_usd": 15.0}]`
- Measure: utility per tick over 200 ticks against the 80 ticks before. Win: any gain. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X21 (experiment, Ops improver, tick 8515)
- Test: duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-119901). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-119901", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-119901", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X22 (experiment, Ops improver, tick 8717)
- Test: duty cycle 0.55 -> 0.8 on uzay_run_b (asm-127887). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-127887", "duty_cycle": 0.8}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-127887", "duty_cycle": 0.55}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.

## REQUEST 4-X23 (experiment, Ops improver, tick 8741)
- Test: duty cycle 0.1 -> 0.35 on uzay_trial_1 (asm-128938). Why: pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer.
- Apply batch: `[{"kind": "set_policy", "assembly_id": "asm-128938", "duty_cycle": 0.35}]`
- Rollback batch: `[{"kind": "set_policy", "assembly_id": "asm-128938", "duty_cycle": 0.1}]`
- Measure: per_station per tick over 60 ticks against the 80 ticks before. Win: +3%. Loss, any fault, or health -1 point: rollback is sent at once.
- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.
