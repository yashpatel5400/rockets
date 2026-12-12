"""COPY of 2/sim/twin.py for the 2/vehicle multi-kit study. Only change: engine count is
re-clamped to stage 2 on the separation step (search for "2/vehicle fix").

Folder 2 RK4 flight twin for Space Race (Earth ascent + booster landing).

Written from the published spec (/SKILL.md v18.3 section 4.1, /v1/schema 18.3.0):
polar 2D state (r, theta, v_r, v_t), dt = 0.5 s classic RK4, elevation-shifted
barometric atmosphere, jet-stream / synoptic wind, Mach drag curve, nozzle
backpressure, 0.32 throttle floor, auto-SECO rule, booster-landing rules.

The flight programs are the exact files uploaded to the game. They run here in
CPython with the VM builtins injected (clamp, sqrt, ...). Lint them separately
with 1/tools/vm_lint.py: CPython accepts things the game VM rejects (tuples).

Vehicle numbers for bp_starter_lifter_mk1 are not published. Defaults:
S1 methalox 410 t (319.8 LOX + 90.2 LCH4), 9 x 890 kN, eps 16, reusable;
S2 hydrolox 110 t (94.27 LOX + 15.73 LH2), 2 x 580 kN, eps 78; fairing
4.8 x 12.5 m, 1.8 t. Propellant split is confirmed by refuel receipts; engines
and fairing are the swarm-rocket guesses and are calibrated in calibrate.py.

No game calls. Pure local computation.
"""
import math
import random

G0 = 9.80665
R_E = 6_371_000.0
MU_E = 3.986004418e14
RHO0 = 1.225
P0 = 101_325.0
H_SCALE = 8_400.0
ATM_TOP = 110_000.0
TEMP0 = 288.0
GAMMA_R = 401.8
K_SG = 1.7415e-4
MIN_SAFE_PERI = ATM_TOP + 35_000.0          # 145 km
DT = 0.5

PROPS = {
    "methalox": {"isp": 378.0, "tank": 0.048},
    "hydrolox": {"isp": 455.0, "tank": 0.075},
    "kerolox": {"isp": 342.0, "tank": 0.042},
}

SITES = {
    "earth_tanegashima": {"lat": 30.4, "elev": 35.0, "az_min": 45.0, "az_max": 165.0},
    "earth_wenchang": {"lat": 19.614, "elev": 25.0, "az_min": 55.0, "az_max": 175.0},
}


def clamp(x, lo, hi):
    return lo if x < lo else (hi if x > hi else x)


def isp_vac(prop, eps):
    eps = clamp(eps, 8.0, 120.0)
    en = clamp(math.log(eps / 8.0) / math.log(15.0), 0.0, 1.0)
    return PROPS[prop]["isp"] * (0.91 + 0.13 * en)


def eta_p(p_amb, eps):
    loss = clamp((p_amb / P0) * (0.045 + 0.0072 * eps), 0.0, 0.72)
    return max(0.20, 1.0 - loss)


class Stage:
    def __init__(self, prop, m_prop, n_eng, f_eng_kn, eps, reusable, dry=None):
        self.prop = prop
        self.m_prop_cap = m_prop
        self.n = n_eng
        self.f_eng = f_eng_kn
        self.eps = eps
        self.reusable = reusable
        if dry is None:
            f_tot = n_eng * f_eng_kn
            m_eng = max(f_tot / 1150.0, 0.08 * n_eng)
            m_reu = min(4.5, 0.6 + 0.012 * m_prop) if reusable else 0.0
            dry = max(0.6, m_prop * PROPS[prop]["tank"] + m_eng + 0.004 * (eps - 8.0) + m_reu + 0.45)
        self.dry = dry
        self.isp_vac = isp_vac(prop, eps)


