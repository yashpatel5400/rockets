# 4 / Improver: what works, what to cut, what we are testing (auto, tick 8060, 2026-12-13 00:38 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$4,371,861** · cash $3,165,259 · stations 6

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $887 | $960 | shrinking |
| Beamed power | $641 | $679 | shrinking |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $0 | $0 | - |
| Revenue per station | $228 | $248 | shrinking |
| NEV change | $1,333 | $1,622 | shrinking |

## Cut list (proposed to Claude, never cut automatically)

- Nothing to cut this cycle: every line earns more than it costs.

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X18 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | proposed | - |
| 4-X17 | duty cycle 0.55 -> 0.8 on uzay_run_a (asm-70419) | proposed | - |
| 4-X16 | duty cycle 0.55 -> 0.8 on uzay_run_e (asm-69744) | proposed | - |
| 4-X15 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X14 | duty cycle 0.55 -> 0.8 on uzay_run_a (asm-70419) | expired | - |
| 4-X13 | duty cycle 0.55 -> 0.8 on uzay_run_e (asm-69744) | expired | - |
| 4-X12 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X11 | duty cycle 0.55 -> 0.8 on uzay_run_d (asm-66063) | expired | - |
| 4-X10 | duty cycle 0.55 -> 0.8 on uzay_trial_1 (asm-66059) | expired | - |
| 4-X9 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X8 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X7 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |

## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)

- 4-JV1: waiting 3659 ticks
- 4-JV2: waiting 3659 ticks
- 4-JV3: waiting 3659 ticks
- 4-RD1: waiting 3659 ticks
- 4-V1: waiting 2483 ticks
- 4-V2: waiting 2237 ticks
- 4-V5: waiting 1386 ticks
- 4-V7: waiting 843 ticks
- 4-DD2: waiting 818 ticks
- 4-X16: waiting 250 ticks
- 4-X17: waiting 250 ticks
- 4-X18: waiting 145 ticks

## Learned so far

- pad fee $2,500 -> $1,500, dish $25.0 -> $15.0: WIN: utility 0.00 -> 1.11/tick; change kept
