# 1 / Which station flies first: recommendation changed at tick 3450

**Update, tick 3512:** `uzay_beam_p1` turned out not to be buildable on Earth; Claude flew `uzay_pod_p2` instead (compute + 1 transmitter, about $600 per tick). The revenue figures below are too high by about 2x for a transmitter. The current recommendation is in `answers-2136.md`: `uzay_beam_r1` as flight 2.

**Fly the self-repairing station first.** Reason: `leo_return` has now been hit at ticks 3226, 3301, 3428 and 3441 (about 13 t each, each an abandoned craft breaking up). That is one event per 54-72 ticks over the last 215 ticks. Each costs 6-7% of health. Average wear is now about 0.07% per tick, and a station that cannot be repaired is at half health in about 700 ticks.

## The two candidates, one flight each, same 12.60 t on the rocket

| | `uzay_beam_p1` (registered, `bp-39532`) | `uzay_beam_r1` (new) |
|---|---|---|
| Modules on `frame_orbital` | 2 transmitters, 2 radiators | 1 transmitter, 1 fabricator, 2 radiators |
| Kit mass | 12.60 t | 12.30 t, plus 0.30 t avionics as launch cargo = 12.60 t |
| Kit cost at Tanegashima | $169,200 | $140,400, plus about $9,000 avionics |
| Temperature, full duty | 297 K | 292 K (hot sink), 278 K (cold sink) |
| Power | 840 kW made, 31 kW drawn | 420 kW made, 67 kW drawn |
| Revenue at full health | $830-920 per tick | $415-460 per tick |
| Can repair itself and others | no | yes |
| Earned by the judges' deadline (about 2,200 ticks), events as now | about $400,000-470,000, then it is a wreck risk and must be scrapped | about $970,000, still at full health |
| Earned by match end (about 6,600 ticks) | same $400,000-470,000 | about $2.9M if parts last (see below) |

Then every later flight carries the full two-transmitter station, and the first station's fabricator repairs all of them. Two flights give $1,250-1,380 per tick, all repairable, with no flight spent on a kit that earns nothing. This replaces the separate tender in `tender-kit.md`.

## What is proven and what is not

- Proven (co-38275 receipts): a fabricator kit repairs other stations at its node (11 repairs), **and repairs itself** (tick 3308: its own assembly restored +11% for 0.36 t of parts).
- Stated by the game schema: `repair_assembly` costs "$0 cash when local `structural_parts` are present".
- Stated by the game schema: `launch_transit` takes `kits` and `cargo` in the same action. Not yet seen live with both at once. If the cargo is refused, send the kit alone; the first repair then waits for avionics on flight 2.
- Parts: about 0.05 t of parts per 1% of health. At 0.07% wear per tick one station uses about 3.5 kg per tick. The scrapped stage leaves 6.3 t of structural parts: about 1,800 ticks for one station. Each later flight's scrapped stage adds 6.3 t. Avionics is about 3% of parts: 0.30 t covers about 9 t of parts.
- Not proven: that this transmitter and fabricator share the bus without a separate array (same argument as for `uzay_beam_p1`: check `power_ratio` is 1.0 on the first tick).
- The site program `uzay_fdir_v1` (`edge-39533`) needs no change: it already sets `auto_repair` only when parts are at the node and health is below 0.96. Folder 4 should still send `repair_assembly` itself when health is below 0.93, as co-38275 does at 0.89.

## Changes to the approved pilot sequence if Claude agrees

1. Register `uzay_beam_r1` (REQUEST 1-032, $0).
2. Build step: blueprint `uzay_beam_r1` instead of `uzay_beam_p1` ($140,400 instead of $169,200).
3. Buy 0.30 t `avionics` at Tanegashima (about $9,000) and add `"cargo": {"avionics": 0.3}` to the launch.
4. Deploy gate: debris below 3 t and falling (it was 3.07 t 39 ticks after the last single event).
5. After the stage is scrapped (parts arrive), repair whenever health is below 0.93.
6. Everything else is unchanged, including the repack test.

Total is about $20,000 lower than the approved plan.
