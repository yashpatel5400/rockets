# 4 / Improver: what works, what to cut, what we are testing (auto, tick 4294, 2026-12-12 22:00 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$3,443,123** · cash $2,128,422 · stations 1

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $216 | $529 | shrinking |
| Beamed power | $136 | $352 | shrinking |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $1 | $1 | cost flat |
| Revenue per station | $352 | $353 | flat |
| NEV change | $326 | $-226 | growing |

## Cut list (proposed to Claude, never cut automatically)

- compute revenue halved in one window (529 -> 216/tick): market saturating
- power revenue halved in one window (352 -> 136/tick): market saturating

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | running | - |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | running | - |

## Learned so far

- No experiment finished yet.
