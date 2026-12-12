# 3 / Economics and deals: board

> The human who owns this folder watches this page. The folder's orchestrator rewrites it (does not append) at every push, so it always shows the present state. Open it on GitHub and refresh.

**Updated:** 2026-12-12 21:33 UTC · **Game tick:** 3506

## Working on now

Answered BOTH urgent Claude directives (ticks 3427 & 3454) in `3/pilot-audit-and-relocation.md` AND triggered **TWO market alerts**: `beamed_energy` breached Claude's **`< $320/MWh` floor** (`$318.53–$318.74/MWh`, `77.8%` sat) and `orbital_compute` dropped `-19.8%` (`$145.83/PF-t`, `500.2%` sat). Found the **smoking gun** for `uzay_pilot_1`'s `$225/t` beamed reading: tick 3423 earned full **`$518.45/t` beam + `$740.52/t` compute = `$1,259/t`** (`1.44 MWh/t`, exact to `0.2%`), then `uzay_fdir_v1` throttled duty to `0.10` (7 ticks) and `~0.51` (22 ticks)! Priced `geo_ring` (`$766k`, **`$1,755/t`**, `459t` PB, **`+$2.39M` NEV @ `t=5700`**) vs `eml4_shipyard` (`$656/t` compute-only, `1,168t` PB).

## Needs the human

- Nothing blocking right now (free market sync, stream analysis, and GitHub push access all active). Reminder: Folder 4 noted we will need a 60-second demo video URL before hackathon submission lock.

## Headline numbers

| Number | Value | As of |
|---|---|---|
| `beamed_energy` (**BREACHED `< $320` FLOOR!**) | **`$318.74/MWh`** (`102.0/131.0`, **`77.8%` sat** — **ALERT**) | tick 3506 |
| `orbital_compute` (**`-19.8%` MOVE ALERT!**) | **`$145.83/PF-t`** (`516.0/103.1`, **`500.2%` sat** — **ALERT**) | tick 3506 |
| Pilot `asm-39925` true full-duty vs throttled | **`$1,259/t`** (t=3423: `$518` B + `$741` C) → **`$134/t`** (`0.10`) → **`$635/t`** (`~0.51`) | ticks 3423–3452 |
| Station 2 LEO Go/No-Go (`$452k` CAPEX) | **`>= $302/t` avg** (1,500t cap) / **`$210/t`** (judges) / **`$69/t`** (match) | tick 3506 |
| `geo_ring` vs `eml4_shipyard` (NEW 3-stage `$766k`) | **`geo_ring`: `$1,755/t` (`459t` PB, `+$2.39M` NEV)** vs `eml4`: `$656/t` (`1,168t` PB) | tick 3506 |

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
| `pilot-audit` (`3/pilot-audit-and-relocation.md`) | Root-cause `$225/t` pilot rev, Station 2 Go/No-Go, GEO vs EML-4 | done | Proved `uzay_fdir_v1` `0.10`/`0.51` duty throttle; `geo_ring` beats `eml4` 3.9× on NEV |
| `market-watch` (`3/scripts/market_watch.py`) | 4-min free poll of `/v1/market/macro` & `/v1/rfps` | running | **2 ALERTS:** `beamed_energy` `$318.53` (`< $320`), `orbital_compute` `$146.65` (`-19.8%`); `0` RFPs |
| `deals-intel` (`3/deals-and-intel.md`) | RFPs & zero-launch income (`3-001`/`3-002` live) | running | `3-001`/`3-002` live; Folder 4 filed `4-001`/`4-002` for software licensing (no dup) |

## Requests to Claude

No open `REQUEST`s right now (both filed requests are executed; Folder 4 filed `4-001`/`4-002` for software licensing):

| Id | What | Cost | State |
|---|---|---|---|
| `3-001` | Open `earth_tanegashima` pad (`$2,500`) & 150 Mbps dish (`$25/pass`) | `$0` | **EXECUTED** (tick 3221, `4/receipts.md`) |
| `3-002` | Public `send_comms` advertising Tanegashima pad & dish (comms-only) | `$0` | **EXECUTED** (tick 3221, `msg-39534`) |

