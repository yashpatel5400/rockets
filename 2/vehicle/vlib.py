"""Multi-kit launch vehicle study: shared library. Pure local computation, no game calls.

Uses a copy of the calibrated folder-2 twin (twin_v.py; one fix, see its docstring) to fly
parametric two-stage vehicles with ascent/booster programs rendered from the
flown starter programs (ascent_tmpl.py, booster_tmpl.py in this folder).
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import twin_v as twin  # noqa: E402  (copy of 2/sim/twin.py with the staging-step engine clamp fixed)

KIT_T = 12.9                        # uzay_pod_p2 packed kit (parent update)
BUS_T = 4.212                       # calibrated on the starter (2/sim/README.md)
FAIR_T_PER_M2 = 1.6153846 / (4.8 * 12.5)   # starter fairing mass per (diameter x length); folder 1 used the same rule
MAX_Q_PA = 54_000.0
# primary = thrust x1.00 (matched our real live launch at tick 3413 with the 220 km target);
# pessimistic = thrust x0.88 on both stages (matched co-38275's launches; may apply to reused cores)
MODELS = {"primary": 1.00, "pessimistic": 0.88}
SITE = "earth_tanegashima"
# Mission (lead update): leo_freeflyer (560 km, 28.5 deg) from Tanegashima at az 90.0. The ascent flies the
# 220 km parking target (matched our real launches); the game then charges stage 2 a 258 m/s plane change
# (no climb charged). 2/vehicle/leo_return_az134/ holds the earlier leo_return study (az 134, no plane change).
AZ = 90.0
TARGET = 220_000.0
PC_DV = 258.0

# ---- cost model
# Rocket: $4,195 per dry tonne list (stage dry + fairing + bus; folder 1, two designs agree), built at Tanegashima x0.90.
# Rebuild on the design's own recovered core (lead update): fresh x (1 - 0.62 x stage-1 cost share x wear), never more
# than 80% of fresh. Wear 0.968 reproduces the starter's real rebuild (40.0% off: 0.62 x 31.63/47.44 x 0.968).
# The floor case (20% off) is the conservative number.
LIST_PER_DRY_T = 4195.0
BUILD_MULT = 0.90
REBUILD_K = 0.62
WEAR = 0.40 / (0.62 * 31.62721739130435 / 47.44292)
REBUILD_FLOOR_OFF = 0.20
IMPACT = 0.00026
# Propellant (lead update): today's per-tonne level, scaled proportionally per tonne.
PRICE = {"lox": 160.0, "lch4": 339.0, "lh2": 627.0, "rp1": 300.0}   # rp1: no receipt, assumption
LOX_FRAC = {"kerolox": 0.720, "methalox": 0.780, "hydrolox": 0.857}
FUEL_OF = {"kerolox": "rp1", "methalox": "lch4", "hydrolox": "lh2"}


def fairing_for(n_kits):
    """Starter fairing (4.8 x 12.5 m) scaled to the same shape with n_kits x the volume."""
    k = n_kits ** (1.0 / 3.0)
    d = round(4.8 * k, 1)
    l = round(12.5 * k, 1)
    return {"diameter_m": d, "length_m": l, "mass_t": round(FAIR_T_PER_M2 * d * l, 4), "max_q_pa": MAX_Q_PA}


def make_vehicle(d):
    s1 = twin.Stage(d["p1"], d["m1"], d["n1"], d["f1"], d["e1"], True)
    s2 = twin.Stage(d["p2"], d["m2"], d["n2"], d["f2"], d["e2"], False)
    fa = d["fairing"]
    return {"stages": [s1, s2], "fairing_t": fa["mass_t"], "fairing_d": fa["diameter_m"],
            "fairing_l": fa["length_m"], "max_q": fa["max_q_pa"]}


def starter_design():
    return {"name": "starter", "kits": 1, "p1": "methalox", "m1": 410.0, "n1": 9, "f1": 890.0, "e1": 16.0,
            "p2": "hydrolox", "m2": 110.0, "n2": 2, "f2": 580.0, "e2": 78.0,
            "fairing": {"diameter_m": 4.8, "length_m": 12.5, "mass_t": 1.6153846, "max_q_pa": MAX_Q_PA}}


def load_cost(tonnes, price):
    """Cost of one load when the price rises by exp(IMPACT x tonnes bought so far in this load)."""
    if tonnes <= 0:
        return 0.0
    return price * (math.exp(IMPACT * tonnes) - 1.0) / IMPACT


def propellant_split(d):
    t = {"lox": 0.0, "lch4": 0.0, "lh2": 0.0, "rp1": 0.0}
    for p, m in ((d["p1"], d["m1"]), (d["p2"], d["m2"])):
        t["lox"] += m * LOX_FRAC[p]
        t[FUEL_OF[p]] += m * (1.0 - LOX_FRAC[p])
    return t


def costs(d, kits_flown=None):
    v = make_vehicle(d)
    s1, s2 = v["stages"]
    dry = s1.dry + s2.dry + v["fairing_t"] + BUS_T
    build_new = LIST_PER_DRY_T * dry * BUILD_MULT
    share = s1.dry / dry
    off = max(REBUILD_FLOOR_OFF, REBUILD_K * share * WEAR)
    build_rb = build_new * (1.0 - off)
    build_floor = build_new * (1.0 - REBUILD_FLOOR_OFF)
    split = propellant_split(d)
    prop = sum(split[k] * PRICE[k] for k in split)
    prop_rise = sum(load_cost(split[k], PRICE[k]) for k in split)   # sensitivity: price rising within this load
    n = d["kits"] if kits_flown is None else kits_flown
    return {"dry_t": round(dry, 3), "s1_dry_t": round(s1.dry, 3), "s2_dry_t": round(s2.dry, 3),
            "s1_cost_share": round(share, 4), "rebuild_off": round(off, 4),
            "list_usd": round(LIST_PER_DRY_T * dry), "build_new_usd": round(build_new),
            "build_rebuild_usd": round(build_rb), "build_rebuild_floor_usd": round(build_floor),
            "prop_usd": round(prop), "prop_with_in_load_rise_usd": round(prop_rise),
            "prop_t": {k: round(x, 1) for k, x in split.items() if x > 0},
            "fresh_flight_usd": round(build_new + prop), "rebuild_flight_usd": round(build_rb + prop),
            "rebuild_floor_flight_usd": round(build_floor + prop),
            "fresh_per_kit_usd": round((build_new + prop) / n), "rebuild_per_kit_usd": round((build_rb + prop) / n),
            "rebuild_floor_per_kit_usd": round((build_floor + prop) / n),
            # ranking key: conservative rebuild (floor, 20% off)
            "rec_per_kit_usd": round((build_floor + prop) / n), "first_per_kit_usd": round((build_new + prop) / n)}


def pc_fuel(d, payload, fuel_left):
    """Stage-2 propellant for the 258 m/s plane change, from the full stage-2 mass incl. the bus (conservative:
    the same formula gives 1.90 t for our flight 2, which the game charged 1.58 t)."""
    s2 = make_vehicle(d)["stages"][1]
    m = s2.dry + payload + BUS_T + fuel_left
    return m * (1.0 - math.exp(-PC_DV / (s2.isp_vac * twin.G0)))


# ---- flight programs
STARTER_ASC = {"RES0": 34.0, "RESK": 0.055, "RESMAX": 14.0, "PDROP": 54.0, "PEXP": 0.78}
STARTER_BOO = {"NENT": 3, "VENT": 1860.0, "FENT": 20.0, "FQB": 14.5, "TENT": 0.80, "QB": 48000.0, "QB2": 40000.0}


def render(tmpl_name, params):
    with open(os.path.join(HERE, tmpl_name)) as f:
        s = f.read()
    for k, val in params.items():
        s = s.replace("__%s__" % k, repr(float(val)) if not isinstance(val, int) else str(val))
    assert "__" not in s.replace("__init__", ""), "unfilled placeholder in %s" % tmpl_name
    return s


def programs(asc_p, boo_p):
    return render("ascent_tmpl.py", asc_p), render("booster_tmpl.py", boo_p)


def scaled_programs(d, res_scale=None, vent=None, nent=None, fscale=None, pdrop=None, pexp=None, tent=None, qb=None):
    """Starter programs scaled to this vehicle's stage-1 dry mass (reserve and fuel thresholds)."""
    s1 = make_vehicle(d)["stages"][0]
    k = s1.dry / 31.62721739130435 if res_scale is None else res_scale
    fk = k if fscale is None else fscale
    asc = {"RES0": round(34.0 * k, 2), "RESK": round(0.055 * k, 4), "RESMAX": round(14.0 * k, 2),
           "PDROP": STARTER_ASC["PDROP"] if pdrop is None else pdrop,
           "PEXP": STARTER_ASC["PEXP"] if pexp is None else pexp}
    boo = {"NENT": int(nent) if nent is not None else 3, "VENT": 1860.0 if vent is None else float(vent),
           "FENT": round(20.0 * fk, 2), "FQB": round(14.5 * fk, 2), "TENT": 0.80 if tent is None else tent,
           "QB": 48000.0 if qb is None else float(qb), "QB2": (48000.0 if qb is None else float(qb)) - 8000.0}
    return asc, boo


