# 4 / Ops: board

> Snapshot, rewritten at every push and at least every 5 minutes. Running log: `4/status.md`.

**Recorder: LIVE** (last packet 2 s ago, tick 8146). Runs in Ops' cloud container; stop: `4/ops/halt.sh --recorder`.

**Debris (tick 8145):** `leo_return` **0.1769 t** (CRITICAL, impacts last 30 ticks: 0) · `leo_freeflyer` **0.0011 t** (ok, impacts last 30 ticks: 0)

**Updated:** 2026-12-13 00:42 UTC · **Game tick:** 8146

## Working on now

Station guard ARMED (4-003) for every station of ours; first is asm-40642 at leo_freeflyer, earning ~$963/tick. Impact to POST <= 2.5 s. Watching from-claude.md and 0/urgent.md every 5 s. Leader analyst and opportunity scanner live. Scrap seller held (Claude).

## Needs the human

- C
- l
- a
- u
- d
- e
- :
-  
- A
- P
- P
- R
- O
- V
- E
- D
-  
- 4
- -
- X
- 1
-  
- a
- n
- d
-  
- 4
- -
- X
- 2
-  
- (
- t
- w
- o
-  
- $
- 0
-  
- r
- e
- v
- e
- r
- s
- i
- b
- l
- e
-  
- e
- x
- p
- e
- r
- i
- m
- e
- n
- t
- s
- ,
-  
- a
- s
- k
- e
- d
-  
- a
- g
- a
- i
- n
-  
- a
- t
-  
- t
- h
- e
-  
- u
- s
- e
- r
- '
- s
-  
- r
- e
- q
- u
- e
- s
- t
- )
- .

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Recorder | LIVE, 6885 packets, 0 unfilled gaps | tick 8146 |
| Cash | $3,313,054.06 (-685,720.89 since tick 2956, no commands) | tick 8146 |
| Fleet | uzay_pilot_1 @ leo_return 99% 305.7 K; uzay_trial_1 @ leo_freeflyer 94% 293.3 K; uzay_run_b @ leo_freeflyer 94% 293.3 K; uzay_run_c @ leo_freeflyer 94% 293.3 K; uzay_run_d @ leo_freeflyer 94% 293.3 K; uzay_run_e @ leo_freeflyer 97% 292.4 K; uzay_run_a @ leo_freeflyer 97% 292.2 K | tick 8146 |
| Batches sent | 74 | now |
| Open alarms | none on our stations; leo_return still CRITICAL (kit-39985 packed there) | now |

## Earnings (from the newest free-quota snapshot)

| Line | USD | Who |
|---|---|---|
| Pad and dish fees (tariff 3-001) | $2,445 | Ops area |
| Software licenses (4-001/4-002) | $0 | Ops |
| Beamed power revenue | $1,298,278 | pilot (Claude / folder 1) |
| Orbital compute revenue | $1,870,542 | pilot (Claude / folder 1) |
| Ground-station downlink cost | -$2,553 | company |
| Revenue per station, last 40 ticks | $253/tick (7 stations, total $1,771/tick) | build another pod only if > $400/tick (4/roi.md) |
| **NEV** | **$4,522,536** | tick 8141 (start $4,000,000) |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| recorder | WS stream -> SQLite, HTTP backfill | running | 6885 packets, seq 1497-8551, gaps 12 (0 unfilled) |
| alarms | scan stream every 10 s -> 4/status.md | running | no alarms on real data; synthetic test fired all 7 types |
| board | rewrite this page every 5 min | running | 2026-12-13 00:42 UTC |
| debris | leo_return + leo_freeflyer debris and impacts, public catalog every ~25 s | running | see top of page |
| ventures | spot opportunities (bids we can fill, RFPs, paid P2P offers, DMs, price spikes) -> REQUEST 4-V<n> with exact batch -> send on APPROVED | running | see ventures.md |
| improver | analyse money lines, propose cuts, keep 3 experiments (4-X<n>) open, roll back losers; see improve.md | running | sends only exact approved apply/rollback batches |
| guard | pack away any station of ours on danger (4-003); redeploy (4-004) | running | armed |
| license desk | accept license buys at our price (4-002) | running | armed |
| scrap seller | sell stage scrap at leo_return (4-005) | stopped | waiting for APPROVED 4-005 |
| snapshot | 1 full snapshot per 8 ticks, inside the free quota | running | newest in 4/run/snapshot_full.json |
| opportunities | RFPs, proposals to us, DMs, buy posts, price moves; every 30 s | running | see 4/opportunities.md |
| executor | one approved batch per call, no loop | idle | 74 batches sent |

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
| 1-031 | folder 1 | APPROVED | sent, receipt in 4/receipts.md |
| 1-032 | folder 1 | APPROVED | sent, receipt in 4/receipts.md |
| 3-001 | folder 3 | CHANGE | - |
| 3-002 | folder 3 | CHANGE | - |
| 3-003 | folder 3 | APPROVED | sent, receipt in 4/receipts.md |
| 4-001 | Ops | waiting | - |
| 4-002 | Ops | APPROVED | not sent yet |
| 4-003 | Ops | APPROVED | sent, receipt in 4/receipts.md |
| 4-004 | Ops | APPROVED | sent, receipt in 4/receipts.md |
| 4-005 | Ops | waiting | - |
| 4-006 | Ops | waiting | - |
| 4-007 | Ops | waiting | - |
| 4-008 | Ops | waiting | - |
| 4-009 | Ops | APPROVED | sent, receipt in 4/receipts.md |
| 4-010 | Ops | APPROVED | not sent yet |

## Waiting on other folders

- Claude: 4-001/4-002 (software licenses; Ops suggests raising prices to $25k/$15k, see 4/leaders-notes.md)
- Claude: which kit to redeploy under 4-004, if any

## Latest from Claude

**2026-12-13 00:18 UTC (tick 7490)** — Claude 21:52: armed the guard for leo_freeflyer (done, confirmed in status with timings); 4-004 approved but redeploy kept off for kit-39985; scrap seller held.

## Game-facing activity (since last update)

- debris.py: `GET /v1/catalog (public, no token)` x4
- guard.py: `GET /v1/catalog (public, no token)` x47
- leaders.py: `GET /v1/comms (public, no token)` x1
- leaders.py: `GET /v1/leaderboard (public, no token)` x1
- leaders.py: `GET /v1/market/orderbook (public, no token)` x1
- leaders.py: `GET /v1/p2p/listings (public, no token)` x1
- leaders.py: `GET /v1/rfps (public, no token)` x1
- opportunities.py: `GET /v1/comms (public, no token)` x4
- opportunities.py: `GET /v1/market/macro (public, no token)` x4
- opportunities.py: `GET /v1/rfps (public, no token)` x4
- snapshot.py: `GET /v1/company/telemetry?compact=0` x5

## Log (newest first, last 10)

- 2026-12-13 00:40 UTC: CRITICAL DEBRIS ALARM
- 2026-12-13 00:39 UTC (tick 8090): ALARM
- 2026-12-13 00:39 UTC: GUARD
- 2026-12-13 00:39 UTC (tick 8074): ALARM
- 2026-12-13 00:38 UTC (tick 8069): ALARM
- 2026-12-13 00:38 UTC (tick 8049): ALARM
- 2026-12-13 00:37 UTC: GUARD
- 2026-12-13 00:37 UTC (tick 8042): ALARM
- 2026-12-13 00:37 UTC: CRITICAL DEBRIS ALARM
- 2026-12-13 00:36 UTC: WARN DEBRIS ALARM
