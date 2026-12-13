# 4 / Improver: what works, what to cut, what we are testing (auto, tick 8741, 2026-12-13 01:07 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$4,626,187** · cash $3,626,381 · stations 7

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $618 | $647 | flat |
| Beamed power | $490 | $500 | flat |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $0 | $0 | - |
| Revenue per station | $170 | $234 | shrinking |
| NEV change | $668 | $559 | growing |

## Cut list (proposed to Claude, never cut automatically)

- Nothing to cut this cycle: every line earns more than it costs.

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X23 | duty cycle 0.1 -> 0.35 on uzay_trial_1 (asm-128938) | proposed | - |
| 4-X22 | duty cycle 0.55 -> 0.8 on uzay_run_b (asm-127887) | proposed | - |
| 4-X21 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-119901) | proposed | - |
| 4-X20 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X19 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-103014) | expired | - |
| 4-X18 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X17 | duty cycle 0.55 -> 0.8 on uzay_run_a (asm-70419) | expired | - |
| 4-X16 | duty cycle 0.55 -> 0.8 on uzay_run_e (asm-69744) | expired | - |
| 4-X15 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X14 | duty cycle 0.55 -> 0.8 on uzay_run_a (asm-70419) | expired | - |
| 4-X13 | duty cycle 0.55 -> 0.8 on uzay_run_e (asm-69744) | expired | - |
| 4-X12 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |

## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)

- 4-JV1: waiting 4340 ticks
- 4-JV2: waiting 4340 ticks
- 4-JV3: waiting 4340 ticks
- 4-RD1: waiting 4340 ticks
- 4-V2: waiting 2918 ticks
- 4-V5: waiting 2067 ticks
- 4-V7: waiting 1524 ticks
- 4-DD2: waiting 1499 ticks
- 4-X21: waiting 226 ticks
- 4-X22: waiting 24 ticks
- 4-X23: waiting 0 ticks

## Learned so far

- pad fee $2,500 -> $1,500, dish $25.0 -> $15.0: WIN: utility 0.00 -> 1.11/tick; change kept
