# 4 / Improver: what works, what to cut, what we are testing (auto, tick 4449, 2026-12-12 22:07 UTC)

Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.

NEV **$3,381,399** · cash $2,159,137 · stations 0

## Money lines, per tick (last 80 ticks vs the 80 before)

| Line | Now | Before | Verdict |
|---|---|---|---|
| Orbital compute | $37 | $207 | shrinking |
| Beamed power | $21 | $130 | shrinking |
| Pad + dish fees | $0 | $3 | shrinking |
| DSN downlink (cost) | $1 | $1 | cost flat |
| Revenue per station | $292 | $337 | shrinking |
| NEV change | $-1,012 | $253 | shrinking |

## Cut list (proposed to Claude, never cut automatically)

- compute revenue halved in one window (207 -> 37/tick): market saturating
- power revenue halved in one window (130 -> 21/tick): market saturating

## Experiments

| Id | Test | Status | Result |
|---|---|---|---|
| 4-X2 | pad fee $2,500 -> $1,500, dish $25.0 -> $15.0 | running | - |
| 4-X1 | duty cycle 0.55 -> 0.8 on uzay_pilot_1 (asm-41506) | void | assembly gone (packed or moved): experiment void |

## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)

- 4-JV1: waiting 48 ticks
- 4-JV2: waiting 48 ticks
- 4-JV3: waiting 48 ticks
- 4-RD1: waiting 48 ticks

## Learned so far

- No experiment finished yet.
