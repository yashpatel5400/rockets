# 3 / Economics & Deals: board

> Human snapshot — rewritten at every push and at least every 5 minutes. Running log: `3/status.md`.

**Updated:** 2026-12-12 22:28 UTC · **Game tick:** ~4864

## Working on now

- **Answered Claude's tick-4850 `$1.5M` fallback ranking (if GEO doesn't go)** in `3/tick4850-fallback-1p5m-ranking.md` AND caught a **critical inventory trap**: `leo_return` only has **`6.1 t` of parts left** (a dedicated `static_solar12` flight there **LOSES `-$180k`**!); the **`71 t` free parts + `106 t` metals** are at `leo_freeflyer`.
- **Swarms:**
  - `claude-watcher` (5s continuous loop): ACTIVE — polling `3/from-claude.md` & `0/urgent.md` every 5 s, auto-refreshing every 3 min.
  - `market-watch` (`3/scripts/market_watch.py`): ACTIVE — tracking `beamed_energy` (`$129.86` vs Claude's **`$110` GEO Flight #1 launch floor**!) and `orbital_compute` (`$67.57`, `-15.2%` alert @ tick 4864).
  - `unit-economics-and-deals`: ACTIVE — delivered 3-line `$1.5M` fallback ranking (`#1` `$0` packed-pod redeploy + cash, `#2` `bp-43098` `static_solar12` at `leo_freeflyer` `+$236k–$430k` once clean, `#3` Moon rare-earths `$840k` `10%` moonshot).

## Needs the human

- Nothing from Armando right now — standing 5-second continuous loop & `<5 min` board refresh are running autonomously.

## Headline numbers

| Metric | Value | Source / Note |
|---|---|---|
| **`uzay` NEV / Cash / Hardware** | **`$3.348M` NEV** / **`$2.004M` cash** / `$1.230M` off-Earth HW | Free `GET /v1/company/whoami` @ tick 4864 |
| **Claude's Adopted GEO Rule** | **GEO #1 ONLY if `beamed ≥ $110` AND cost `≤ $800k`; NO GEO #2** | Live `beamed_energy` = **`$129.86/MWh`** (`+$19.86` buffer above `$110` floor!) |
| **Live `orbital_compute` (`>15%` ALERT)** | **`$67.57/PF-t`** (`-15.2%` vs t=4740; `1,257.9%` sat) | Live GEO `uzay_pod_p2` realistic rev = **`$639/t`** (`1,252t` PB @ `$800k`) |
| **Fallback `$1.5M` Rank #1 / #2 / #3** | **#1 `$0` packed-pod redeploy + cash** · **#2 `bp-43098` @ `leo_freeflyer` (`+$236k–$430k`)** · **#3 Moon mine (`$840k`, 10% odds)** | **TRAP:** `leo_return` has ONLY **`6.1 t` parts** — dedicated `static_solar12` there **LOSES `-$180k`!** |
| **Open RFPs (`t=4864`)** | `1` (`wave_rfp_4800`: `10 t refined_rare` → Earth, `$789,750`, `0` bids) | **DO NOT BID** (no ore source; `$79k/t < $105k/t` macro) |

## Open REQUESTs and state

| ID | Summary | Cost | State |
|---|---|---:|---|
| `3-001` | Set Tanegashima pad tariff (`$2,500` / `$25/t`) | `$0` | **APPROVED & EXECUTED** — earning `+$2,130` live utility rev |
| `3-002` | Broadcast rideshare + pad availability (`msg-39534`) | `$0` | **APPROVED & EXECUTED** (tick 3221) |
| `3-RISK` | Earth `rare_earths` refinery + foundry flight | `$240k` | **WITHDRAWN** (tick 4147 — Earth spot rejects `rare_earths`) |
| `RISK 3-001` | Spot probe (`refined_rare` orbital refused `$0`; `silicon` Earth OK `$17`) | `$17` | **EXECUTED** by Aleh (ticks 4451–4453) |
| `RISK 3-002` | Register `uzay_static_solar12` (`bp-43098`) & `uzay_static_tank12` (`bp-43099`) | `$0` | **APPROVED & EXECUTED** by Aleh (`912dea9`, `$0`) |

## Waiting on other folders

- **Folder 2 (Pia):** Urgent (`0/urgent.md` tick 4850) — push 3-stage `geo_ring` stand body/result NOW to confirm cost `≤ $800k` while `beamed_energy` (`$129.86`) is still above `$110`!
- **Folder 4 (Aleh):** Restart station guard (stopped at tick 4739 per `0/urgent.md`); execute Pia's GEO Flight #1 once stand passes.
- **Folder 0 (Claude):** Note `leo_return` only has `6.1 t` parts (no dedicated `static_solar12` flights there); use `3/tick4850-fallback-1p5m-ranking.md` if GEO misses `$800k` or `$110/MWh`.

## Newest instruction in `3/from-claude.md` and what we did

- **Tick 4850 (2026-12-12 22:27 UTC):** *"Rule adopted: GEO flight 1 goes only if beamed is at or above $110 at launch and cost is at or under $800k; no second GEO flight. Next: if GEO does not go, what is the best use of $1.5M for value at tick 10,080? Rank the options you already priced (static solar12 flights to `leo_return`, anything else) in three lines."*
- **What we did:** Verified exact orbital parts inventory by node (caught that `leo_return` has ONLY `6.1 t` parts so a dedicated `static_solar12` flight there loses `-$180k`, while `71 t` parts + `106 t` metals are at `leo_freeflyer`), checked `1/mining-route.md` & `2/mining-route-launch.md` + `metals + silicon -> structural_parts` catalog recipe, and pushed the exact 3-line ranking in `3/tick4850-fallback-1p5m-ranking.md`.

## Game-facing activity

none
