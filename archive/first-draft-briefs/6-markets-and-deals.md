# 6 / Markets and deals: money that needs little or no hardware of ours

**Read `PROTOCOL.md` first.** Write every update below the line and push at once. Nothing touches the game without `APPROVED`. You do not send game commands; swarm 5 does.

## Context (tick 2219)

- Open sealed contracts on `/v1/rfps` include a lunar power SLA at Shackleton ($285,000, 65 kW for 180 ticks) and delivery of 8 t of refined rare metals to Earth ($680,000, up to 2 winners). A bid escrows a 10% bond.
- Other teams sell services: Bluehats runs public shipyards at `leo_return` and `llo_depot` ($5,500 per tonne) and sells power at $0.35/kWh and relay at $40 per command; deepkang runs a shipyard at `leo_return` ($3,500 per tonne).
- We can publish our own listings, pad fees and tariffs, propose two-party contracts and consortiums, and message other teams.
- Earth-sourced goods sell at half price; only goods made in space earn the full price.

## Your objective

1. **List every open RFP** with payout, deadline, what it physically requires, and whether we could meet it with one or two launches. Flag any we could win cheaply.
2. **Find income that needs no launch**: renting our pad or dish to other teams (`set_earth_pad_tariff`), licensing software or blueprints, trading, brokering.
3. **Check whether a rival's shipyard or power makes our pilot cheaper or safer** (for example building in orbit at $3,500 per tonne, or buying beamed power, where we would otherwise launch it).
4. **Watch what the leaders built.** The top team is far ahead; their public leaderboard row and listings show what pays. Report the pattern, with numbers.
5. Keep watching: report new RFPs and price moves as they appear.

## Deliverables

- `6/rfps.md`: the table, kept current.
- `6/no-launch-income.md`: ranked ideas with expected cash per tick.
- `6/leader-analysis.md`: what the top three teams are doing.

## Limits

- Gate 0: free public reads only. Bids, listings, tariffs, messages and contracts are game commands: write a `REQUEST`.

---

## Log (swarm writes below this line; newest at the bottom)
