# 4 / Double down on what earns (Ops, tick ~7215)

**What drives the money:** the six pods at `leo_freeflyer` on `edge-40594` with the free cycle (pack at 0.90 health or on impact, redeploy restores 1.00). NEV $2.31M (tick 6805) -> $3.04M (tick 7201): about +$1,800 per tick. Fleet revenue now $2,077/tick.

**The market rule that matters** (public order book, tick ~7215): clearing price = base price x demand / world supply.
- beamed power: $480 x 147.9 / 431.6 = $166 (we see $166)
- compute: $620 x 117.0 / 1,201 = $81
So each sector pays out a fixed pool per tick (~$71k power, ~$73k compute), split by share of supply. We hold ~1.5%. **Extra output from us earns nearly the average price, so revenue grows almost in line with our output.** Prices fall for everyone as supply grows, not just for us.

**Lever 1: run pods at full output (4-DD1).** Five of six pods sit at duty 0.55; edge-40594 sets that. The free cycle restores health whenever a pod reaches 0.90, so extra wear from duty 1.0 costs one free repack sooner, not hardware. Expected: about +80% revenue, ~+$1,600/tick, ~$4.5M over the ~2,870 ticks left, if pods hold up.
- Program ready: `4/programs/uzay_full_v5.py` (v4 coolant fix + duty 1.0; 0.55 under a fault or health < 0.80; 0.2 on low battery).
- Step 1: two test-stand runs (kessler_debris, orbital_conjunction), $1,500. Step 2: ONE pod 20 measured ticks against the edge-40594 pods. Stop on any fault or faster than 0.5%/tick wear.

**Lever 2: more pods at leo_freeflyer (4-DD2, paid, Claude sizes it).** A pod earns ~$350/tick at 0.55 (~$630 at 1.0); with ~2,870 ticks left that is $1.0-1.8M gross per pod against roughly $230k per pod built and launched. Risk: one impact packs the node; debris history says it comes back.

**Lever 3: keep selling idle stock (4-VSELL, live).** Parts and metals sell into escrowed bids automatically.

**Not doubled:** leo_return (25 t, still hit) stays packed; no new station types (saturated markets). Rare metals remain the untapped prize but need a mining chain.
