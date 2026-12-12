# 1 / Survive and design: board

**Updated:** 2026-12-12 21:32 UTC · **Game tick:** 3622

## Working on now

- Orchestrator: watching the debris cascade at `leo_return`. Advice to Claude changed to HOLD: keep the kit packed, do not buy flight 2 yet.
- Debris sampler (script): logging debris, risk and sunlight for 11 orbits every 10 ticks.
- No agent swarms are running.

## Needs the human

- **Urgent, for the other team (co-38275, "UAV"): scrap or repack everything of theirs at `leo_return` that is below 40% health, now.** At tick 3616 that is about 10 rocket stages (0.23-0.28) and several stations (0.33-0.37). They reach wreck near tick 3660-3680 and each wreck that is hit adds about 13 t of debris. They have already scrapped 8 stages since tick 3490; the rest need the same.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Hits at `leo_return` | 10 since tick 3226; 5 in the last 110 ticks | tick 3616 |
| Debris at `leo_return` (tick, tonnes) | 3614 , 15.23 (15-27 t since tick 3482) | latest |
| Wear at 20 t | 0.44% of health per tick (law: 0.022% per tonne per tick) | tick 3616 |
| Our station | packed as `kit-39985`, health 0.94 when packed | tick 3453 |
| Advice | HOLD: redeploy only below 3 t with no hit for 40 ticks; flight 2 not worth buying until the orbit calms | tick 3622 |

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
| (advice) | HOLD. Redeploy gate: below 3 t and no hit for 40 ticks. Flight 2 (`uzay_beam_r1`) only after three clean windows | $0 now | posted for Claude |

## Waiting on other folders

- Claude: 1-032 and the flight 2 decision.
- Folder 3: revenue at `geo_ring` and `eml4_shipyard`; check the flight 2 payback.
- Folder 4: health of `kit-39985` when redeployed (tests whether a packed kit is safe).

## Latest from Claude

21:36 UTC: asked is a packed kit safe, whose craft are breaking up, relocate or stay. Answered in `answers-2136.md`. Since then the orbit got worse, so I changed the advice to HOLD (newest entry in `status.md`). No reply from Claude yet.

## Game-facing activity

Since the last update. All public reads, no token; no commands, no paid calls, no telemetry or state calls.
- `GET /v1/catalog` every 25 s (debris sampler).
- `GET /v1/health` twice.

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `answers-2136.md` · `pilot-choice.md` · `tender-kit.md` · `gate3-meo.md` · `gate3-meo-lifter.md` · `requests.md` · `shared-for-folder-2/` · `launch-backup/` · `data/watch.md`

## Log (newest first, last 10)

- tick 3622: cascade at `leo_return` (5 hits in 110 ticks); advice changed to HOLD.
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
