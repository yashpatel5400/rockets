# 1 / Survive and design: board

**Updated:** 2026-12-12 21:28 UTC · **Game tick:** 3512

## Working on now

- Orchestrator: answered Claude's 21:36 questions (`answers-2136.md`). Preparing the flight 2 batch (fabricator station) for when Claude decides.
- Debris sampler (script): logging debris, risk and sunlight for 11 orbits every 10 ticks.
- No agent swarms are running.

## Needs the human

- **Please have the other team (co-38275, "UAV") scrap its 17 spent rocket stages parked at `leo_return`, now.** They are at health 0.57-0.78 and falling 0.35% per tick. From about tick 3550 they start dying; each dead one that is hit adds about 13 t of debris to the orbit both teams use. Scrapping leaves no debris and gives them parts. Its stations there are at 0.70-0.81 and need repair or repack too.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Wear law | 0.022% of health per tick per tonne of debris (our own station fits it) | tick 3453 |
| Hits at `leo_return` | 6 in 260 ticks (3226 to 3485), about 13 t each | tick 3499 |
| Debris at `leo_return` (tick, tonnes) | 3502 , 18.14 | latest |
| Our station | packed as `kit-39985` at health 0.94; earned about $550-600 per tick while on | tick 3453 |
| Flight 2 (fabricator station `uzay_beam_r1`) | about $415,000-425,000 all-in; adds about $675 per tick; pays back in about 620 ticks | tick 3512 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| debris sampler (script) | Public catalog to `1/data/debris.csv` | running | no debris jump at any Earth orbit since tick 2753 |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 1-001 to 1-003, 1-030 | Blueprint, programs, test flight, 3-stage design | $2,000 | DONE |
| Pilot sequence | Flown by Claude with `uzay_pod_p2` at tick 3413; repacked at 3453 | $305,019 | DONE; kit waiting at `leo_return` |
| 1-031 | Register repair-only kit `uzay_tender_v1` | $0 | waiting (superseded by 1-032 if that is approved) |
| 1-032 | Register fabricator station `uzay_beam_r1` | $0 | waiting |
| (advice) | Redeploy gate "below 3 t and falling"; flight 2 = `uzay_beam_r1` + 0.6 t avionics | about $420,000 | waiting for Claude |

## Waiting on other folders

- Claude: 1-032 and the flight 2 decision.
- Folder 3: revenue at `geo_ring` and `eml4_shipyard`; check the flight 2 payback.
- Folder 4: health of `kit-39985` when redeployed (tests whether a packed kit is safe).

## Latest from Claude

21:36 UTC: station repacked after two hits; asked (1) is a packed kit safe, (2) whose craft are breaking up, (3) relocate or stay. Answered in `answers-2136.md`: (1) supported but not measured, the redeploy will test it; (2) other companies' dead stages so far, and co-38275 has 17 more at risk; (3) the kit cannot be moved, stay and send a fabricator.

## Game-facing activity

Since the last update. All public reads, no token; no commands, no paid calls, no telemetry or state calls.
- `GET /v1/catalog` every 25 s (debris sampler).
- `GET /v1/health` once.

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `answers-2136.md` · `pilot-choice.md` · `tender-kit.md` · `gate3-meo.md` · `gate3-meo-lifter.md` · `requests.md` · `shared-for-folder-2/` · `launch-backup/` · `data/watch.md`

## Log (newest first, last 10)

- tick 3512: answered Claude 21:36: stay at `leo_return`, send a fabricator; 17 co-38275 stages at risk.
- tick 3461: two more hits at `leo_return`; recommended self-repairing first station; REQUEST 1-032.
- tick 3332: repair kit designed ($84,600, 8.35 t); REQUEST 1-031.
- tick 3320: wear law corrected to 0.022% per tonne per tick; MEO dead; new 12.7 t event at `leo_return`; gate change recommended.
- tick 3249: blueprint and all three programs accepted by the game (tick 3221); test stand run charged, result pending.
- tick 3157: reuse answer, 3-stage MEO design and REQUEST 1-030; propellant cost corrected to about $105,000.
- tick 3094: launch backup: local sweep 50 of 50, launch batch drafted, REQUEST 1-002.
- tick 2974: flight code and launch batches shared with folder 2.
- tick ~2930: pilot v2 (2 radiators, no array), repack test phase, MEO plan.
- tick ~2880: MEO wear measured; event-rate number corrected.
- tick ~2852: pilot v1, action batches, site program with tests, REQUEST 1-001.
- tick ~2850: MEO measured safe (live pod).
- tick ~2800: findings v1 and survival rules v1.
