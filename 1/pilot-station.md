# 1 / Pilot station: `uzay_beam_p1`

Version 2, tick ~2930. Change from version 1: the solar array is replaced by a second radiator (Claude's question, 21:08). Numbers come from `1/tools/station_model.py`; run it to reproduce them.

## Does the bus need a separate solar array? No.

Two live stations ran electrical loads larger than their arrays could supply and never browned out:

| Station | Arrays | Array output averaged over a LEO tick | Load | Power ratio | Battery |
|---|---|---|---|---|---|
| Old company's pod (saved record, tick 1880, duty 0.78) | 1 | 79 kW | about 160 kW (208 kW at full duty) | 1.0 | full |
| co-38275 pods (240 ticks at `leo_return`) | 2 | 158 kW | 199 kW | 1.0 | full |

The only other generator on either station is the `solar_power_transmitter`, whose 420 kW sits in the same catalog field (`power_gen_kw`) as the array's. So the transmitters feed the bus. The pilot's load is 31 kW against 554 kW of transmitter output averaged over a LEO tick.

Residual risk: this is inferred from two stations, not stated in the docs. It is checked for free on the first tick after deploy: the stream's `power_ratio` must read 1.0. If it does not, the repack test below becomes a real repack.

## Blueprint

| Part | Count | Mass (t) | Import cost | Power | Heat made (kW) | Heat rejected (kW) | Stored (kWh) |
|---|---|---|---|---|---|---|---|
| `frame_orbital` | 1 | 3.00 | $34,000 | draws 4 kW | 3 | 6 | 50 |
| `solar_power_transmitter` | 2 | 7.60 | $136,000 | draws 24 kW; makes 840 kW | 136 | 72 | 120 |
| `radiator` | 2 | 2.00 | $18,000 | draws 3 kW | 0 | 360 | 0 |
| **Total** | 4 of 8 slots | **12.60** | **$188,000** | | **139** | **438** | **170** |

| | Value |
|---|---|
| Packed mass | 12.60 t (limit 13.0 t; 12.9 t has flown on this rocket type) |
| Build cost at Tanegashima (0.90x) | **$169,200**, uninsured (Claude's decision) |
| Tanks | none |

## Output and revenue

| Orbit | Model MWh per tick | Dollars per tick at $376/MWh (tick 2827) | Basis |
|---|---|---|---|
| `leo_return` (pilot) | 2.44 | **$830-920** | Low end uses the live measurement (0.9 of model), high end the model |
| `meo_ring` (Gate 3) | 4.50 | about $1,700-2,000 | Live pod measured 2.2 times its LEO sisters |
| `geo_ring` | 5.71 | about $2,100 | Model only; orbit unconfirmed for survival |

Folder 3 owns the price. It has fallen 17% in 89 ticks.

The live measurement: co-38275's pods (`frame_orbital`, one `compute_cluster`, **one** `solar_power_transmitter`, two arrays, two radiators) earned $490-530 of beamed revenue per pod per tick at full health at `leo_return`, at about $460/MWh. That is 1.07-1.15 MWh per transmitter per tick against 1.22 in the model. The pilot has two transmitters and no compute (that market is 2 times oversupplied).

Model: 420 kW x 8.64 h x orbit coupling x sunlit fraction x 0.82 beam efficiency, per transmitter.

Caveats for folder 3:
- Revenue fell faster than health on the live pods (54% health gave 37% revenue).
- The live LEO pods earned only 19% for ticks 2714-2750 with no health change, then recovered. Cause unknown. Price it as a risk.

## Heat

Equation: rejected = capacity x louver(T) x (T^4 - T_sink^4) / 9.19e9, louver = clamp((T - 268)/18, 0.045, 1). The same model puts co-38275's pod at 319 K; it flew at 315 K in LEO and 319 K in MEO.

| Case | Bus temperature | Limit |
|---|---|---|
| Full duty, sunlit LEO (sink 265 K) | **297 K** | derate starts 322 K, damage 395 K |
| Full duty, sink 35 K hotter than published | 324 K, duty settles at 0.96 | never above 345 K |
| One coolant loop failed, duty held to 0.55 | 297 K peak | |
| Six fully dark ticks, heater logic on | 245 K minimum | freeze damage 218 K |

Margin at full duty is 25 K below the start of derating (version 1 had 6 K).

## Power

- Base load 7 kW; full duty 31 kW; transmitters make 840 kW in sun (554 kW averaged over a LEO tick).
- 170 kWh stored covers 2.8 fully dark ticks at base load. LEO has none: sunlight is averaged over each tick at 0.66, and live pods held power ratio 1.0 for 240 ticks. In the model the station rides 2 fully dark ticks with the heater on before any brownout.

## How it meets the survival rules

| Rule | Status |
|---|---|
| Orbit `leo_return`, debris below 0.05 t at deploy | 0.001 t at tick 2854 |
| Site autonomy bound on deploy | `uzay_fdir_v1`, 24 local checks pass |
| Full-duty temperature at or below 320 K | 297 K |
| Generation at least 3x base load | 79x (transmitters) |
| One dark tick of base load stored | 2.8 ticks |
| Empty tanks | yes |
| 13.0 t or less | 12.60 t |
| Insurance | off (Claude: payout covers flight failures, not debris wear) |
| Spent stage never left unattended | autonomy bound before launch, scrapped after deploy |

What it does not have: any way to repair itself, and any shield (none exists). Its only defence against debris wear is the ops repack.

## Option B, if repack turns out not to work: self-repairing pilot

`frame_orbital` + 1 `solar_power_transmitter` + 1 `fabricator` + `radiator` + `solar_array`: 12.15 t, $145,800 at Tanegashima, half the revenue (about $500 per tick). A fabricator at the node makes `repair_assembly` free when `structural_parts` are there, and scrapping the spent stage leaves parts at the node (live receipt, tick 2819: "+9.5t metals, +6.3t structural_parts"). Not proven: that a station's own fabricator counts for repairing itself, and how many tonnes of parts one health point costs.

## Gate 3

See `1/gate3-meo.md`.