_PROG_CACHE = {}


def _fns(asc_src, boo_src):
    """step() keeps all state in `mem`, so a loaded program can be reused across flights."""
    key = (asc_src, boo_src)
    if key not in _PROG_CACHE:
        if len(_PROG_CACHE) > 64:
            _PROG_CACHE.clear()
        _PROG_CACHE[key] = (twin.load_program(asc_src), twin.load_program(boo_src))
    return _PROG_CACHE[key]


def wind_for(seed, wmax=15.0):
    return round(wmax * ((seed * 37) % 101) / 100.0, 2)    # same spread as 2/sim/sweep.py


def fly(d, asc_src, boo_src, payload, model, seed=None, wind=7.0):
    a, b = _fns(asc_src, boo_src)
    v = make_vehicle(d)
    r = twin.fly_ascent(a, v, payload, SITE, AZ, TARGET, live_shear=wind, seed=seed, bus_t=BUS_T,
                        booster_fn=b, thrust_mult=MODELS[model])
    bo = r.get("booster") or {}
    sep = r.get("sep") or {}
    return {"seed": seed, "wind": wind, "model": model, "payload": payload, "ok": bool(r["ok"]), "reason": r["reason"],
            "peri_km": round(r.get("peri", 0) / 1e3, 1), "apo_km": round(r.get("apo", 0) / 1e3, 1),
            "ecc": round(r.get("ecc", 0), 4), "t": r.get("t"), "maxq_kpa": round(r["max_q"] / 1e3, 2),
            "qalpha_frac": round(r["max_qa"], 3), "g": round(r["peak_g"], 2), "fuel_t": round(r.get("fuel", 0), 2),
            "pc_fuel_t": round(pc_fuel(d, payload, r.get("fuel", 0.0)), 2),
            "fuel_after_pc_t": round(r.get("fuel", 0.0) - pc_fuel(d, payload, r.get("fuel", 0.0)), 2),
            "sep_fuel_t": round(sep.get("fuel", -1), 1), "sep_v": round(math.hypot(sep.get("vr", 0), sep.get("vt", 0) - sep.get("v_rot", 0)), 0) if sep else -1,
            "booster_ok": bool(bo.get("ok")), "booster": bo.get("reason"), "v_td": round(bo.get("v_td", -1), 2),
            "booster_q_kpa": round(bo.get("max_q", 0) / 1e3, 2), "booster_g": round(bo.get("peak_g", 0), 2),
            "booster_dr_km": round(bo.get("downrange_km", -1), 0), "booster_fuel_t": round(bo.get("fuel", -1), 2)}


