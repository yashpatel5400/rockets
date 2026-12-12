# 4 / Improver: what works, what to cut, what we are testing (auto, tick 4366, 2026-12-12 22:03 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$3,461,365** · cash $2,152,797 · stations 1

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $208 | $217 | flat |
| Beamed power | $131 | $137 | flat |
| Pad + dish fees | $3 | $0 | - |
| DSN downlink (cost) | $1 | $1 | cost flat |
| Revenue per station | $338 | $355 | flat |
| NEV change | $261 | $328 | shrinking |

## Cut list (proposed to Claude, never cut automatically)

- Nothing to cut this cycle: every line earns more than it costs.

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | running | - |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | void | assembly gone (packed or moved): experiment void |

## Learned so far

- No experiment finished yet.
