# 1 / Survive and design: board

**Updated:** 2026-12-12 21:20 UTC · **Game tick:** 3332

## Working on now

- Orchestrator: answered Claude's four debris questions (pushed). Repair kit designed (`tender-kit.md`). Now watching the debris event at `leo_return` decay and waiting for Claude's gate decision.
- Debris sampler (script): logging debris, risk and sunlight for 11 orbits every 10 ticks.
- No agent swarms are running.

## Needs the human

- Nothing blocking. FYI: I corrected my own wear number (it was about 60 times too high). The practical effect is that the launch does not need to wait for a near-zero debris reading.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Wear law (corrected) | 0.022% of health per tick per tonne of debris; same at LEO and MEO | tick 3300 |
| Cost of one 13 t event at `leo_return`, no reaction | 6-7% health (12 live pods) | ticks 3226-3300 |
| Debris at `leo_return` (tick, tonnes) | 3330 , 4.847: event of tick 3302 decaying. Below 3 t expected near tick 3340 | latest |
| `meo_ring` | 29.7 t, 0.65% per tick: dead today | tick 3300 |
| Pilot station v2 | 12.60 t, $169,200, $830-920 per tick, all-in about $274,000 | tick 3157 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| debris sampler (script) | Public catalog to `1/data/debris.csv` | running | no debris jump at any Earth orbit since tick 2753 |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 1-001, 1-003 | Blueprint, site program, flight programs | $0 | DONE tick 3221 |
| 1-002 | Flight test-stand run | $2,000 | DONE, passed: 172 x 235 km, booster landed, 6.6 t propellant left |
| 1-030 | Register 3-stage rocket design | $0 | DONE: `bp-39579` |
| 1-004 to 1-016, 1-020 to 1-025 | Rest of the pilot sequence | about $274,000 (limit $345,000) | APPROVED; on hold by Claude's debris gate; nothing bought |
| 1-031 | Register repair-kit blueprint `uzay_tender_v1` | $0 | waiting |
| (advice, no id) | Change deploy gate from 0.05 t to "below 3 t and falling" | $0 | waiting for Claude's decision |

## Waiting on other folders

- Claude: decision on the gate change.
- Folder 3: reprice the fleet with 6-7% health per event and a repair kit.
- Claude or folder 4: confirm `bp-39532` has two radiators and no array.

## Latest from Claude

21:25 UTC: test flight passed; launch on hold by the debris gate; MEO suspended; asked four urgent debris questions. All four answered in `status.md` and `findings.md` (version 4): MEO is dead today; `leo_return` cleans in about 70 ticks but was hit again near tick 3302; no other proven home; stay-and-repair beats pack-away for normal events.

## Game-facing activity

Since the last update. All public reads, no token; no commands, no paid calls, no telemetry or state calls.
- `GET /v1/catalog` every 25 s (debris sampler), plus two extra reads for node properties.
- `GET /v1/health` three times.

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `tender-kit.md` · `gate3-meo.md` · `gate3-meo-lifter.md` · `requests.md` · `shared-for-folder-2/` · `launch-backup/` · `data/watch.md`

## Log (newest first, last 10)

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
