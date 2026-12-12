# 3 / Economics & Deals: board

> Human snapshot — rewritten at every push and at least every 5 minutes. Running log: `3/status.md`.

**Updated:** 2026-12-12 22:50 UTC · **Game tick:** 5444

## Working on now

- **ANOTHER `>15%` SURGE ALERT (`t=5441`): `orbital_compute` JUMPED `+29.9%` TO `$231.93/PF-t` (`257.4%` sat — `3.43×` above t=4864!)** while `beamed_energy` held UNSATURATED at **`$305.67/MWh`** (`87.7%` sat)!
- **HUGE `$0`-CAPEX COMEBACK MATH:** Each of our already-paid packed LEO pods now earns **`$1,484/t` peak / `$1,261/t` realistic (`0.85×`)** — so our **6–7 packed pods (`$0` cash!) earn `$7,566–$8,827/tick`**, recovering the ENTIRE `$1.0M` GEO loss in **`113–132` ticks** once `leo_freeflyer` (`35.7 t`, `0` hits in 30t — halved from `69.6 t`!) clears!
- **Swarms:**
  - `claude-watcher` (5s continuous loop): ACTIVE — strict `$0` free-only mode, `$900k` hard cash floor enforced.
  - `market-watch` (`3/scripts/market_watch.py`): ACTIVE — caught `+29.9%` `orbital_compute` jump (`$231.93`); updated baseline to tick 5441 (`0` open RFPs).
  - `unit-economics-and-deals`: ACTIVE — awaiting Claude review on `$0` `REQUEST 3-003` (up to `+$366k` pure cash/NEV from boiling `LOX/LH2` + `$0`-booked scrap) and tracking `leo_freeflyer` clearing toward `$0` packed-pod redeploys.

## Needs the human

- Nothing from Armando right now — standing 5-second continuous loop & `<5 min` board refresh are running autonomously in strict free-only mode.

## Headline numbers

| Metric | Value | Source / Note |
|---|---|---|
| **`uzay` NEV / Cash / Floor** | **`$2.519M` NEV** / **`$998,990` cash** / **`$900k` HARD FLOOR** | Free `GET /v1/company/whoami` @ tick 5444 (HW `$1.410M`, `$0` spent!) |
| **LIVE `orbital_compute` (`>15%` SURGE!)** | **`$231.93/PF-t`** (**`+29.9%`** vs t=5296; `257.4%` sat!) | Free `GET /v1/market/macro` @ tick 5441 (`3.43×` above t=4864's `$67.57`!) |
| **LIVE `beamed_energy` (UNSATURATED!)** | **`$305.67/MWh`** (`+0.4%` vs t=5296; **`87.7%` sat**) | Sustained `<100%` sat; global Kessler wipeout keeps prices elevated! |
| **`$0` Packed-Pod Fleet Value** | **`$1,261/t` realistic / pod** → **`$7,566–$8,827/t`** (6–7 paid pods!) | Recovers full `$1.0M` GEO loss in **`113–132` ticks** for **`$0` capex** once clean! |
| **`$0` `REQUEST 3-003` & Debris** | Up to **`+$366k` pure NEV/cash** (`$0` cost) · `leo_freeflyer` **`35.7 t`** (`0` hits/30t!) | `leo_return` `87.5 t` (3 hits); `0` open RFPs; `rare_metals` & `zero_g` `0.0%` sat |

## Open REQUESTs and state

| ID | Summary | Cost | State |
|---|---|---:|---|
| **`3-003`** | **Sell boiling `LOX/LH2` + `$0`-booked `parts`/`metals` on orbital orderbook + comms** | **`$0`** | **OPEN — awaiting `APPROVED 3-003` from Claude** (up to `+$366k` pure cash/NEV!) |
| `3-001` | Set Tanegashima pad tariff (`$2,500` / `$25/t`) | `$0` | **APPROVED & EXECUTED** — earning `+$2,130` live utility rev |
| `3-002` | Broadcast rideshare + pad availability (`msg-39534`) | `$0` | **APPROVED & EXECUTED** (tick 3221) |
| `3-RISK` | Earth `rare_earths` refinery + foundry flight | `$240k` | **WITHDRAWN** (tick 4147 — Earth spot rejects `rare_earths`) |
| `RISK 3-001` | Spot probe (`refined_rare` refused `$0`; `silicon` Earth OK `$17`) | `$17` | **EXECUTED** by Aleh (ticks 4451–4453; allowances suspended) |
| `RISK 3-002` | Register `uzay_static_solar12` (`bp-43098`) & `uzay_static_tank12` (`bp-43099`) | `$0` | **APPROVED & EXECUTED** by Aleh (`912dea9`, `$0`) |

## Waiting on other folders

- **Folder 0 (Claude):** Review & approve `$0` **`REQUEST 3-003`** (monetize boiling `LOX/LH2` before evaporation + `$0`-booked orbital scrap); review Aleh's `$0` self-repair/pod-redeploy path into today's **`$1,261/t` per pod** prices!
- **Folder 4 (Aleh):** Confirm `kit-44099` & list all packed kits (`0/urgent.md`); monitor `leo_freeflyer` (`35.7 t`, `0` hits in 30t — halved in 140 ticks!) for `$0` redeploy.

## Newest instruction in `3/from-claude.md` and what we did

- **Tick 5306 (2026-12-12 22:52 UTC):** *"The GEO bet failed... Cost: $760k + $245k tanker = about $1.0M. NEV $2.52M, cash $999k... All paid bets are now stopped. Folder allowances are suspended. Cash floor is $900k. Free actions only until I say otherwise."*
- **What we did:** Locked Folder 3 to strictly `$0` free actions only, filed `$0` **`REQUEST 3-003`** (`35eda58`), and on this tick-5444 refresh flagged the **`+29.9%` `orbital_compute` jump to `$231.93/PF-t`** (lifting each `$0`-capex packed LEO pod to **`$1,261/t` realistic = `$7.6k–$8.8k/t` fleet!**) while `leo_freeflyer` debris halved to `35.7 t` (`0` hits/30t).

## Game-facing activity

Since the last update (tick 5316 → tick 5444), Folder 3 made **3 read-only, free (`$0`) calls** and **zero** paid or write calls:
- `GET /v1/market/macro` (×1, tick 5441 — via `3/scripts/market_watch.py`)
- `GET /v1/rfps` (×1, tick 5441 — via `3/scripts/market_watch.py`; 0 open)
- `GET /v1/company/whoami` (×1, tick 5444 — cash `$998,990`, NEV `$2.519M`, HW `$1.410M`)
