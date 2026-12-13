# 4 / Improver: what works, what to cut, what we are testing (auto, tick 7266, 2026-12-13 00:05 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$3,160,834** · cash $1,937,646 · stations 6

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $1,192 | $1,334 | shrinking |
| Beamed power | $789 | $979 | shrinking |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $0 | $0 | - |
| Revenue per station | $330 | $385 | shrinking |
| NEV change | $1,939 | $2,248 | shrinking |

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

- 4-JV1: waiting 2865 ticks
- 4-JV2: waiting 2865 ticks
- 4-JV3: waiting 2865 ticks
- 4-RD1: waiting 2865 ticks
- 4-V1: waiting 1689 ticks
- 4-V2: waiting 1443 ticks
- 4-V5: waiting 592 ticks
- 4-X10: waiting 299 ticks
- 4-X11: waiting 299 ticks
- 4-X12: waiting 194 ticks
- 4-V7: waiting 49 ticks
- 4-DD1: waiting 24 ticks
- 4-DD2: waiting 24 ticks

## Learned so far

- pad fee $2,500 -> $1,500, dish $25.0 -> $15.0: WIN: utility 0.00 -> 1.11/tick; change kept
