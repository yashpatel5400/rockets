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
