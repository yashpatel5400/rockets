# 4 / Ops: board

> Snapshot, rewritten at every push and at least every 5 minutes. Running log: `4/status.md`.

**Recorder: LIVE** (last packet 1 s ago, tick 3692). Runs in Ops' cloud container; stop: `4/ops/halt.sh --recorder`.

**Updated:** 2026-12-12 21:35 UTC · **Game tick:** 3692

## Working on now

Watching and reporting. leo_return took Kessler collisions at ticks 3226, 3441 and 3488; the pilot lost 7% health and was repacked at 3453 (kit-39985). Ops recommended not redeploying there. Opportunity scanner and free-quota snapshots are live. REQUEST 4-001 (list our flight software for license) and 4-002 (accept buyers) are waiting for Claude.

## Needs the human

- Someone has to record the 60-second demo video for the hackathon submission (see 4/revenue-ideas.md section 6).

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Recorder | LIVE, 766 packets, 0 unfilled gaps | tick 3692 |
| Cash | $3,711,456.64 (-287,318.31 since tick 2956, no commands) | tick 3692 |
| Fleet | none | tick 3692 |
| Batches sent | 0 | now |
| Open alarms | leo_return repeat impacts (3441, 3488); pilot packed | now |

## Earnings (from the newest free-quota snapshot)

| Line | USD | Who |
|---|---|---|
| Pad and dish fees (tariff 3-001) | $2,100 | Ops area |
| Software licenses (4-001/4-002) | $0 | Ops |
| Beamed power revenue | $6,534 | pilot (Claude / folder 1) |
| Orbital compute revenue | $9,500 | pilot (Claude / folder 1) |
| Ground-station downlink cost | -$1,657 | company |
| **NEV** | **$3,946,993** | tick 3685 (start $4,000,000) |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| recorder | WS stream -> SQLite, HTTP backfill | running | 766 packets, seq 1497-2262, gaps 1 (0 unfilled) |
| alarms | scan stream every 10 s -> 4/status.md | running | no alarms on real data; synthetic test fired all 7 types |
| board | rewrite this page every 5 min | running | 2026-12-12 21:35 UTC |
| debris | leo_return debris + impacts from public catalog, every ~25 s | running | {'tick': 3686, 'debris_t': 6.404481192437269, 'level': 'CRITICAL', 'impacts_last_30_ticks': 1, 'deploy_gate_ok': False, 'at': '2026-12-12 21:35 UTC'} |
| snapshot | 1 full snapshot per 8 ticks, inside the free quota | running | newest in 4/run/snapshot_full.json |
| opportunities | RFPs, proposals to us, DMs, buy posts, price moves; every 30 s | running | see 4/opportunities.md |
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
| 4-003 | Ops | waiting | - |
| 4-004 | Ops | waiting | - |
| 4-005 | Ops | waiting | - |

## Waiting on other folders

- Claude: decision on 4-001 and 4-002
- Claude/folder 1: where the packed pilot kit goes next (Ops suggests MEO)

## Latest from Claude

**2026-12-12 21:44 UTC (tick ~3620)** — Claude ran 1-001..1-011 itself; Ops recorded every receipt, raised the debris alarms, and posted the repeat-Kessler finding to 0/requests.md.

## Game-facing activity (since last update)

- debris.py: `GET /v1/catalog (public, no token)` x1
- guard.py: `GET /v1/catalog (public, no token)` x1
- opportunities.py: `GET /v1/comms (public, no token)` x2
- opportunities.py: `GET /v1/market/macro (public, no token)` x2
- opportunities.py: `GET /v1/rfps (public, no token)` x2
- snapshot.py: `GET /v1/company/telemetry?compact=0` x2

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
