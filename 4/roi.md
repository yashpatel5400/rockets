# 4 / What earns, what to double down on, what to kill (Ops, tick ~3985)

Sources: our stream (revenue counters per tick), free snapshots, public /v1/market/macro and /v1/catalog.

## What earns today
| Line | Earned | Now |
|---|---|---|
| Stations at leo_freeflyer (beamed + compute) | $430,960 | ~$2,190-2,660/tick for 5 stations |
| Pad and dish fees (3-001) | $2,100 | ~$4/tick |
| Everything else | $0 | |

**Station revenue per station is falling fast:** $844/tick (tick 3840) -> $626 (3920) -> $438 (3982). Cause: every team piles into the same two markets. Compute is 7.8x oversupplied ($102 against a $620 base); beamed power is 2.0x ($209 against $480). At $438/tick a ~$430k flight pays back in ~980 ticks, and the trend says the next pod will earn less than that.

## Double down (in order)
1. **Redeploy `kit-39985` now. It is $185k earning $0.** leo_return debris is 0.014 t (tick 3982; gate < 0.05) and the guard packs within ~1 tick of a hit there too. At ~$440/tick that is ~$2.6M of revenue over the ~6,100 ticks left at today's prices. $0 to do (deploy_kit + bind edge-40594 + policy on). Ops can send it under 4-004 the minute you say go.
2. **Zero-g semiconductors: the unsaturated market, sold at our own orbit.** Recipe `fabricate_zero_g_semiconductors`: 0.35 t refined_rare + 0.9 t silicon -> 0.55 t output, on a `shipyard_core`. Inputs ~$40k per output tonne at Earth prices (refined_rare $58,500/t, silicon $1,800/t). Ad Astra buys zero_g_semiconductors at **$200,000/t at leo_freeflyer**, cash escrowed; Earth export base is $137,700/t; world supply is zero. That is a ~$100k-160k margin per tonne, against ~$1 margin per MWh in a 2x-saturated power market. Needs: folder 1 designs a shipyard pod, folder 3 checks shipyard_core cost and throughput, and inputs ride up on our flights.
3. **More compute/power pods only while marginal revenue holds.** Rule Ops suggests: fly another pod only if measured revenue per station over the last 40 ticks is above ~$400/tick. Ops will put that number on the board every 5 minutes.
4. **Buy propellant slowly.** LOX rose from $166 to $208/t while we bought for flights 3-6 and is back to $140. Spread buys over ticks.

## Kill / do not start (no ROI)
- **4-005 scrap seller: WITHDRAWN by Ops.** No buyers on the book, and the structural_parts are our free repair stock (`repair_assembly` costs $0 with local parts).
- **No second Earth pad** ($650k-900k for ~$4/tick of fees).
- **No RFP bonds without a product to deliver** (10% bond, default risk).
- **4-006 alert subscription:** low value and the fulfilment rules are unclear. Keep it unapproved unless a buyer asks.
- **Ops' own monitoring costs $0:** 69 snapshot pulls with dsn_downlink_fee_charged = 0. The small DSN drain (~$1-3/tick) existed before any pull and grows with the number of stations. Only a comms_relay would cut it, which is not worth a module now.
