# 4 / Improver: what works, what to cut, what we are testing (auto, tick 4480, 2026-12-12 22:08 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$3,360,925** · cash $2,060,075 · stations 0

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $0 | $184 | shrinking |
| Beamed power | $0 | $109 | shrinking |
| Pad + dish fees | $0 | $0 | - |
| DSN downlink (cost) | $1 | $1 | cost growing |
| Revenue per station | $0 | $330 | shrinking |
| NEV change | $-278 | $-1,046 | growing |

## Cut list (proposed to Claude, never cut automatically)

- compute revenue halved in one window (184 -> 0/tick): market saturating
- power revenue halved in one window (109 -> 0/tick): market saturating

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | running | - |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | void | assembly gone (packed or moved): experiment void |

## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)

- 4-JV1: waiting 79 ticks
- 4-JV2: waiting 79 ticks
- 4-JV3: waiting 79 ticks
- 4-RD1: waiting 79 ticks

## Learned so far

- No experiment finished yet.
