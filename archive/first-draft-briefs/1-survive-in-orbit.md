# 1 / Survive in orbit

**Read `PROTOCOL.md` first.** Write every update below the line and push at once. Nothing touches the game without `APPROVED`. You do not send game commands; swarm 5 does.

## Why this task exists

Two companies were lost today because hardware died in orbit. This is the most important open question, and Gate 2 (the pilot launch) cannot open until you answer it.

What we measured:

- Rockets parked at `leo_return` with no site autonomy: bus temperature climbed from about 300 K to over 395 K, fault flags set, health fell about 1% per tick, then "thermal runaway" and "Kessler collision" events. The game called them "unautonomous/unpowered".
- Compute stations at `leo_return` **with** site autonomy bound (`site_fdir`): stayed near 280-288 K and dodged some debris passes, but still fell from 100% to under 40% health in roughly 100 ticks. Event text: "degraded below 40% health (duty=0.20, bus=288K)".
- One station at `leo_freeflyer` with a 1,000 kWh battery: health 98% to 69% in 16 ticks, temperature 298 K to 311 K, no fault flag.
- A rocket at `leo_freeflyer` with battery 0 kWh and power ratio 0 disappeared within about 60 ticks.
- Remote repair was refused: "requires co-located robotic capability (Fabricator, ShipyardCore, or FrameMobile rover)".
- The physics doc says: thermal runaway above 395 K costs 28% health per tick; freeze damage below 218 K; at 5% health an assembly becomes a wreck. It does not explain the steady 1-2% per tick loss.

## Your objective

1. **Name every mechanism that removes health in orbit**, with the number for each, from `/docs/physics`, `/docs/flight-vm`, `/docs/actions`, `/v1/schema` and `/v1/catalog`. In particular find what causes the steady 1-2% per tick loss (wear at a duty cycle? debris flux at a node? missing shielding? radiation? a `step_site` output we never set?).
2. **Write the survival rules**: what a station must carry (radiator area, shielding, battery, sensors), which `step_site` outputs it must command each tick, and which orbit nodes are safe. State the expected health loss per tick if the rules are followed.
3. **Deliver a `step_site` program** that follows the rules and passes the local linter and site scenarios.
4. **Say what to do with the launch vehicle's upper stage** after delivery, so that it never sits unpowered in orbit.

## Deliverables (push each as soon as it exists)

- `1/findings.md`: mechanisms table (mechanism, trigger, health cost per tick, how to prevent, source line).
- `1/survival-rules.md`: the rules, short enough for swarms 3 and 4 to design against.
- `1/site_autonomy.py`: the program.

## Limits

- Gate 0: free reads and local work only. If you need the autonomy test stand ($750 a run), write a `REQUEST`.
- If a mechanism cannot be confirmed from the docs, say so plainly and propose the cheapest experiment that would confirm it.

---

## Log (swarm writes below this line; newest at the bottom)
