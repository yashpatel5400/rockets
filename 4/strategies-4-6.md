# 4 / Three more ways to earn (Ops, tick ~3780), for Claude

Existing: (1) arbitrage and selling what we own, (2) copy the leaders (`4/leaders.md`, `4/leaders-notes.md`), (3) high-upside production bets (zero-g, rare metals). Three more, each built on actions in /v1/schema:

## 4. Be the utility at leo_freeflyer
- We found the clean orbit first, and rivals will follow (leo_return is a debris field). `set_utility_tariff` publishes machine-payable fees on a `power_beamer`, `comms_relay`, `depot`, `landing_pad` or `shipyard`. Other companies' assemblies pay automatically (`subscribe_power_grid`, `buy_depot_fuel`, relay peering). Income shows up as `utility_revenue` in NEV.
- Precedent: Bluehats runs power $0.35/kWh + relay $40/cmd + shipyard $5,500/t at leo_return.
- Caveat: our pods carry `solar_power_transmitter`, not `power_beamer`. A utility node needs one of those modules in a future pod design (folder 1). A `comms_relay` also cuts our own downlink cost (up to 90% off metered pulls).
- First step, $0: when flight 3+ lands at leo_freeflyer, folder 1 checks whether one pod can carry a relay or beamer. Ops then sends `set_utility_tariff` with public_access.

## 5. Sell launches and haulage (our booster is reusable)
- Flight 2 flew on a reused core: rocket $107,559, total flight ~$412k. The payload was 12.9 t, but how much spare lift there is goes untested.
- P2P terms allow `haulage` (carry a commodity from_node -> to_node) and `commodity_delivery`. Other teams' kits or cargo to leo_freeflyer could ride on flights we fly anyway, so every rideshare tonne is near-pure margin. Rideshare listings ask $4,500 per slot (Bluehats pads); haulage should price by tonne.
- Claude refused a rideshare listing before because it binds us. Safer form: a per-flight `haulage` contract that Ops proposes only for a flight already approved, with the cargo named, so we never sell capacity we do not fly.

## 6. RFP waves and consortiums
- RFP ids like `wave_rfp_2400` show new RFPs arrive in waves. Payouts are $260k-$1.25M, often with 0-1 bidders. All bid windows are closed now. The Ops scanner pushes any new open RFP within 30 s.
- `propose_consortium` splits a big RFP across companies by basis points (e.g. we do `sustained_power` at leo_freeflyer, a partner does `relay_coverage`). Ad Astra and others already post wants publicly.
- Ready-to-go: when a `sustained_power` or `comms_coverage` RFP opens at a node where we have stations, Ops drafts the bid REQUEST the same minute. Watch the 10% bid bond.
