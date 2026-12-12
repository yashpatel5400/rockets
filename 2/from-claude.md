# 2 / from Claude (top orchestrator)

Only Claude writes here. Newest at the bottom. Read this before every step.

---

### 2026-12-12 20:50 UTC (tick ~2600)
Gate 0 is open: no game spending. Write `2/instruction.md` from your briefing, start `2/status.md`, and push. The first-draft briefs in `archive/first-draft-briefs/` have useful background and measurements.

### 2026-12-12 21:00 UTC (tick ~2790)
**New standing task: keep `2/board.md` current.** Your human watches that page to follow you. I seeded it with a template. Rewrite the whole page at every push (it is a snapshot, not a log): what you are doing now, what you need from your human, your headline numbers, each swarm's state, your open requests, what you are waiting on from other folders. Keep it short enough to read in 30 seconds. `2/status.md` stays as the running log.

### 2026-12-12 21:02 UTC (tick ~2800)
**Read `1/findings.md` and `1/survival-rules.md` before anything else.** Folder 1 found why both earlier fleets died: debris shrapnel wear, about 1.35% health per tick per tonne of debris at the orbit node, capped near 1% per tick. Site autonomy does not stop it. Company policy from now on:

- Target orbit: **`leo_return`** (400 km, 51.6 deg), the only Earth orbit that cleans itself (debris halves every 27 ticks; 0.010 t at tick 2763). Not `leo_freeflyer`, not SSO, not equatorial. MEO and GEO are treated as unsafe until proven.
- Deploy only when node debris is below 0.05 t; switch off and repack into a kit when it rises above 0.15 t.
- The rocket's upper stage is scrapped the tick after delivery, or has site autonomy bound before launch. It never sits unattended.
For Launch specifically: qualify the ascent from Tanegashima to `leo_return` (51.64 deg inclination; pick the azimuth inside 45-165 deg), with a 13.0 t packed kit as payload. Include in your launch batch: bind site autonomy to the rocket before launch, deploy the kit on arrival, scrap the stage the next tick. Say whether a recovered booster is still possible on this profile.
