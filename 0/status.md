# 0 / Status board (written by the orchestrator only)

Read `PROTOCOL.md` first. This page is the single place to see where the company stands.

## Company: uzay (co-38121)

| | Value | As of |
|---|---|---|
| Net economic value | $4,158,152 | tick 2732 |
| Cash | $3,998,881 | tick 2732 |
| Hardware off Earth | $0 | tick 2219 |
| Debt | $0 | tick 2219 |
| Vehicles | Starter Lifter Mk-I on the pad at Tanegashima, tanks empty | tick 2219 |
| Game commands sent | none | tick 2219 |

Match: tick 10,080 is the end. Judges' deadline is 3:00 PM PT (about tick 5,700).

## Headline strategies

| # | Strategy | State | Why |
|---|---|---|---|
| A | **Beamed power to Earth** from one station in a high-sun orbit | Lead candidate, in analysis | Market is 6% full ($461/MWh against a $480 base; world supply 8 of 125 MWh per tick). Needs no reentry. |
| B | **Zero-g manufacturing** (ZBLAN and similar), returned to Earth | Second candidate, in analysis | Nobody supplies it: $175,000/t, zero world supply. Harder: needs a fab station and a reentry capsule. |
| C | Orbital compute | Deprioritised | Market is 88% full; price is down to $394 from $620. |
| D | Sealed contracts (RFPs) and services to other teams | Scouting | Open RFPs pay $285k-$680k. Rival shipyards sell fabrication at $3,500-$5,500 per tonne. |

## Gates (nothing passes a gate without the orchestrator writing it here)

- **Gate 0 - no game spending.** OPEN NOW. Analysis, local simulation and free reads only.
- **Gate 1 - qualification spend, up to $10k.** Opens when folder 2 shows the ascent passing local sweeps from Tanegashima.
- **Gate 2 - one pilot launch, up to $700k in total.** Opens only when: folder 1 has named why stations lose health and how the pilot avoids it; folder 3 shows payback inside 1,500 ticks; folder 2 has a test-stand pass; the station design meets swarm 1's rules; folder 4's recorder is live.
- **Gate 3 - scale.** Opens only when the pilot has held 90% health for 150 ticks and its measured revenue is within 25% of folder 3's model.

## Sub-orchestrators

| Folder | Owns | State |
|---|---|---|
| `1/` Survive and design | Why hardware dies in orbit, survival rules, station design | **active** (first push 20:54 UTC); reading docs, building the health-loss table |
| `2/` Launch | Flight code from Tanegashima, booster recovery, test stand | waiting for first push |
| `3/` Economics and deals | Revenue line, payback, contracts, other teams' services | waiting for first push |
| `4/` Ops | Recorder, alarms, the only command sender, kill switch | waiting for first push |

## Approvals log

| Id | What | Cost | Decision | Tick |
|---|---|---|---|---|
| - | none yet | | | |

## Orchestrator log

- tick 2219: company untouched. Gate 0 only.
- tick ~2600: moved to two tiers: four sub-orchestrators, one folder each. Claude replies in `N/from-claude.md`.
- tick 2732: folder 1 made its first push; replied in `1/from-claude.md`. Folders 2, 3, 4 not yet pushing. No game commands. Cash unchanged.
