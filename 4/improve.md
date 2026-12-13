# 4 / Improver: what works, what to cut, what we are testing (auto, tick 7217, 2026-12-13 00:03 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$3,067,661** · cash $1,842,578 · stations 6

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $1,262 | $1,501 | shrinking |
| Beamed power | $864 | $1,146 | shrinking |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $0 | $0 | - |
| Revenue per station | $354 | $456 | shrinking |
| NEV change | $2,071 | $2,681 | shrinking |

## Cut list (proposed to Claude, never cut automatically)

- Nothing to cut this cycle: every line earns more than it costs.

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X12 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | proposed | - |
| 4-X11 | duty cycle 0.55 -> 0.8 on uzay_run_d (asm-66063) | proposed | - |
| 4-X10 | duty cycle 0.55 -> 0.8 on uzay_trial_1 (asm-66059) | proposed | - |
| 4-X9 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X8 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X7 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X6 | duty cycle 0.1 -> 0.35 on uzay_pod_6 (asm-46222) | expired | - |
| 4-X5 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X4 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X3 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | adopted | WIN: utility 0.00 -> 1.11/tick; change kept |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | void | assembly gone (packed or moved): experiment void |

## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)

- 4-JV1: waiting 2816 ticks
- 4-JV2: waiting 2816 ticks
- 4-JV3: waiting 2816 ticks
- 4-RD1: waiting 2816 ticks
- 4-V1: waiting 1640 ticks
- 4-V2: waiting 1394 ticks
- 4-V5: waiting 543 ticks
- 4-X10: waiting 250 ticks
- 4-X11: waiting 250 ticks
- 4-X12: waiting 145 ticks
- 4-V7: waiting 0 ticks

## Learned so far

- pad fee $2,500 -> $1,500, dish $25.0 -> $15.0: WIN: utility 0.00 -> 1.11/tick; change kept
