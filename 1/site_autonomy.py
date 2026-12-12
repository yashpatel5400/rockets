def _num(telem, key, default):
    val = telem.get(key, default)
    if val == None:
        return default
    if val != val:
        return default
    return val


def _flag(telem, key):
    val = telem.get(key, False)
    if val == True:
        return True
    return False


def step_site(telem, mem):
    # uzay_fdir_v1. Works on the beamed-power pilot and on a spent rocket stage.
    # Order of priority: 1 stay alive, 2 keep the bus powered, 3 beam at full duty.
    # Rules and evidence: 1/survival-rules.md and 1/findings.md.
    t_bus = _num(telem, "bus_temp_k", 290.0)
    flux = _num(telem, "solar_flux", 1.0)
    health = _num(telem, "health", 1.0)
    cap = _num(telem, "battery_cap_kwh", 0.0)
    kwh = _num(telem, "battery_kwh", 0.0)
    batt = 1.0
    if cap > 1.0:
        batt = clamp(kwh / cap, 0.0, 1.0)

    # Small log for a later (paid) look at mem; never read by the logic below.
    mem["n"] = mem.get("n", 0) + 1
    if t_bus > mem.get("tmax", 0.0):
        mem["tmax"] = t_bus
    if t_bus < mem.get("tmin", 999.0):
        mem["tmin"] = t_bus
    debris = _num(telem, "orbital_debris_t", 0.0)
    if debris > mem.get("dmax", 0.0):
        mem["dmax"] = debris

    # Coolant loops: use only loops that hold pressure. A loop 25 kPa below its twin is leaking.
    pa = _num(telem, "loop_a_kpa", 240.0)
    pb = _num(telem, "loop_b_kpa", 240.0)
    a_ok = pa > 45.0 and pa > pb - 25.0
    b_ok = pb > 45.0 and pb > pa - 25.0
    one_loop = not (a_ok and b_ok)
    loop = "dual"
    if a_ok and not b_ok:
        loop = "loop_a"
    elif b_ok and not a_ok:
        loop = "loop_b"

    # Every tick: dodge debris passes (an unevaded pass costs 14% health) and scrub memory.
    cmd = {
        "enabled": True,
        "duty_cycle": 1.0,
        "heater_kw": 0.0,
        "cryocooler_kw": 0.0,
        "coolant_loop": loop,
        "edac_scrub": True,
        "evade_conjunction": True,
    }

    # Free repair only if parts are at the node (needs a fabricator, shipyard or rover there).
    need = _num(telem, "repair_parts_needed_t", 0.0)
    parts = _num(telem, "inv_structural_parts", 0.0)
    if health < 0.96 and need > 0.0 and parts > 0.05 and batt > 0.35:
        cmd["auto_repair"] = True
        cmd["repair_kw"] = 15.0

    # Heater ceiling: spend at most half of the stored energy above one tick of base load
    # (a tick is 8.64 h), so heating can never cause the brownout it is meant to prevent.
    base_kw = _num(telem, "base_draw_kw", 7.0)
    hmax = clamp((kwh - base_kw * 8.64) / 17.28, 0.0, 8.0)

    # 1. Radiation latch-up: power-cycle the avionics, carry no load this tick.
    if _flag(telem, "sel_latched"):
        mem["sel"] = mem.get("sel", 0) + 1
        cmd["avionics_power_cycle"] = True
        cmd["duty_cycle"] = 0.0
        if t_bus < 252.0:
            cmd["coolant_loop"] = "stowed"
            cmd["heater_kw"] = clamp(256.0 - t_bus, 0.0, hmax)
        return cmd

    # 2. Flare now, or a storm within 2 ticks: shed load.
    cme = _num(telem, "cme_eta_ticks", -1.0)
    if _flag(telem, "flare_active") or (cme >= 0.0 and cme <= 2.0):
        cmd["duty_cycle"] = 0.10

    # 3. Dark tick or low battery: nothing to beam, keep the bus alive.
    if flux < 0.08:
        cmd["duty_cycle"] = 0.0
    elif batt < 0.20:
        cmd["duty_cycle"] = min(cmd["duty_cycle"], 0.05)
    elif batt < 0.40:
        cmd["duty_cycle"] = min(cmd["duty_cycle"], 0.50)

    # 4. One coolant loop out: run derated so the other can carry the heat.
    if one_loop:
        if t_bus > 325.0:
            cmd["duty_cycle"] = 0.0
        else:
            cmd["duty_cycle"] = min(cmd["duty_cycle"], 0.55)

    # 5. Temperature. Freeze damage below 218 K, wear x4.5 when hot, 28% per tick above 395 K.
    if t_bus < 252.0:
        cmd["coolant_loop"] = "stowed"
        cmd["heater_kw"] = clamp(256.0 - t_bus, 0.0, hmax)
    elif t_bus > 344.0:
        cmd["duty_cycle"] = 0.0
    elif t_bus > 322.0:
        frac = clamp((t_bus - 322.0) / 22.0, 0.0, 1.0)
        cmd["duty_cycle"] = min(cmd["duty_cycle"], 1.0 - 0.9 * frac)

    return cmd