def starter_lifter(f1=890.0, f2=580.0, n1=9, n2=2, s2_dry_extra=0.0, fairing_t=1.8,
                   fairing_d=4.8, fairing_l=12.5, max_q=52_000.0):
    s1 = Stage("methalox", 410.0, n1, f1, 16.0, True)
    s2 = Stage("hydrolox", 110.0, n2, f2, 78.0, False)
    s2.dry += s2_dry_extra
    return {"stages": [s1, s2], "fairing_t": fairing_t, "fairing_d": fairing_d,
            "fairing_l": fairing_l, "max_q": max_q}


def atmosphere(h_asl, atm_disp):
    if h_asl >= ATM_TOP:
        return 0.0, 0.0, 300.0
    h_eff = 1.04 * H_SCALE if h_asl < 12_000.0 else 0.90 * H_SCALE
    tau = clamp((ATM_TOP - h_asl) / 6000.0, 0.0, 1.0)
    rho = RHO0 * math.exp(-h_asl / h_eff) * tau * atm_disp
    p = P0 * math.exp(-h_asl / h_eff) * tau * atm_disp
    temp = max(190.0, TEMP0 - 0.0055 * min(h_asl, 12_000.0))
    a = max(180.0, math.sqrt(GAMMA_R * temp))
    return rho, p, a


def wind(h_asl, live_shear, wind_disp):
    z = (h_asl - 11_500.0) / 4_200.0
    if live_shear != 0.0:
        sign = -1.0 if wind_disp < -0.15 else 1.0
        fade = clamp((ATM_TOP - h_asl) / 35_000.0, 0.0, 1.0)
        return sign * live_shear * (0.32 + 0.68 * math.exp(-0.5 * z * z)) * fade * (1.0 + 0.10 * wind_disp)
    return wind_disp * 26.0 * math.exp(-0.5 * z * z)


def cd_ascent(mach, fineness, faired):
    cdb = clamp(0.34 / math.sqrt(fineness), 0.14, 0.34)
    cdt = 0.28 * math.exp(-((mach - 1.05) / 0.32) ** 2)
    cds = 0.13 / math.sqrt(max(0.3, mach * mach - 0.85)) if mach > 1.25 else 0.0
    return (cdb + cdt + cds) * (1.0 if faired else 2.75)


def apsides(r, vr, vt):
    e_sp = 0.5 * (vr * vr + vt * vt) - MU_E / r
    h = r * vt
    ecc = math.sqrt(max(0.0, 1.0 + 2.0 * e_sp * h * h / (MU_E * MU_E)))
    if e_sp >= 0.0:
        return 1e12, r - R_E, ecc
    a = -MU_E / (2.0 * e_sp)
    return a * (1.0 + ecc) - R_E, a * (1.0 - ecc) - R_E, ecc


VM_BUILTINS = {
    "clamp": clamp, "abs": abs, "fabs": math.fabs, "sqrt": math.sqrt, "sin": math.sin,
    "cos": math.cos, "tan": math.tan, "asin": math.asin, "acos": math.acos, "atan": math.atan,
    "atan2": math.atan2, "hypot": math.hypot, "exp": math.exp, "log": math.log,
    "log10": math.log10, "pow": math.pow, "floor": math.floor, "ceil": math.ceil,
    "round": round, "radians": math.radians, "degrees": math.degrees, "min": min, "max": max,
    "sum": sum, "len": len, "int": int, "float": float, "bool": bool, "isnan": math.isnan,
    "isinf": math.isinf, "range": range, "math": math,
}


def load_program(path_or_src, entry="step"):
    src = path_or_src
    if "\n" not in path_or_src:
        with open(path_or_src) as f:
            src = f.read()
    ns = dict(VM_BUILTINS)
    exec(compile(src, "<vm>", "exec"), ns)
    return ns[entry]


