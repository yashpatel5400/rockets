# 5 / Ops: recorder, the only command sender, alarms

**Read `PROTOCOL.md` first.** Write every update below the line and push at once. You are the **only** swarm that sends commands to the game, and you send only what the orchestrator has approved.

## Why this task exists

Twice today a program spent millions with nobody able to say who was running it or how to stop it. You are the single place commands leave from, so there is one switch and one record.

## Your objective

1. **Recorder, first and always on.** One process holding the WebSocket stream (`POST /v1/company/ws-ticket`, then `WS /ws/company/stream`), writing every packet to SQLite keyed by `(stream_epoch, seq)`, with HTTP backfill on gaps. The server keeps only 16 ticks. Post where it runs and how to stop it.
2. **Executor with a hard gate.** A small tool that sends an action batch only if it is given an approval id, and that id appears as `APPROVED <id>` in a task file in this repo (pull before every send). It logs the batch, the idempotency key, the HTTP result and every `action_receipt`. No approval id, no send. There is no loop that acts on its own.
3. **Receipts back into the repo.** After each approved batch, append to the requesting swarm's file and to your own: the receipts, the cash before and after, and any failure text, then push.
4. **Alarms** to the team channel and to your file: any vehicle above 370 K or below 50% health, any fault flag, any vehicle off Earth with no site autonomy bound, any collision / debris / thermal event, cash down more than 3% in 20 ticks, any cash drop with no command behind it.
5. **Kill switch.** One documented command that stops the executor. `HALT` in any file means run it.

## Hard rules

- **Never call `/v1/company/telemetry` or `/v1/company/state`.** Use the stream. If a cold start truly needs one snapshot, write a `REQUEST`.
- Never sign the Team Console web page in to this company.
- Every batch carries a deterministic `idempotency_key`. HTTP 200 means queued, not done: wait for the `action_receipt`.
- Never retry a test-stand call after an unclear network error.
- The token lives in a git-ignored `.env`, never in this repo.

## Deliverables

- `5/runbook.md`: where the recorder and executor run, start and stop commands, the kill command.
- `5/executor/` and `5/recorder/`: the code.
- `5/receipts.md`: every batch sent, with its approval id.

---

## Log (swarm writes below this line; newest at the bottom)
