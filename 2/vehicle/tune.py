"""Multi-kit vehicle search, step 2: booster/reserve tuning on the cheapest screened designs.
Pure local computation, no game calls.

For each of the cheapest designs that passed the screen (screen_<k>kit.json), and each stage-1 reserve
multiplier, flies the ascent on seeds 1..N in both thrust models once, then re-flies only the booster
from the stored separation states over a grid of entry-burn settings (engines, cut-off speed, throttle,
Q-burn trigger, fuel floors). Stage-2 fuel figures are after the 258 m/s plane change.
Output: tune_<k>kit.json (best settings per design, ranked by cost).
Usage: python3 2/vehicle/tune.py <kits> [n_designs] [n_seeds]
"""
import itertools
import os
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vlib  # noqa: E402

RES_MULTS = (1.0, 1.2, 1.4)
GRID = list(itertools.product((3, 5), (1860.0, 1450.0, 1150.0), (0.8, 1.0), (48000.0, 40000.0), (0.7, 1.0)))


def job(args):
    d, res_mult, n_seeds = args
    k = vlib.booster_dry_fraction(d)
    asc_p, _ = vlib.scaled_programs(d, res_scale=k * res_mult)
    asc_src = vlib.render("ascent_tmpl.py", asc_p)
    pay = vlib.KIT_T * d["kits"]
    seps, asc_rows = [], []
    for model in vlib.MODELS:
        for s in range(1, n_seeds + 1):
            r, si = vlib.fly_sep(d, asc_src, pay, model, seed=s, wind=vlib.wind_for(s))
            fl = r.get("fuel", 0.0)
            asc_rows.append({"model": model, "ok": bool(r["ok"]), "fuel": fl - vlib.pc_fuel(d, pay, fl), "g": r["peak_g"],
                             "qa": r["max_qa"]})
            seps.append((model, si if r["ok"] else {"sep": None}))
    prim = [a for a in asc_rows if a["model"] == "primary"]
    pess = [a for a in asc_rows if a["model"] == "pessimistic"]
    asc_ok = all(a["ok"] for a in asc_rows)
    out = {"design": d, "res_mult": res_mult, "asc_params": asc_p, "asc_ok": asc_ok,
           "prim_fuel_min": min(a["fuel"] for a in prim) if all(a["ok"] for a in prim) else 0.0,
           "pess_fuel_min": min(a["fuel"] for a in pess) if all(a["ok"] for a in pess) else 0.0,
           "g_max": max(a["g"] for a in asc_rows), "qa_max": max(a["qa"] for a in asc_rows), "best": None}
    if not asc_ok:
        return out
    best = None
    for nent, vent, tent, qb, fsc in GRID:
        _, boo_p = vlib.scaled_programs(d, res_scale=k * res_mult, vent=vent, nent=nent, fscale=k * fsc,
                                        tent=tent, qb=qb)
        boo_src = vlib.render("booster_tmpl.py", boo_p)
        land = {"primary": 0, "pessimistic": 0}
        qmax = {"primary": 0.0, "pessimistic": 0.0}
        fuel_min = 1e9
        for model, si in seps:
            b = vlib.fly_boost(d, boo_src, si)
            qmax[model] = max(qmax[model], b.get("max_q", 0.0))
            if b.get("ok"):
                land[model] += 1
                fuel_min = min(fuel_min, b.get("fuel", 0.0))
        score = (land["primary"], land["pessimistic"], -qmax["primary"])
        if best is None or score > best["score"]:
            best = {"score": score, "boo_params": boo_p, "land": land, "qmax_kpa": {m: round(q / 1e3, 2) for m, q in qmax.items()},
                    "booster_fuel_min": round(fuel_min, 2)}
    out["best"] = best
    return out


def main():
    kits = int(sys.argv[1])
    n_designs = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    n_seeds = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    import json
    with open(os.path.join(HERE, "screen_%dkit.json" % kits)) as f:
        rows = json.load(f)
    passing = [r for r in rows if r["pass"]]
    # the cheapest designs that keep >= 0.3 t after the plane change in the pessimistic nominal flight,
    # plus the 3 cheapest overall for comparison
    robust = [r["design"] for r in passing if r["pessimistic"]["fuel_after_pc_t"] >= 0.3][:n_designs]
    designs = robust + [r["design"] for r in passing[:3] if r["design"] not in robust]
    jobs = [(d, rm, n_seeds) for d in designs for rm in RES_MULTS]
    with Pool(8) as pool:
        res = pool.map(job, jobs, chunksize=1)
    for r in res:
        r["cost"] = vlib.costs(r["design"])
    res.sort(key=lambda r: (not (r["asc_ok"] and r["best"] and r["best"]["land"]["primary"] == 2 * n_seeds // 2),
                            r["cost"]["rec_per_kit_usd"]))
    for r in res:
        d, b = r["design"], r["best"]
        print("%s m1 %.0f %dx%.0f e%.0f / %s m2 %.0f %dx%.0f | res x%.1f | rec/kit $%d | asc_ok %s fuel %.1f/%.1f g %.2f qa %.3f"
              " | booster %s Q %s fuel>=%s | %s" % (
                  d["p1"][:4], d["m1"], d["n1"], d["f1"], d["e1"], d["p2"][:4], d["m2"], d["n2"], d["f2"], r["res_mult"],
                  r["cost"]["rec_per_kit_usd"], r["asc_ok"], r["prim_fuel_min"], r["pess_fuel_min"], r["g_max"], r["qa_max"],
                  b and b["land"], b and b["qmax_kpa"], b and b["booster_fuel_min"],
                  b and {k: v for k, v in b["boo_params"].items() if k in ("NENT", "VENT", "TENT", "QB", "FQB")}))
    vlib.dump(os.path.join(HERE, "tune_%dkit.json" % kits), res)


if __name__ == "__main__":
    main()
