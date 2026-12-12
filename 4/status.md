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
