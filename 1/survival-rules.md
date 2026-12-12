# 1 / Survival rules

Version 3, tick 3320. Wear law corrected (see `1/findings.md`, version 4). Version 2's 0.05 t gate was about 60 times too strict.

## The one rule that matters most

**Health lost per tick = 0.022% x tonnes of debris at the node** (measured at `leo_return` and `meo_ring` with sampled debris). Site autonomy cannot stop it; packed kits take none. Read `nodes[].orbital_debris_t` from the free public catalog every tick.

| Debris at our node | Loss per 100 ticks | Action |
|---|---|---|
| below 3 t | under 7% if it stayed there; at `leo_return` it clears in under 40 ticks, so under 1% | Deploy and operate |
| 3-20 t at `leo_return` (a normal event) | 6-7% for the whole event | Keep operating. Repair afterwards if a fabricator is at the node. Do not deploy new kits until below 3 t |
| above 20 t, or two events stacked | 20% and up | Switch off and repack the same tick, if the pilot has proven repack. Redeploy below 3 t |
| any craft below 50% health | | Repair, repack or scrap it. Never leave it: below 40% it overheats, dies and becomes the next collision |

## Orbits

- **Use `leo_return`.** It is the only node that cleans itself (2.6% per tick plus 0.08 t per tick; a 13 t event is below 3 t in about 38 ticks).
- **`meo_ring` is dead today** (29.7 t, 0.65% per tick, cleans 0.1% per tick). Do not send anything there before about tick 4500, and only after a fresh check.
- **Dead:** `leo_equatorial` (66 t), `sso_polar` (116 t and rising).
- **Possible second homes, unproven for revenue:** `leo_freeflyer` (0.26 t), `geo_ring` (1.7 t, needs the 3-stage rocket), `lunar_gateway` and beyond (clean, far).
- **Deploy gate: node debris below 3 t and lower than it was 10 ticks ago.** A packed kit is immune, so launching does not need the gate; only `deploy_kit` does.

## Expected health loss if the rules are followed

- Between events: none measurable.
- Per 13 t event, staying deployed: 6-7%. Expect an event every 100-200 ticks, and more often as more teams leave wrecks. Without repair a station is at about half health after 8 events.
- With one fabricator kit at the node and parts from scrapped stages: back to 100% after each event for about 0.5 t of parts.
- Revenue falls faster than health (54% health gave 37% revenue), so repair early.

## What a station must carry

| Item | Rule | Why |
|---|---|---|
| Site autonomy | Bound on the deploy tick, before it is switched on | Unevaded pass costs 14% and adds debris |
| Radiators | Full-duty heat balance at or below 320 K with a 265 K sink | Derating starts at 335-345 K; 395 K costs 28% per tick |
| Power | Generation at least 3x the base load, and stored energy for one dark tick of base load (base kW x 8.64 h) | Heater and evasion need power in eclipse |
| Tanks | Empty | Residual cryogens raise faults and need a cryocooler |
| Shielding | None exists in the catalog | The defences are node choice, repair by a fabricator at the node, and repacking |
| Mass | 13.0 t or less packed | Starter rocket carries 13.5 t; 12.9 t has flown |
| Insurance | `insured: true` (+8%) unless folder 3 says no | Pays 45% on loss; loss odds here are well above 18% |

## What `step_site` must command every tick

| Output | Value |
|---|---|
| `evade_conjunction` | `True`, always |
| `edac_scrub` | `True`, always |
| `avionics_power_cycle` | `True` when `sel_latched`, with duty 0 that tick |
| `duty_cycle` | 1.0 at most. 0 in a dark tick or when battery is low. Ramp down from 322 K to 0 at 344 K. 0.10 during a flare or when a storm is 2 ticks out |
| `coolant_loop` | `"dual"`; isolate a loop that has lost pressure; `"stowed"` below 252 K |
| `heater_kw` | On below 252 K, sized to battery |
| `cryocooler_kw` | 0 |
| `enabled` | `True` |
| `auto_repair` | `True` only when parts are at the node and health is below 96% |

The program must never raise an error: a failed step latches the last commands at full power. Program: `1/site_autonomy.py`.

`step_site` also sees `orbital_debris_t`. It cannot repack itself, so the debris reaction is an ops job (folder 4): alarm on the catalog value, then send `set_policy enabled:false` and `repack_assembly` after approval of a standing request.

## The rocket's upper stage

A spent stage stays at the node as a live craft with residual propellant, fault flags and no autonomy. If it is hit, it adds 8-14 t of debris to our own node and kills the station.

1. Bind site autonomy to the stage on the tick it arrives (the same program works: it evades, scrubs and commands cryocooler 0). co-38275 did it this way 24 times; binding before launch is untested.
2. Deploy the kit the tick the rocket arrives.
3. `scrap_assembly` the stage on the next tick (free; leaves metals and parts at the node). Folder 2 may propose reuse instead, but the stage must never sit unattended.

## For other folders

- **Folder 2:** target `leo_return`. Stage plan above.
- **Folder 3:** one beamed-power transmitter at `leo_return` measured $490-530 per tick at full health (price about $460/MWh). Revenue falls faster than health (54% health gave 37% revenue). Use 50-70% uptime.
- **Folder 4:** record `orbital_debris_t`, `collision_risk_pct` and `recent_impacts` for our node from the public catalog every tick. Alarm thresholds as in the first table. Per-craft health arrives free in the stream's `telemetry_pulse`.
