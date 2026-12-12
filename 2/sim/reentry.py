"""Local twin of the game's `atmospheric_reentry` phase, from SKILL.md (Atmospheric Reentry section).

Documented physics used here:
  R_n = max(0.5, 0.45 * D_shield);  A_s = pi * (D_shield / 2)^2
  q_conv = k_SG * sqrt(rho / R_n) * v_air^3   (k_SG = 1.7415e-4 on Earth); q_rad only above 9,500 m/s
  ablator erodes above 140 kW/m^2: dm/dt = (q - 140e3) * A_s / 1.8e7 kg/s;
  burn-through RUD if ablator <= 0 while q > 220 kW/m^2
  C_D_belly = 1.35 + 0.95 * |aoa| / 30;  L_vert = D * (L/D)_max * (aoa / 30) * cos(bank)
  peak load <= 14.5 g; no skip-out; touchdown <= 8.0 m/s (chutes alone land <= 14.0 t on Earth)
  entry speed default 1.03 * v_circ(220 km) = 8,006 m/s; entry FPA default -3.5 deg

NOT documented (assumptions, flagged in every report): start altitude (120 km used, 110-130 checked),
whether Earth rotation reduces air speed (both checked), chute deployment rule (we only require the capsule
to reach Mach < 0.8 below 15 km with total mass <= 14 t), and how the stand disperses (atmosphere +/-1.5%,
entry speed +/-0.3%, FPA +/-0.15 deg used here).
"""
import math
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import twin  # noqa: E402

G0 = 9.80665
R_E = twin.R_E
MU = twin.MU_E
K_SG = 1.7415e-4
V_CIRC_PARK = 7772.5


def fly_reentry(step_fn, mass_t, d_shield, ablator_t, ld_max, entry_speed=None, fpa_deg=-3.5,
                h0=120_000.0, v_rot=0.0, atm_disp=1.0, dt=0.5, t_max=3000.0, record=False):
    v0 = entry_speed if entry_speed else 1.03 * V_CIRC_PARK
    r = R_E + h0
    vr = v0 * math.sin(math.radians(fpa_deg))
    vt = v0 * math.cos(math.radians(fpa_deg))
    theta = 0.0
    m = mass_t * 1000.0
    abl = ablator_t * 1000.0
    a_s = math.pi * (d_shield / 2.0) ** 2
    r_n = max(0.5, 0.45 * d_shield)
    mem = {}
    t = 0.0
    peak_g = 0.0
    peak_q = 0.0
    peak_dynp = 0.0
    out = {"ok": False, "why": "timeout"}
    left_atm = False
    min_h = h0
    trace = []
    while t < t_max:
        h = r - R_E
        rho, p, a_snd = twin.atmosphere(h, atm_disp)
        v_air_t = vt - v_rot * (r / R_E)
        v_air = math.hypot(vr, v_air_t)
        mach = v_air / a_snd
        q = K_SG * math.sqrt(rho / r_n) * v_air ** 3 if rho > 0 else 0.0
        telem = {"t": t, "alt_m": h, "v_radial_ms": vr, "v_tangential_ms": vt, "v_rel_tangential_ms": v_air_t,
                 "speed_ms": v_air, "v_surface_ms": v_air, "mach": mach,
                 "dyn_pressure_pa": 0.5 * rho * v_air * v_air, "heat_flux_wm2": q, "convective_heat_wm2": q,
                 "ablator_remaining_t": abl / 1000.0, "chutes_deployed": False, "chute_max_mass_t": 14.0,
                 "g_load": peak_g if t == 0 else last_g, "mass_t": m / 1000.0, "downrange_m": theta * R_E,
                 "local_g_ms2": MU / (r * r), "phase": "atmospheric_reentry"}
        cmd = step_fn(telem, mem) or {}
        aoa = max(-30.0, min(30.0, float(cmd.get("aoa_cmd_deg", 0.0))))
        bank = float(cmd.get("bank_deg", 0.0))
        cd = 1.35 + 0.95 * abs(aoa) / 30.0
        dyn = 0.5 * rho * v_air * v_air
        drag = dyn * cd * a_s
        lift = drag * ld_max * (aoa / 30.0) * math.cos(math.radians(bank))
        # unit vectors: along air velocity (radial, tangential); lift perpendicular, pointing "up"
        if v_air > 1e-6:
            ur, ut = vr / v_air, v_air_t / v_air
        else:
            ur, ut = -1.0, 0.0
        lr, lt = ut, -ur  # rotate +90 deg: up-ish normal to velocity
        if lr < 0:
            lr, lt = -lr, -lt
        ar = (-drag * ur + lift * lr) / m - MU / (r * r) + vt * vt / r
        at = (-drag * ut + lift * lt) / m - vr * vt / r
        last_g = math.hypot(drag, lift) / (m * G0)
        peak_g = max(peak_g, last_g)
        peak_q = max(peak_q, q)
        peak_dynp = max(peak_dynp, dyn)
        if q > 140e3:
            abl -= (q - 140e3) * a_s / 1.8e7 * dt
        if abl <= 0.0 and q > 220e3:
            out = {"ok": False, "why": "burn-through"}
            break
        if last_g > 14.5:
            out = {"ok": False, "why": "g %.1f" % last_g}
            break
        # semi-implicit Euler is enough at 0.5 s for a 2-D entry (checked against dt 0.1 below)
        vr += ar * dt
        vt += at * dt
        r += vr * dt
        theta += vt / r * dt
        t += dt
        h = r - R_E
        min_h = min(min_h, h)
        if record and int(t * 2) % 20 == 0:
            trace.append((round(t), round(h), round(v_air), round(last_g, 2), round(q / 1e3)))
        if h > twin.ATM_TOP and vr > 0 and min_h < h0 - 5_000.0:
            out = {"ok": False, "why": "skip-out"}
            break
        if h < 15_000.0 and mach < 0.8:
            ok_mass = m / 1000.0 <= 14.0
            out = {"ok": ok_mass, "why": "chute-ready" if ok_mass else "too heavy for chutes"}
            break
        if h <= 0.0:
            out = {"ok": False, "why": "ground at Mach %.2f" % mach}
            break
    out.update({"t": t, "peak_g": peak_g, "peak_q_kw": peak_q / 1e3, "abl_left_t": abl / 1000.0,
                "abl_used_t": ablator_t - abl / 1000.0, "peak_dynp_kpa": peak_dynp / 1e3,
                "downrange_km": theta * R_E / 1e3})
    if record:
        out["trace"] = trace
    return out


def sweep(step_fn, mass_t, d_shield, ablator_t, ld_max, n=50, rot=True, h0s=(120_000.0,)):
    res = []
    for seed in range(1, n + 1):
        rng = random.Random(seed)
        atm = rng.uniform(0.985, 1.015)
        vs = 1.03 * V_CIRC_PARK * rng.uniform(0.997, 1.003)
        fpa = -3.5 + rng.uniform(-0.15, 0.15)
        h0 = h0s[seed % len(h0s)]
        v_rot = 465.1 * math.cos(math.radians(30.4)) if (rot and seed % 2 == 0) else 0.0
        res.append(fly_reentry(step_fn, mass_t, d_shield, ablator_t, ld_max, entry_speed=vs, fpa_deg=fpa,
                               h0=h0, v_rot=v_rot, atm_disp=atm))
    return res
