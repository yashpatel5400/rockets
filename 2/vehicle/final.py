"""Multi-kit vehicle search, step 3: full sweeps and deliverables. Pure local computation, no game calls.

Takes tuned candidates (tune_<k>kit.json), runs 50 seeds (wind shear 0-15 m/s spread as in 2/sim/sweep.py)
in each thrust model at full payload, plus a one-kit check, and applies the pass criteria:
  primary (x1.00):     orbit 50/50, booster 50/50, stage-2 fuel left after the 258 m/s plane change >= 1.5 t
  pessimistic (x0.88): orbit 50/50 (booster rate reported)
  both:                max Q-alpha / max_q <= 0.15, peak g <= 6
  one kit (12.9 t):    orbit 50/50 in both models (booster reported)
Recommends the cheapest passing candidate (rebuild at the 20%-off floor) in the best margin tier: sweeps keep
>= 2.0 t (primary) after the plane change, >= 3 t booster fuel at touchdown, booster 50/50 with one kit, and
>= 1.0 t (tier 0) or >= 0.5 t (tier 1) after the plane change in the pessimistic model. Writes for it:
  design_<name>.json, ascent_<name>.py, booster_<name>.py, and sweep_results.json (all candidates swept).
Usage: python3 2/vehicle/final.py <kits> [max_candidates]
"""
import json
import os
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vlib  # noqa: E402

N = 50


def criteria(full, one):
    p, q = full["primary"], full["pessimistic"]
    checks = {
        "primary_orbit_50": p["orbit_ok"] == N,
        "primary_booster_50": p["booster_ok"] == N,
        "primary_s2_fuel_after_pc_ge_1.5t": p["orbit_ok"] == N and p["fuel_after_pc_t"][0] >= 1.5,
        "pessimistic_orbit_50": q["orbit_ok"] == N,
        "qalpha_le_0.15": max(p.get("qalpha_frac", [0, 0, 9])[2], q.get("qalpha_frac", [0, 0, 9])[2]) <= 0.15,
        "peak_g_le_6": max(p.get("g", [0, 0, 99])[2], q.get("g", [0, 0, 99])[2]) <= 6.0,
        "one_kit_orbit_50_both": one["primary"]["orbit_ok"] == N and one["pessimistic"]["orbit_ok"] == N,
    }
    return checks


