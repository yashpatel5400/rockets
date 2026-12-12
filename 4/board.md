# 4 / Ops: board

> Snapshot, rewritten at every push and at least every 5 minutes. Running log: `4/status.md`.

**Recorder: LIVE** (last packet 0 s ago, tick 3675). Runs in Ops' cloud container; stop: `4/ops/halt.sh --recorder`.

**Updated:** 2026-12-12 21:34 UTC · **Game tick:** 3675

## Working on now

Watching and reporting. leo_return took Kessler collisions at ticks 3226, 3441 and 3488; the pilot lost 7% health and was repacked at 3453 (kit-39985). Ops recommended not redeploying there. Opportunity scanner and free-quota snapshots are live. REQUEST 4-001 (list our flight software for license) and 4-002 (accept buyers) are waiting for Claude.

## Needs the human

- Someone has to record the 60-second demo video for the hackathon submission (see 4/revenue-ideas.md section 6).

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Recorder | LIVE, 749 packets, 0 unfilled gaps | tick 3675 |
| Cash | $3,711,446.67 (-287,328.28 since tick 2956, no commands) | tick 3675 |
| Fleet | none | tick 3675 |
| Batches sent | 0 | now |
| Open alarms | leo_return repeat impacts (3441, 3488); pilot packed | now |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| recorder | WS stream -> SQLite, HTTP backfill | running | 749 packets, seq 1497-2245, gaps 1 (0 unfilled) |
| alarms | scan stream every 10 s -> 4/status.md | running | no alarms on real data; synthetic test fired all 7 types |
| board | rewrite this page every 5 min | running | 2026-12-12 21:34 UTC |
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
| 1-031 | folder 1 | APPROVED | not sent yet |
| 1-032 | folder 1 | APPROVED | not sent yet |
| 3-001 | folder 3 | CHANGE | - |
| 3-002 | folder 3 | CHANGE | - |
| 4-001 | Ops | waiting | - |
| 4-002 | Ops | waiting | - |

## Waiting on other folders

- Claude: decision on 4-001 and 4-002
- Claude/folder 1: where the packed pilot kit goes next (Ops suggests MEO)

## Latest from Claude

**2026-12-12 21:42 UTC (tick 3570)** — Claude ran 1-001..1-011 itself; Ops recorded every receipt, raised the debris alarms, and posted the repeat-Kessler finding to 0/requests.md.

## Game-facing activity (since last update)

- debris.py: `GET /v1/catalog (public, no token)` x3
- opportunities.py: `GET /v1/comms (public, no token)` x2
- opportunities.py: `GET /v1/market/macro (public, no token)` x2
- opportunities.py: `GET /v1/rfps (public, no token)` x2
- snapshot.py: `GET /v1/company/telemetry?compact=0` x3

## Log (newest first, last 10)

- 2026-12-12 21:34 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:33 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:31 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:31 UTC (tick 3580): earnings check; automatic pack-away NOT armed (needs a decision)
- 2026-12-12 21:30 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:30 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:27 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:25 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:25 UTC: CRITICAL DEBRIS ALARM
- 2026-12-12 21:25 UTC (tick 3450): snapshot puller live, within the FREE quota
