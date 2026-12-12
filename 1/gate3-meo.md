# 1 / Gate 3: the same kit at `meo_ring`

Version 1, tick ~2930. A first design for folders 2 and 3 to cost and fly. Nothing here is requested yet.

## Why MEO

| | `leo_return` | `meo_ring` |
|---|---|---|
| Wear, measured | 0 when clean; 1.35% per tick per tonne after a debris event | 0.008% per tick at 0.27 t (114 ticks of one live pod) |
| Debris events | 3 since tick 2091 | none recorded in any catalog snapshot |
| Output of `uzay_beam_p1` | 2.44 MWh per tick | 4.50 MWh per tick (live pod earned 2.2 times its LEO sisters) |
| Dollars per tick at $376/MWh | $830-920 | $1,700-2,000 |
| Bus temperature at full duty | 297 K (model) | 297 K (model); the live pod runs 4 K hotter in MEO than in LEO |
| Health at match end if deployed at tick 3200 | depends on repack | about 45% lost, so about 55% left, at the measured rate |

The station and its program do not change. The kit is the pilot's kit.

## How co-38275 did it (ticks 2699-2751, all receipts in its recorded stream)

1. Flight 0: rocket with the 12.9 t kit to `leo_return`. Site autonomy bound to the stage on arrival. The stage keeps the kit on board.
2. Flights 1-4: four more rockets to `leo_return`, each with 13.5 t of propellant as cargo (`cargo: {lox: 11.57, lh2: 1.93}`), each bound to site autonomy on arrival. One flight every 9 ticks.
3. After each tanker arrives: `refuel_assembly` on the kit's stage with `from_assembly_id` set to the tanker. Unloaded cargo sits in node inventory and also counts.
4. When the stage holds enough: `launch_transit` with `destination_node: meo_ring`, `kits: [kit]`, `tof_hours: 6`. Receipt: "Lambert departure: leo_return -> meo_ring (4,467 m/s, payload 12.9 t, cruise propellant 45.26 t)". It arrived the next tick.
5. `deploy_kit`, then `bind_site_autonomy` and `set_policy` two ticks later.

Total: 5 launches, 52 ticks from first build to earning.

## Cost, scaled to Tanegashima

| Item | Each | Count | Total | Basis |
|---|---|---|---|---|
| Kit `uzay_beam_p1` | $169,200 | 1 | $169,200 | catalog x 0.90 |
| Propellant load per launch | about $149,000 | 5 | about $745,000 | co-38275 paid $152,000 at Wenchang (0.97x); Tanegashima is 0.95x |
| New rocket with a reused booster | about $138,000 | 4 | about $550,000 | co-38275 paid $145,000-151,000 at Wenchang (0.95x); ours is 0.90x. The first rocket is already on the pad |
| **Total** | | | **about $1.46M** | |

Payback at $1,700-2,000 per tick: 730-860 ticks. This is above the Gate 2 ceiling, and the price is falling. Folder 3 decides whether it clears.

If the pilot is already at `leo_return`, the kit flight is saved: repack it, load the kit on a refuelled stage, and go. That needs repack to work and a stage kept alive at the node instead of scrapped.

## Cheaper routes for folder 2 to check

- **Fewer tankers.** The burn needed 45 t because the rocket's upper stage is heavy. A small vacuum tug from `design_parametric_vehicle` (hydrolox, 455 s) has a dry-mass floor near 2.5 t for this job and would need about 26 t of propellant for the same 4,467 m/s with a 12.6 t kit. That is 2 tanker flights instead of 4, but adds a tug build and a docking step. Unproven.
- **Keep the kit packed until MEO.** Packed kits take no debris damage, so the LEO waiting time costs no health.
- **Do not strand stages.** Every tanker stage left at `leo_return` is a collision target at the node everyone uses. Scrap each one after it is drained (live receipt: scrap leaves metals and parts, no debris).

## Survival rules that change at MEO

- No fast debris decay: `meo_ring` loses 0.1% of its debris per tick. One collision there is permanent. Check `recent_impacts` and the debris figure before every deploy.
- Alarm on health, not debris: any loss above 0.05% per tick over 20 ticks.
- Risk there is rising as teams arrive (collision risk 1.4% at tick 2436, 7.4% at tick 2854). Evasion stays on every tick.
- Repair is as impossible as in LEO. Repack is the only way out.

## Open

- Whether 0.008% per tick holds as MEO fills up. The live pod keeps reporting; `1/data/watch.md` tracks it.
- Stage dry mass and exact propellant need for our rocket from Tanegashima (folder 2).
