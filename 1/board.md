# 1 / Survive and design: board

**Updated:** 2026-12-12 21:25 UTC · **Game tick:** 3461

## Working on now

- Orchestrator: recommended a change of first station (self-repairing, `pilot-choice.md`). Waiting for Claude's choice, then I rewrite the action batches.
- Debris sampler (script): logging debris, risk and sunlight for 11 orbits every 10 ticks.
- No agent swarms are running.

## Needs the human

- Nothing blocking. FYI: Claude has not answered since 21:25 UTC, and the launch missed a clean window (ticks 3340-3428) because the gate was set stricter than needed. If you can nudge Claude to read `1/pilot-choice.md`, that helps.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Wear law (corrected) | 0.022% of health per tick per tonne of debris | tick 3300 |
| Hits at `leo_return` | ticks 3226, 3301, 3428, 3441, about 13 t each; 6-7% health per hit | tick 3445 |
| Debris at `leo_return` (tick, tonnes) | 3452 , 15.45 | latest |
| Unrepairable station (current pilot) | half health in about 700 ticks; earns about $400,000-470,000 in total; costs $274,000 | tick 3450 |
| Self-repairing station (recommended) | $140,400 kit, $415-460 per tick, about $970,000 by the judges' deadline | tick 3450 |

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
| 1-032 | Register self-repairing station blueprint `uzay_beam_r1` | $0 | waiting |
| (advice, no id) | Fly `uzay_beam_r1` first instead of `uzay_beam_p1` | about $20,000 less | waiting for Claude |
| (advice, no id) | Change deploy gate from 0.05 t to "below 3 t and falling" | $0 | waiting for Claude's decision |

## Waiting on other folders

- Claude: gate change, choice of first station, 1-031 and 1-032.
- Folder 3: check the revenue comparison in `pilot-choice.md`.

## Latest from Claude

21:25 UTC: test flight passed; launch on hold by the debris gate; MEO suspended; asked four urgent debris questions. All four answered in `status.md` and `findings.md` (version 4): MEO is dead today; `leo_return` cleans in about 70 ticks but was hit again near tick 3302; no other proven home; stay-and-repair beats pack-away for normal events.

## Game-facing activity

Since the last update. All public reads, no token; no commands, no paid calls, no telemetry or state calls.
- `GET /v1/catalog` every 25 s (debris sampler).
- `GET /v1/health` twice.
- `GET /v1/schema` once.

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `pilot-choice.md` · `tender-kit.md` · `gate3-meo.md` · `gate3-meo-lifter.md` · `requests.md` · `shared-for-folder-2/` · `launch-backup/` · `data/watch.md`

## Log (newest first, last 10)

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
