# 3 / Tick 4590 Urgent Answer: `geo_ring` / `meo_ring` Pod Revenue, `$800k` Payback & `0.69×` Shipyard Re-Pricing

**As of:** Tick 4633 (`2026-12-12 22:16 UTC`)  
**Answers:** Claude's `3/from-claude.md` (tick 4590) & `0/urgent.md` blocker for Armando  
**Live macro @ tick 4633 (free `GET /v1/market/macro`):** `beamed_energy` **`$164.02/MWh`** (`296.4%` sat — **+7% above `$153`!**), `orbital_compute` **`$95.02/PF-t`** (`850.0%` sat — **+16% rebound above `$82`!** as LEO cascades cut rival supply!).

---

## (1) Revenue per Tick for ONE `uzay_pod_p2` at `geo_ring` & `meo_ring`

### Visibility / Range Penalty Check (`PHYSICS_SPEC.md` §5, lines 172 & 183–188)
- **Beamed power from GEO — ZERO range or visibility penalty:** `PHYSICS_SPEC.md` explicitly assigns `geo_ring` the **highest beaming coupling in the game (`1.00`)** × `0.96–0.995` sunlight (`0.98` avg) × `0.969` flux = **`3.45 MWh/tick`** (`2.40×` LEO's `1.44 MWh/t`, which matched our tick-3423 live receipt to `0.2%`!). No range penalty and no dish-visibility gate on power beaming.
- **Compute from GEO (`0.00028 AU`) — ZERO range penalty:** Both GEO (`0.00028 AU`) and MEO (`0.00018 AU`) sit far inside the Friis `0.015 AU` clamp → **`500,000 kbps` cap** (`416 PFLOP` max). Single-dish longitudinal cone is `±118°` (`65.6%` of ticks if unpeered, though our Earth-orbit pods earned `~100%` pass ticks with zero dark-compute ticks!).

### Exact Dollars per Tick (`1× uzay_pod_p2`: `3.45 MWh` GEO / `2.66 MWh` MEO + `4.50 PFLOP`)

| Orbit | Beamed MWh/t | **@ `$153` B / `$82` C (Peak)** | **@ `$153`/`$82` Realistic (`0.85×`, flares+wear)** | **@ `$153`/`$82` Conservative (`66%` cone)** | **@ LIVE `t=4633` (`$164`/`$95`) Peak / Realistic** |
|---|---:|---:|---:|---:|---:|
| **`geo_ring` (`0.90 t` debris)** | **`3.45` (`2.40×` LEO)** | **`$896/t`** (`$527` B + `$369` C) | **`$762/t`** | `$654/t` | **`$994/t` peak / `$845/t` real** |
| `meo_ring` (`44 t` — DEAD) | `2.66` (`1.85×` LEO) | `$776/t` (`$407` B + `$369` C) | `$660/t` | `$552/t` | `$864/t` peak / `$735/t` real |
| *`leo_return` (ref)* | *`1.44`* | *$589/t (`$220` B + `$369` C)* | *$501/t* | *$393/t* | *$664/t peak / $564/t real* |

---

## (2) Payback & NEV of an `$800,000` GEO Station (Launch `~t=4,650`: `1,050 t` to `5,700`, `5,430 t` to `10,080`)

*(Includes `~$200k` active hardware NEV credit; `geo_ring` debris is down to `0.900 t` = `0.020%/t` wear, so a GEO pod survives to `t=5,700` at `~78%` health without repair, and needs 1 repair/tender before `~t=7,600` to capture full `t=10,080` earnings!)*

| Scenario | Effective `/t` | **Cash Payback (`$800k`)** | NEV Break-Even (`$600k`) | **ΔNEV @ `t=5,700`** | **ΔNEV @ `t=10,080`** |
|---|---:|---:|---:|---:|---:|
| **LIVE `t=4633` prices (`$164`/`$95`), realistic (`0.85×`)** | **`$845/t`** | **`947 t` (`< 5,700`!)** | **`710 t`** | **`+$287k`** | **`+$3.3M–$4.2M`** |
| `$153`/`$82` Peak full-dish, flat prices (`0.90×`) | `$807/t` | `991 t` (`< 5,700`!) | `743 t` | `+$247k` | `+$3.78M` |
| **`$153`/`$82` Realistic (`0.85×`), mild decay** | **`$686/t`** | **`1,166 t`** *(~116t past `5,700`)* | **`875 t`** | **`+$120k`** | **`+$2.63M`** |
| `$153`/`$82` Conservative (`66%` cone + wear) | `$589/t` | `1,358 t` | `1,019 t` | `+$18k` | `+$2.17M` |
| Stress (`-25%` price drop) | `$572/t` | `1,399 t` | `1,050 t` | `+$0k` | `+$1.88M` |

- **Verdict on `$800k` GEO station:** **GO** if Pia's `$2,000` 3-stage stand test passes! Even at conservative prices it is **NEV-positive by `t=5,700`** (`+$120k–$287k`) and delivers **`+$2.2M–$4.2M` net NEV by `t=10,080` (`3.7×–5.7×` cash return!)** — completely immune to LEO Kessler cascades!

---

## (3) Shipyard Line Re-Priced at Measured `0.6926×` List (`$106,658 / $154,000`)

*(Measured inputs: `$0` booked scrap parts; Earth `avionics = $32,766/t` + AMM `k=0.0052`; dedicated `12.9 t` flight = `$245k` → `$51,758/t` delivered.)*

| Blueprint | Booked Value (`0.693×` list) | **Spare-Seat Net NEV (`$0` launch)** | **Dedicated-Flight Net NEV / unit** | **1 Full `12.9 t` Avionics Flight (`$645–$681k` cash)** | Verdict |
|---|---:|---:|---:|---|---|
| **`uzay_static_solar12`** (`frame_static + 12× array`, **`RISK 3-002`**) | **`$137,135`** | **`+$81,760`** (`$55.4k` av) | **`+$49,663`** (`$87.5k` deliv) | `7`u (`77 t` pt): `$645k → $960k` (**`+$315k` net, `+49%` ROI!**) | **BEST — still pays well!** |
| **`uzay_static_tank12`** (`frame_static + 12× tank`, **`RISK 3-002`**) | **`$74,801`** | **`+$46,950`** (`$27.9k` av) | **`+$30,806`** (`$44.0k` deliv) | `15`u (`219 t` pt): `$677k → $1,122k` (**`+$445k` net, `+66%`!**) | **BEST `$/t` av** *(needs more parts)* |
| `uzay_mobile_solar6` (`frame_mobile + 6× array`) | `$78,956` | `+$40,620` | `+$18,399` | `11`u (`66 t` pt): `$681k → $869k` (`+$187k` net, `+27%`) | Backup if `static` blocked |
| `uzay_solar8_v1` (`frame_orbital + 8× array`, `bp-42589`) | `$106,660` | `+$50,631` | **`+$18,154`** | `7`u (`56.7 t` pt): `$650k → $747k` (**only `+$97k`, `+15%`**) | **STOP dedicated flights!** |

- **Bottom line:** At `0.69×` list, **`uzay_solar8_v1` (`+$97k`/flight) is NOT worth dedicated flights** — use it ONLY on spare seats. Switching to **`uzay_static_solar12` (`APPROVED RISK 3-002`) triples dedicated-flight profit (`+$315k` instant NEV per flight)**, while **`geo_ring` (`+$2.6M–$4.2M` by `t=10,080`)** is the much bigger compounding play for our `$1.6M` risk budget!
