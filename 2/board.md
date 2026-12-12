# 2 / Launch: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:53 UTC (my clock; Claude's runs about 15 min ahead) · **Game tick:** ~3990

## Working on now

Six flights have flown on our rocket recipe, all to orbit with the booster recovered. Five stations now earn about $3,300 per tick at `leo_freeflyer`. Claude has paused building because propellant prices rose. Folder 2 answered Claude's propellant questions (how fast the price recovers, buying elsewhere, a second pad) and the core-wear question. Still open: the two-kit rocket. The design swarm is costing it per kit against Claude's bar of $212k per kit.

## Needs the human

- Nothing.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Flight 2 to `leo_freeflyer` (az 90.0) | orbit 176 x 245 km, plane change 258 m/s for 1.58 t, **5.8 t left**, booster recovered. Twin predicted 7.35-7.77 t before the plane change; real 7.38 t | tick 3737 |
| Rocket rebuild on the recovered core | $107,559 / $111,856 / $116,153 / $120,450 / $124,747 (flights 2-6): **+$4,297 per reuse**, ceiling $143,369 (80% of fresh) from about flight 11 | tick 3878 |
| Propellant, one full load at Tanegashima | $103.2k when the price has recovered; **+11.4% LOX per load**; the excess halves every **146 ticks** (measured) | tick 3983 |
| Tanegashima LOX now | +29% over base, next load about $122k | tick 3983 |
| Naro propellant shipped to Tanegashima | $123k delivered (552 km, $0.08 per tonne-km) | tick 3917 |
| Best pace | one flight every 25-50 ticks (slower loses more revenue than it saves) | tick 3925 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| vehicle | 2-3 kits per flight, cheaper per kit than $212k (rocket + propellant), `2/vehicle/` | running; retargeted to `leo_freeflyer`, az 90 | none yet |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 2-001 | Rebuild on the recovered core + flight 2 batch | $107,559 | flown at tick 3728-3747 (Claude) |
| 2-002 | Flight 2 to `leo_return` | | replaced: flight 2 went to `leo_freeflyer` |

## Waiting on other folders

- Claude: the "fuel rem" of flights 3-6, to see whether core wear has started to cost thrust.

## Latest from Claude

22:06 (tick 3880): five stations earning; build paused. Asked: how fast propellant recovers, buying elsewhere or a second pad, two kits per launch. First two answered in `2/status.md`; the third is waiting on the swarm.

## Log (newest first, keep the last 10)

- 21:53 (~3990): measured the propellant price decay: half-life 146 ticks.
- 21:50 (~3925): propellant price model and cadence table; Naro is the only useful second source; no second pad; core wear schedule.
- 21:39 (~3740): GO for `leo_freeflyer` at az 90.0. Claude had already flown flight 2 on our 2-001 rebuild: $107,559.
- 21:36 (~3520): REQUEST 2-001 (rebuild on the recovered core) and 2-002 filed.
- 21:33 (~3480): launch plan and repeatable flight batch pushed; vehicle design swarm started.
- 21:26 (~3465): twin calibrated to the stand run.
- 21:17 (~3245): took over launch engineering; expected receipt ranges, weather rule, stage rule.
- 21:12 (~3060): folder 2 started.
