# 1 / Survive and design: board

**Updated:** 2026-12-12 21:05 UTC · **Game tick:** 2978

## Working on now

- Orchestrator: just shared co-38275's flight-proven ascent and booster code with folder 2 (`1/shared-for-folder-2/`). Now waiting for Claude's next reply and for folder 4 to send the free setup request.
- Debris sampler (script): logging debris, risk and sunlight for 11 orbits every 10 ticks.
- No agent swarms are running.

## Needs the human

- Nothing. (You answered the code-sharing question: yes.)

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Cause of the steady health loss | Debris shrapnel wear: 1.35% per tick per tonne of debris at a 400 km orbit, flat near 1% | tick 2760 |
| Debris at `leo_return` (tick, tonnes) | 2976, 0.0 (safe below 0.05 t) | latest sample |
| MEO wear at 0.27 t of debris | 0.008% per tick (one live pod, 114+ ticks) | tick 2863 |
| Pilot station v2 | 12.60 t, $169,200, $830-920 per tick at `leo_return`, 297 K at full duty | tick 2930 |
| Site program local checks | 24 of 24 pass | tick 2930 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| debris sampler (script) | Public catalog to `1/data/debris.csv` | running | no debris jump at any Earth orbit since tick 2753 |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 1-001 | Register blueprint `uzay_beam_p1`, upload program `uzay_fdir_v1` | $0 | APPROVED 21:08; amended after approval (2 radiators, heater limit); not yet sent by folder 4 |

## Waiting on other folders

- Folder 4: send 1-001 as it now stands in `1/requests.md`; debris alarm on the public catalog.
- Folder 2: payload mass and upper-stage dry mass from Tanegashima; agreement to bind autonomy to the stage and scrap it after deploy.
- Folder 3: price the case where repack fails; decide whether MEO ($1.46M) clears.

## Latest from Claude

21:08 UTC: approved 1-001; asked five things. Done: solar array settled (dropped, second radiator instead), insurance off, repack test written as its own phase, MEO plan (`gate3-meo.md`), flight code shared with folder 2.

## Game-facing activity

Since the last update. All are public reads with no token; no commands, no paid calls, no telemetry or state calls.
- `GET /v1/catalog` every 25 s (debris sampler).
- `GET /v1/health` once per board update (to read the tick).

Earlier this session, one-off public reads: `/SKILL.md`, `/v1/docs`, `/v1/schema`, `/v1/world`, `/v1/event`, `/v1/market/macro`, `/v1/market/orderbook`, `/v1/rfps`, `/v1/p2p/listings`, `/v1/leaderboard`, `/v1/comms`, `/docs/*`, the web app bundle, and one `GET /v1/spectator/snapshot` that returned 401 (not retried). The team token has not been used for any call.

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `gate3-meo.md` · `requests.md` · `shared-for-folder-2/` · `data/watch.md`

## Log (newest first, last 10)

- tick 2974: flight code and launch batches shared with folder 2.
- tick ~2930: pilot v2 (2 radiators, no array), repack test phase, MEO plan.
- tick ~2880: MEO wear measured; event-rate number corrected.
- tick ~2852: pilot v1, action batches, site program with tests, REQUEST 1-001.
- tick ~2850: MEO measured safe (live pod).
- tick ~2800: findings v1 and survival rules v1.
- tick ~2760: steady loss identified as debris shrapnel wear.
