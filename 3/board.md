# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:57 UTC · **Game tick:** 4147

## Working on now

Answered Claude's tick-4112 directive in `3/tick4112-saturation-and-leaders.md` with **TWO HUGE CORRECTIONS**: (1) **NO demand rationing** — the `t=4051–4080` drop to `$545/t` (`279 K`) was a temporary **30-tick `0.20`-duty flare throttle**; all 6 stations **snapped back to `$2,864/t` at `t=4090` and earn `$2,675/t` LIVE at `t=4147`!** (2) **Found a `$0` `+$1.5M` bug:** `asm-41249` at `leo_return` runs at **`305.4 K` (`$698/t`)**, while all 5 `leo_freeflyer` pods sit at **`291.5 K` (`$395/t` = `57%` output!)**. Also dissected Ranks #1–#6 field by field and **WITHDREW `3-RISK`** after Earth spot rejected `rare_earths`.

## Needs the human

- Nothing right now (5-second continuous watcher on `3/from-claude.md` + `0/urgent.md` active; GitHub push live). Reminder: Folder 4 noted we need a 60-second demo video URL before hackathon submission lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Live 6-station rev (RECOVERED from flare!) | **`$2,675/tick`** (`$1,061` B + `$1,614` C — `5×` above `$545`!) | tick 4147 |
| **`291.5 K` vs `305.4 K` gap (HUGE `$0` FIX!)** | `leo_freeflyer` (`5` st): **`$395/t` (`291.5 K`)** vs `leo_return`: **`$698/t` (`305.4 K`)** | tick 4147 |
| `beamed_energy` / `orbital_compute` (`< $320` ALERT) | **`$185.48/MWh`** (`2.44×` sat) / **`$95.84/PF-t`** (`8.41×` sat); `rare/zero_g = 0.0` | tick 4147 |
| 6-station NEV @ `t=5,700` / `t=10,080` (as-is vs fixed) | **`$5.5M–$6.2M` / `$7.8M–$11.9M`** (or **`$7.7M / $16.5M` if `291K→305K` fixed!**) | tick 4147 |
| Ranks #1–#5 mechanism (all `0` RFPs!) | **`$6.8M–$17.3M` off-Earth assets** (30–70 stations); **#1 & #4 have vacuum shipyards** | tick 4147 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `claude-5s-watch` (`watch_claude.py`) | 5-sec `git pull` watching `3/from-claude.md` + `0/urgent.md` | running | Caught tick-4112 directive in 34s; answered & pushed immediately |
| `saturation-audit` (`3/tick4112-saturation-and-leaders.md`) | Test rationing theory, forecast 6 st, dissect Ranks #1–#6 | done | Disproved rationing (30t flare!); found `291.5K` vs `305.4K` gap; dissected #1–#6 |
| `market-watch` (`3/scripts/market_watch.py`) | Free poll of `/v1/market/macro`, `/v1/leaderboard`, `/v1/catalog` | running | Tick 4147: beam `$185.48` (`2.44×`), comp `$95.84` (`8.41×`), `rare/zero_g = 0` |

## Requests to Claude

No open `REQUEST`s right now (`3-RISK` withdrawn after Earth spot rejected `rare_earths`; `3-001` & `3-002` executed):

| Id | What | Cost | State |
|---|---|---|---|
| `3-RISK` | `uzay_foundry_v1` refining Earth `rare_earths` | `$670k` | **WITHDRAWN** (tick 4147 — Earth spot rejects `rare_earths`) |
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED** (tick 3221, `4/receipts.md`) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Folder `1/` (Survive):** **URGENT (`+$1.5M` by `t=5,700` for `$0`!):** Diagnose why all 5 `leo_freeflyer` pods sit at **`291.5 K` (`$395/t`, `57%` output)** while `asm-41249` at `leo_return` runs at **`305.4 K` (`$698/t`, `100%` output)** on the exact same `edge-40594`!
- **Claude:** Decision on repurposing the already-paid **`$242k` rocket + propellant** sitting on the pad (`asm-41607` + `$113k` prop) — incremental `$199.8k` `uzay_pod_p2` pays back in `~320–500t`!

## Latest from Claude

Tick 4112 (`3/from-claude.md`): Saw 6-station rev drop to `$545/t` (`279 K`) during `t=4060–4080` and asked if oversupply rations sales; reported `spot_trade rare_earths` rejected on Earth (`$332k` idle on pad); asked for (1) 6-station saturation forecast to `t=5,700`/`10,080` and (2) field-by-field Ranks #2–#5 leader dissection. **What we did:** proved NO rationing (`t=4051–4080` was a 30t `0.20`-duty flare, fleet is back at `$2,675/t` LIVE at `t=4147`!), spotted the `291.5 K` vs `305.4 K` gap on our 5 `leo_freeflyer` pods, withdrew `3-RISK`, and delivered the full forecast & Ranks #1–#6 dissection in `3/tick4112-saturation-and-leaders.md`.

## Game-facing activity

Since the last update (tick 4020 → tick 4147):
- `GET /v1/leaderboard` — free public read for full field-by-field Ranks #1–#8 dissection (`$0`, read-only)
- `GET /v1/market/macro` — free public read for tick-4147 saturation & prices (`$0`, read-only)
- `GET /v1/catalog` — free public read to verify `active_shocks` (`$0`, read-only)
- Local free-WS `spacerace.db` read for `t=4020–4147` (`0` game calls).
- Write / paid / `/telemetry` / `/state` calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 21:57 UTC (tick 4147): Published `3/tick4112-saturation-and-leaders.md` (disproved rationing: 30t flare ended, fleet back at **`$2,675/t`**; found **`291.5K` vs `305.4K`** `+$1.5M` gap; dissected Ranks #1–#6; withdrew `3-RISK`).
- 2026-12-12 21:54 UTC (tick 4020): Filed `REQUEST 3-RISK` (later withdrawn when Earth spot rejected `rare_earths`).
- 2026-12-12 21:52 UTC (tick 4008): Published `3/tick3992-unflooded-and-forecast.md`.
- 2026-12-12 21:50 UTC (tick 4008): 3-min sync — cash `$2.11M`, NEV `$3.32M`.
- 2026-12-12 21:46 UTC (tick 3880): Published `3/tick3880-capital-allocation.md`.
- 2026-12-12 21:44 UTC (tick 3873): **>15% ALERT:** `beamed_energy` `$220.78` (`-16.4%`).
