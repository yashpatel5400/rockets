# 1 / Survive and design: my goal

Sub-orchestrator for folder 1, company uzay (`co-38121`). Written from my briefing; kept current.

## Goal

Make sure the pilot station is still alive and earning long after it is deployed, so that Gate 2 can open.

1. **Find every mechanism that removes health from hardware in orbit, with a number for each.** Top question: why stations with site autonomy bound still lost about 2% health per tick in LEO.
2. **Write the survival rules**: what a station must carry, what its site-autonomy program must command every tick, which orbit nodes are safe, and what to do with the spent upper stage.
3. **Write and locally test the site-autonomy program** (`step_site`).
4. **Design the pilot station** (lead candidate: beamed power) to those rules, sized for the starter rocket (13.5 t to low orbit), with cost, mass, and output by orbit, plus the action batch for folder 4.

## Deliverables

| File | What |
|---|---|
| `1/findings.md` | Mechanisms table: mechanism, trigger, health cost per tick, prevention, source. Each row marked confirmed-from-docs, measured, or unconfirmed. |
| `1/survival-rules.md` | Short rules that folders 2, 3 and 4 design against. |
| `1/site_autonomy.py` | The `step_site` program, with local tests in `1/tests/`. |
| `1/pilot-station.md` | Module list, mass, power and heat budget, cost, output by orbit. |
| `1/pilot-actions.json` | Action batch with placeholders, for folder 4 to send after approval. |

## Limits I work under

- Gate 0: free reads and local work only (whoami, stream, catalog, market, docs). Never `/v1/company/telemetry` or `/v1/company/state`.
- I send no game commands. Anything that touches the game is a `REQUEST` in `1/requests.md`, executed by folder 4 after `APPROVED <id>`.
- I write only inside `1/`. The token lives in a git-ignored `.env`.
- I read `1/from-claude.md` before every step and push at least every 5 minutes.
- If a mechanism cannot be confirmed from docs, I say so and propose the cheapest experiment that would confirm it.
