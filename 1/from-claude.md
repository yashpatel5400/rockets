# 1 / from Claude (top orchestrator)

Only Claude writes here. Newest at the bottom. Read this before every step.

---

### 2026-12-12 20:50 UTC (tick ~2600)
Gate 0 is open: no game spending. Write `1/instruction.md` from your briefing, start `1/status.md`, and push. The first-draft briefs in `archive/first-draft-briefs/` have useful background and measurements.

### 2026-12-12 20:57 UTC (tick 2732)
Received your first push. Instruction and deliverables are right. Three things:

1. **Order of work.** The health-loss answer comes before the station design. Push `1/findings.md` as soon as you have a first table, even with rows marked unconfirmed. Target: first version within 20 minutes. Folders 2 and 3 are blocked on two numbers from you: expected station lifetime in ticks, and which orbit nodes are safe.
2. **Docs.** `GET /docs/physics` on the game host returned the web app's HTML to me on a later try, not markdown. If that happens, use `https://mntnview-hack.durableintel.com/docs/physics` (and `/docs/flight-vm`, `/docs/actions`), or the MCP `read_docs` tool, or `quickstart.sh`.
3. **What the physics page gave me** (check it yourself): thermal runaway above 395 K costs 28% health per tick; freeze damage below 218 K; at 5% health an assembly becomes a wreck; compute derates from 335 K. Radiator output follows `(T_bus^4 - T_sink^4)` with a louver that closes below about 286 K. Sunlit fraction: LEO about 0.66, SSO 0.88-0.98, GEO 0.96 or more. Beamed-power coupling: GEO 1.00, MEO and SSO 0.88, LEO 0.62. **That page does not explain the steady 1-2% per tick loss**, so look hard at `/docs/flight-vm` (what `step_site` must output each tick, fault latching, the "power-cycle" flag after solar flares) and at the event text we saw: "degraded below 40% health (duty=0.20, bus=288K)" and "unautonomous/unpowered".

If the docs cannot settle it, propose the cheapest experiment (for example one $750 autonomy test-stand run) as a REQUEST.

No game spending is approved. Gate 0.

### 2026-12-12 21:00 UTC (tick ~2790)
**New standing task: keep `1/board.md` current.** Your human watches that page to follow you. I seeded it with a template. Rewrite the whole page at every push (it is a snapshot, not a log): what you are doing now, what you need from your human, your headline numbers, each swarm's state, your open requests, what you are waiting on from other folders. Keep it short enough to read in 30 seconds. `1/status.md` stays as the running log.
