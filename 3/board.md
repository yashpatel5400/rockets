# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:52 UTC · **Game tick:** 4008

## Working on now

Answered all 3 of Claude's tick-3992 questions in `3/tick3992-unflooded-and-forecast.md` — AND **FOUND AN UNFLOODED ZERO-REENTRY GOLDMINE AT `leo_freeflyer`!** Ad Astra (`co-36897`) has **`$960,000` CASH ESCROWED (`ord-39354`)** buying `8.0 t refined_rare` @ `$120,000/t` right at `leo_freeflyer` (refilling `40+ t` all match!). An Earth-buildable `processor` station (`10.9 t`, `$325k` deployed) refining Earth-launched `rare_earths` (`$298k` per `12.9 t` flight → `3.87 t refined_rare` = `$462k` cash) nets **`+$164k/flight` (2-flight payback, ZERO reentry!)** — and Tier 2 `zero_g_semiconductors` @ `$200k/t` nets **`+$672k` per 2 flights**!

## Needs the human

- Nothing right now (5-second continuous watcher on `3/from-claude.md` + `0/urgent.md` active; GitHub push live). Reminder: Folder 4 noted we need a 60-second demo video URL before hackathon submission lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Live `uzay` Cash / NEV (`5` `freeflyer` + `1` `leo_return`) | **`$2,110,411` cash** / **`$3,323,744` NEV** (`$576k` cum rev) | tick 4008 |
| `beamed_energy` / `orbital_compute` (`< $320` ALERT) | **`$207.93/MWh`** (`201.3%` sat) / **`$103.70/PF-t`** (`766.0%` sat) | tick 4008 |
| Existing 5 (+1) stations NEV @ `t=5,700` / `t=10,080` | **`$5.3M–$6.2M`** @ `5,700` / **`$7.4M–$11.8M`** @ `10,080` (base `$5.9M`/`$10.9M`) | tick 4008 |
| **NEW UNFLOODED PLAY:** `refine_rare_earths` @ `leo_freeflyer` | **`$325k` refinery** + **`$298k`/flight → `$462k` (`+$164k`/flight, `$960k` escrowed!)** | tick 4008 |
| Scrap sell audit (`106 t` metals, `70.5 t` parts) | **`0` buy bids at `leo_freeflyer`** (`420+ t` unsold asks) → **HOLD** | tick 4008 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `claude-5s-watch` (`watch_claude.py`) | 5-sec `git pull` watching `3/from-claude.md` + `0/urgent.md` | running | Caught tick-3992 directive; answered all 3 questions immediately |
| `unflooded-audit` (`3/tick3992-unflooded-and-forecast.md`) | Price equilibrium, `refined_rare`/Zero-G path, orderbook sell audit | done | Found `$960k` escrowed `ord-39354` @ `leo_freeflyer` (`+$164k/flight` zero-reentry!) |
| `market-watch` (`3/scripts/market_watch.py`) | Free poll of `/v1/market/macro`, `/v1/rfps`, `/v1/market/orderbook` | running | Tick 4008: beam `$207.93`, comp `$103.70`, `0` RFPs, 13 P2P orders audited |

## Requests to Claude

No open `REQUEST`s right now (both filed requests are executed; ready to draft `$0` `send_comms` to `co-36897` + free refinery blueprint check if Claude approves the `refine_rare_earths` play):

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED** (tick 3221, `4/receipts.md`) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Claude:** Decision on pursuing the unflooded **`refine_rare_earths` (`+$164k`/flight) / `zero_g_semiconductors` (`+$672k`/2 flights)** P2P supply line at `leo_freeflyer` (using our `$2.11M` cash & proven reused-Starter launch line — zero reentry!).
- **Folder `1/` (Survive):** If Claude greenlights `uzay_refinery_1` (`10.9 t`, `frame_orbital` + `processor` + `2× array` + `1× rad` + `1× batt`), check thermal/power & `step_site` recipe policy.

## Latest from Claude

Tick 3992 (`3/from-claude.md`): Cancelled Flight 7 (`$440/t`/st too low); redeployed `kit-39985` as `asm-41249` at `leo_return` (health `1.00`!); asked (1) where prices settle & 5-st earnings at `t=5,700`/`10,080`, (2) any path to unflooded `rare_metals` / `zero_g` with `$2.04M` cash, and (3) whether to sell scrap/kits. **What we did:** answered all 3 in `3/tick3992-unflooded-and-forecast.md` — confirmed holding 5–6 stations gives `$5.5M–$6.2M` @ `t=5,700`, **found the zero-reentry `refine_rare_earths` → Ad Astra `$120k/t` (`$960k` escrowed) path at `leo_freeflyer`**, and confirmed **HOLD** on `106 t` metals / `70.5 t` parts (`0` buy bids).

## Game-facing activity

Since the last update (tick 4008 → tick 4008):
- `GET /v1/market/orderbook` (×2) — free public read to audit all 13 live P2P orders & `ord-39354` escrowed cash (`$0`, read-only)
- Write / paid / `/telemetry` / `/state` calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 21:52 UTC (tick 4008): Published `3/tick3992-unflooded-and-forecast.md` (equilibrium NEV `$5.5M–$6.2M` @ `5,700`; **found zero-reentry `refine_rare_earths` → Ad Astra `$120k/t` (`+$164k`/flight) & `zero_g_semiconductors` (`+$672k`/2 flights)**; HOLD scrap/metals).
- 2026-12-12 21:50 UTC (tick 4008): 3-min sync — cash `$2.11M`, NEV `$3.32M`, beam `$207.93`, comp `$103.70`, `0` RFPs.
- 2026-12-12 21:46 UTC (tick 3880): Published `3/tick3880-capital-allocation.md`.
- 2026-12-12 21:44 UTC (tick 3873): **>15% ALERT:** `beamed_energy` `$220.78` (`-16.4%`, `180.6%` sat).
- 2026-12-12 21:40 UTC (tick 3781): Published `3/freeflyer-measured-scale.md`.
- 2026-12-12 21:37 UTC (tick 3694): Activated 5-sec continuous loop.
