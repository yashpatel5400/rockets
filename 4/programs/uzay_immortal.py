def step_site(telem, mem):
    """uzay_immortal: keep a station alive and earning inside a debris field.
    Self-repair from local structural_parts, dodge conjunctions, clear faults, run hot only when healthy."""
    g = telem.get
    out = {"enabled": True, "priority": 1}
    h = g("health", 1.0) or 1.0
    parts = g("inv_structural_parts", 0.0) or 0.0
    # 1. self-repair from scrap already at the node
    if h < 0.999 and parts > 0.05:
        out["auto_repair"] = True
        out["repair_kw"] = 60.0 if h < 0.90 else (30.0 if h < 0.97 else 10.0)
    else:
        out["auto_repair"] = False
        out["repair_kw"] = 0.0
    # 2. dodge every conjunction the sim announces
    out["evade_conjunction"] = bool(g("in_conjunction", False)) or (g("collision_risk_pct", 0) or 0) > 20
    # 3. faults
    if (g("solar_dust_coat", 0) or 0) > 0.05:
        out["eds_dust_sweep_kw"] = 15.0
        out["gimbal_dither"] = True
    if (g("edac_seu_count", 0) or 0) > 0:
        out["edac_scrub"] = True
    if g("sel_latched", False):
        out["avionics_power_cycle"] = True
    t = g("bus_temp_k", 293.0) or 293.0
    if t > 330:
        out["coolant_loop"] = "dual"
    elif t < 255:
        out["heater_kw"] = 20.0
    for k in ("lox_ullage_kpa", "lh2_ullage_kpa", "lch4_ullage_kpa"):
        if (g(k, 0) or 0) > 290:
            out["purge_valve_open"] = True
    # 4. output: push hard only while healthy, cool and fully powered; prices are up (compute ~2x, power ~1.3x)
    ok = (g("last_power_ratio", 1) or 0) >= 0.99 and (g("last_thermal_ratio", 1) or 0) >= 0.99 and t < 320
    if h < 0.80 or g("has_active_fault", False):
        out["duty_cycle"] = 0.3            # spend power on repair, not output
    elif ok and h > 0.95:
        out["duty_cycle"] = 1.3
    else:
        out["duty_cycle"] = 0.9
    mem["ticks"] = mem.get("ticks", 0) + 1
    mem["min_h"] = min(mem.get("min_h", 1.0), h)
    return out
