#!/usr/bin/env python3
"""Exact Unit Economics & Market Model for uzay (co-38121) at earth_tanegashima.

Uses ONLY free public endpoints (/v1/catalog, /v1/market/macro, /v1/rfps, /v1/leaderboard).
NEVER calls /v1/company/telemetry or /v1/company/state.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

TANEGASHIMA_MFG_MULT = 0.90
TANEGASHIMA_PROP_MULT = 0.95
EARTH_ASK_MULT = 1.07  # 1 + bid_ask_spread / 2 from PHYSICS_SPEC.md Section 6
HOURS_PER_TICK = 8.64


def load_data():
    cat = json.loads((DATA / "catalog.json").read_text())
    macro = json.loads((DATA / "macro.json").read_text())
    whoami = json.loads((DATA / "whoami.json").read_text())
    return cat, macro, whoami


def main() -> None:
    cat, macro, whoami = load_data()
    mods = {m["kind"]: m for m in cat["modules"]}
    spot = cat["spot_prices_by_hub"]["earth"]
    sectors = macro["sectors"]

    def prop_cost_earth(lox_t: float, lch4_t: float, lh2_t: float) -> float:
        # Ask price * Tanegashima regional multiplier (0.95x) * slight AMM impact (~1.05x for ~400t)
        raw = (
            lox_t * spot["lox"]
            + lch4_t * spot["lch4"]
            + lh2_t * spot["lh2"]
        )
        return raw * EARTH_ASK_MULT * TANEGASHIMA_PROP_MULT * 1.05

    def station_spec(mod_list: list[str]) -> dict:
        mass = sum(mods[k]["mass_t"] for k in mod_list)
        base_cost = sum(mods[k]["import_cost"] for k in mod_list)
        tane_cost = base_cost * TANEGASHIMA_MFG_MULT
        pgen = sum(mods[k]["power_gen_kw"] for k in mod_list)
        pdraw = sum(mods[k]["power_draw_kw"] for k in mod_list)
        hgen = sum(mods[k]["heat_gen_kw"] for k in mod_list)
        hrej = sum(mods[k]["heat_reject_kw"] for k in mod_list)
        batt = sum(mods[k]["storage_kwh"] for k in mod_list)
        return {
            "modules": mod_list,
            "mass_t": round(mass, 2),
            "base_cost_usd": round(base_cost, 2),
            "tanegashima_cost_usd": round(tane_cost, 2),
            "pgen_kw": pgen,
            "pdraw_kw": pdraw,
            "hgen_kw": hgen,
            "hrej_kw": hrej,
            "batt_kwh": batt,
        }

    # Exact Starter Lifter Mk-I full fuel cost at Tanegashima (415t LOX, 91t LCH4, 16t LH2)
    starter_fuel_usd = prop_cost_earth(415.0, 91.0, 16.0)
    # New Starter Lifter Mk-I build cost at Tanegashima: $199,089 * 0.90 (or -62% S1 with booster recovery)
    starter_build_usd = 199_088.90 * TANEGASHIMA_MFG_MULT
    # Heavy 3-stage MEO/GEO lifter (650t methalox + 300t hydrolox + 80t hydrolox) build + fuel at Tanegashima
    heavy_build_usd = 395_000.0 * TANEGASHIMA_MFG_MULT
    heavy_fuel_usd = prop_cost_earth(835.0, 143.0, 55.0)

    print(f"Tick: {whoami['tick']}")
    print(f"Starter Lifter Mk-I fuel at Tanegashima: ${starter_fuel_usd:,.0f} (existing pad rocket build=$0; replacement=${starter_build_usd:,.0f})")
    print(f"3-Stage MEO/GEO Lifter at Tanegashima: build=${heavy_build_usd:,.0f} + fuel=${heavy_fuel_usd:,.0f} = ${heavy_build_usd + heavy_fuel_usd:,.0f}")
    print()

    # 1. BEAMED POWER UNIT MODELS
    p_beam = sectors["beamed_energy"]["clearing_price_usd"]
    beam_2x = station_spec(["frame_orbital", "solar_power_transmitter", "solar_power_transmitter", "radiator"])
    beam_3x = station_spec(["frame_orbital", "solar_power_transmitter", "solar_power_transmitter", "solar_power_transmitter", "radiator", "radiator"])
    print("== 1. BEAMED POWER ==")
    print("  bp_beam_2x (fits existing Starter Lifter Mk-I 13.5t!):", beam_2x)
    print("  bp_beam_3x (16.4t, high-output):", beam_3x)
    for label, spec, n_tx, launch_cost in [
        ("2x Tx LEO (existing Starter Lifter)", beam_2x, 2, starter_fuel_usd),
        ("2x Tx MEO (3-stage direct)", beam_2x, 2, heavy_build_usd + heavy_fuel_usd),
        ("2x Tx GEO (3-stage direct)", beam_2x, 2, heavy_build_usd + heavy_fuel_usd),
        ("3x Tx MEO (3-stage direct)", beam_3x, 3, heavy_build_usd + heavy_fuel_usd),
        ("3x Tx GEO (3-stage direct)", beam_3x, 3, heavy_build_usd + heavy_fuel_usd),
    ]:
        if "LEO" in label:
            coupling, sun = 0.62, 0.66
        elif "MEO" in label:
            coupling, sun = 0.88, 0.86
        else:
            coupling, sun = 1.00, 0.98
        mwh_tick = (n_tx * 420.0 * HOURS_PER_TICK / 1000.0) * coupling * sun
        # Account for own supply price impact on macro demand curve
        q_new = sectors["beamed_energy"]["tick_world_supply"] + mwh_tick
        p_eff = 480.0 / (1.0 + 0.65 * (q_new / sectors["beamed_energy"]["demand_capacity"]))
        rev_tick = mwh_tick * p_eff
        total_capex = spec["tanegashima_cost_usd"] + launch_cost
        payback = total_capex / rev_tick
        nev_1000 = rev_tick * 1000.0 - total_capex + spec["tanegashima_cost_usd"] * 1.10
        nev_5000 = rev_tick * 5000.0 - total_capex + spec["tanegashima_cost_usd"] * 1.10
        print(f"  {label:38s} | capex=${total_capex:7,.0f} | {mwh_tick:5.2f} MWh/t @ ${p_eff:5.1f} = ${rev_tick:6,.0f}/t | payback={payback:5.0f}t | NEV+1k=${nev_1000:9,.0f} | NEV+5k=${nev_5000:10,.0f}")

    # 2. ORBITAL COMPUTE UNIT MODEL
    p_comp = sectors["orbital_compute"]["clearing_price_usd"]
    comp_1x = station_spec(["frame_orbital", "compute_cluster", "solar_array", "solar_array", "radiator", "radiator", "battery_bank", "comms_relay"])
    print("\n== 2. ORBITAL COMPUTE ==")
    print("  bp_compute_1x:", comp_1x)
    # 4.5 PFLOPs nominal * sunlit duty (or 1.0 with battery? 180kW*8.64h = 1555 kWh; 850kWh battery covers LEO eclipse ~34% = 528kWh -> ~100% uptime in MEO/GEO, ~85% LEO!)
    for label, uptime, launch_cost in [
        ("1x Compute LEO (existing Starter Lifter)", 0.85, starter_fuel_usd),
        ("1x Compute MEO (3-stage direct)", 1.00, heavy_build_usd + heavy_fuel_usd),
    ]:
        pflops = 4.5 * uptime
        q_new = sectors["orbital_compute"]["tick_world_supply"] + pflops
        p_eff = 620.0 / (1.0 + 0.65 * (q_new / sectors["orbital_compute"]["demand_capacity"]))
        rev_tick = pflops * p_eff
        total_capex = comp_1x["tanegashima_cost_usd"] + launch_cost
        payback = total_capex / rev_tick
        nev_1000 = rev_tick * 1000.0 - total_capex + comp_1x["tanegashima_cost_usd"] * 1.10
        nev_5000 = rev_tick * 5000.0 - total_capex + comp_1x["tanegashima_cost_usd"] * 1.10
        print(f"  {label:40s} | capex=${total_capex:7,.0f} | {pflops:4.2f} PF/t @ ${p_eff:5.1f} = ${rev_tick:6,.0f}/t | payback={payback:5.0f}t | NEV+1k=${nev_1000:9,.0f} | NEV+5k=${nev_5000:10,.0f}")

    # 3. ZERO-G MANUFACTURING (ZBLAN Fiber — highest margin per input tonne, requires shipyard_core + refined_rare + reentry capsule!)
    zg_fab = station_spec(["frame_orbital", "shipyard_core", "solar_array", "radiator", "battery_bank"])
    # Needs: (1) fab station in microgravity, (2) off-Earth refined_rare supply (cannot buy refined_rare on Earth spot!),
    # (3) reentry capsule with heatshield + atmospheric_reentry GNC to return ZBLAN to Earth!
    # Recipe zblan_optical_fiber: 0.45t refined_rare + 0.70t silicon -> 0.60t zblan_fiber/tick at fab_rate=1.0
    zblan_t_per_tick = 0.60
    # 12t ZBLAN batch = 20 ticks manufacturing + 1 reentry capsule delivery ($250k) + off-Earth lunar rare-earth mine/refinery ($1.2M+)
    zblan_batch_rev = 12.0 * 175_000.0 / (1.0 + 0.65 * (12.0 / sectors["zero_g_manufacturing"]["demand_capacity"]))
    print("\n== 3. ZERO-G MANUFACTURING (ZBLAN FIBER) ==")
    print("  bp_zg_fab:", zg_fab)
    print(f"  CRITICAL BLOCKER: ALL 3 zero-g recipes require `refined_rare` (0.25-0.45t/batch), which CANNOT be bought on Earth spot -> requires lunar/asteroid rare_earths mining + processor OR P2P purchase!")
    print(f"  12t ZBLAN batch gross rev if refined_rare available: ${zblan_batch_rev:,.0f} (over ~20 fab ticks + reentry roundtrip)")

    # 4. RARE METALS (Lunar / Asteroid Mining + Refining + Earth Reentry)
    # Needs: Lunar/asteroid lander + extractor + processor + power + radiator + return reentry capsule
    print("\n== 4. RARE METALS (LUNAR / ASTEROID MINING + REENTRY) ==")
    print("  Refined rare = $58,500/t, Thorium = $92,000/t, PGMs (metallic asteroid only) = $105,000/t")
    print("  Requires multi-launch deep-space stack ($1.5M-$2.2M+ CAPEX): survey + lander + extractor/processor + nuclear/solar + reentry GNC")


if __name__ == "__main__":
    main()
