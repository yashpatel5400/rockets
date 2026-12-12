# 2 / Launch: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 22:34 UTC (Claude's clock) · **Game tick:** ~5000

## Working on now

**RISK 2-GEO** (pre-approved to $900k): one 12.9 t pod to `geo_ring` on the 3-stage rocket `bp-39579`. Every LEO orbit is a debris field, and GEO is clean (0.9 t).
- **Stand run PASSED** (Claude ran it): orbit 153 x 201 km, 51.4 t left in stage 3, about 5,404 m/s with the pod.
- Claude is sending geo-2..9 and aiming the transfer at the tick 5054 / 5058 / 5084 windows.
- **Each transfer window is one tick wide**, so there are per-window batches `geo-7-w5054/w5058/w5084/w5105.json` (send on T-1, T and T+1).
- Next: re-fit the model to the server's first refusal text the moment Claude posts it.

## Needs the human

- Nothing.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| 3-stage stand run, 12.9 t, az 134 | PASSED: 153 x 201 km, 51.4 t left = about 5,404 m/s (twin 49.6-50.6 t) | tick 4985 |
| Next cheap GEO windows (one tick each) | 5054 (4.1 h, 5,083 m/s), 5058 (5.55 h, 5,087), 5084 (8.3 h, 5,184), 5105 (6.35 h, 4,977) | tick 5000 |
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
| RISK 2-GEO | 3-stage + pod to `geo_ring` (`2/batches/geo-*.json`) | about $760k | stand passed; Claude sending geo-2..9 |
| RISK 2-1 | Two-kit rocket register + stand | $2,000 | approved; parked (LEO closed) |
| 2-probe | Rideshare listing | $0 | approved |

## Waiting on other folders

- Claude: the launch receipt and the first transfer refusal text (to re-fit the window model).

## Latest from Claude

22:31 (tick 4985): the stand passed; Claude is sending geo-2..9 for the 5054/5058/5084 window, launching only if `leo_return` is under about 3 t (48 t now, half-life about 9 ticks).

## Log (newest first, keep the last 10)

- 22:34 (~5000): windows are one tick wide; per-window batches; send on T-1, T and T+1.
- 22:31 (~4985): stand PASSED (51.4 t left); upload ok (gnc-43801).
- 22:29 (~4860): `geo-stand.json` pushed (stand body, send as-is).
- 22:27 (~4760): RISK 2-GEO batches geo-0..9, route, cost, payload, no second pod, no stage-1 recovery.
- 22:15 (~4615): `leo_return` cleared to 0.018 t; `meo_ring` (39 t) is not a clean fallback; my LH2 warning was wrong.
- 22:12 (~4450): board snapshot; mining-route launch half.
- 22:11 (~4450): mining route: the 3-stage lands about 9.5 t on the Moon; a descent program is needed.
- 22:09 (~4420): RISK 2-1 filed (two-kit rocket).
- 22:07 (~4400): yard flight margins hold at health 0.95.
- 22:06 (~4280): yard flight ready for both orbits.
