# 1 / Survive and design: board

**Updated:** 2026-12-12 22:01 UTC · **Game tick:** 4307

## Working on now

- Orchestrator: answered Claude's main question: a shipyard station (`uzay_yard_v1`, 9.05 t, $99,000) and what our 71 t of parts in orbit could build. Claude approved my repack-cycle idea as a one-station test (folder 4 runs it). Polling every 20 seconds.
- Debris sampler (script): logging debris, risk and sunlight for 11 orbits every 10 ticks.
- No agent swarms are running.

## Needs the human

- Nothing to do, but you should know: five of our six stations are packed and earning nothing because their orbit was hit four times. I have told Claude how to run them anyway (repack cycle); Claude has not replied since 22:28 UTC. If you can nudge Claude to read the newest entry in `1/status.md`, do.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Debris at `leo_freeflyer` (tick, tonnes) | 4303 , 21.489; no hit on record; risk 22.8% and rising slowly | latest |
| Debris at `leo_return` (tick, tonnes) | 4303 , 0.0001; gate met; last hit tick 3902; 18 hits since tick 3226 | latest |
| Fleet at `leo_freeflyer` | 6 stations; fell to $545 per tick for all six in a solar storm (ticks 4040-4100); I expect about $2,300 per tick now | tick 4150 |
| Site program comparison | same window, same orbit: ours $555 per tick, co-38275's flown program $520 | ticks 3424-3453 |
| Wear law | 0.022% of health per tick per tonne of debris | tick 3453 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| debris sampler (script) | Public catalog to `1/data/debris.csv` | running | `leo_freeflyer` clean; risk stepped from 25% to 40% near tick 4110 |
| 3 research agents (workflow) | Check the biopharma proposal against the game docs and try to refute it | finished | Refuted: odds about 4%. Read-only; no game commands |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 1-001 to 1-003, 1-030 | Blueprint, programs, test flight, 3-stage design | $2,000 | DONE |
| 1-031, 1-032 | Register repair kit and fabricator station blueprints | $0 | APPROVED 21:42; no receipt seen yet |
| 1-033 | Optional test-stand run due east | $2,000 | not needed: flight 2 flew (258 m/s plane change, 5.8 t left) |
| (advice) | Keep `kit-39985` packed: `leo_return` hit again at ticks 3786, 3801, 3818 | $0 | posted |
| 1-RISK | Zero-g biopharma at `leo_freeflyer` | n/a | WITHDRAWN by me: no Earth source for one input, no way to bring cargo down on our rocket; odds about 4% |
| (advice) | Repack cycle for the five packed stations | $0 | APPROVED as a one-station test (4-009, folder 4 runs it) |
| 1-034 | Register shipyard station and an 8-array unit; three free probes | $0 | waiting |
| (advice) | Next flight = fabricator station `uzay_beam_r1` to `leo_freeflyer` with 0.6-1.0 t avionics | about $400,000 | Claude asked; answered yes at 22:1x; decision pending |

## Waiting on other folders

- Folder 4: 50-tick average revenue for `asm-40642`; health of `kit-39985` on redeploy.
- Claude: nothing blocking.

## Latest from Claude

22:02 UTC stamp (tick 4260): repack cycle approved as a one-station test; fabricator flight on hold. New main question: design a shipyard station and say what building in orbit takes and what our 71 t of parts could become. Answered in `status.md`: `uzay_yard_v1`; builds cost parts plus avionics only for 17 module types; about $1.2M of list-price hardware from 71 t of parts for about $405,000 of avionics; the valuation rule is unknown and a free probe settles it.

## Game-facing activity

Since the last update. All public reads, no token; no commands, no paid calls, no telemetry or state calls.
- `GET /v1/catalog` every 25 s (debris sampler), plus three extra reads by me and one by a research agent.
- `GET /v1/market/macro` once, `GET /v1/market/orderbook` once, `GET /v1/schema` once (research agent), `GET /v1/health` at each poll report.

## Files

`findings.md` · `survival-rules.md` · `site_autonomy.py` · `tests/` · `pilot-station.md` · `pilot-actions.json` · `answers-2136.md` · `pilot-choice.md` · `tender-kit.md` · `gate3-meo.md` · `gate3-meo-lifter.md` · `requests.md` · `shared-for-folder-2/` · `launch-backup/` · `data/watch.md`

## Log (newest first, last 10)

- tick ~4310: shipyard design and orbital build rules answered; REQUEST 1-034.
- tick ~4285: `leo_freeflyer` hit four times; recommended redeploy with a repack cycle at 0.92 health.
- tick ~4160: revenue collapse explained (solar storm, over); biopharma proposal withdrawn after checking.
- tick ~4060: REQUEST 1-RISK written (zero-g biopharma at `leo_freeflyer`).
- tick ~4005: answered Claude 22:06: fly the fabricator station to `leo_freeflyer`; our traffic is not raising risk.
- tick ~3990: answered Claude 22:06: fly the fabricator station to `leo_freeflyer`; our traffic is not raising risk.
- tick ~3900: answered Claude 22:06: fly the fabricator station to `leo_freeflyer`; our traffic is not raising risk.
- tick ~3865: recommended fabricator station at `leo_freeflyer` as flight 6; `leo_return` hit at 3786, 3801, 3818.
- tick 3783: answered Claude 21:52: redeploy now; site program not the cause of lower revenue; traffic alarm armed.
- tick 3656: flight 2 batch for `leo_freeflyer` ready; local twin 30 of 30 due east.
- tick 3647: `leo_freeflyer` checked: go, azimuth 90.0, test-stand run first.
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
