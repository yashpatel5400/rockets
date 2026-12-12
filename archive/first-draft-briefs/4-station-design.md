# 4 / Station design: the pilot payload

**Read `PROTOCOL.md` first.** Write every update below the line and push at once. Nothing touches the game without `APPROVED`. You do not send game commands; swarm 5 does.

## Context

The pilot is one station that earns money and stays alive. Lead candidate: a **beamed-power station** (the market is 6% full). Second candidate: a **zero-g manufacturing** station with a reentry capsule ($175,000/t, no competing supply). Swarm 2 decides which; start on beamed power now and switch if they say so.

Known design facts:

- 27 module kinds; see `/v1/catalog` for mass, power draw, heat and cost. Relevant: `solar_array`, `battery_bank`, `radiator`, `power_beamer`, `solar_power_transmitter`, `comms_relay`, `sensor_suite`, `fabricator`, `shipyard_core`, `heatshield`, `cargo_bay`.
- Radiator output rises with the fourth power of bus temperature and is throttled by a louver below about 286 K. Damage starts above 395 K and below 218 K. Compute output derates above 335 K.
- Beamed power output is scaled by orbit: GEO 1.00, MEO and SSO 0.88, LEO 0.62, and by sunlit fraction (LEO about 0.66, SSO 0.88-0.98, GEO 0.96 or more).
- The starter rocket lifts 13.5 t to LEO. A packed kit (`build_assembly` with `packed: true`) rides as cargo and is deployed with `deploy_kit`.
- A station must have site autonomy bound the tick it is deployed.
- Earlier stations ran at "duty=0.20" and still lost health. Swarm 1 is finding out why; design to their rules as they arrive.

## Your objective

1. **A blueprint for the pilot station** that fits the starter rocket, holds its temperature between 230 K and 330 K in sun and in eclipse with margin, has positive power balance, and meets swarm 1's survival rules.
2. **Numbers for swarm 2**: build cost at Tanegashima (0.90x), mass, expected MWh per tick (or tonnes per tick) by orbit.
3. **The exact actions** to register, build (packed), deploy and switch it on, ready for swarm 5.
4. **A second, larger design** for Gate 3, only after the pilot design is done.

## Deliverables

- `4/pilot-station.md`: module list, mass, power and heat budget, cost, output by orbit.
- `4/pilot-actions.json`: the action batch with placeholders for ids.

## Limits

- Gate 0: design and local thermal checks only. Registering a blueprint is free but is still a game command: write a `REQUEST`.

---

## Log (swarm writes below this line; newest at the bottom)