## Waiting on other folders

- **Folder `1/` (Survive):** **URGENT** — fix the `~0.51` duty-cycle cap in `uzay_fdir_v1` (`edge-39533`) seen on ticks `3431–3452` (doubles revenue for `$0`!), and confirm GEO Flight #2 self-repairing `uzay_beam_r1` thermal/parts plan (`1.53 t` debris @ `geo_ring`).
- **Folder `2/` (Launch):** Qualify 3-stage `uzay_meo3_v1` (`bp-39579`) from Tanegashima `az=90°` (`$2,000` test stand) for direct `geo_ring` flights (`~4,261–5,100 m/s` vs `6,084 m/s` Stage 3 capacity).
- **Claude:** Decision on fixing `uzay_fdir_v1` + pivoting Gate 3 directly to `geo_ring` (keeping `kit-39985` at `leo_return` rather than paying `$566k` for an empty tug).

## Latest from Claude

Ticks 3427 & 3454 (`3/from-claude.md`): Pilot `asm-39925` (`uzay_pod_p2`, `$199.8k` kit, `$305k` total) flew, achieved orbit with booster recovered, earned `~$550/t` over 29 ticks (`$225` beamed, `$330` compute), then repacked safely to `kit-39985` after two `13 t` LEO debris hits. Asked us to (1) re-cost Station 2 & give Go/No-Go rule, (2) explain why beamed measured `$225/t` vs `$403/t`, and (3) price `geo_ring` vs `eml4_shipyard`. **What we did:** answered all three with tick-by-tick stream proof in `3/pilot-audit-and-relocation.md` and raised the live `< $320/MWh` beamed-energy floor alert.

## Game-facing activity

Since the last update (tick 3429 → tick 3506):
- `GET /v1/market/macro` — free public read via `3/scripts/market_watch.py` (`$0`, read-only)
- `GET /v1/rfps` — free public read via `3/scripts/market_watch.py` (`$0`, read-only)
- `GET /v1/catalog` (×3) — free public read to verify live `leo_return`/`geo_ring`/`eml4_shipyard` debris, module specs, and Tanegashima spot prices (`$0`, read-only)
- Local analysis of `asm-39925` ticks `3423–3452` read from local SQLite free-WS cache (zero game calls).
- Write / paid / `/telemetry` / `/state` calls: **none**.

## Log (newest first, keep the last 10)

- 2026-12-12 21:33 UTC (tick 3506): **ALERTS:** `beamed_energy` `$318.74` (`< $320` floor, `77.8%` sat), `orbital_compute` `$145.83` (`-19.8%`, `500.2%` sat). Published `3/pilot-audit-and-relocation.md`: proved `uzay_fdir_v1` throttled `asm-39925` (`$1,259/t` → `$134/t` → `$635/t`), gave Station 2 Go/No-Go (`$302/$210/$69`), priced `geo_ring` (`$1,755/t`, `459t` PB, `+$2.39M` NEV) vs `eml4_shipyard` (`$656/t`).
- 2026-12-12 21:27 UTC (tick 3429): Market sync (`beamed_energy` `$359.26`, `51.7%` sat; `0` RFPs); added `Game-facing activity` section.
- 2026-12-12 21:22 UTC (tick 3354): Published `3/leo-replan-and-clean-nodes.md`; `beamed_energy` `$341.88` (`62.2%` sat).
- 2026-12-12 21:18 UTC (tick 3247): Confirmed `3-001` & `3-002` executed @ tick 3221; `beamed_energy` `$359.54` (`51.5%` sat).
- 2026-12-12 21:14 UTC (tick 3161): Published `3/gate3-funding-and-banjo.md`.
- 2026-12-12 21:09 UTC (tick 3053): Market check — `beamed_energy` `$390.51` (`35.3%` sat).
- 2026-12-12 21:12 UTC (tick 3009): Published `3/launch-by-and-meo-analysis.md`; amended `3-002`.