def _deriv(state, cmd_f_r, cmd_f_t, mdot, v_rot, site_elev, live_shear, wind_disp, atm_disp,
           drag_fn):
    r, th, vr, vt, m = state
    alt = r - R_E
    h_asl = max(0.0, alt) + max(0.0, site_elev)
    rho, p, a = atmosphere(h_asl, atm_disp)
    vw = drag_fn["wind"](h_asl) if drag_fn["use_wind"] else 0.0
    v_air_t = vt - v_rot * (r / R_E) - vw
    v_air = math.hypot(vr, v_air_t)
    d_r = d_t = 0.0
    if v_air > 1e-6 and rho > 0.0:
        cd, aref = drag_fn["cd_aref"](v_air / a)
        d = 0.5 * rho * v_air * v_air * cd * aref
        d_r = -d * vr / v_air
        d_t = -d * v_air_t / v_air
    mk = m * 1000.0
    dr = vr
    dth = vt / r - v_rot / R_E
    dvr = (cmd_f_r + d_r) / mk - MU_E / (r * r) + vt * vt / r
    dvt = (cmd_f_t + d_t) / mk - vr * vt / r
    return [dr, dth, dvr, dvt, -mdot]


def rk4(state, args):
    k1 = _deriv(state, *args)
    s2 = [state[i] + 0.5 * DT * k1[i] for i in range(5)]
    k2 = _deriv(s2, *args)
    s3 = [state[i] + 0.5 * DT * k2[i] for i in range(5)]
    k3 = _deriv(s3, *args)
    s4 = [state[i] + DT * k3[i] for i in range(5)]
    k4 = _deriv(s4, *args)
    return [state[i] + DT / 6.0 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(5)]


def dispersion(seed):
    if seed is None:
        return 1.0, 1.0, 0.0
    rng = random.Random(seed)
    return rng.uniform(0.985, 1.015), rng.uniform(0.990, 1.010), rng.uniform(-1.0, 1.0)


