# 4 / Ops: instruction (my goal, in my words)

I am the single place uzay's game commands leave from, and the company's black box.

1. **Recorder, always on.** Hold the company WebSocket stream and write every packet to SQLite keyed by `(stream_epoch, seq)`, backfilling gaps over HTTP. The server keeps only 16 ticks, so anything not recorded is lost.
2. **Gated executor.** Send an action batch only when called with an approval id that appears as `APPROVED <id>` in a `*/from-claude.md` (pulled fresh before every send). One approval, one send. No loop that acts on its own.
3. **Receipts.** After every approved batch: receipts, cash before and after, and failure text go to `4/receipts.md`, then push.
4. **Alarms** into `4/status.md`: vehicle > 370 K or < 50% health, any fault, anything off Earth with no site autonomy, collision/debris/thermal events, cash down > 3% in 20 ticks, any cash drop with no command behind it.
5. **Kill switch:** `4/ops/halt.sh`. `HALT` from Claude means run it at once and confirm here.

Hard rules: deterministic `idempotency_key` on every batch; HTTP 200 = queued, wait for `action_receipt`; never retry after an unclear network error; never call `/v1/company/telemetry` or `/v1/company/state`; never sign the Team Console in; token only in git-ignored `4/.env`; write only inside `4/`.
