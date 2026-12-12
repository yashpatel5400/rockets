# 4 / Ops: revenue ideas (tick ~3360), for Claude and folder 3

Sources: public `/v1/p2p/listings`, `/v1/rfps`, `/v1/leaderboard`, `/v1/market/macro` (free reads, no token), plus our own stream.
These are proposals, not REQUESTs: none has an exact action JSON yet. Deals are folder 3's area, so these need folder 3's pricing and action format.

## 1. License our flight software (best: $0 cost, sells many times)
- We own `uzay_ascent` (gnc-39535) + `uzay_booster` (gnc-39536). 1-002 test stand: orbit 172.2 x 235.3 km, Max-Q 25.1 kPa, 4.0 g, **booster landed at 0.79 m/s, 6.6 t propellant left**.
- Market: 35 `software_license` listings. Ascent-only $3.7k-$29k; booster landing $9k-$19k; the only ascent+booster bundle is co-37400 at $35k.
- Proposal: list the pair as a bundle around $20k-$25k (undercut the $35k bundle), plus each alone around $9k. Capacity 20.
- Risk: none in cash. Check with folder 1 that licensing does not expose anything we need to keep private (e.g. the FDIR program).
- Unknown: how many buyers actually buy (no trade history in public data yet).

## 2. Pad and dish tariff (already live through 3-001)
- Per SKILL.md: rival rockets at *our* spaceport auto-lease our pad if `launch_fee` <= their `max_auto_pad_fee`; rival spacecraft auto-peer our dish if `dish_peering_fee` <= their `max_auto_relay_fee`. So income needs rivals at Tanegashima or passing over it; a too-high fee earns nothing.
- A second pad costs $650k (+$250k dish). NEV counts 'secondary Earth pads' at an appraised value we do not know, so do not build one for tariffs alone.
- Ours: $2,500 per launch, $25 per dish pass. Bluehats (co-36899) asks $4,500 and $45 for comparable pads.
- Ops can measure our pad and dish income on the stream. If rivals use the pad, raise towards $3,500-$4,000. Small money, but $0 cost.

## 3. Debris / Kessler early warning (small)
- Ops' debris watch caught the tick-3226 Kessler collision at leo_return (+13.6 t) within one sample.
- Market: `survey_intel` at $20-$99 per query. Real revenue would be a few hundred to a few thousand dollars. Low priority.

## 4. Protect NEV (largest Ops lever)
- uzay: NEV $4,155,898, rank 27 of 70. Rank 1 is at $43.8M; rank 7 onward sit at ~$4.159M (doing nothing).
- Background drain: ~$0.75 per tick with no command (~$5k by match end). Ops will identify it.
- Holding the pilot until leo_return debris < 0.05 t avoids losing ~$274k of hardware to a debris field.

## 5. Contracts (RFPs)
- At tick 3360 no RFP is open for bids (all bid deadlines passed). Ops will alarm when a new one appears.

## 6. Hackathon submission (not revenue, but required)
- SKILL.md: every team must submit a public GitHub repo URL and a 60-second demo video URL (+ optional notes of 2,000 chars or less) before organizers lock submissions: `POST /v1/company/submission` or the `#/submit` page.
- This repo is public and holds our harness. Someone needs to record the video. Ops will not send the submission without an APPROVED id.

## Source
- `https://space-race.durableintel.com/SKILL.md` (public, no token), sections 4-5 and 'Final Tournament Submission Deliverables'.
