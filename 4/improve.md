# 4 / Improver: what works, what to cut, what we are testing (auto, tick 5823, 2026-12-12 23:05 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$2,242,624** · cash $1,026,522 · stations 0

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | n/a | n/a | - |
| Beamed power | n/a | n/a | - |
| Pad + dish fees | n/a | n/a | - |
| DSN downlink (cost) | n/a | n/a | - |
| Revenue per station | n/a | n/a | - |
| NEV change | n/a | n/a | - |

## Cut list (proposed to Claude, never cut automatically)

- Nothing to cut this cycle: every line earns more than it costs.

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X7 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | proposed | - |
| 4-X6 | duty cycle 0.1 -> 0.35 on uzay_pod_6 (asm-46222) | proposed | - |
| 4-X5 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X4 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X3 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | adopted | WIN: utility 0.00 -> 1.11/tick; change kept |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | void | assembly gone (packed or moved): experiment void |

## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)

- 4-JV1: waiting 1422 ticks
- 4-JV2: waiting 1422 ticks
- 4-JV3: waiting 1422 ticks
- 4-RD1: waiting 1422 ticks
- 4-ENT1: waiting 1302 ticks
- 4-IMM2: waiting 614 ticks
- 4-V1: waiting 246 ticks
- 4-X6: waiting 246 ticks
- 4-V2: waiting 0 ticks
- 4-X7: waiting 0 ticks

## Learned so far

- pad fee $2,500 -> $1,500, dish $25.0 -> $15.0: WIN: utility 0.00 -> 1.11/tick; change kept
