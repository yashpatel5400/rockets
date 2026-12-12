# uzay reentry capsule v1 (atmospheric_reentry). Full trim angle for drag and lift; lift up while descending,
# lift down while climbing (no skip-out); explicit throttle 0.0 (no retro burn; chutes land <= 14 t).
def step(telem, mem):
    vr = telem["v_radial_ms"]
    alt = telem["alt_m"]
    g = telem["g_load"]
    bank = 0.0
    if vr > 15.0:
        bank = 180.0
    elif vr > 0.0:
        bank = 90.0
    if g > 9.0 and vr < 0.0:
        bank = 0.0
    if alt < 9000.0:
        bank = 0.0
    mem["n"] = mem.get("n", 0) + 1
    return {"aoa_cmd_deg": 30.0, "bank_deg": bank, "throttle": 0.0}
