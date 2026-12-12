# 1 / Survival rules

Version 2, tick ~2850 (MEO measured safe). Evidence for each rule is in `1/findings.md`.

## The one rule that matters most

**Debris at the node decides whether a station lives.** Health lost per tick = min(about 1%, 1.35% x tonnes of debris at the node). Site autonomy cannot stop it. Read `nodes[].orbital_debris_t` from the free public catalog before every deploy and every tick after.

| Debris at our node | Health loss per tick | Action |
|---|---|---|
| below 0.05 t | under 0.07%, not measurable below 0.03 t | Operate |
| 0.05-0.15 t | 0.07-0.2% | Alarm. Operate only if debris is falling |
| above 0.15 t, or any new impact at our node in `recent_impacts` | 0.2% and up | Switch off and repack into a kit the same tick. Redeploy below 0.05 t |
| above 0.7 t | about 1% | Never deploy |

## Orbits

- **Use `leo_return`** (400 km, 51.6 deg). Debris 0.010 t at tick 2763, and it halves every 27 ticks. Tanegashima reaches it with no plane change (azimuth corridor 45-165 deg).
- **Do not use** `leo_equatorial` (112 t), `sso_polar` (78 t), `leo_freeflyer` (6.5 t).
- **`meo_ring` is measured safe** at its present 0.29 t: a pod there lost 1% of health in its first 114 ticks (0.008% per tick, close to documented base wear). It earns 2.2 times LEO per transmitter. It needs about 4 tanker flights to reach, so it is a Gate 3 target, not the pilot. Its debris barely decays (0.1% per tick), so a collision there would be permanent: re-check before every deploy.
- **`geo_ring` (2.2 t) is unconfirmed.** No live trace.
- The debris thresholds in the table above are for the 400 km orbits. At MEO the alarm is health-based: any loss above 0.05% per tick over 20 ticks.
- Deploy gate, checked on the launch tick and again on the deploy tick: node debris below 0.05 t, and no impact at the node in the last 30 ticks.

## Expected health loss if the rules are followed

- Clean node: 0.006% per tick documented base wear; none visible in 60 ticks of live data.
- A debris event while deployed, with repack within 3 ticks: about 1-3% per event.
- A debris event with no reaction: a 1 t event costs about 50% of health; 10 t kills.
- Events at `leo_return` so far: ticks 2091, 2420 and about 2589, so one per 170-330 ticks; none since. After a 1 t event the node needs about 115 ticks to fall back to 0.05 t; after 10 t, about 200 ticks. Folder 3 should assume the station earns for 50-70% of ticks.

## What a station must carry

| Item | Rule | Why |
|---|---|---|
| Site autonomy | Bound on the deploy tick, before it is switched on | Unevaded pass costs 14% and adds debris |
| Radiators | Full-duty heat balance at or below 320 K with a 265 K sink | Derating starts at 335-345 K; 395 K costs 28% per tick |
| Power | Generation at least 3x the base load, and stored energy for one dark tick of base load (base kW x 8.64 h) | Heater and evasion need power in eclipse |
| Tanks | Empty | Residual cryogens raise faults and need a cryocooler |
| Shielding | None exists in the catalog | The only defences are node choice and repacking |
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
