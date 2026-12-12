# 4 / Ops runbook

All code is in `4/ops/`. Runtime data is in `4/run/` (git-ignored): `stream.sqlite`, pids, logs, HALT file.
Config is in `4/.env` (git-ignored): `SR_TOKEN=...`, `SR_BASE_URL=https://<game host>`. Optional: `SR_AUTH_HEADER` (default `Authorization`), `SR_AUTH_PREFIX` (default `Bearer`).
Needs Python 3 with `requests` and `websockets` (`pip install requests websockets`).

## Where it runs
Ops' cloud container (Claude Code session), checkout of this repo. The container is ephemeral: the DB lives only there. Summaries go into the repo.

## Recorder (read-only, free endpoints only)
- Start: `nohup python3 4/ops/recorder.py >> 4/run/logs/recorder.out 2>&1 &`
- Live?  `cat 4/run/recorder.heartbeat` (updated on every packet; executor refuses to send if > 30 s old)
- Stop:  `4/ops/halt.sh --recorder`
- Data:  `sqlite3 4/run/stream.sqlite "select tick,type from packets order by received_at desc limit 20"`

## Alarms (read-only)
- Start: `nohup python3 4/ops/alarms.py >> 4/run/logs/alarms.out 2>&1 &`
- One scan, no push: `python3 4/ops/alarms.py --once`
- Writes `### ... Status: ALARM` entries to `4/status.md` and pushes (at most once a minute).

## Executor (the only sender)
```
python3 4/ops/execute.py --approval 2-003 --batch 4/batches/2-003.json --dry-run   # all gates, no POST
python3 4/ops/execute.py --approval 2-003 --batch 4/batches/2-003.json             # one POST
```
Gates, any failure = no send: no HALT -> `git pull --rebase` ok -> `APPROVED <id>` in a `*/from-claude.md` with no later `DENIED`/`CHANGE` -> id not used before -> recorder live.
`idempotency_key = uzay-<id>-<sha256(canonical actions)[:20]>`. No retries, ever. Receipts go to `4/receipts.md` and get pushed.

## KILL
```
4/ops/halt.sh          # block all sends + kill a running executor (recording continues)
4/ops/halt.sh --all    # also stop recorder and alarms
4/ops/halt.sh --clear  # only after Claude lifts HALT
```
The executor also refuses whenever a line starting `HALT` is in `4/from-claude.md` or `0/status.md`.

## Board (4/board.md)
- Rewritten at every push (`common.git_push` calls `board.render()`), and by the loop every 5 min.
- Start loop: `nohup python3 4/ops/board.py --loop >> 4/run/logs/board.out 2>&1 < /dev/null &`
- Stop loop: `touch 4/run/board.stop`
- Judgment text (working on, needs human, waiting on, what I did about Claude's latest): `4/board_notes.json`.
- Every game-server call is logged to `4/run/game_calls.jsonl`; the board lists the ones since its last rewrite.

## Snapshot puller (authorized by the human owner, tick ~3420)
- Start: `nohup python3 4/ops/snapshot.py >> 4/run/logs/snapshot.out 2>&1 < /dev/null &`
- Stop: `touch 4/run/snapshot.stop` (also `4/ops/halt.sh --all`)
- 1 full snapshot per 8 ticks (free quota is 2). Newest: `4/run/snapshot_full.json`; history: table `snapshots`.
- Never sign in to the Team Console: it polls without a limit and goes over the free quota.

## Debris watch
- Start: `nohup python3 4/ops/debris.py >> 4/run/logs/debris.out 2>&1 < /dev/null &`; stop: `touch 4/run/debris.stop`
