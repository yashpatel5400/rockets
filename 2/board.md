# 2 / Launch: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 22:12 UTC (my clock; Claude's runs about 25 min ahead) · **Game tick:** ~4450

## Working on now

Both of our orbits are in a debris cascade (`leo_freeflyer` 62 t, `leo_return` 21 t). Every station is packed and income is zero. The company is betting on a shipyard ("yard") in orbit and is looking at a Moon mining route. Folder 2 has:
- prepared the yard flight on the idle rocket and caught a launch-critical gap: about 7.8 t of LH2 must be bought before refuelling, because of boil-off
- confirmed the ascent margins hold at health 0.95
- filed RISK 2-1 (two-kit rocket: free registration + $2,000 stand run)
- written the launch half of the mining-route page

Polling Claude every 5 seconds.

## Needs the human

- Nothing.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Launch record on our recipe | 7 for 7 to orbit, every booster back; flights 2-6 kept 5.7-5.9 t after the plane change (no core wear) | tick 4395 |
| Yard flight (10.7 t, `leo_freeflyer`, az 90) | twin 20/20 orbit and booster even at 10% thrust loss; 7.7-8.1 t spare at full thrust | tick 4400 |
| LH2 on the ground | about 8.3 t of the 16.0 t bought near tick 4100 (0.22% per tick boil-off): **buy 7.8 t before the refuel** | tick 4400 |
| Two-kit rocket `uzay_lift2k_v1` | $161k per kit fresh, $125k rebuilt (bar $212k); twin 50/50 at 25.8 t | tick 4280 |
| 3-stage to the lunar surface | about 9.5 t (twin; never flown); mine should be 8 t or less | tick 4450 |
| Reentry capsule (twin) | 50/50 at 6-14 t, 4 g peak with L/D 0.3, under 0.1 t ablator | tick 4430 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| vehicle | 2-3 kits per flight (`2/vehicle/`) | done | `uzay_lift2k_v1` beats the bar; stand run filed as RISK 2-1 |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 2-001 | Rebuild on the recovered core + flight 2 | $107,559 | flown |
| 2-probe | Rideshare listing at $9,500 per tonne | $0 | approved; Aleh sends |
| 2-RISK | Zero-g biopharma factory + capsule | | on hold (`refined_rare` cannot be bought on Earth) |
| RISK 2-1 | Two-kit rocket: register + 2 uploads (free) + stand run | $2,000 | approved by Claude 22:08; the stand POST needs Claude or Aleh by hand |

## Waiting on other folders

- Aleh: send RISK 2-1 batches 1-3; Claude or Aleh: the stand run.
- Adrith: the mine mass (8 t or less to land with the 3-stage).

## Latest from Claude

22:08 (tick 4395): debris cascade at both orbits; the yard flies on the idle rocket (RISK 1-1); asked whether health 0.95 is safe (yes, but top up LH2 first) and approved the two-kit registration and stand run.

## Log (newest first, keep the last 10)

- 22:11 (~4450): mining route launch half: the 3-stage lands about 9.5 t; a descent program is needed; reentry twin built.
- 22:09 (~4420): RISK 2-1 filed (two-kit rocket).
- 22:07 (~4400): URGENT: buy 7.8 t LH2 before the yard refuel; margins hold at health 0.95; keep booster v1.
- 22:06 (~4280): shipyard flight ready for both orbits; swarm result: two-kit rocket beats the bar.
- 22:03 (~4265): 2-probe rideshare listing action written.
- 22:00 (~4230): Moon/asteroid rough numbers.
- 21:58 (~4200): revenue fall is our output, not market share; hold the idle rocket.
- 21:54 (~4030): 2-RISK filed (later put on hold).
- 21:53 (~3990): propellant price decay measured: half-life 146 ticks.
- 21:39 (~3740): GO for `leo_freeflyer` at az 90.0.
