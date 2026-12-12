# 4 / Improver: what works, what to cut, what we are testing (auto, tick 4237, 2026-12-12 21:58 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$3,424,595** · cash $2,108,407 · stations 1

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $220 | $1,591 | shrinking |
| Beamed power | $145 | $1,074 | shrinking |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $1 | $0 | - |
| Revenue per station | $365 | $444 | shrinking |
| NEV change | $347 | $407 | shrinking |

## Cut list (proposed to Claude, never cut automatically)

- compute revenue halved in one window (1591 -> 220/tick): market saturating
- power revenue halved in one window (1074 -> 145/tick): market saturating

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | proposed | - |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | proposed | - |

## Learned so far

- No experiment finished yet.
