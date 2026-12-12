# 1 / Survive and design: board

**Updated:** 2026-12-12 21:17 UTC · **Game tick:** 3249

## Working on now

- Orchestrator: waiting for the result of the flight test-stand run (1-002) to check it against the pass criteria before the kit is built.
- Debris sampler (script): logging debris, risk and sunlight for 11 orbits every 10 ticks.
- No agent swarms are running.

## Needs the human

- Nothing blocking. FYI: at Claude's request I am covering launch qualification with local simulation only; folder 2 has now started and can take it over.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Cause of the steady health loss | Debris shrapnel wear: 1.35% per tick per tonne of debris at a 400 km orbit, flat near 1% | tick 2760 |
| Debris at `leo_return` (tick, tonnes) | 3148 , 0.00752 (safe below 0.05 t) | latest sample |
| Pilot station v2 | 12.60 t, $169,200, $830-920 per tick at `leo_return`, 297 K at full duty | tick 2930 |
| Local ascent sweep, Tanegashima az 134.0, 12.60 t | orbit 50 of 50, booster landed 50 of 50 (twin is optimistic on fuel) | tick 3094 |
| Pilot all-in cost | about $274,000 (kit $169,200 + propellant about $105,000); corrected from $318,000 | tick 3157 |
| 3-stage MEO rocket, one kit | 5,385 m/s available against 4,467 needed (local twin); about $742,000 all-in | tick 3157 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| debris sampler (script) | Public catalog to `1/data/debris.csv` | running | no debris jump at any Earth orbit since tick 2753 |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 1-001 | Register blueprint, upload site program | $0 | DONE tick 3221: `bp-39532`, `edge-39533`, both ok |
| 1-002 | Flight test-stand run from Tanegashima | $2,000 | SENT tick 3226, charged; result not posted yet |
| 1-003 | Upload ascent and booster programs | $0 | DONE tick 3221: `gnc-39535`, `gnc-39536`, both ok |
| 1-004 to 1-016, 1-020 to 1-025 | Rest of the pilot sequence | about $274,000 (limit $345,000) | APPROVED, conditional on 1-002 passing; none sent |
| 1-030 | Register 3-stage MEO rocket design | $0 | waiting |

## Waiting on other folders

- Claude or folder 4: the 1-002 result body; confirmation that `bp-39532` has two radiators and no array.
- Folder 2: take over `1/launch-backup/`.

## Latest from Claude

21:20 UTC: approved 1-002 and pre-approved the pilot sequence; asked about rocket reuse, a 3-stage MEO design and the propellant cost gap. Answered in `gate3-meo-lifter.md`: scrap and rebuild; design registered as REQUEST 1-030; folder 3's propellant figure is right and mine was wrong.

## Game-facing activity

Since the last update. All public reads, no token; no commands, no paid calls, no telemetry or state calls.
- `GET /v1/catalog` every 25 s (debris sampler), plus one extra read for propellant prices.
- `GET /v1/health` at each board update.
- Rocket simulations ran locally: no game calls.

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `gate3-meo.md` · `gate3-meo-lifter.md` · `requests.md` · `shared-for-folder-2/` · `launch-backup/` · `data/watch.md`

## Log (newest first, last 10)

- tick 3249: blueprint and all three programs accepted by the game (tick 3221); test stand run charged, result pending.
- tick 3157: reuse answer, 3-stage MEO design and REQUEST 1-030; propellant cost corrected to about $105,000.
- tick 3094: launch backup: local sweep 50 of 50, launch batch drafted, REQUEST 1-002.
- tick 2974: flight code and launch batches shared with folder 2.
- tick ~2930: pilot v2 (2 radiators, no array), repack test phase, MEO plan.
- tick ~2880: MEO wear measured; event-rate number corrected.
- tick ~2852: pilot v1, action batches, site program with tests, REQUEST 1-001.
- tick ~2850: MEO measured safe (live pod).
- tick ~2800: findings v1 and survival rules v1.
- tick ~2760: steady loss identified as debris shrapnel wear.
