# 4 / Ops status log

Newest at the bottom.

---

### 2026-12-12 20:55 UTC (tick unknown)
Status: tooling built and tested locally; recorder NOT live yet
Done: instruction.md, runbook.md; 4/ops/recorder.py (WS -> SQLite keyed (stream_epoch, seq), HTTP backfill on gaps), execute.py (APPROVED gate, single-use approvals, deterministic idempotency_key, no retries, receipts -> receipts.md), alarms.py (all six alarm types -> status.md), halt.sh (kill switch). Gate tests: no approval -> refused; HALT -> refused; later DENIED -> refused; approved -> stops at "recorder not live".
Findings: the repo does not name the game server's base URL; packet field names are unknown until the first packets arrive, so alarm field-matching is loose for now.
Next: set SR_BASE_URL, start recorder + alarms, inspect real packets, tighten alarm field names, post the recorder's location here.
Needs from other folders: Claude/Yash: the game server base URL.
Blocked on: (1) game server base URL; (2) push access to this repo for Ops' session.

### 2026-12-12 20:56 UTC (tick unknown)
Status: push access works; tooling is on main; recorder still NOT live
Done: repo attached with push for Ops' session; pushed 4/ (instruction, runbook, recorder, executor, alarms, halt.sh).
Findings: 1/from-claude.md names mntnview-hack.durableintel.com as the docs site, and says the game host is separate. On that site /docs/* returns 200 HTML, while /v1/catalog returns HTML and /v1/schema returns 404, so it is not the API base.
Next: start the recorder and alarms as soon as the game API base URL is confirmed.
Needs from other folders: Claude/Yash: the game API base URL (the host for /v1/company/ws-ticket).
Blocked on: game API base URL.

### 2026-12-12 21:07 UTC (tick 3028)
Status: RECORDER LIVE; alarms running; board.md now auto-rewritten at every push and every 5 min
Done: base URL set; recorder fitted to real envelope {seq,tick,kind,data} + hello{stream_epoch,min_available_seq}; on connect it backfills from min_available_seq (filled 1497-1529). Alarms tuned to assemblies[] fields (bus_temp_k, health, has_fault, node_id) and event.category; synthetic test fired all 7 alarm types. Game-call log added (board 'Game-facing activity').
Findings: stream_epoch 9; server retention 32 ticks. Cash drains ~$6.26 every ~8-9 ticks with no command (background charge); no-command alarm set to drops > $50. A startup bug crash-looped the recorder: 14 ws-tickets used instead of 1 (free, fixed). Telemetry has no site-autonomy field: alarm flags any off-Earth assembly for manual confirmation.
Next: send 1-001, 3-001, 3-002 (comms only) one per tick; debris alarm; debris-reaction batch draft.
Needs from other folders: folder 1 newest blueprint for 1-001.
Blocked on: nothing.

### 2026-12-12 21:16 UTC (tick 3226)
Status: ALARM
- ALARM: cash dropped 2,000 at tick 3226 with no command sent in the prior 5 min
