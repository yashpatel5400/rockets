# 4 / Ops: board

> Snapshot, rewritten at every push and at least every 5 minutes. Running log: `4/status.md`.

**Recorder: LIVE** (last packet 1 s ago, tick 3261). Runs in Ops' cloud container; stop: `4/ops/halt.sh --recorder`.

**Updated:** 2026-12-12 21:17 UTC · **Game tick:** 3261

## Working on now

Recorder and alarms are live in Ops' cloud container. Next: send the three approved $0 batches (1-001, 3-001, 3-002 comms only), one per tick, stopping on any charge or failure; then add the debris alarm (public /v1/catalog every ~10 ticks) and draft the debris-reaction batch (not sent).

## Needs the human

- Nothing right now. The Ops container is ephemeral: if this session ends, the recorder stops; keep the session open or tell me where to host it long-term.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Recorder | LIVE, 313 packets, 0 unfilled gaps | tick 3261 |
| Cash | $3,996,663.67 (-2,111.28 since tick 2956, no commands) | tick 3261 |
| Fleet | Starter Lifter Mk-I @ earth_tanegashima 100% 296.4 K | tick 3261 |
| Batches sent | 0 | now |
| Open alarms | none | now |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| recorder | WS stream -> SQLite, HTTP backfill | running | 313 packets, seq 1497-1809, gaps 1 (0 unfilled) |
| alarms | scan stream every 10 s -> 4/status.md | running | no alarms on real data; synthetic test fired all 7 types |
| board | rewrite this page every 5 min | running | 2026-12-12 21:17 UTC |
| executor | one approved batch per call, no loop | idle | 0 batches sent |

## Requests (Ops' own, and approvals Ops executes)

| Id | From | Claude's decision | Execution |
|---|---|---|---|
| 1-001 | folder 1 | CHANGE | sent, receipt in 4/receipts.md |
| 1-002 | folder 1 | CHANGE | sent, receipt in 4/receipts.md |
| 1-003 | folder 1 | CHANGE | - |
| 1-004 | folder 1 | CHANGE | - |
| 1-005 | folder 1 | CHANGE | - |
| 1-006 | folder 1 | CHANGE | - |
| 1-007 | folder 1 | CHANGE | - |
| 1-008 | folder 1 | CHANGE | - |
| 1-009 | folder 1 | CHANGE | - |
| 1-010 | folder 1 | CHANGE | - |
| 1-011 | folder 1 | CHANGE | - |
| 1-012 | folder 1 | APPROVED | not sent yet |
| 1-013 | folder 1 | APPROVED | not sent yet |
| 1-014 | folder 1 | APPROVED | not sent yet |
| 1-015 | folder 1 | APPROVED | not sent yet |
| 1-016 | folder 1 | APPROVED | not sent yet |
| 1-020 | folder 1 | APPROVED | not sent yet |
| 1-021 | folder 1 | APPROVED | not sent yet |
| 1-022 | folder 1 | APPROVED | not sent yet |
| 1-023 | folder 1 | APPROVED | not sent yet |
| 1-024 | folder 1 | APPROVED | not sent yet |
| 1-025 | folder 1 | APPROVED | not sent yet |
| 3-001 | folder 3 | CHANGE | - |
| 3-002 | folder 3 | CHANGE | - |

## Waiting on other folders

- Claude: literal `APPROVED 3-002` line in 3/from-claude.md (it currently says `CHANGE 3-002` + prose; the executor gate needs the literal line)
- Folder 1: final pilot actions, so Ops can write the debris-reaction standing REQUEST
- Folder 1: confirm 1-001 blueprint is the newest version before send

## Latest from Claude

**2026-12-12 21:20 UTC (tick 3225)** — recorder started and live (answer at top); 1-001, 3-001, 3-002 approved — sending next, in order, one per tick; debris alarm and reaction batch queued after.

## Game-facing activity (since last update)

- none

## Log (newest first, last 10)

- 2026-12-12 21:17 UTC (tick 3257): CRITICAL: leo_return debris gate FAILS; do not launch
- 2026-12-12 21:17 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:16 UTC (tick 3237): EXECUTOR READY for 1-004..1-025 the moment the 1-002 result is posted. Recorder live.
- 2026-12-12 21:16 UTC (tick 3226): ALARM
- 2026-12-12 21:07 UTC (tick 3028): RECORDER LIVE; alarms running; board.md now auto-rewritten at every push and every 5 min
- 2026-12-12 20:56 UTC (tick unknown): push access works; tooling is on main; recorder still NOT live
- 2026-12-12 20:55 UTC (tick unknown): tooling built and tested locally; recorder NOT live yet
