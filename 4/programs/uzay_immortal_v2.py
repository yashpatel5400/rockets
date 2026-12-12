def step_site(telem, mem):
    """uzay_immortal v2: survive and earn inside a debris field.
    Priorities: 1) never be where a conjunction is, 2) repair from local parts with all spare power,
    3) clear faults, 4) earn only with what power is left."""
    g = telem.get
    h = g("health", 1.0) or 1.0
    parts = g("inv_structural_parts", 0.0) or 0.0
    risk = g("collision_risk_pct", 0.0) or 0.0
    need = g("repair_parts_needed_t", 0.0) or 0.0
    out = {"enabled": True, "priority": 1}
    # 1. evasion: always on whenever there is any collision risk
    out["evade_conjunction"] = bool(g("in_conjunction", False)) or risk > 0.0
    # 2. repair: on whenever anything is damaged and parts exist; power scales with damage
    dmg = max(0.0, 1.0 - h)
    if parts > 0.01 and (dmg > 0.0005 or need > 0):
        out["auto_repair"] = True
        out["repair_kw"] = min(120.0, 15.0 + 600.0 * dmg)
    else:
        out["auto_repair"] = False
        out["repair_kw"] = 0.0
    # 3. faults
    if (g("solar_dust_coat", 0) or 0) > 0.03:
        out["eds_dust_sweep_kw"] = 15.0
        out["gimbal_dither"] = True
    if (g("edac_seu_count", 0) or 0) > 0:
        out["edac_scrub"] = True
    if g("sel_latched", False):
        out["avionics_power_cycle"] = True
    t = g("bus_temp_k", 293.0) or 293.0
    if t > 325:
        out["coolant_loop"] = "dual"
    elif t < 255:
        out["heater_kw"] = 15.0
    for k in ("lox_ullage_kpa", "lh2_ullage_kpa", "lch4_ullage_kpa"):
        if (g(k, 0) or 0) > 290:
            out["purge_valve_open"] = True
    # 4. output with the power that is left
    pr = g("last_power_ratio", 1.0) or 0.0
    tr = g("last_thermal_ratio", 1.0) or 0.0
    if h < 0.75 or g("has_active_fault", False):
        duty = 0.2
    elif dmg > 0.03:
        duty = 0.6
    elif pr >= 0.99 and tr >= 0.99 and t < 315:
        duty = 1.3
    else:
        duty = 0.9
    out["duty_cycle"] = duty
    # telemetry for our measurement
    mem["n"] = mem.get("n", 0) + 1
    mem["min_h"] = min(mem.get("min_h", 1.0), h)
    mem["last_h"] = h
    return out
