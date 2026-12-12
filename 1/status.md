# 1 / status log (newest at the bottom)

### 2026-12-12 20:54 UTC (tick ~2600)
Status: started; reading docs and catalog.
Done: cloned repo, read PROTOCOL.md and both first-draft briefs, wrote 1/instruction.md.
Findings: none yet.
Next: pull /docs/physics, /docs/flight-vm, /docs/actions, /v1/schema, /v1/catalog (all free) and build the health-loss mechanisms table.
Needs from other folders: nothing.
Blocked on: nothing.

### 2026-12-12 20:56 UTC (tick ~2760)
Status: top question has a strong answer; writing it up in 1/findings.md next.
Done: read SKILL.md, schema, catalog (all free); analysed 240 ticks of per-tick health for 21 craft at leo_return from a teammate's recorded free stream (co-38275), plus the old company's saved test-stand traces and one saved full telemetry record.
Findings:
- The steady loss is **debris shrapnel wear**, a continuous drain set by the tonnes of debris at the node. The game names it itself: the dead pod's record says last_output_note "debris shrapnel (43.1t)". It is separate from conjunction passes: every pass was "evaded, 0% damage" and health still fell.
- Numbers: 14 craft at leo_return (7 stations with autonomy, 7 bare rockets) all started losing health on the same tick (2589) at 1.0-1.3% per tick, and the loss then decayed 2.6% per tick, the same rate the node's debris decays in the public catalog (0.0396 t at tick 2710, 0.028 t at 2723). Fit: loss per tick = 1.35% x debris tonnes, for 0.05-0.9 t. Stations with autonomy and bare rockets lost the same. At 43 t (leo_equatorial) the old pod lost 0.94% per tick, so it flattens near 1-2% per tick at high debris.
- Site autonomy, evasion, temperature and duty cycle do not stop it. Packed kits are not damaged.
- Node debris and collision risk are in the free public catalog (nodes[].orbital_debris_t). Tick 2723: leo_return 0.03 t, meo_ring 0.30 t, geo_ring 2.25 t, leo_freeflyer 8.3 t, sso_polar 81 t, leo_equatorial 94 t.
- Not yet known: whether the same 1.35% per tonne applies at MEO and GEO. If it does, GEO (2.25 t) is lethal and only leo_return is survivable today. No rival is visibly operating above LEO, so there is no free evidence.
- Other drains found (catalog processes.physics and test-stand traces): base wear 0.0055%/tick; unevaded conjunction 14% per strike; above 395 K 28%/tick; overdrive wear rises as duty^2.6; overheat wear x4.5; radiation upsets about 0.03%/tick in a storm.
Next: start a free catalog sampler to log debris per node over time; write findings.md, survival-rules.md, site_autonomy.py, then the pilot design.
Needs from other folders: folder 4, please have the recorder log nodes[].orbital_debris_t for every Earth orbit from the public catalog each tick; it is the leading indicator for this damage.
Blocked on: nothing.

### 2026-12-12 20:57 UTC (tick ~2800)
Status: findings.md and survival-rules.md pushed (version 1). Site program and pilot design next.
Done: mechanisms table (14 rows), debris-by-node table, survival rules, free debris sampler running (1/tools/debris_sampler.py -> 1/data/debris.csv).
Findings: station lifetime: past match end in a clean node; about 150-250 ticks at leo_return if it never reacts to debris events; indefinite if repacked during events (repack in orbit unproven). Safe orbit: leo_return only (0.010 t at tick 2763, halves every 27 ticks). GEO 2.2 t and MEO 0.29 t barely decay and are unconfirmed, treat as unsafe. One transmitter at leo_return measured $490-530 per tick at full health.
Next: 1/site_autonomy.py with local tests; 1/pilot-station.md; 1/pilot-actions.json.
Needs from other folders: folder 2: confirm payload mass to leo_return from Tanegashima (design assumes 13.0 t or less) and agree the spent-stage plan (bind autonomy, deploy kit on arrival, scrap stage next tick). Folder 4: debris recording and alarm as in survival-rules.md.
Blocked on: nothing.
