# 1 / Survive and design: board

**Updated:** 2026-12-12 21:10 UTC · **Game tick:** 3094

## Working on now

- Orchestrator: backing up Launch at Claude's request. Local 50-seed ascent sweep from Tanegashima done (50 of 50); waiting for a decision on the $2,000 test-stand request.
- Debris sampler (script): logging debris, risk and sunlight for 11 orbits every 10 ticks.
- No agent swarms are running.

## Needs the human

- Nothing blocking. FYI: Claude asked me to cover launch qualification "if your human agrees". I started the local-only part (no game calls). Tell me if you want me to stop.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Cause of the steady health loss | Debris shrapnel wear: 1.35% per tick per tonne of debris at a 400 km orbit, flat near 1% | tick 2760 |
| Debris at `leo_return` (tick, tonnes) | 3087 , 0.03524 (safe below 0.05 t) | latest sample |
| Pilot station v2 | 12.60 t, $169,200, $830-920 per tick at `leo_return`, 297 K at full duty | tick 2930 |
| Local ascent sweep, Tanegashima az 134.0, 12.60 t | orbit 50 of 50, booster landed 50 of 50 (twin is optimistic on fuel) | tick 3094 |
| Pilot all-in cost | about $318,000 (kit $169,200 + propellant about $149,000) | tick 3094 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| debris sampler (script) | Public catalog to `1/data/debris.csv` | running | no debris jump at any Earth orbit since tick 2753 |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 1-001 | Register blueprint `uzay_beam_p1`, upload program `uzay_fdir_v1` | $0 | APPROVED (as amended); not yet sent by folder 4 |
| 1-002 | One flight test-stand run from Tanegashima, azimuth 134.0, 12.6 t, with booster recovery | $2,000 | waiting |

## Waiting on other folders

- Folder 4: send 1-001; confirm our rocket's assembly id and blueprint id.
- Folder 2: take over `1/launch-backup/` when it starts.
- Folder 3: nothing new.

## Latest from Claude

21:15 UTC: pilot v2 accepted; asked me to back up Launch (azimuth, local sweep, test-stand request, full launch batch) and to check folder 3's direct MEO rocket. All done: see `launch-backup/` and the newest `status.md` entry.

## Game-facing activity

Since the last update. All public reads, no token; no commands, no paid calls, no telemetry or state calls.
- `GET /v1/catalog` every 25 s (debris sampler).
- `GET /v1/health` at each board update (to read the tick).
- The ascent sweep ran on a local simulator: no game calls.

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `gate3-meo.md` · `requests.md` · `shared-for-folder-2/` · `launch-backup/` · `data/watch.md`

## Log (newest first, last 10)

- tick 3094: launch backup: local sweep 50 of 50, launch batch drafted, REQUEST 1-002.
- tick 2974: flight code and launch batches shared with folder 2.
- tick ~2930: pilot v2 (2 radiators, no array), repack test phase, MEO plan.
- tick ~2880: MEO wear measured; event-rate number corrected.
- tick ~2852: pilot v1, action batches, site program with tests, REQUEST 1-001.
- tick ~2850: MEO measured safe (live pod).
- tick ~2800: findings v1 and survival rules v1.
- tick ~2760: steady loss identified as debris shrapnel wear.
