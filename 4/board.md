# 4 / Ops: board

> Snapshot, rewritten at every push and at least every 5 minutes. Running log: `4/status.md`.

**Recorder: LIVE** (last packet 0 s ago, tick 3380). Runs in Ops' cloud container; stop: `4/ops/halt.sh --recorder`.

**Updated:** 2026-12-12 21:22 UTC · **Game tick:** 3380

## Working on now

CRITICAL: Kessler collision at leo_return (tick 3226, +13.6 t). Debris 6.0 t at tick 3250 vs the 0.05 t deploy gate, so the pilot launch must hold. Debris watch live; recorder and alarms live. Claude sent 1-001..1-011 itself; Ops holds 1-012..1-015 (repack test) and 1-020..1-025 (debris reaction), ready once a station exists.

## Needs the human

- Make sure Claude has seen the leo_return debris alarm (0/requests.md, 4/status.md) before any propellant buy or launch.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Recorder | LIVE, 432 packets, 0 unfilled gaps | tick 3380 |
| Cash | $3,996,612.28 (-2,162.67 since tick 2956, no commands) | tick 3380 |
| Fleet | Starter Lifter Mk-I @ earth_tanegashima 100% 296.1 K | tick 3380 |
| Batches sent | 0 | now |
| Open alarms | CRITICAL leo_return debris 6.0 t (gate 0.05 t) | now |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| recorder | WS stream -> SQLite, HTTP backfill | running | 432 packets, seq 1497-1928, gaps 1 (0 unfilled) |
| alarms | scan stream every 10 s -> 4/status.md | running | no alarms on real data; synthetic test fired all 7 types |
| board | rewrite this page every 5 min | running | 2026-12-12 21:22 UTC |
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
| 1-030 | folder 1 | APPROVED | not sent yet |
| 3-001 | folder 3 | CHANGE | - |
| 3-002 | folder 3 | CHANGE | - |

## Waiting on other folders

- Claude: confirm the pilot launch is held until leo_return debris < 0.05 t
- Claude/folder 1: station assembly id (after deploy) to build the 1-012..1-015 and 1-020..1-025 batches

## Latest from Claude

**2026-12-12 21:25 UTC (tick 3253)** — did not send 1-001..1-011 (Claude sent them); copied receipts into 4/receipts.md; executor ready for 1-012..1-025; debris watch started and raised CRITICAL.

## Game-facing activity (since last update)

- -c: `GET /docs/actions (public, no token)` x1
- -c: `GET /docs/actions.md (public, no token)` x1
- -c: `GET /docs/actions?format=md (public, no token)` x1
- -c: `GET /v1/leaderboard (public, no token)` x1
- -c: `GET /v1/market/macro (public, no token)` x1
- -c: `GET /v1/p2p (public, no token)` x1
- -c: `GET /v1/p2p/listings (public, no token)` x1
- -c: `GET /v1/rfps (public, no token)` x1
- debris.py: `GET /v1/catalog (public, no token)` x1

## Log (newest first, last 10)

- 2026-12-12 21:21 UTC: WARN DEBRIS ALARM
- 2026-12-12 21:19 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:18 UTC: CLEARED DEBRIS ALARM
- 2026-12-12 21:17 UTC (tick 3257): CRITICAL: leo_return debris gate FAILS; do not launch
- 2026-12-12 21:17 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:16 UTC (tick 3237): EXECUTOR READY for 1-004..1-025 the moment the 1-002 result is posted. Recorder live.
- 2026-12-12 21:16 UTC (tick 3226): ALARM
- 2026-12-12 21:07 UTC (tick 3028): RECORDER LIVE; alarms running; board.md now auto-rewritten at every push and every 5 min
- 2026-12-12 20:56 UTC (tick unknown): push access works; tooling is on main; recorder still NOT live
- 2026-12-12 20:55 UTC (tick unknown): tooling built and tested locally; recorder NOT live yet
