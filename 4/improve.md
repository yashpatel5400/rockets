# 4 / Improver: what works, what to cut, what we are testing (auto, tick 8539, 2026-12-13 00:58 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$4,574,639** · cash $3,440,326 · stations 0

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $37 | $116 | shrinking |
| Beamed power | $28 | $89 | shrinking |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $0 | $0 | - |
| Revenue per station | $218 | $342 | shrinking |
| NEV change | $-157 | $160 | shrinking |

## Cut list (proposed to Claude, never cut automatically)

- revenue per station fell >30% two windows running (342 -> 218/tick): stop adding stations of this kind; shift to another product
- compute revenue halved in one window (116 -> 37/tick): market saturating
- power revenue halved in one window (89 -> 28/tick): market saturating

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X21 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-119901) | proposed | - |
| 4-X20 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | proposed | - |
| 4-X19 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-103014) | proposed | - |
| 4-X18 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X17 | duty cycle 0.55 -> 0.8 on uzay_run_a (asm-70419) | expired | - |
| 4-X16 | duty cycle 0.55 -> 0.8 on uzay_run_e (asm-69744) | expired | - |
| 4-X15 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X14 | duty cycle 0.55 -> 0.8 on uzay_run_a (asm-70419) | expired | - |
| 4-X13 | duty cycle 0.55 -> 0.8 on uzay_run_e (asm-69744) | expired | - |
| 4-X12 | pad fee $1,500 -> $900, dish $15.0 -> $9.0 | expired | - |
| 4-X11 | duty cycle 0.55 -> 0.8 on uzay_run_d (asm-66063) | expired | - |
| 4-X10 | duty cycle 0.55 -> 0.8 on uzay_trial_1 (asm-66059) | expired | - |

## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)

- 4-JV1: waiting 4138 ticks
- 4-JV2: waiting 4138 ticks
- 4-JV3: waiting 4138 ticks
- 4-RD1: waiting 4138 ticks
- 4-V1: waiting 2962 ticks
- 4-V2: waiting 2716 ticks
- 4-V5: waiting 1865 ticks
- 4-V7: waiting 1322 ticks
- 4-DD2: waiting 1297 ticks
- 4-X19: waiting 253 ticks
- 4-X20: waiting 202 ticks
- 4-X21: waiting 24 ticks

## Learned so far

- pad fee $2,500 -> $1,500, dish $25.0 -> $15.0: WIN: utility 0.00 -> 1.11/tick; change kept
