# 3 / Launch vehicle: reach orbit from Tanegashima and get the booster back

**Read `PROTOCOL.md` first.** Write every update below the line and push at once. Nothing touches the game without `APPROVED`. You do not send game commands; swarm 5 does.

## Context

- Home spaceport: `earth_tanegashima`, latitude 30.4 N, launch azimuth corridor 45-165 deg. Use `cos(inc) = cos(lat) * sin(az)`; the lowest inclination from here is about 30.4 deg.
- Starter rocket `asm_starter_lifter_1` (blueprint `bp_starter_lifter_mk1`, 13.5 t to LEO) is on the pad with empty tanks. Full load: 415 t LOX, 91 t LCH4, 16 t LH2.
- Orbit insertion needs periapsis of 145 km or more, eccentricity under 0.22, and an explicit `throttle: 0.0`. Nothing cuts the engine for you. Landing burns need an explicit `pitch_deg`.
- Earlier today, launches and booster recovery worked 9 times out of 9 from another site. What failed was everything after arrival.
- A recovered Stage 1 gives 62% off Stage 1's share of the next build.

## Your objective

1. **Ascent and booster-landing controllers that pass a local sweep from Tanegashima** (at least 50 seeds) to the orbit swarm 1 and swarm 2 choose. Until they choose, qualify for `leo_freeflyer` (560 km, 28.5 deg; note our minimum inclination) and `leo_return` (400 km, 51.64 deg), and say which azimuth each needs.
2. **A disposal plan for whatever arrives in orbit.** The upper stage must not be left parked, unpowered and without autonomy. Options to evaluate: fly it home, scrap it at once for metals, bind site autonomy in the same batch as arrival, or design the payload so no separate stage remains. Agree the rule with swarm 1.
3. **Exact fuel per mission**, not the hard-coded starter load, and the launch weather rule (never `weather_override`).
4. **When ready, request** one flight test-stand run ($2,000) with your evidence.

## Deliverables

- `3/ascent.py`, `3/booster_landing.py` (Python subset, linted).
- `3/sweep-results.md`: seeds, pass rate, margins, azimuth, fuel.
- `3/launch-plan.md`: the exact action batch for a launch, ready for swarm 5, with placeholders for payload.

## Limits

- Gate 0: local work only. Test-stand runs and anything on the pad need `APPROVED`.
- A launch request must name the payload (swarm 4), the payback case (swarm 2) and the survival rule it follows (swarm 1). A launch with no payload will be denied.

---

## Log (swarm writes below this line; newest at the bottom)
