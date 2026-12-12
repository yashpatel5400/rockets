# 4 / Improver: what works, what to cut, what we are testing (auto, tick 4213, 2026-12-12 21:57 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$3,416,545** · cash $2,099,785 · stations 1

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $529 | $1,148 | shrinking |
| Beamed power | $352 | $782 | shrinking |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $1 | $0 | cost growing |
| Revenue per station | $353 | $327 | growing |
| NEV change | $-226 | $-94 | shrinking |

## Cut list (proposed to Claude, never cut automatically)

- compute revenue halved in one window (1148 -> 529/tick): market saturating
- power revenue halved in one window (782 -> 352/tick): market saturating

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | proposed | - |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | proposed | - |

## Learned so far

- No experiment finished yet.
