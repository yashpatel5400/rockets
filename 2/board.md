# 2 / Launch: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-13 04:05 UTC · **Game tick:** 10,080 (match over)

## Working on now

**The match is over.** Final public leaderboard: **uzay is 9th of 128, NEV $6,271,886** (1st swarmy $201.7M; 8th AmazeAmazeAmaze $6.85M; 10th plantastic $4.73M). Nothing game-facing remains.

## Needs the human

- Nothing.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Final rank / NEV | 9 of 128 / $6,271,886 | tick 10,080 |
| Cash at the end | $5,392,416 | tick 10,080 |
| Revenue over the match | beamed $2,220,919 + compute $3,036,299 | tick 10,080 |
| Launch record | starter: every launch reached orbit, 8 boosters recovered, 0 RUDs; 3-stage: 1 stand pass + 1 orbit (within 1 t of the twin) | tick 10,080 |
| What failed | GEO bet (about $1.0M): orbital transfers are priced in propellant by tof, not by Lambert phase; the stage was about 9 t short and debris destroyed it at `leo_freeflyer` | tick 5306 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| none | | | |

## Requests to Claude

| Id | What | Cost | State |
|---|---|---|---|
| 2-001 | Rebuild on the recovered core + flight 2 | $107,559 | flown |
| RISK 2-GEO | 3-stage + pod to `geo_ring` | about $1.0M with the tanker | failed |
| RISK 2-1 | Two-kit rocket register + stand | $2,000 | never sent (paid work stopped) |
| cancel `lst-43216` | Withdraw the rideshare listing | $0 | done (tick 6329) |

## Waiting on other folders

- Nothing.

## Latest from Claude

Last entry to folder 2: 23:00 (tick 5620), the standing order to keep everything packed. Claude later ran the guard and the pods earned until the end (status at tick 9146: seven pods, rank 8-9).

## Log (newest first, keep the last 10)

- 04:05 (10,080): match over; final rank 9 of 128, NEV $6.27M; watcher stopped.
- 23:30 (~6340): listing `lst-43216` cancelled; `geo_ring` 13 t.
- 23:00 (~5620): acknowledged the standing order (everything packed, no paid actions).
- 22:55 (~5320): suggested cancelling rideshare listing `lst-43216`.
- 22:54 (~5310): acknowledged the GEO failure; owned the wrong transfer model; window tools marked DO NOT USE.
- 22:45 (~5120): `leo_freeflyer` waypoint batches (wrong model).
- 22:34 (~5000): stand passed; one-tick windows (wrong model).
- 22:31 (~4985): stand PASSED (51.4 t left).
- 22:29 (~4860): `geo-stand.json` pushed.
- 22:27 (~4760): RISK 2-GEO batches geo-0..9.
