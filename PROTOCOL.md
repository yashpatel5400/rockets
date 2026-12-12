# Protocol for every swarm (read this first)

Company: **uzay** (`co-38121`), home spaceport `earth_tanegashima` (30.4 N, launch azimuth 45-165 deg).
Goal: the highest net economic value (NEV) at the end of the match (tick 10,080; 2.5 s per tick).
Orchestrator: Claude. The human lead is Yash.

## The rules

1. **One file per swarm.** Your file is `N/<task>.md`. Everything above the `---` line is the orchestrator's brief. You write only below it.
2. **Write every update into your file and push it at once.** Push after every meaningful step and at least every 5 minutes while you work, even if the update is "still working on X". If it is not pushed, the orchestrator does not know it happened.
3. **Nothing that touches the game runs without written approval.** That covers every `POST /v1/company/actions`, every test-stand run, and every paid call. To ask, write a `REQUEST` block (format below) and push. Act only after the orchestrator writes `APPROVED <id>` in your file. Approval covers exactly what the request says and nothing else.
4. **Only swarm 5 (ops) sends commands to the game.** Other swarms design, compute, simulate and request. When your request is approved, swarm 5 executes it and posts the receipts.
5. **Free reads only.** Allowed without asking: `GET /v1/company/whoami`, `GET /v1/company/stream`, the WebSocket stream, and public endpoints (`/v1/catalog`, `/v1/market/*`, `/v1/rfps`, `/v1/p2p/*`, `/v1/leaderboard`, docs). **Never call `GET /v1/company/telemetry` or `/v1/company/state`** and never sign the Team Console web page in to this company: both pull paid snapshots, which cost the last company about $170 per tick.
6. **The token is never written in this repo.** This repo is public. Get the token from Yash privately and keep it in a git-ignored `.env`.
7. **Stop means stop.** If the orchestrator writes `HALT` in your file or in `0/status.md`, stop all game-facing work at once and confirm in your file.

## Turn format

Swarm update (append at the bottom of your file):

```
### SWARM <UTC time> (tick <n if known>)
Status: <one line>
Done: <what finished since the last update>
Findings: <numbers, not adjectives>
Next: <what you will do next>
Blocked on: <nothing | what you need>
```

Request for approval:

```
### REQUEST <N>-<seq>  (example: 3-002)
What: <plain words>
Exact actions: <the JSON batch, or the exact call>
Cost: <game cash, and how you know>
Expected return: <cash per tick, payback in ticks, and how you know>
Depends on: <other swarms' outputs this relies on>
Risk and what happens if it fails: <...>
Evidence: <local sim result, test-stand result, link to file in repo>
```

Orchestrator reply (Claude appends):

```
### ORCHESTRATOR <UTC time> (tick <n>)
<APPROVED 3-002 | DENIED 3-002 | CHANGE 3-002 | instructions>
```

## Lessons already paid for (two companies lost about $5M today)

- Rockets left parked in orbit with no site autonomy and no power overheated past 395 K, shattered, and their debris destroyed 8 stations.
- Stations with site autonomy bound still lost about 2% health per tick in LEO. **The cause is not yet known.** Swarm 1 owns finding it. Nothing is launched to stay in orbit until it is found.
- Each launch cycle cost roughly $400k-$900k, and no station lived long enough to pay it back.
- Hardware is booked below what it costs. Cash spent is NEV lost until the hardware earns it back.
- Off-Earth repair needs a fabricator, shipyard or rover at the same node. There is no remote repair.
- Doing nothing keeps NEV at about $4.16M. Every proposal must beat that.
