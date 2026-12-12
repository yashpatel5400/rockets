def step_site(telem, mem):
    out = {}
    out["enabled"] = True
    out["priority"] = 1
    h = telem.get("health", 1.0)
    parts = telem.get("inv_structural_parts", 0.0)
    risk = telem.get("collision_risk_pct", 0.0)
    conj = telem.get("in_conjunction", False)
    dmg = 1.0 - h
    if conj or risk > 0.0:
        out["evade_conjunction"] = True
    else:
        out["evade_conjunction"] = False
    if dmg > 0.0005:
        out["auto_repair"] = True
        kw = 15.0 + 600.0 * dmg
        if kw > 120.0:
            kw = 120.0
        out["repair_kw"] = kw
    else:
        out["auto_repair"] = False
        out["repair_kw"] = 0.0
    if telem.get("solar_dust_coat", 0.0) > 0.03:
        out["eds_dust_sweep_kw"] = 15.0
        out["gimbal_dither"] = True
    if telem.get("edac_seu_count", 0) > 0:
        out["edac_scrub"] = True
    if telem.get("sel_latched", False):
        out["avionics_power_cycle"] = True
    t = telem.get("bus_temp_k", 293.0)
    if telem.get("has_active_fault", False):
        out["coolant_loop"] = 2
    if t > 325.0:
        out["coolant_loop"] = 2
    if t < 255.0:
        out["heater_kw"] = 15.0
    if telem.get("lox_ullage_kpa", 0.0) > 290.0:
        out["purge_valve_open"] = True
    if telem.get("lh2_ullage_kpa", 0.0) > 290.0:
        out["purge_valve_open"] = True
    pr = telem.get("last_power_ratio", 1.0)
    tr = telem.get("last_thermal_ratio", 1.0)
    bat = telem.get("battery_pct", 100.0)
    duty = 0.9
    if h < 0.75 or telem.get("has_active_fault", False):
        duty = 0.2
    elif dmg > 0.03:
        duty = 0.6
    elif pr >= 0.99 and tr >= 0.99 and t < 315.0 and bat > 30.0:
        duty = 1.2
    if bat < 15.0:
        duty = 0.1
    out["duty_cycle"] = duty
    mem["n"] = mem.get("n", 0) + 1
    mem["last_h"] = h
    mem["parts"] = parts
    return out