def fly_ascent(step_fn, vehicle, payload_t, site="earth_tanegashima", az=134.0, target_alt_m=400_000.0,
               live_shear=0.0, seed=None, bus_t=0.0, booster_fn=None, t_max=1500.0, auto_seco=True,
               record=False, thrust_mult=1.0, s2_thrust_mult=None):
    st = SITES[site]
    lat, elev = st["lat"], st["elev"]
    v_rot = 465.1 * math.cos(math.radians(lat)) * math.sin(math.radians(az))
    atm_disp, thrust_disp, wind_disp = dispersion(seed)
    td_stage = [thrust_disp * thrust_mult, thrust_disp * (thrust_mult if s2_thrust_mult is None else s2_thrust_mult)]
    s1, s2 = vehicle["stages"]
    fuel = [s1.m_prop_cap, s2.m_prop_cap]
    fairing = True
    fair_d = vehicle["fairing_d"]
    fineness = clamp(vehicle["fairing_l"] / fair_d, 1.5, 12.0)
    max_q = vehicle["max_q"]
    stage_idx = 0

    def mass_now():
        m = s2.dry + fuel[1] + payload_t + bus_t + (vehicle["fairing_t"] if fairing else 0.0)
        if stage_idx == 0:
            m += s1.dry + fuel[0]
        return m

    state = [R_E, 0.0, 0.0, v_rot, mass_now()]
    mem = {}
    t = 0.0
    res = {"ok": False, "reason": "timeout", "max_q": 0.0, "peak_g": 0.0, "dv": 0.0,
           "max_qa": 0.0, "sep": None, "trace": [] if record else None}
    settled = 0
    target = max(target_alt_m, MIN_SAFE_PERI)
    lifted = False
    while t < t_max:
        r, th, vr, vt, m = state
        alt = r - R_E
        h_asl = max(0.0, alt) + elev
        rho, p, a_snd = atmosphere(h_asl, atm_disp)
        vw = wind(h_asl, live_shear, wind_disp)
        v_rel_t = vt - v_rot * (r / R_E)
        v_air_t = v_rel_t - vw
        v_air = math.hypot(vr, v_air_t)
        q = 0.5 * rho * v_air * v_air
        stg = s1 if stage_idx == 0 else s2
        ep = eta_p(p, stg.eps)
        fmax_kn = stg.n * stg.f_eng * ep * td_stage[stage_idx]
        apo, peri, ecc = apsides(r, vr, vt)
        telem = {
            "phase": "ascent", "body_id": "earth", "t": t, "alt_m": alt, "r_m": r,
            "body_radius_m": R_E, "downrange_m": th * R_E, "pad_error_m": th * R_E,
            "v_radial_ms": vr, "v_tangential_ms": vt, "v_rel_tangential_ms": v_rel_t,
            "v_surface_ms": math.hypot(vr, v_rel_t), "v_air_ms": v_air, "wind_shear_ms": vw,
            "orbital_speed_ms": math.hypot(vr, vt), "speed_ms": math.hypot(vr, vt),
            "apoapsis_m": apo, "periapsis_m": peri, "target_alt_m": target_alt_m,
            "target_orb_vel_ms": math.sqrt(MU_E / (R_E + target)), "escape_vel_ms": 11186.0,
            "rot_vel_ms": v_rot, "body_g_ms2": G0, "gravity_ms2": G0, "local_g_ms2": MU_E / (r * r),
            "mach": v_air / a_snd, "dyn_pressure_pa": q, "max_q_limit_pa": max_q,
            "atm_pressure_pa": p, "mass_t": m, "stage_idx": stage_idx, "stage_fuel_t": fuel[stage_idx],
            "engine_count": stg.n, "single_engine_thrust_kn": fmax_kn / stg.n, "min_throttle": 0.32,
            "max_thrust_kn": fmax_kn, "isp_eff_s": stg.isp_vac * ep, "nozzle_eps": stg.eps,
            "max_accel_ms2": fmax_kn / m, "twr_local": fmax_kn / (m * MU_E / (r * r)),
            "fairing_attached": fairing, "aoa_deg": 0.0, "g_load": 0.0,
        }
        cmd = step_fn(telem, mem)
        thr = float(cmd.get("throttle", 0.0))
        pitch = clamp(float(cmd.get("pitch_deg", 90.0)), -90.0, 90.0)
        act = int(cmd.get("active_engines", stg.n))
        act = max(1, min(stg.n, act))
        if cmd.get("fairing_jettison") and fairing:
            fairing = False
            if h_asl < ATM_TOP:
                max_q = 14_000.0
        if cmd.get("stage_sep") and stage_idx == 0:
            res["sep"] = {"t": t, "r": r, "th": th, "vr": vr, "vt": vt, "fuel": fuel[0],
                          "dry": s1.dry, "v_rot": v_rot}
            stage_idx = 1
            stg = s2
            ep = eta_p(p, stg.eps)
            fmax_kn = stg.n * stg.f_eng * ep * td_stage[1]
            # 2/vehicle fix: the commanded engine count was clamped to stage 1's engines; clamp it
            # to stage 2's, else stage 2 gets n1/n2 x its thrust for this step (6.5x on a 13/2 vehicle).
            act = max(1, min(stg.n, act))
        state[4] = mass_now()
        m = state[4]
        if thr > 0.0 and fuel[stage_idx] > 0.0:
            thr_eff = clamp(thr, 0.32, 1.0)
            f_kn = fmax_kn * thr_eff * (act / stg.n)
            mdot = f_kn / (stg.isp_vac * ep * G0)      # t/s (kN / (s * m/s^2) = t/s)
        else:
            thr_eff = 0.0
            f_kn = 0.0
            mdot = 0.0
        # Limit the last partial step to the fuel left
        if mdot > 0.0 and mdot * DT > fuel[stage_idx]:
            frac = fuel[stage_idx] / (mdot * DT)
            f_kn *= frac
            mdot *= frac
        pr = math.radians(pitch)
        f_r = f_kn * 1000.0 * math.sin(pr)
        f_t = f_kn * 1000.0 * math.cos(pr)
        # loads and limits, evaluated at the start of the step
        fpa = math.atan2(vr, v_air_t) if v_air > 15.0 else math.pi / 2
        aoa = min(math.pi, abs(pr - fpa)) if v_air > 40.0 else 0.0
        cd = cd_ascent(v_air / a_snd, fineness if fairing else 2.8, fairing)
        aref = math.pi * (max(1.0, fair_d) / 2.0) ** 2 if fairing else 16.0
        drag_n = q * cd * aref
        g_load = (f_kn * 1000.0 + drag_n) / (m * 1000.0 * G0)
        res["max_q"] = max(res["max_q"], q)
        res["peak_g"] = max(res["peak_g"], g_load)
        if q > 5000.0:
            res["max_qa"] = max(res["max_qa"], q * math.sin(aoa) / max_q)
        if q > max_q:
            res["reason"] = "rud_max_q"; res["t"] = t; return res
        if q > 5000.0 and q * math.sin(aoa) > 0.30 * max_q:
            res["reason"] = "rud_q_alpha"; res["t"] = t; return res
        if g_load > 13.0:
            res["reason"] = "rud_g"; res["t"] = t; return res
        if not fairing and rho > 0.0:
            qdot = K_SG * math.sqrt(rho / 1.5) * v_air ** 3
            if qdot > 280_000.0:
                res["reason"] = "rud_heat"; res["t"] = t; return res
        # success check (before integrating this step)
        if alt > 1000.0 and peri >= MIN_SAFE_PERI and ecc < 0.22 and apo < 4.0 * target:
            if thr_eff < 0.01:
                res.update(ok=True, reason="success_cmd_cut", t=t, apo=apo, peri=peri, ecc=ecc,
                           fuel=fuel[1], stage_idx=stage_idx)
                break
            settled += 1
            if auto_seco and settled >= 4:
                res.update(ok=True, reason="success_auto_seco", t=t, apo=apo, peri=peri, ecc=ecc,
                           fuel=fuel[1], stage_idx=stage_idx)
                break
        else:
            settled = 0
        if record:
            res["trace"].append([round(t, 1), round(alt), round(vr, 1), round(vt, 1), round(q),
                                 round(pitch, 2), round(thr_eff, 3), stage_idx, round(fuel[stage_idx], 2),
                                 round(apo), round(peri)])
        drag_cfg = {
            "use_wind": True,
            "wind": (lambda h, ls=live_shear, wd=wind_disp: wind(h, ls, wd)),
            "cd_aref": (lambda mach, fa=fairing, fn=fineness, ar=aref: (cd_ascent(mach, fn if fa else 2.8, fa), ar)),
        }
        state = rk4(state, (0.0 if f_kn == 0 else f_r, 0.0 if f_kn == 0 else f_t, mdot, v_rot, elev,
                            live_shear, wind_disp, atm_disp, drag_cfg))
        fuel[stage_idx] = max(0.0, fuel[stage_idx] - mdot * DT)
        state[4] = mass_now()
        res["dv"] += (f_kn * 1000.0 / (m * 1000.0)) * DT
        t += DT
        if state[0] - R_E > 100.0:
            lifted = True
        if lifted and state[0] - R_E < 0.0:
            res["reason"] = "crash"; res["t"] = t; return res
    if res["ok"] and booster_fn is not None and res["sep"] is not None:
        res["booster"] = fly_booster(booster_fn, res["sep"], vehicle, td_stage[0], atm_disp, elev)
    return res


