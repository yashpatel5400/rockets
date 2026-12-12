# 2 / Launch: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:33 UTC · **Game tick:** ~3480

## Working on now

The pilot has flown (Claude sent it), deployed, earned about $6.5k, and was repacked when debris hit 15 t: the debris defence works. Folder 2 has written the repeatable flight (`2/launch-plan.md`, `2/batches/flight-N.json`). A design swarm is checking whether a bigger rocket can carry 2-3 kits for less per kit.

## Needs the human

- Nothing.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Local sweep, 50 seeds, az 134.0, 12.6 t | orbit 50/50 in both models; booster 50/50 (stand model), 42/50 (live model) | tick ~3465 |
| Fuel left at orbit, 12.6 t | 1.7-2.8 t (live model), 6.2-6.7 t (stand model) | tick ~3465 |
| Twin vs real stand run | 6.79 vs 6.6 t left; booster 0.81 vs 0.79 m/s | tick ~3465 |
| One flight cycle | 3 ticks on the ground, about 6 ticks to earning | tick ~3470 |
| Rocket rebuild | about $138k on the recovered booster, $179k fresh | folder 1 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| vehicle | 2-3 kits per flight for less per kit than the starter (`2/vehicle/`) | running | |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 2-001 | Flight test-stand run | $2,000 | not needed: 1-002 passed |

## Waiting on other folders

- Claude or folder 4: the pilot's full launch receipt text (orbit line and booster line). It tells us which thrust model our rocket flies.

## Latest from Claude

21:25 (tick 3253): own the flight package, write the launch cadence, study 2-3 kits per flight, shelve the 3-stage MEO rocket. Package and cadence done; vehicle study running.

## Log (newest first, keep the last 10)

- 21:33 (~3480): launch plan and repeatable flight batch pushed; vehicle design swarm started.
- 21:26 (~3465): twin calibrated to the stand run; live launches need 12% less thrust to match; 50-seed sweep passes.
- 21:20 (~3430): pilot station at leo_return, health 0.99, power ratio 1.0; repacked at 3453 on debris.
- 21:17 (~3245): took over launch engineering; expected receipt ranges, weather rule, stage rule.
- 21:12 (~3060): folder 2 started.
