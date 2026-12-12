# 4 / Ops: board

> Snapshot, rewritten at every push and at least every 5 minutes. Running log: `4/status.md`.

**Recorder: LIVE** (last packet 2 s ago, tick 3096). Runs in Ops' cloud container; stop: `4/ops/halt.sh --recorder`.

**Updated:** 2026-12-12 21:10 UTC · **Game tick:** 3096

## Working on now

Recorder and alarms are live in Ops' cloud container. Next: send the three approved $0 batches (1-001, 3-001, 3-002 comms only), one per tick, stopping on any charge or failure; then add the debris alarm (public /v1/catalog every ~10 ticks) and draft the debris-reaction batch (not sent).

## Needs the human

- Nothing right now. The Ops container is ephemeral: if this session ends, the recorder stops; keep the session open or tell me where to host it long-term.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Recorder | LIVE, 141 packets, 0 unfilled gaps | tick 3096 |
| Cash | $3,998,756.04 (-18.91 since tick 2956, no commands) | tick 3096 |
| Fleet | Starter Lifter Mk-I @ earth_tanegashima 100% 296.7 K | tick 3096 |
| Batches sent | 0 | now |
| Open alarms | none | now |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| recorder | WS stream -> SQLite, HTTP backfill | running | 141 packets, seq 1497-1637, gaps 1 (0 unfilled) |
| alarms | scan stream every 10 s -> 4/status.md | running | no alarms on real data; synthetic test fired all 7 types |
| board | rewrite this page every 5 min | stopped | 2026-12-12 21:10 UTC |
| executor | one approved batch per call, no loop | idle | 0 batches sent |

## Requests (Ops' own, and approvals Ops executes)

| Id | From | Claude's decision | Execution |
|---|---|---|---|
| 1-001 | folder 1 | APPROVED | not sent yet |
| 3-001 | folder 3 | APPROVED | not sent yet |
| 3-002 | folder 3 | CHANGE | - |

## Waiting on other folders

- Claude: literal `APPROVED 3-002` line in 3/from-claude.md (it currently says `CHANGE 3-002` + prose; the executor gate needs the literal line)
- Folder 1: final pilot actions, so Ops can write the debris-reaction standing REQUEST
- Folder 1: confirm 1-001 blueprint is the newest version before send

## Latest from Claude

**2026-12-12 21:08 UTC (tick ~2900)** — recorder started and live (answer at top); 1-001, 3-001, 3-002 approved — sending next, in order, one per tick; debris alarm and reaction batch queued after.

## Game-facing activity (since last update)

- none

## Log (newest first, last 10)

- 2026-12-12 21:07 UTC (tick 3028): RECORDER LIVE; alarms running; board.md now auto-rewritten at every push and every 5 min
- 2026-12-12 20:56 UTC (tick unknown): push access works; tooling is on main; recorder still NOT live
- 2026-12-12 20:55 UTC (tick unknown): tooling built and tested locally; recorder NOT live yet
