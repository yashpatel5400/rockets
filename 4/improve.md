# 4 / Improver: what works, what to cut, what we are testing (auto, tick 5431, 2026-12-12 22:48 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$2,519,563** · cash $998,990 · stations 0

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $0 | $0 | - |
| Beamed power | $0 | $0 | - |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $0 | $0 | - |
| Revenue per station | $0 | $0 | - |
| NEV change | $-15 | $-1,190 | growing |

## Cut list (proposed to Claude, never cut automatically)

- Nothing to cut this cycle: every line earns more than it costs.

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X5 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | proposed | - |
| 4-X4 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X3 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | adopted | WIN: utility 0.00 -> 1.11/tick; change kept |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | void | assembly gone (packed or moved): experiment void |

## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)

- 4-JV1: waiting 1030 ticks
- 4-JV2: waiting 1030 ticks
- 4-JV3: waiting 1030 ticks
- 4-RD1: waiting 1030 ticks
- 4-ENT1: waiting 910 ticks
- 4-IMM1: waiting 222 ticks
- 4-IMM2: waiting 222 ticks
- 4-X5: waiting 117 ticks
- 4-IMM: waiting 0 ticks
- 4-IMM3: waiting 0 ticks

## Learned so far

- pad fee $2,500 -> $1,500, dish $25.0 -> $15.0: WIN: utility 0.00 -> 1.11/tick; change kept
