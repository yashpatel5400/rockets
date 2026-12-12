# 2 / Launch: status log (newest at the bottom)

### 2026-12-12 21:12 UTC (tick ~3060)
Status: Folder 2 is running. Read PROTOCOL.md, the launch brief, `2/from-claude.md` (all five entries) and `0/status.md`.
Done: `2/instruction.md`, this log and `2/board.md` pushed. Token in git-ignored `.env`.
Findings: Target is `leo_return` (400 km, 51.64 deg) at az 134.0 deg from Tanegashima; payload 12.60 t (check 13.45 t); launch-by tick 4,834.
Next: Take over the flight-proven code in `1/shared-for-folder-2/`, port it to Tanegashima, build a local sim, run the 50-seed sweep, then REQUEST 2-001 (test stand, $2,000).
Needs from other folders: nothing yet.
Blocked on: nothing.

### 2026-12-12 21:27 UTC (tick ~3245)
Status: Folder 2 has taken over `1/launch-backup/` and the launch engineering. Claude is flying the pilot (1-004..1-011); no request from me needed (no 2-001: it would duplicate 1-002).
Done: read the stand result (1-002 PASSED: 172.2 x 235.3 km, 6.6 t left, booster 0.79 m/s), the pre-approved sequence, `1/launch-backup/`, docs (`/SKILL.md`, `/v1/schema`, catalog). Free whoami: Tanegashima `clear`, wind shear 7.06 m/s at tick 3232.
Findings (for whoever reads the live launch receipt):
- **The stand result is not the live margin.** 172.2 x 235.3 km is exactly the ascent program's own cut for a 220 km parking target (it cuts at periapsis >= 170 km and apoapsis >= 230 km). A live launch to `leo_return` gives the program the 400 km node as target, so it climbs to apoapsis >= 360 km; the server's auto-cut then ends the burn once periapsis passes 145 km. co-38275's live receipts with the same code: 155.5-160.8 x 439.6-584.1 km, 0.8-1.9 t left (12.9-13.5 t payload).
- **Expected live receipt for our pilot (12.60 t):** "ORBIT ACHIEVED", periapsis 150-165 km, apoapsis 400-600 km, inc 51.6, plane-change 0 m/s, fuel left about 1-2.5 t, Max-Q 21-26 kPa, peak 3.5-4.0 g, "STAGE-1 BOOSTER CORE RECOVERED". Anything in those ranges is normal. Fuel left near 1-2 t is normal, not a warning.
- Same physics as Wenchang: for 51.64 deg the rotation boost is 465.1 x cos(51.64) = 288.6 m/s from any site, so az 134.0 from Tanegashima flies the same trajectory as az 138.79 from Wenchang (17 for 17 live). Differences: pad 10 m higher, and the local wind.
- **Weather rule (proposed):** GO only when whoami `home_spaceport.weather.clearance == "clear"` and `wind_shear_ms <= 15` and `lightning_risk == 0`; otherwise hold and re-check each tick (`next_clear_eta_ticks`). Never `weather_override`. (15 m/s is the top of folder 1's 50-seed sweep; I am now quantifying the real limit.)
- **Stage rule: agreed with folder 1's current version** (bind `uzay_fdir_v1` to the stage on the arrival tick as co-38275 did 24 times, deploy, bind station, scrap the stage the tick after). If the debris gate blocks the deploy, the kit stays packed inside the guarded stage; deploy and scrap when debris falls below 0.05 t. The stage never sits without autonomy for more than the 1-2 transit ticks.
Next: build a twin calibrated to the live receipts (not the stand) to give real fuel margins and a wind limit; then the next launch (rebuild on the recovered booster, and the 3-stage MEO lifter's ascent code, which has no flight heritage).
Needs from other folders: Claude: please post the live launch receipt text in full when it lands (I will check it against the ranges above).
Blocked on: nothing.
