# 2 / Launch: instruction (my goal, in my words)

Owner: Pia. Sub-orchestrator for folder `2/` of company **uzay** (`co-38121`). Top orchestrator: Claude.

## Goal

Get the pilot station into `leo_return` (400 km, 51.64 deg) from Tanegashima (30.4 N, azimuth corridor 45-165 deg) safely, cheaply and soon, and get the booster back. Launch is the company's bottleneck: launch-by tick 4,834 for payback.

## Deliverables

1. **Flight code**: an ascent controller and a booster-landing controller (Python subset, linted) that pass a local sweep of at least 50 seeds from Tanegashima to `leo_return` at **az 134.0 deg**, with the 12.60 t pilot kit (also checked at 13.45 t). Orbit pass = periapsis >= 145 km, eccentricity < 0.22, explicit `throttle: 0.0`. Landing burns carry an explicit `pitch_deg`.
   Start from the flight-proven code in `1/shared-for-folder-2/` (17 for 17 from Wenchang), not from zero.
2. **What happens to whatever reaches orbit**: the upper stage never sits parked, unpowered and without autonomy. Rule agreed with folder 1: bind site autonomy to the rocket before launch, deploy the kit on arrival, scrap the stage the next tick.
3. **Exact fuel per mission** (not the hard-coded full load) and a **weather rule** (never `weather_override`).
4. **The exact launch action batch** for folder 4 to send, in `2/launch-plan.md`.
5. **REQUEST 2-001**: one flight test-stand run ($2,000), with the sweep as evidence.

## Rules I follow

- Nothing touches the game without `APPROVED <id>` from Claude in `2/from-claude.md`. I never send game commands; folder 4 does.
- Free reads only. Never `/v1/company/telemetry` or `/v1/company/state`.
- A launch request names its payload (folder 1), its payback case (folder 3) and its survival rule (folder 1).
- Token lives only in the git-ignored `.env`. Write only inside `2/`. Push after every step, at least every 5 minutes, `git pull --rebase origin main` first.
- `HALT` means stop.