def main():
    kits = int(sys.argv[1])
    maxc = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    with open(os.path.join(HERE, "tune_%dkit.json" % kits)) as f:
        tuned = json.load(f)
    cands = [t for t in tuned if t["asc_ok"] and t["best"] and t["best"]["land"]["primary"] == t["best"]["land"]["pessimistic"]
             and t["best"]["land"]["primary"] >= 12 and t["prim_fuel_min"] >= 2.0]
    # margins first (12-seed tuning, stage-2 fuel after the plane change: >= 2 t primary and >= 0 t pessimistic;
    # booster fuel at touchdown >= 3 t), then cheapest per kit (rebuild at the 20%-off floor)
    for t in cands:
        t["robust"] = t["prim_fuel_min"] >= 2.0 and t["pess_fuel_min"] >= 0.0 and t["best"]["booster_fuel_min"] >= 3.0
    cands.sort(key=lambda t: (not t["robust"], t["cost"]["rec_per_kit_usd"]))
    cands = [t for t in cands if t["robust"]][:maxc] + sorted([t for t in cands if not t["robust"]],
                                                                key=lambda t: t["cost"]["rec_per_kit_usd"])[:2]
    out_path = os.path.join(HERE, "sweep_results.json")
    allres = {}
    if os.path.exists(out_path):
        with open(out_path) as f:
            allres = json.load(f)
    results = []
    winner = None
    with Pool(8) as pool:
        for t in cands:
            d = t["design"]
            asc_src = vlib.render("ascent_tmpl.py", t["asc_params"])
            boo_src = vlib.render("booster_tmpl.py", t["best"]["boo_params"])
            full, one = {}, {}
            for model in vlib.MODELS:
                full[model] = vlib.summarize(vlib.sweep(d, asc_src, boo_src, vlib.KIT_T * kits, model, N, pool))
                one[model] = vlib.summarize(vlib.sweep(d, asc_src, boo_src, vlib.KIT_T, model, N, pool))
            chk = criteria(full, one)
            passed = all(chk.values())
            row = {"robust_margins": t["robust"], "res_mult": t["res_mult"],
                   "design": d, "asc_params": t["asc_params"], "boo_params": t["best"]["boo_params"],
                   "cost": t["cost"], "full_payload_t": round(vlib.KIT_T * kits, 2), "full": full,
                   "one_kit": one, "checks": chk, "pass": passed}
            results.append(row)
            p, q = full["primary"], full["pessimistic"]
            print("%s m1 %.0f %dx%.0f e%.0f / %s m2 %.0f %dx%.0f e%.0f | per kit fresh $%d rebuild $%d floor $%d | prim orbit %d booster %d after-PC %s g %s qa %s"
                  " | pess orbit %d booster %d after-PC %s | 1 kit %d/%d | robust=%s PASS=%s %s" % (
                      d["p1"][:4], d["m1"], d["n1"], d["f1"], d["e1"], d["p2"][:4], d["m2"], d["n2"], d["f2"], d["e2"],
                      t["cost"]["fresh_per_kit_usd"], t["cost"]["rebuild_per_kit_usd"], t["cost"]["rebuild_floor_per_kit_usd"],
                      p["orbit_ok"], p["booster_ok"], p.get("fuel_after_pc_t"), p.get("g"),
                      p.get("qalpha_frac"), q["orbit_ok"], q["booster_ok"], q.get("fuel_after_pc_t"), one["primary"]["orbit_ok"],
                      one["pessimistic"]["orbit_ok"], t["robust"], passed, [k for k, v in chk.items() if not v]))

    # recommendation: cheapest (rebuild at the 20%-off floor) passing design whose 50-seed sweeps keep
    # >= 2.0 t (primary) and >= 1.0 t (pessimistic) of stage-2 fuel after the plane change and >= 3 t of
    # booster fuel at touchdown (primary); else the cheapest passing one
    # tier 0: pessimistic >= 1.0 t; tier 1: pessimistic >= 0.5 t; tier 2: any pass. Tiers 0-1 also need the
    # booster to land 50/50 when flying one kit (primary model).
    def tier(r):
        p, q = r["full"]["primary"], r["full"]["pessimistic"]
        base = (r["pass"] and p["fuel_after_pc_t"][0] >= 2.0 and p["booster_fuel_t"][0] >= 3.0
                and r["one_kit"]["primary"]["booster_ok"] == N)
        qa = q.get("fuel_after_pc_t", [-9])[0]
        if base and qa >= 1.0:
            return 0
        if base and qa >= 0.5:
            return 1
        return 2
    for r in results:
        r["margin_tier"] = tier(r)
        r["margins_ok"] = r["margin_tier"] == 0
    ranked = sorted([r for r in results if r["pass"]], key=lambda r: (r["margin_tier"], r["cost"]["rec_per_kit_usd"]))
    winner = ranked[0] if ranked else None
    allres["%dkit" % kits] = {"criteria": "see final.py docstring", "seeds": N, "wind_ms": "0-15 spread",
                              "target_alt_m": vlib.TARGET, "site": vlib.SITE, "az_deg": vlib.AZ,
                              "plane_change_ms": vlib.PC_DV, "destination": "leo_freeflyer",
                              "candidates": results, "recommended": winner and winner["design"],
                              "recommended_index": results.index(winner) if winner else None}
    vlib.dump(out_path, allres)
    if winner:
        name = "uzay_lift%dk_v1" % kits
        vlib.dump(os.path.join(HERE, "design_%s.json" % name), vlib.action_json(winner["design"], name))
        with open(os.path.join(HERE, "ascent_%s.py" % name), "w") as f:
            f.write(vlib.render("ascent_tmpl.py", winner["asc_params"]))
        with open(os.path.join(HERE, "booster_%s.py" % name), "w") as f:
            f.write(vlib.render("booster_tmpl.py", winner["boo_params"]))
        print("wrote design_%s.json, ascent_%s.py, booster_%s.py" % (name, name, name))


if __name__ == "__main__":
    main()
