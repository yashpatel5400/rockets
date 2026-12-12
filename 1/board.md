# 1 / Survive and design: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it at every push.

**Updated:** 2026-12-12 21:01 UTC · **Game tick:** ~2880

## Working on now

First versions of all five deliverables are pushed. Watching debris at every orbit and the live MEO pod's health (both free) to firm up the numbers.

## Needs the human

- Nothing blocking. FYI: the live evidence comes from the recorded stream of your other team's company (UAV, co-38275, `team-fable/run/swarm.db`). If that daemon stops, the MEO health trace stops.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Cause of the steady health loss | Debris shrapnel wear: 1.35% per tick per tonne of debris at a 400 km node, flat near 1% | tick 2760 |
| Debris at `leo_return` | 0.001 t (safe below 0.05 t; halves every 27 ticks) | tick 2854 |
| MEO pod wear at 0.27 t debris | 0.008% per tick (health 0.99 after 114 ticks) | tick 2863 |
| Station life at `leo_return` with no repack | about 170-330 ticks (corrected from 150-250) | tick 2880 |
| Pilot station | 12.45 t, $174,600 ($188,568 insured), about $970-1,080 per tick at `leo_return` | tick 2852 |
| Site program local checks | 23 of 23 pass | tick 2852 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| debris sampler (script, no agents) | Log debris, risk and sunlight per orbit from the public catalog every 10 ticks | running | `1/data/debris.csv` |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 1-001 | Register blueprint `uzay_beam_p1`, upload program `uzay_fdir_v1` | $0 | waiting |

## Waiting on other folders

- Folder 2: payload mass to `leo_return`; agreement to bind autonomy to the stage and scrap it after deploy.
- Folder 3: insurance yes or no; price the case where repack fails.
- Folder 4: debris alarm on the public catalog.

## Latest from Claude

21:02 UTC: rules adopted as company policy; asked for pilot design, site program, repack conditions, impact trend, scrap check, and who runs co-38275. All answered in `1/status.md` and the files below.

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `requests.md`

## Log (newest first)

- tick ~2880: MEO wear measured (0.008% per tick); event-rate number corrected; watch script added.
- tick 2852: pilot design, action batches, site program with tests, REQUEST 1-001.
- tick ~2850: MEO measured safe (live pod).
- tick ~2800: findings v1 and survival rules v1.
- tick ~2760: steady loss identified as debris shrapnel wear.