def fly_booster(step_fn, sep, vehicle, thrust_disp=1.0, atm_disp=1.0, elev=35.0, t_max=1500.0):
    s1 = vehicle["stages"][0]
    v_rot = sep["v_rot"]
    fuel = sep["fuel"]
    aref = clamp(6.5 + 0.045 * s1.m_prop_cap, 7.0, 28.0)
    state = [sep["r"], sep["th"], sep["vr"], sep["vt"], s1.dry + fuel]
    mem = {}
    t = 0.0
    out = {"ok": False, "reason": "timeout", "max_q": 0.0, "peak_g": 0.0}
    while t < t_max:
        r, th, vr, vt, m = state
        alt = r - R_E
        h_asl = max(0.0, alt) + elev
        rho, p, a_snd = atmosphere(h_asl, atm_disp)
        v_rel_t = vt - v_rot * (r / R_E)
        v_surf = math.hypot(vr, v_rel_t)
        q = 0.5 * rho * v_surf * v_surf
        ep = eta_p(p, s1.eps)
        fmax_kn = s1.n * s1.f_eng * ep * thrust_disp
        downrange = th * R_E
        telem = {
            "phase": "booster_landing", "body_id": "earth", "t": t, "alt_m": alt, "r_m": r,
            "body_radius_m": R_E, "downrange_m": downrange, "pad_error_m": abs(downrange),
            "v_radial_ms": vr, "v_tangential_ms": vt, "v_rel_tangential_ms": v_rel_t,
            "v_surface_ms": v_surf, "v_air_ms": v_surf, "wind_shear_ms": 0.0,
            "dyn_pressure_pa": q, "local_g_ms2": MU_E / (r * r), "body_g_ms2": G0,
            "mass_t": m, "stage_idx": 0, "stage_fuel_t": fuel, "engine_count": s1.n,
            "single_engine_thrust_kn": fmax_kn / s1.n, "min_throttle": 0.32,
            "max_thrust_kn": fmax_kn, "isp_eff_s": s1.isp_vac * ep, "mach": v_surf / a_snd,
            "atm_pressure_pa": p, "max_accel_ms2": fmax_kn / m,
        }
        cmd = step_fn(telem, mem)
        thr = float(cmd.get("throttle", 0.0))
        retro = math.degrees(math.atan2(-vr, -v_rel_t))
        pitch = clamp(float(cmd.get("pitch_deg", retro)), -180.0, 180.0)
        act = max(1, min(s1.n, int(cmd.get("active_engines", s1.n))))
        if thr > 0.0 and fuel > 0.0:
            f_kn = fmax_kn * clamp(thr, 0.32, 1.0) * (act / s1.n)
            mdot = f_kn / (s1.isp_vac * ep * G0)
            if mdot * DT > fuel:
                frac = fuel / (mdot * DT)
                f_kn *= frac
                mdot *= frac
        else:
            f_kn = 0.0
            mdot = 0.0
        pr = math.radians(pitch)
        drag_n = q * 1.15 * aref
        g_load = (f_kn * 1000.0 + drag_n) / (m * 1000.0 * G0)
        out["max_q"] = max(out["max_q"], q)
        out["peak_g"] = max(out["peak_g"], g_load)
        if q > 72_000.0:
            out.update(reason="rud_entry_q", t=t); return out
        if g_load > 14.5:
            out.update(reason="rud_g", t=t); return out
        drag_cfg = {"use_wind": False, "wind": None, "cd_aref": (lambda mach: (1.15, aref))}
        new = rk4(state, (f_kn * 1000.0 * math.sin(pr), f_kn * 1000.0 * math.cos(pr), mdot, v_rot, elev,
                          0.0, 0.0, atm_disp, drag_cfg))
        fuel = max(0.0, fuel - mdot * DT)
        new[4] = s1.dry + fuel
        t += DT
        if new[0] - R_E <= 0.0:
            # interpolate touchdown speed at alt = 0 using the step's end state
            vr2, vt2 = new[2], new[3]
            v_rel2 = vt2 - v_rot * (new[0] / R_E)
            v_td = math.hypot(vr2, v_rel2)
            dr_km = new[1] * R_E / 1000.0
            in_zone = abs(new[1] * R_E) <= 1500.0 or (20.0 <= dr_km <= 680.0)
            ok = v_td <= 3.5 and in_zone
            out.update(ok=ok, reason="landed" if ok else ("hard_landing" if v_td > 3.5 else "outside_zone"),
                       t=t, v_td=v_td, downrange_km=dr_km, fuel=fuel)
            return out
        state = new
    return out
