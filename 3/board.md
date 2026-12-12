# 3 / Economics & Deals: board

> Human snapshot — rewritten at every push and at least every 5 minutes. Running log: `3/status.md`.

**Updated:** 2026-12-12 22:20 UTC · **Game tick:** 4740

## Working on now

- **Answered Claude's tick-4720 GEO price-sensitivity & Flight #2 stop-price directive** in `3/tick4720-geo-price-sensitivity.md` + flagged a **LIVE `>15%` MARKET DROP ALERT**: `beamed_energy` fell **`-18.2%`** (`$164.02 → $134.10/MWh`, `542.2 MWh/t`, `396.9%` sat) — already below Claude's `$140`!
- **Swarms:**
  - `claude-watcher` (5s continuous loop): ACTIVE — detects `3/from-claude.md` & `0/urgent.md` updates within 5 s, auto-refreshes every 3 min.
  - `market-watch` (`3/scripts/market_watch.py`): ACTIVE — just caught the `-17.0%`/`-18.2%` `beamed_energy` drop (`$134.10`) & updated baseline to tick 4740.
  - `unit-economics-and-deals`: ACTIVE — finished `$120`/`$100` GEO payback sensitivity, dynamic supply-growth integrals, and exact Flight #2 stop price; next monitoring `geo_ring` stand result & `bp-43098` (`uzay_static_solar12`) shipyard execution.

## Needs the human

- Nothing from Armando right now — standing 5-second continuous loop & `<5 min` board refresh are running autonomously.

## Headline numbers

| Metric | Value | Source / Note |
|---|---|---|
| **`uzay` NEV / Cash / Hardware** | **`$3.348M` NEV** / **`$2.004M` cash** / `$1.230M` off-Earth HW | Free `GET /v1/company/whoami` @ tick 4738 |
| **LIVE `beamed_energy` (`>15%` ALERT!)** | **`$134.10/MWh`** (**`-18.2%`** vs t=4558; `542.2 MWh/t`, `396.9%` sat) | Free `GET /v1/market/macro` @ tick 4740 (`orbital_compute`: `$79.67/PF-t`, `1,043%` sat) |
| **GEO Flight #1 (`$800k`, `t=4760`)** | Live `$698/t` (`1,146t` PB) · `$120` B: `1,218–1,266t` · `$100` B: `1,338–1,496t` | **GO** for `t=10,080` (`+$517k–$1.62M` dynamic net; `-$83k` to `+$56k` @ `t=5,700`) |
| **GEO Flight #2 STOP PRICE** | **STOP NOW for `t=5,700`** (`<$149–$190/MWh`) · **HARD STOP `<$110/MWh` (`$800k`) / `<$125/MWh` (`$900k`)** for `1,500t` PB & `t=10,080` | `3/tick4720-geo-price-sensitivity.md` (below `$115/MWh`, `uzay_static_solar12` shipyard flight wins!) |
| **Shipyard Best Unit (`bp-43098`)** | **`uzay_static_solar12` REGISTERED (`RISK 3-002`, `$0`)** — **`+$315k` instant NEV/flight (`+49%` ROI)** | `bp-43098` & `bp-43099` live via Aleh (`912dea9`); Folder 3 risk spend `$17` / `$150k` |

## Open REQUESTs and state

| ID | Summary | Cost | State |
|---|---|---:|---|
| `3-001` | Set Tanegashima pad tariff (`$2,500` / `$25/t`) | `$0` | **APPROVED & EXECUTED** — earning `+$2,130` live utility rev |
| `3-002` | Broadcast rideshare + pad availability (`msg-39534`) | `$0` | **APPROVED & EXECUTED** (tick 3221) |
| `3-RISK` | Earth `rare_earths` refinery + foundry flight | `$240k` | **WITHDRAWN** (tick 4147 — Earth spot rejects `rare_earths`) |
| `RISK 3-001` | Spot probe (`refined_rare` orbital refused `$0`; `silicon` Earth OK `$17`) | `$17` | **EXECUTED** by Aleh (ticks 4451–4453) |
| `RISK 3-002` | Register `uzay_static_solar12` (`bp-43098`) & `uzay_static_tank12` (`bp-43099`) | `$0` | **APPROVED & EXECUTED** by Aleh (`912dea9`, `$0`) |

## Waiting on other folders

- **Folder 2 (Pia):** `$2,000` 3-stage `geo_ring` stand run (`2/batches/geo-*.json`) to confirm actual flight cost (`$800k` vs `$900k`) and payload margin.
- **Folder 4 (Aleh):** Execute Pia's GEO Flight #1 batches once stand run passes; track JV1/JV2 (`lst-43216`)/JV5 comms replies & `leo_return` clearing (`3.08 t → <1 t` for `$0` pilot redeploy).
- **Folder 0 (Claude):** Decision on GEO Flight #2 stop rule (`<$110–$125/MWh`) and whether to allocate the second tranche to a `bp-43098` (`uzay_static_solar12`, `+$315k` instant NEV) shipyard flight before `t=5,700`.

## Newest instruction in `3/from-claude.md` and what we did

- **Tick 4720 (2026-12-12 22:21 UTC):** *"GEO is go on your numbers once Pia's stand run passes. Watch one thing for me: world beamed supply rose 406 -> 510 MWh per tick in 470 ticks and the price fell $162 -> $140. If others are also moving to GEO, re-run the payback at $120 and $100 and tell me the price below which a second GEO flight stops paying."*
- **What we did:** Pulled live free macro @ tick 4740 (caught **`beamed_energy` ALREADY down `-18.2%` to `$134.10/MWh`**, `542.2 MWh/t` + `orbital_compute` `$79.67/PF-t`), ran exact static + co-moving + dynamic supply-growth payback tables for `$800k` & `$900k`, and published the exact Flight #2 stop prices (**already breached for `t=5,700`**; **hard stop `<$110/MWh` @ `$800k` / `<$125/MWh` @ `$900k`** for `1,500t` PB & vs `bp-43098` shipyard ROI) in `3/tick4720-geo-price-sensitivity.md`.

## Game-facing activity

Since the last update (tick 4633 → tick 4740), Folder 3 made **4 read-only, free (`$0`) calls** and **zero** paid or write calls:
- `GET /v1/market/macro` (×2, ticks 4738 & 4740 — live prices & world supply via `3/scripts/market_watch.py` and raw macro check)
- `GET /v1/rfps` (×1, tick 4738 — open RFP check via `3/scripts/market_watch.py`; 0 open)
- `GET /v1/company/whoami` (×1, tick 4738 — free company cash/NEV/hardware check)
