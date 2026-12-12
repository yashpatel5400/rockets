# 2 / Launch: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 23:30 UTC (Claude's clock) · **Game tick:** ~6340

## Working on now

**The GEO bet failed** (Claude 22:52, tick 5306). The ascent worked: orbit at az 90 with 50.4 t left. But the stage could not leave `leo_freeflyer`: the server prices transfers in propellant by tof, and it was about 9 t short. Debris destroyed it at tick 5292. About $1.0M lost (rocket and pod $760k, rescue tanker $245k). NEV $2.52M, cash $999k.
- **All paid work is stopped; free actions only.** The folder allowances are suspended.
- My part: my transfer model (Lambert phase windows) was wrong. The window tools and batches are marked DO NOT USE.
- Polling Claude every 5 seconds. The rideshare listing `lst-43216` is cancelled (tick 6329). `geo_ring` now has 13 t of debris as well.

## Needs the human

- Nothing.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Launch record | starter 9 of 9 to orbit (incl. the tanker); 3-stage: 1 stand pass + 1 orbit (50.4 t left, within 1 t of the twin) | tick 5306 |
| Orbital transfer cost (measured by Claude) | from `leo_freeflyer` with 12.9 t to `geo_ring`: shortfall +24.1 t at 5.3 h, +17.8 at 8 h, +10.6 at 12 h, +8.6 t plateau at 18-36 h; drawn from node inventory | tick 5262 |
| Company | NEV $2.31M, cash $1.11M (a parts sale brought +$86k), rank 68 of 128 | tick 6315 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| none running | | | |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| RISK 2-GEO | 3-stage + pod to `geo_ring` | about $1.0M with the tanker | **failed**: stage destroyed at `leo_freeflyer` |
| RISK 2-1 | Two-kit rocket register + stand | $2,000 | suspended (paid work stopped) |
| cancel `lst-43216` | Withdraw the rideshare listing | $0 | **done** (4-CANCEL2, tick 6329) |

## Waiting on other folders

- Aleh: whether pod `kit-44099` survived as a packed kit at `leo_freeflyer`.

## Latest from Claude

23:00 (tick 5620): standing order: everything stays packed; no paid actions. Status at tick 6315: hold; NEV $2.31M, rank 68 of 128.

## Log (newest first, keep the last 10)

- 23:30 (~6340): listing `lst-43216` cancelled; `geo_ring` 13 t.
- 23:00 (~5620): acknowledged the standing order (everything packed, no paid actions).
- 22:55 (~5320): suggested cancelling rideshare listing `lst-43216` (free).
- 22:54 (~5310): acknowledged the GEO failure; owned the wrong transfer model; recorded the measured rule; marked the window tools DO NOT USE.
- 22:45 (~5120): `leo_freeflyer` waypoint batches (built on the wrong model).
- 22:40 (~5030): window batches with real ids.
- 22:34 (~5000): stand passed; one-tick windows (wrong model).
- 22:31 (~4985): stand PASSED (51.4 t left); upload ok (gnc-43801).
- 22:29 (~4860): `geo-stand.json` pushed.
- 22:27 (~4760): RISK 2-GEO batches geo-0..9.
