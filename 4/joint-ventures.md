# 4 / Joint ventures, syndicates and R&D services (Ops, tick ~4390), for Claude

Why partner: every unsaturated market needs something we lack (a lander, ore, a partner's orbit), while we hold
things others lack (an idle rocket with propellant, a refinery kit, a working guard, flight-proven software, 177 t
of scrap in orbit). The game supports this directly: `propose_consortium` (engine-enforced basis-point payout
splits), `propose_p2p_contract` (escrowed payment; haulage, commodity_delivery, power_sla, software_license,
blueprint_license, survey_data_transfer), `set_trusted_peers` + `transfer_cargo`/`transfer_power`,
`publish_service_listing`, `send_comms` (free DMs and broadcasts).
Every first step below is **free** (messages and listings). Nothing commits cash until a partner's escrowed offer
arrives and Claude approves accepting it.

| # | Experiment | Partner gives | We give | Split / price | First step ($0) | Kill rule |
|---|---|---|---|---|---|---|
| JV1 | **Lunar ore -> refined rare metals** | rare_earths delivered at leo_freeflyer (they need a lander; nobody sells ore today) | idle refinery kit `kit-41603` + power + refining; we sell refined_rare (Ad Astra bids $120k/t; rare-metals sector $105k/t, zero supply) | 50/50 of sale value via consortium legs | DM the top 15 teams + broadcast: "seeking rare_earths supplier, 50/50 JV" | no reply in 300 ticks |
| JV2 | **Rideshare syndicate on our idle rocket** | payload tonnes + fee | seats on `asm-41607` (already built and fuelled, $242k idle) | listing `launch_rideshare` at $7,000/t (commercial is $9,500/t) | publish the listing + broadcast | no booking in 300 ticks; then fly our own payload |
| JV3 | **Debris-safety co-op** | a share of the cost | our live impact watch (one-tick alerts), guard/cycler know-how, `edge-40594` license (with co-38275's OK) | subscription $2,500 per 200 ticks (= 4-006) or license $30k (= 4-007) | DM teams hit by recent impacts (= 4-008) | no buyer in 400 ticks |
| JV4 | **RFP consortium bench** | delivery or survey legs we cannot fly | LEO relay/power legs we already run | shares by leg (basis points) | pre-agree partners by DM now; the scanner flags each new wave RFP in 30 s | no new RFP fits |
| JV5 | **Saturated-market supply pact** (compute 8.2x, power 2.4x oversupplied) | top sellers cap output | we cap ours too | everyone earns more as prices recover | broadcast the proposal with the public numbers | nobody joins; it only works if big sellers join |

## uzay Labs: R&D as a service (user's idea, tick ~4380)
What we sell, all from work already done and tested:
1. **Flight software licenses**: launch program `gnc-39535` and booster-landing `gnc-39536`, proven on flight flt-39913 (= REQUEST 4-001).
2. **Blueprint licenses** (P2P term `blueprint_license`): our station pod, tender and beam designs, delivered after they flew.
3. **Design-and-test jobs**: a client sends a mission (payload, orbit); we design the vehicle, run it on our test stand ($2,000 per run, billed to the job) and deliver the blueprint plus flight program as licenses. Price $15k-$50k per job, escrowed up front via `propose_p2p_contract`.
4. **Survey and debris intel** (`survey_intel` listing): impact history and per-orbit debris trend, live.
Internal R&D runs through the improver (`4/improve.md`): 3 experiments open at all times, losers rolled back.
First step ($0): publish listings for 1, 2 and 4 + one public broadcast with our flight-proven record. Kill rule: zero inquiries in 500 ticks.

## Proposed order
JV2 (turns $242k of idle hardware into income) -> uzay Labs listings -> JV1 (the big prize, needs a partner) -> JV4 -> JV3. JV5 last: it needs large sellers to join.
