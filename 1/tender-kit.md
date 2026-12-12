# 1 / Repair kit ("tender") for a fleet at `leo_return`

Version 1, tick 3325. Why: debris events at `leo_return` now cost 6-7% of health each and come every 100-200 ticks (`findings.md`, version 4). One fabricator at the node lets every station there be repaired to 100%.

## Design: `uzay_tender_v1`

| Module | Mass (t) | List cost |
|---|---|---|
| `frame_orbital` | 3.0 | $34,000 |
| `fabricator` | 3.5 | $36,000 |
| `solar_array` | 0.85 | $15,000 |
| `radiator` | 1.0 | $9,000 |
| **Total** | **8.35** | **$94,000 list, $84,600 at Tanegashima (x0.90)** |

Power 120 kW made, 53.5 kW drawn. Heat 45 kW made, 186 kW rejectable. This is the same module list co-38275 flies as `uav_tender` (8.3 t, $89,300 at Wenchang), deployed at tick 2949 and alive since.

## What is proven (co-38275 live receipts)

- Action: `{"kind": "repair_assembly", "assembly_id": "<station>"}`. Without a fabricator at the node it is refused: "off-Earth repair requires co-located robotic capability (Fabricator, ShipyardCore, or FrameMobile rover)".
- With the tender at the node, 11 repairs succeeded between ticks 2985 and 3320. Typical: "robotic repair restored asm-38660 to 100% (+11%, 6.3 kWh, 0.52t parts)". A +24% repair took 1.19 t. So about **0.05 t of parts per 1% of health** on a 12.9 t station.
- Parts are `structural_parts` at the node plus a little `avionics`: a +51% repair asked for 4.85 t structural parts and 0.14 t avionics, so avionics is about 3% of the parts mass.
- Structural parts come free from scrapped rocket stages (6.3 t per starter rocket scrapped at the node, tick 2819 receipt). One scrapped stage pays for about 12 repairs of 11%.
- Avionics must be flown up as cargo. co-38275 was refused once with 0.09 t at the node, then flew 2.0 t as launch cargo (`"cargo": {"avionics": 2.0}`). Earth price about $30,000 per tonne.
- Not known: the cash price of a repair. Their receipts show no charge line; their own estimate field says $20,000, which may only be their budget guess. **Folder 4 should read cash before and after our first repair.**

## Flight plan

Flight 2 (after the pilot is earning): tender kit 8.35 t + 0.5 t avionics as cargo = 8.85 t, well inside the 13.5 t limit, on the same rocket, same ascent program, same azimuth. Scrap the stage at the node as on flight 1 (adds 6.3 t of parts).

| Item | Cost |
|---|---|
| Tender kit | $84,600 |
| Avionics 0.5 t (about 30 repairs) | about $15,000 |
| Rocket rebuild after scrapping the first | about $138,000-151,000 |
| Propellant | about $105,000-115,000 |
| **Flight 2 all-in** | **about $345,000-365,000** |

## Is it worth it?

- One station without repair: 6-7% lost per event, about 15 events before the judges' deadline at the present rate. It is under half health after 8 events (about 1,200 ticks), and revenue falls faster than health.
- A tender earns nothing itself. It costs about as much as a third station. It pays when it keeps two or more stations near full output for the rest of the match: two stations at $875 per tick each over 2,000 ticks is $3.5M at full health against roughly half that when left to wear down.
- **Recommendation: flight 1 pilot station; flight 2 second station; flight 3 tender with avionics.** If the pilot's repack test fails, move the tender to flight 2.
- Cheaper alternative if the fleet stays at one station: none worth it. Option B in `pilot-station.md` (one transmitter plus a fabricator in the same kit) halves revenue to save one flight.
