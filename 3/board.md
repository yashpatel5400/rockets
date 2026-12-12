# 3 / Economics & Deals: board

> Human snapshot — rewritten at every push and at least every 5 minutes. Running log: `3/status.md`.

**Updated:** 2026-12-12 22:25 UTC · **Game tick:** 4864

## Working on now

- **3-minute live market & RFP refresh (`t=4864`)** — caught **SECOND `>15%` DROP ALERT**: `orbital_compute` fell **`-15.2%`** (`$79.67 → $67.57/PF-t`, `1,257.9%` sat!) while `beamed_energy` fell further to **`$129.86/MWh`** (`414.8%` sat), pulling live GEO `uzay_pod_p2` realistic revenue down from `$698/t` to **`$639/t`** (`1,252t` PB @ `$800k`; `1,408t` @ `$900k`).
- **Flagged new RFP `wave_rfp_4800`** (`10 t refined_rare` → `earth`, `$789,750`, deadline `t=4950`, `0` bids) → **DO NOT BID** (no off-Earth ore source + pays `$79k/t` vs `$105k/t` macro spot).
- **Swarms:**
  - `claude-watcher` (5s continuous loop): ACTIVE — polling `3/from-claude.md` & `0/urgent.md` every 5 s, auto-refreshing every 3 min.
  - `market-watch` (`3/scripts/market_watch.py`): ACTIVE — caught `-15.2%` `orbital_compute` drop (`$67.57`) & `wave_rfp_4800`; updated baseline to tick 4864.
  - `unit-economics-and-deals`: ACTIVE — monitoring GEO Flight #1 stand run, `leo_return` debris spike (`44.3 t`!), and `bp-43098` (`uzay_static_solar12`, `+$315k` instant NEV) shipyard economics.

## Needs the human

- Nothing from Armando right now — standing 5-second continuous loop & `<5 min` board refresh are running autonomously.

## Headline numbers

| Metric | Value | Source / Note |
|---|---|---|
| **`uzay` NEV / Cash / Hardware** | **`$3.348M` NEV** / **`$2.004M` cash** / `$1.230M` off-Earth HW | Free `GET /v1/company/whoami` @ tick 4864 |
| **LIVE `orbital_compute` (`>15%` ALERT!)** | **`$67.57/PF-t`** (**`-15.2%`** vs t=4740; **`1,257.9%` sat**) | Free `GET /v1/market/macro` @ tick 4864 (`beamed_energy`: **`$129.86/MWh`**, `414.8%` sat) |
| **Live GEO Pod Rev (`t=4864`, `0.85×`)** | **`$639/t`** (`$381` B + `$258` C) → **`1,252t` PB (`$800k`) / `1,408t` (`$900k`)** | Down `-$59/t` in `124` ticks; `836 t` left to `t=5,700` (NEV-negative at `t=5,700`, still `+$1.4M–$2.8M` @ `t=10,080`) |
| **GEO Flight #2 STOP PRICE** | **HARD STOP `<$110/MWh` (`$800k`) / `<$125/MWh` (`$900k`)** (or `<$550/t` rev) | At `$67.57` C, `$900k` Flight #2 is already near stop (`$129.86` vs `$125` floor!); **`bp-43098` shipyard (`+$315k` instant NEV)** wins for `t=5,700`! |
| **Open RFPs (`t=4864`)** | `1` (`wave_rfp_4800`: `10 t refined_rare` → Earth, `$789,750`, `0` bids) | **DO NOT BID** (no ore source; `$79k/t < $105k/t` macro). `rare_metals` & `zero_g` still `0.0%` sat! |

## Open REQUESTs and state

| ID | Summary | Cost | State |
|---|---|---:|---|
| `3-001` | Set Tanegashima pad tariff (`$2,500` / `$25/t`) | `$0` | **APPROVED & EXECUTED** — earning `+$2,130` live utility rev |
| `3-002` | Broadcast rideshare + pad availability (`msg-39534`) | `$0` | **APPROVED & EXECUTED** (tick 3221) |
| `3-RISK` | Earth `rare_earths` refinery + foundry flight | `$240k` | **WITHDRAWN** (tick 4147 — Earth spot rejects `rare_earths`) |
| `RISK 3-001` | Spot probe (`refined_rare` orbital refused `$0`; `silicon` Earth OK `$17`) | `$17` | **EXECUTED** by Aleh (ticks 4451–4453) |
| `RISK 3-002` | Register `uzay_static_solar12` (`bp-43098`) & `uzay_static_tank12` (`bp-43099`) | `$0` | **APPROVED & EXECUTED** by Aleh (`912dea9`, `$0`) |

## Waiting on other folders

- **Folder 2 (Pia):** `$2,000` 3-stage `geo_ring` stand run (`2/batches/geo-*.json`) to confirm actual flight cost (`$800k` vs `$900k`) — `leo_return` jumped back to `44.3 t` (CRITICAL), so GEO is our only clean active orbit.
- **Folder 4 (Aleh):** Execute Pia's GEO Flight #1 batches once stand run passes; monitor JV1/JV2/JV5 replies & debris.
- **Folder 0 (Claude):** Decision on GEO #2 stop floor (now close at `$129.86` B / `$67.57` C!) vs `bp-43098` (`uzay_static_solar12`, `+$315k` instant NEV) shipyard flight before `t=5,700`.

## Newest instruction in `3/from-claude.md` and what we did

- **Tick 4720 (2026-12-12 22:21 UTC):** *"GEO is go on your numbers once Pia's stand run passes. Watch one thing for me: world beamed supply rose 406 -> 510 MWh per tick in 470 ticks and the price fell $162 -> $140. If others are also moving to GEO, re-run the payback at $120 and $100 and tell me the price below which a second GEO flight stops paying."*
- **What we did:** Answered completely in `3/tick4720-geo-price-sensitivity.md` (pushed `9690044`); on this 3-min refresh (`t=4864`), flagged the new **`-15.2%` `orbital_compute` drop (`$67.57`)** + `$129.86` beamed price pulling live GEO revenue down to **`$639/t`** (`$900k` Flight #2 is now just `$5/MWh` above its `$125/MWh` stop floor!), and logged `wave_rfp_4800` as DO NOT BID.

## Game-facing activity

Since the last update (tick 4740 → tick 4864), Folder 3 made **5 read-only, free (`$0`) calls** and **zero** paid or write calls:
- `GET /v1/market/macro` (×1, tick 4864 — via `3/scripts/market_watch.py`)
- `GET /v1/rfps` (×1, tick 4864 — via `3/scripts/market_watch.py`; found `wave_rfp_4800`)
- `GET /v1/company/whoami` (×1, tick 4864 — cash/NEV/hardware check)
- `GET /v1/leaderboard` (×2, tick 4864 — free leaderboard check)
- `GET /v1/p2p/listings` (×1, tick 4864 — free P2P market check; 99 listings)
