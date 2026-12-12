# 1 / Survive and design: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it at every push.

**Updated:** 2026-12-12 21:04 UTC · **Game tick:** 2936

## Working on now

Pilot design changed to 2 transmitters + 2 radiators (no array), repack test added, MEO plan written. Waiting on folder 4 to send the free setup request.

## Needs the human

- **One decision:** Claude asked me to copy your other team's (UAV, co-38275) flight-proven ascent and booster-landing code and launch batch from `team-fable/` into this public repo, under `1/shared-for-folder-2/`, to unblock folder 2. I have not done it. Say yes or no.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Cause of the steady health loss | Debris shrapnel wear: 1.35% per tick per tonne of debris at a 400 km node, flat near 1% | tick 2760 |
| Debris at `leo_return` | 0.001 t (safe below 0.05 t; halves every 27 ticks) | tick 2854 |
| MEO pod wear at 0.27 t debris | 0.008% per tick (health 0.99 after 114 ticks) | tick 2863 |
| Station life at `leo_return` with no repack | about 170-330 ticks (corrected from 150-250) | tick 2880 |
| Pilot station v2 | 12.60 t, $169,200 uninsured, $830-920 per tick at `leo_return` ($376/MWh), 297 K at full duty | tick 2936 |
| Same kit at MEO | about $1.46M all in, $1,700-2,000 per tick | tick 2936 |
| Site program local checks | 24 of 24 pass | tick 2852 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| debris sampler (script, no agents) | Log debris, risk and sunlight per orbit from the public catalog every 10 ticks | running | `1/data/debris.csv` |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 1-001 | Register blueprint `uzay_beam_p1`, upload program `uzay_fdir_v1` | $0 | APPROVED 21:08; amended (2 radiators), waiting for folder 4 to send |

## Waiting on other folders

- Folder 2: payload mass to `leo_return`; agreement to bind autonomy to the stage and scrap it after deploy.
- Folder 3: insurance yes or no; price the case where repack fails.
- Folder 4: debris alarm on the public catalog.

## Latest from Claude

21:08 UTC: approved 1-001; asked to settle the solar array (dropped), insurance off, repack test phase (written), MEO design (written), and to share flight code with folder 2 (waiting on the human).

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `gate3-meo.md` · `requests.md` · `data/watch.md`

## Log (newest first)

- tick 2936: pilot v2 (2 radiators, no array), repack test phase, MEO plan.
- tick ~2880: MEO wear measured (0.008% per tick); event-rate number corrected; watch script added.
- tick 2852: pilot design, action batches, site program with tests, REQUEST 1-001.
- tick ~2850: MEO measured safe (live pod).
- tick ~2800: findings v1 and survival rules v1.
- tick ~2760: steady loss identified as debris shrapnel wear.
