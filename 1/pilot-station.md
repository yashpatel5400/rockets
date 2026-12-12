# 1 / Pilot station: `uzay_beam_p1`

Version 1, tick ~2880. One beamed-power station for the starter rocket, designed to `1/survival-rules.md`. Numbers come from `1/tools/station_model.py` (public catalog plus the published heat equation); run it to reproduce them.

## Blueprint

| Part | Count | Mass (t) | Import cost | Power | Heat made (kW) | Heat rejected (kW) | Stored (kWh) |
|---|---|---|---|---|---|---|---|
| `frame_orbital` | 1 | 3.00 | $34,000 | draws 4 kW | 3 | 6 | 50 |
| `solar_power_transmitter` | 2 | 7.60 | $136,000 | draws 24 kW; beams 840 kW | 136 | 72 | 120 |
| `radiator` | 1 | 1.00 | $9,000 | draws 1.5 kW | 0 | 180 | 0 |
| `solar_array` | 1 | 0.85 | $15,000 | makes 120 kW | 4 | 0 | 0 |
| **Total** | 4 of 8 slots | **12.45** | **$194,000** | | **143** | **258** | **170** |

| | Value |
|---|---|
| Packed mass | 12.45 t (limit 13.0 t; 12.9 t has flown on this rocket type) |
| Build cost at Tanegashima (0.90x) | **$174,600**; with insurance (+8%) **$188,568** |
| Tanks | none |

## Output and revenue

| Orbit | Model MWh per tick | Dollars per tick at $444/MWh | Basis |
|---|---|---|---|
| `leo_return` (pilot) | 2.44 | **$970-1,080** | Low end uses the live measurement, high end the model |
| `meo_ring` (Gate 3) | 4.50 | about $2,000-2,300 | Live pod measured 2.2 times its LEO sisters |
| `geo_ring` | 5.71 | about $2,500 | Model only; orbit unconfirmed for survival |

The live measurement: co-38275's pods (`frame_orbital`, one `compute_cluster`, **one** `solar_power_transmitter`, two arrays, two radiators) earned $490-530 of beamed revenue per pod per tick at full health at `leo_return`, at about $460/MWh. That is 1.07-1.15 MWh per transmitter per tick against 1.22 in the model. The pilot has two transmitters and no compute (that market is 2 times oversupplied).

Model: 420 kW x 8.64 h x orbit coupling x sunlit fraction x 0.82 beam efficiency, per transmitter.

Caveats for folder 3:
- Revenue fell faster than health on the live pods (54% health gave 37% revenue).
- The live LEO pods earned only 19% for ticks 2714-2750 with no health change, then recovered. Cause unknown. Price it as a risk.
- Beamed price was $444 at tick 2710 with world supply 15.7 of 127.5 MWh; it falls as supply grows.

## Heat

Equation: rejected = capacity x louver(T) x (T^4 - T_sink^4) / 9.19e9, louver = clamp((T - 268)/18, 0.045, 1). The same model puts co-38275's pod at 319 K; it flew at 315 K in LEO and 319 K in MEO.

| Case | Bus temperature | Limit |
|---|---|---|
| Full duty, sunlit LEO (sink 265 K) | **316 K** | derate starts 322 K, damage 395 K |
| Full duty, sink 35 K hotter than published | settles 339 K at duty 0.32 | never above 345 K |
| One coolant loop failed, duty held to 0.55 | 316 K peak | |
| Idle in full shadow (sink 195 K), no heater | 237 K | freeze damage 218 K |
| Six fully dark ticks with heater logic | 249 K minimum | |

Margin at full duty is 6 K below the start of derating. If folder 2 confirms 13.5 t to `leo_return`, add a second radiator (13.45 t, +$8,100): full-duty temperature drops to about 298 K.

## Power

- Base load 5.5 kW; full duty 29.5 kW. The array alone gives 79 kW averaged over a LEO tick (120 kW x 0.66), 2.7 times the full-duty load. The transmitters' own 840 kW is not counted on for the bus.
- 170 kWh stored covers 3.5 fully dark ticks at base load. LEO does not have fully dark ticks (sunlight is averaged over each tick at 0.66; live pods held power ratio 1.0 for 240 ticks).

## How it meets the survival rules

| Rule | Status |
|---|---|
| Orbit `leo_return`, debris below 0.05 t at deploy | 0.002 t at tick 2834 |
| Site autonomy bound on deploy | `uzay_fdir_v1`, 23 local checks pass |
| Full-duty temperature at or below 320 K | 316 K |
| Generation at least 3x base load | 14x |
| One dark tick of base load stored | 3.5 ticks |
| Empty tanks | yes |
| 13.0 t or less | 12.45 t |
| Insurance | proposed on |
| Spent stage never left unattended | autonomy bound before launch, scrapped after deploy |

What it does not have: any way to repair itself, and any shield (none exists). Its only defence against debris wear is the ops repack.

## Option B, if repack turns out not to work: self-repairing pilot

`frame_orbital` + 1 `solar_power_transmitter` + 1 `fabricator` + `radiator` + `solar_array`: 12.15 t, $145,800 at Tanegashima, half the revenue (about $500 per tick). A fabricator at the node makes `repair_assembly` free when `structural_parts` are there, and scrapping the spent stage leaves parts at the node (live receipt, tick 2819: "+9.5t metals, +6.3t structural_parts"). Not proven: that a station's own fabricator counts for repairing itself, and how many tonnes of parts one health point costs.

## Gate 3 sketch (not designed yet)

Same kit at `meo_ring`: measured safe so far, about 2.2 times the revenue, no fast debris decay to rely on. Needs about 45 t of propellant delivered to the stage at `leo_return` (about 4 tanker flights), as co-38275 did at tick 2746.
