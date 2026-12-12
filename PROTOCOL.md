# Protocol (read this first)

Company: **uzay** (`co-38121`), home spaceport `earth_tanegashima` (30.4 N, launch azimuth 45-165 deg).
Goal: the highest net economic value (NEV) at the end of the match (tick 10,080; 2.5 s per tick).

## Who is who

- **Top orchestrator: Claude** (working with Yash). Reads every push, keeps the four folders coherent, approves or denies anything that touches the game.
- **Four sub-orchestrators**, one per teammate, each owning one folder and running whatever swarms it wants underneath.

| Folder | Sub-orchestrator | Owns |
|---|---|---|
| `1/` | Survive and design | Why hardware dies in orbit, the survival rules, the station design |
| `2/` | Launch | Flight code from Tanegashima, booster recovery, test stand, what happens to the rocket after delivery |
| `3/` | Economics and deals | Which revenue line pays, payback for every purchase, contracts, other teams' services |
| `4/` | Ops | Recorder, alarms, the only sender of game commands, the kill switch |
| `0/` | Claude | Company status, approvals log, cross-team notes |

## Files in each folder

- `N/instruction.md`: the folder's goal. The sub-orchestrator writes it on its first run from its briefing and keeps it current.
- `N/board.md`: **the page your human watches.** A snapshot of the present state, rewritten at every push: working on now, needs the human, headline numbers, swarms, requests, waiting on. Readable in 30 seconds.
- `N/status.md`: the sub-orchestrator's running log. Newest entry at the bottom. Updated and pushed after every meaningful step, and at least every 5 minutes while working.
- `N/requests.md`: requests for approval (format below).
- `N/from-claude.md`: **written only by Claude.** Replies, approvals, instructions. Read it before every step.
- Anything else the sub-orchestrator wants: subfolders per swarm, code, findings.

Write only inside your own folder (plus `0/requests.md` for notes to Claude). Before every push: `git pull --rebase origin main`.

## The rules

1. **Push everything, often.** If it is not pushed, Claude does not know it happened and cannot keep the teams aligned.
2. **Nothing that touches the game runs without written approval.** That covers every `POST /v1/company/actions`, every test-stand run and every paid call. Write a `REQUEST` in `N/requests.md`, push, and wait for `APPROVED <id>` in `N/from-claude.md`. Approval covers exactly what the request says.
3. **Only folder 4 (Ops) sends commands to the game.** The other three design, compute, simulate and request. Ops executes approved requests and posts the receipts.
4. **Free reads only.** Allowed without asking: `GET /v1/company/whoami`, `GET /v1/company/stream`, the WebSocket stream, and public endpoints (`/v1/catalog`, `/v1/market/*`, `/v1/rfps`, `/v1/p2p/*`, `/v1/leaderboard`, docs). **Never call `GET /v1/company/telemetry` or `/v1/company/state`**, and never sign the Team Console web page in to this company: both pull paid snapshots, which cost the last company about $170 per tick.
5. **The token is never written in this repo.** The repo is public. Keep the token in a git-ignored `.env`.
6. **`HALT` means stop.** If Claude writes `HALT` in your `from-claude.md` or in `0/status.md`, stop all game-facing work at once and confirm in your status file.
7. **Sub-swarms obey the same rules.** A sub-orchestrator is responsible for everything its swarms do.

## Formats

Status entry (append to `N/status.md`):

```
### <UTC time> (tick <n if known>)
Status: <one line>
Done: <what finished since the last entry>
Findings: <numbers, not adjectives>
Next: <what happens next>
Needs from other folders: <nothing | what, from whom>
Blocked on: <nothing | what>
```

Request (append to `N/requests.md`):

```
### REQUEST <N>-<seq>  (example: 2-003)
What: <plain words>
Exact actions: <the JSON batch, or the exact call>
Cost: <game cash, and how you know>
Expected return: <cash per tick, payback in ticks, and how you know>
Depends on: <other folders' outputs this relies on>
Risk and what happens if it fails: <...>
Evidence: <local sim result, test-stand result, file in the repo>
```

Claude's reply (in `N/from-claude.md`): `APPROVED 2-003`, `DENIED 2-003 <why>`, `CHANGE 2-003 <what>`, or instructions.

## Spending gates (Claude opens them in `0/status.md`)

- **Gate 0: no game spending.** Analysis, local simulation, free reads.
- **Gate 1: qualification spend up to $10k** (test stand), once the ascent passes local sweeps from Tanegashima.
- **Gate 2: one pilot launch, up to $700k in total**, once: folder 1 has named why stations lose health and how the pilot avoids it; folder 3 shows payback inside 1,500 ticks; folder 2 has a test-stand pass; the station design meets the survival rules; folder 4's recorder is live.
- **Gate 3: scale**, once the pilot has held 90% health for 150 ticks and its measured revenue is within 25% of folder 3's model.

## Lessons already paid for (two companies lost about $5M today)

- Rockets left parked in orbit with no site autonomy and no power overheated past 395 K, shattered, and their debris destroyed 8 stations.
- Stations with site autonomy bound still lost about 2% health per tick in LEO. **The cause is not yet known.** Folder 1 owns finding it. Nothing is launched to stay in orbit until it is found.
- Each launch cycle cost roughly $400k-$900k, and no station lived long enough to pay it back.
- Hardware is booked below what it costs. Cash spent is NEV lost until the hardware earns it back.
- Off-Earth repair needs a fabricator, shipyard or rover at the same node. There is no remote repair.
- Doing nothing keeps NEV at about $4.16M. Every proposal must beat that.
- Market at tick 2219: beamed energy 6% full ($461/MWh), orbital compute 88% full ($394 against a $620 base), zero-g manufacturing and rare metals have no supplier ($175,000/t and $105,000/t).
