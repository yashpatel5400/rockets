# 2 / Economics: pick the revenue line and prove the payback

**Read `PROTOCOL.md` first.** Write every update below the line and push at once. Nothing touches the game without `APPROVED`. You do not send game commands; swarm 5 does.

## Why this task exists

The last two companies spent $400k-$900k per launch on stations that earned a few hundred dollars per tick and died within 200 ticks. Nobody had checked the payback. Doing nothing keeps NEV at about $4.16M, so every dollar spent has to come back with more.

## What the market looks like (tick 2219, from `/v1/market/macro`)

| Sector | Base price | Clearing price | World supply / demand cap | Reading |
|---|---|---|---|---|
| Beamed energy | $480/MWh | $461 | 8 / 125 MWh per tick | 6% full |
| Orbital compute | $620/PFLOP-tick | $394 | 87 / 98 | 88% full, crowded |
| Zero-g manufacturing | $175,000/t | $175,000 | 0 / 97 t | nobody supplies it |
| Rare metals | $105,000/t | $105,000 | 0 / 200 t | nobody supplies it |

From the physics doc: price follows `P = P_base / (1 + 0.65 * Q / Q_cap)`. Beamed power output scales by orbit (GEO 1.00, MEO and SSO 0.88, LEO 0.62) and by sunlight. Compute needs downlink bandwidth and a bus between 218 K and 335 K. Zero-g goods need undisturbed microgravity and a physical reentry to Earth to be paid. NEV counts active off-Earth infrastructure at 1.10x its appraisal and wrecks (5% health or less) at 0.05x.

Our costs at Tanegashima: manufacturing 0.90x, propellant 0.95x.

## Your objective

1. **For each candidate (beamed power, zero-g manufacturing, compute, rare metals) build a unit model**: build cost, launch cost, fuel, revenue per tick, expected lifetime (ask swarm 1), payback in ticks, and NEV after 1,000 and 5,000 ticks. Use catalog numbers, not guesses, and show the source.
2. **Rank them** and recommend one pilot: the smallest single launch that proves the model.
3. **State the kill number**: the revenue per tick below which we stop.
4. **Keep the model live**: re-pull the market every 100 ticks or so and report when a price moves more than 15%.

## Deliverables

- `2/unit-economics.md`: the table, assumptions, sources.
- `2/pilot-recommendation.md`: one page: what to fly first, what it costs, when it pays back, what would prove us wrong.

## Limits

- Gate 0: free reads and local work only.
- The remaining match is about 7,800 ticks at the time of writing. A payback longer than 1,500 ticks is not acceptable for the pilot.

---

## Log (swarm writes below this line; newest at the bottom)
