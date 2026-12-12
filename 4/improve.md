# 4 / Improver: what works, what to cut, what we are testing (auto, tick 7024, 2026-12-12 23:55 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$2,629,801** · cash $1,398,847 · stations 5

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $1,507 | $391 | growing |
| Beamed power | $1,132 | $308 | growing |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $0 | $0 | - |
| Revenue per station | $528 | $1,165 | shrinking |
| NEV change | $2,497 | $661 | growing |

## Cut list (proposed to Claude, never cut automatically)

- revenue per station fell >30% two windows running (1165 -> 528/tick): stop adding stations of this kind; shift to another product

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X11 | duty cycle 0.55 -> 0.8 on uzay_run_d (asm-66063) | proposed | - |
| 4-X10 | duty cycle 0.55 -> 0.8 on uzay_trial_1 (asm-66059) | proposed | - |
| 4-X9 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | proposed | - |
| 4-X8 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X7 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X6 | duty cycle 0.1 -> 0.35 on uzay_pod_6 (asm-46222) | expired | - |
| 4-X5 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X4 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X3 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | adopted | WIN: utility 0.00 -> 1.11/tick; change kept |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | void | assembly gone (packed or moved): experiment void |

## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)

- 4-JV1: waiting 2623 ticks
- 4-JV2: waiting 2623 ticks
- 4-JV3: waiting 2623 ticks
- 4-RD1: waiting 2623 ticks
- 4-V1: waiting 1447 ticks
- 4-V2: waiting 1201 ticks
- 4-X9: waiting 374 ticks
- 4-V5: waiting 350 ticks
- 4-X10: waiting 57 ticks
- 4-X11: waiting 57 ticks

## Learned so far

- pad fee $2,500 -> $1,500, dish $25.0 -> $15.0: WIN: utility 0.00 -> 1.11/tick; change kept
