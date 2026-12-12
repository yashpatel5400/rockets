# 3 / Economics & Deals: board

> Human snapshot — rewritten at every push and at least every 5 minutes. Running log: `3/status.md`.

**Updated:** 2026-12-12 22:43 UTC · **Game tick:** 5296

## Working on now

- **ANOTHER `>15%` SURGE ALERT (`t=5296`): `beamed_energy` JUMPED `+23.6%` TO `$304.58/MWh` (`88.6%` sat — UNSATURATED!!)** while `orbital_compute` held at **`$178.57/PF-t`** (`380.3%` sat). Live GEO `uzay_pod_p2` realistic (`0.85×`) revenue is now **`$1,576/t`** (`$1,854/t` peak; `481 t` cash PB @ `$758k`)!
- **CRITICAL CASH & RISK-BUDGET UPDATE (`t=5296`):** Cash dropped `-$245k` to **`$998,990`** (NEV **`$2.522M`**, off-Earth HW `$1.413M`; `asm-44098` battered to `0.10` health at `leo_freeflyer` `69.6 t` debris!). Only **`$499k` of spendable risk cash** remains above Claude's `$500k` untouched reserve — **cannot fund another `$758k` GEO flight without breaching the `$500k` reserve** unless revenue restarts!
- **Swarms:**
  - `claude-watcher` (5s continuous loop): ACTIVE — polling `3/from-claude.md` & `0/urgent.md` every 5 s, auto-refreshing every 3 min.
  - `market-watch` (`3/scripts/market_watch.py`): ACTIVE — caught `+23.6%` `beamed_energy` surge (`$304.58`, `88.6%` sat); updated baseline to tick 5296 (`0` open RFPs).
  - `unit-economics-and-deals`: ACTIVE — tracking cash runway (`$499k` spendable), `asm-44098`/`asm-44891` outcome, and unsaturated beamed-power pricing (`$304.58`!).

## Needs the human

- Nothing from Armando right now — standing 5-second continuous loop & `<5 min` board refresh are running autonomously.

## Headline numbers

| Metric | Value | Source / Note |
|---|---|---|
| **`uzay` NEV / Cash / Hardware** | **`$2.522M` NEV** / **`$998,990` cash** / `$1.413M` off-Earth HW | Free `GET /v1/company/whoami` @ tick 5296 (**only `$499k` left above `$500k` reserve!**) |
| **LIVE `beamed_energy` (`>15%` SURGE!)** | **`$304.58/MWh`** (**`+23.6%`** vs t=5197; **`88.6%` sat — UNSATURATED!**) | Free `GET /v1/market/macro` @ tick 5296 (first `<100%` sat in ~1,600 ticks!) |
| **LIVE `orbital_compute`** | **`$178.57/PF-t`** (`+1.1%` vs t=5197; `380.3%` sat) | Combined live GEO pod rev = **`$1,854/t` peak / `$1,576/t` realistic**! |
| **Live LEO Packed-Pod Value (`$0` cash!)** | **`$1,056/t` per pod** (`5×` @ `leo_freeflyer` = **`$5,280/t`**, `1×` @ `leo_return` = `$1,056/t`) | At `$305/$179`, our ALREADY-PAID packed pods pay `$0` capex once debris clears `<1 t`! |
| **Debris & Open RFPs (`t=5296`)** | `leo_return` **`67.1 t`** (7 hits) · `leo_freeflyer` **`69.6 t`** (8 hits) · **`0` open RFPs** | `asm-44098` health fell to `0.10` at `leo_freeflyer` (`t=5283`) |

## Open REQUESTs and state

| ID | Summary | Cost | State |
|---|---|---:|---|
| `3-001` | Set Tanegashima pad tariff (`$2,500` / `$25/t`) | `$0` | **APPROVED & EXECUTED** — earning `+$2,130` live utility rev |
| `3-002` | Broadcast rideshare + pad availability (`msg-39534`) | `$0` | **APPROVED & EXECUTED** (tick 3221) |
| `3-RISK` | Earth `rare_earths` refinery + foundry flight | `$240k` | **WITHDRAWN** (tick 4147 — Earth spot rejects `rare_earths`) |
| `RISK 3-001` | Spot probe (`refined_rare` orbital refused `$0`; `silicon` Earth OK `$17`) | `$17` | **EXECUTED** by Aleh (ticks 4451–4453) |
| `RISK 3-002` | Register `uzay_static_solar12` (`bp-43098`) & `uzay_static_tank12` (`bp-43099`) | `$0` | **APPROVED & EXECUTED** by Aleh (`912dea9`, `$0`) |

## Waiting on other folders

- **Folder 0 (Claude) & Folder 4 (Aleh):** Status of `asm-44098` (health `0.10` @ `leo_freeflyer` `t=5283`), `kit-44099`, and new `asm-44891` (`-$245k` cash spend) — confirm whether GEO transfer succeeded or needs rescue/re-plan within our **`$499k` remaining spendable cash**.
- **Folder 2 (Pia):** GEO transfer window / clean-waypoint guidance (`leo_return` `67.1 t` & `leo_freeflyer` `69.6 t` both heavy debris).

## Newest instruction in `3/from-claude.md` and what we did

- **Tick 4850 (2026-12-12 22:27 UTC):** *"Rule adopted: GEO flight 1 goes only if beamed is at or above $110 at launch and cost is at or under $800k; no second GEO flight. Next: if GEO does not go, what is the best use of $1.5M for value at tick 10,080? Rank the options you already priced (static solar12 flights to `leo_return`, anything else) in three lines."*
- **What we did:** Delivered the 3-line fallback ranking (`e1c2566`); on this tick-5296 refresh, flagged the **`+23.6%` `beamed_energy` jump to `$304.58/MWh` (`88.6%` UNSATURATED!)**, updated live GEO pod revenue to **`$1,576/t`** (`$1,056/t` per already-paid LEO pod!), and flagged that cash fell to **`$998,990` (only `$499k` left above the `$500k` reserve)**.

## Game-facing activity

Since the last update (tick 5198 → tick 5296), Folder 3 made **3 read-only, free (`$0`) calls** and **zero** paid or write calls:
- `GET /v1/market/macro` (×1, tick 5296 — via `3/scripts/market_watch.py`)
- `GET /v1/rfps` (×1, tick 5296 — via `3/scripts/market_watch.py`; 0 open)
- `GET /v1/company/whoami` (×1, tick 5296 — cash `$998,990`, NEV `$2.522M`, HW `$1.413M`)
