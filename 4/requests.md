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
