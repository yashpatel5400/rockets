# 4 / Improver: what works, what to cut, what we are testing (auto, tick 4261, 2026-12-12 21:59 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$3,432,451** · cash $2,116,858 · stations 1

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $219 | $1,153 | shrinking |
| Beamed power | $142 | $777 | shrinking |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $1 | $0 | cost growing |
| Revenue per station | $360 | $429 | shrinking |
| NEV change | $339 | $-1,393 | growing |

## Cut list (proposed to Claude, never cut automatically)

- compute revenue halved in one window (1153 -> 219/tick): market saturating
- power revenue halved in one window (777 -> 142/tick): market saturating

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | proposed | - |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | proposed | - |

## Learned so far

- No experiment finished yet.