def _job(args):
    return fly(*args)


def sweep(d, asc_src, boo_src, payload, model, n=50, pool=None, wmax=15.0):
    jobs = [(d, asc_src, boo_src, payload, model, s, wind_for(s, wmax)) for s in range(1, n + 1)]
    rows = pool.map(_job, jobs) if pool is not None else [_job(j) for j in jobs]
    return rows


def summarize(rows):
    ok = [r for r in rows if r["ok"]]
    out = {"n": len(rows), "orbit_ok": len(ok), "booster_ok": sum(1 for r in rows if r["booster_ok"])}
    for k in ("peri_km", "apo_km", "ecc", "fuel_t", "pc_fuel_t", "fuel_after_pc_t", "maxq_kpa", "qalpha_frac", "g", "v_td", "booster_q_kpa",
              "booster_g", "booster_dr_km", "booster_fuel_t", "sep_fuel_t"):
        src = [r for r in ok if r["booster_ok"]] if k.startswith("booster") or k == "v_td" else ok
        xs = sorted(r[k] for r in src)
        if xs:
            out[k] = [xs[0], xs[len(xs) // 2], xs[-1]]
    fails = [r for r in rows if not (r["ok"] and r["booster_ok"])]
    out["fail_reasons"] = {}
    for r in fails:
        key = r["reason"] if not r["ok"] else "booster_" + str(r["booster"])
        out["fail_reasons"][key] = out["fail_reasons"].get(key, 0) + 1
    return out


def action_json(d, name):
    st = []
    for i, (p, m, n, f, e, reu) in enumerate(((d["p1"], d["m1"], d["n1"], d["f1"], d["e1"], True),
                                              (d["p2"], d["m2"], d["n2"], d["f2"], d["e2"], False))):
        st.append({"name": "S%d" % (i + 1), "propellant": p, "propellant_mass_t": float(m), "engine_count": int(n),
                   "thrust_per_engine_kn": float(f), "nozzle_expansion_ratio": float(e), "reusable": reu})
    return {"kind": "design_parametric_vehicle", "name": name, "cargo_capacity_t": round(KIT_T * d["kits"] + 0.9, 1),
            "stages": st, "fairing": dict(d["fairing"])}


def check_limits(d):
    errs = []
    if d["m1"] > 650 or d["n1"] * d["f1"] > 26000:
        errs.append("S1 over limit")
    if d["m2"] > 320 or d["n2"] * d["f2"] > 12000:
        errs.append("S2 over limit")
    for n, f in ((d["n1"], d["f1"]), (d["n2"], d["f2"])):
        if not (1 <= n <= 33) or f > 5000:
            errs.append("engine limit")
    for e in (d["e1"], d["e2"]):
        if not (8 <= e <= 120):
            errs.append("eps limit")
    if d["fairing"]["diameter_m"] > 9.5:
        errs.append("fairing too wide")
    return errs


def dump(path, obj, compact=False):
    with open(path, "w") as f:
        if compact:
            json.dump(obj, f, separators=(",", ":"))
        else:
            json.dump(obj, f, indent=1)


# ---- booster re-flights from a stored separation state (fast booster tuning)
def fly_sep(d, asc_src, payload, model, seed=None, wind=7.0):
    a = twin.load_program(asc_src)
    v = make_vehicle(d)
    r = twin.fly_ascent(a, v, payload, SITE, AZ, TARGET, live_shear=wind, seed=seed, bus_t=BUS_T,
                        booster_fn=None, thrust_mult=MODELS[model])
    atm_disp, thrust_disp, _ = twin.dispersion(seed)
    return r, {"sep": r.get("sep"), "td": thrust_disp * MODELS[model], "atm": atm_disp}


def fly_boost(d, boo_src, sepinfo):
    if not sepinfo.get("sep"):
        return {"ok": False, "reason": "no_sep", "max_q": 0.0, "peak_g": 0.0}
    b = twin.load_program(boo_src)
    return twin.fly_booster(b, sepinfo["sep"], make_vehicle(d), sepinfo["td"], sepinfo["atm"],
                            twin.SITES[SITE]["elev"])


def booster_dry_fraction(d):
    return make_vehicle(d)["stages"][0].dry / 31.62721739130435
