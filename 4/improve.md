# 4 / Improver: what works, what to cut, what we are testing (auto, tick 8165, 2026-12-13 00:42 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$4,564,771** · cash $3,346,564 · stations 7

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $1,008 | $904 | growing |
| Beamed power | $761 | $657 | growing |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $0 | $0 | - |
| Revenue per station | $253 | $236 | growing |
| NEV change | $1,753 | $1,549 | growing |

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

- 4-JV1: waiting 3764 ticks
- 4-JV2: waiting 3764 ticks
- 4-JV3: waiting 3764 ticks
- 4-RD1: waiting 3764 ticks
- 4-V1: waiting 2588 ticks
- 4-V2: waiting 2342 ticks
- 4-V5: waiting 1491 ticks
- 4-V7: waiting 948 ticks
- 4-DD2: waiting 923 ticks
- 4-X16: waiting 355 ticks
- 4-X17: waiting 355 ticks
- 4-X18: waiting 250 ticks

## Learned so far

- pad fee $2,500 -> $1,500, dish $25.0 -> $15.0: WIN: utility 0.00 -> 1.11/tick; change kept
