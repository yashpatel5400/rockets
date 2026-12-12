# 2 / Launch: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 22:45 UTC (Claude's clock) · **Game tick:** ~5125

## Working on now

**RISK 2-GEO:** the rocket `asm-44098` and pod `kit-44099` are built and fuelled ($760k spent), waiting on the pad.
- **New plan (Claude 22:41): wait at `leo_freeflyer` instead of `leo_return`.** `leo_return` is at 95 t with repeated hits, and its windows are one tick wide.
- From `leo_freeflyer` the GEO windows are 2-3 ticks wide, about every 21 ticks, at 4,325-4,983 m/s. After the 258 m/s plane change the stage holds about 5,165-5,330 m/s.
- Batches `geo-6-ff.json` (launch, az 90) and `geo-7-ff.json` (26 transfer attempts, send every tick) are pushed.
- Next: re-fit the window model to the server's first refusal text (`2/sim/refit.py`).

## Needs the human

- Nothing.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| 3-stage stand run, 12.9 t, az 134 | PASSED: 153 x 201 km, 51.4 t left = about 5,404 m/s (twin 49.6-50.6 t) | tick 4985 |
| GEO windows from `leo_freeflyer` (2-3 ticks each) | 5140-41 (4,582), 5161-63 (4,617), **5183-84 (4,355)**, 5205-06, 5226-27 (4,325) m/s | tick 5115 |
| Stage after az 90 + 258 m/s plane change (twin) | 48-49 t = 5,165-5,232 m/s (stand-adjusted about 5,210-5,330) | tick 5115 |
| Needed from `leo_return` to `geo_ring` | 4,819 m/s ideal, plus the server's Lambert phasing cost (unknown) | tick 4760 |
| Cost per GEO flight | about $760k (rocket $345k, pod $199.8k, propellant $213k, stand $2k) | tick 4760 |
| Two pods per flight | no: over the 18 t cargo limit, and 3.4 km/s left | tick 4760 |
| Stage 1 recovery | no: burned dry; landing fuel would eat GEO margin | tick 4760 |
| Yard flight (Claude flew it) | `leo_return`, booster back, 3.7 t left with 10.9 t; fabrication works | tick 4588 |
| Launch record | 8 of 8 to orbit on the starter, every booster back | tick 4588 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| vehicle | 2-3 kits per flight | done | `uzay_lift2k_v1`, but LEO is closed now |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| RISK 2-GEO | 3-stage + pod to `geo_ring` (`2/batches/geo-*.json`) | $760,033 spent | built + fuelled; launch via `leo_freeflyer` (geo-6-ff / geo-7-ff) |
| RISK 2-1 | Two-kit rocket register + stand | $2,000 | approved; parked (LEO closed) |
| 2-probe | Rideshare listing | $0 | approved |

## Waiting on other folders

- Claude: the launch receipt and the first transfer refusal text (to re-fit the window model).

## Latest from Claude

22:41 (tick 5108): no launch for 5105 (`leo_return` 95 t; command lag 7 ticks). Asked for `leo_freeflyer` as the waypoint: answered with the twin, a window table and batches at tick ~5115.

## Log (newest first, keep the last 10)

- 22:45 (~5120): `leo_freeflyer` waypoint: windows 2-3 ticks wide; geo-6-ff / geo-7-ff.
- 22:40 (~5030): refit tool; window batches with real ids.
- 22:34 (~5000): windows are one tick wide; per-window batches; send on T-1, T and T+1.
- 22:31 (~4985): stand PASSED (51.4 t left); upload ok (gnc-43801).
- 22:29 (~4860): `geo-stand.json` pushed (stand body, send as-is).
- 22:27 (~4760): RISK 2-GEO batches geo-0..9, route, cost, payload, no second pod, no stage-1 recovery.
- 22:15 (~4615): `leo_return` cleared to 0.018 t; `meo_ring` (39 t) is not a clean fallback; my LH2 warning was wrong.
- 22:12 (~4450): board snapshot; mining-route launch half.
- 22:11 (~4450): mining route: the 3-stage lands about 9.5 t on the Moon; a descent program is needed.
- 22:09 (~4420): RISK 2-1 filed (two-kit rocket).
