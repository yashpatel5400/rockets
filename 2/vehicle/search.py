"""Multi-kit vehicle search, step 1: coarse ascent screen. Pure local computation, no game calls.

For 2 and 3 kits (12.9 t each) builds two-stage vehicles over a grid (stage-1 methalox or kerolox,
stage-2 hydrolox; loads, thrust, expansion), flies each once per thrust model (primary x1.00, pessimistic
x0.88; no dispersion, wind 7.5 m/s, Tanegashima az 90.0, 220 km parking target) with the starter programs
scaled to the stage-1 dry mass, deducts the 258 m/s plane change to leo_freeflyer from stage-2 fuel, and
ranks the ones that pass by cost per kit (rebuild at the 20%-off floor; kit price excluded).
(Methalox stage 2 was in the first, leo_return screen and never ranked in the top 12; dropped here.)
Output: screen_<kits>kit.json. Usage: python3 2/vehicle/search.py [kits ...]
"""
import json
import math
import os
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vlib  # noqa: E402

G0 = 9.80665


def build(kits, p1, m1, twr1, e1, p2, m2, twr2, e2, eng_g=0.75):
    """Thrust from lift-off and stage-2 ignition thrust/weight; booster engine sized like the starter's
    (one engine at the 0.32 floor = eng_g x the empty booster's weight at sea level)."""
    fair = vlib.fairing_for(kits)
    pay = vlib.KIT_T * kits + vlib.BUS_T
    t2 = None
    dry2 = 0.0
    for _ in range(4):
        m_up = m2 + dry2 + pay + fair["mass_t"]
        t2 = twr2 * m_up * G0
        n2 = max(1, int(math.ceil(t2 / 2500.0)))
        f2 = round(t2 / n2 / 5.0) * 5.0
        dry2 = vlib.twin.Stage(p2, m2, n2, f2, e2, False).dry
    m_up = m2 + dry2 + pay + fair["mass_t"]
    eta = vlib.twin.eta_p(vlib.twin.P0, e1)
    dry1 = 0.0
    for _ in range(4):
        t1 = twr1 * (m1 + dry1 + m_up) * G0 / eta
        f1 = min(5000.0, eng_g * dry1 * G0 / (0.32 * eta)) if dry1 > 0 else 1000.0
        n1 = max(1, int(math.ceil(t1 / f1)))
        f1 = round(t1 / n1 / 5.0) * 5.0
        dry1 = vlib.twin.Stage(p1, m1, n1, f1, e1, True).dry
    return {"name": "c", "kits": kits, "p1": p1, "m1": float(m1), "n1": n1, "f1": f1, "e1": float(e1),
            "p2": p2, "m2": float(m2), "n2": n2, "f2": f2, "e2": float(e2), "fairing": fair,
            "twr1": twr1, "twr2": twr2}


def grid(kits):
    if kits == 3:
        m1s, m2s = (450, 500, 550, 600, 650), (250, 280, 300, 320)
    else:
        m1s, m2s = (340, 380, 420, 460, 500), (170, 190, 210, 230, 260)
    out = []
    for p1 in ("methalox", "kerolox"):
        for p2 in ("hydrolox",):
            for m1 in m1s:
                for m2 in m2s:
                    for twr1 in (1.35, 1.5, 1.7):
                        for twr2 in (0.8, 1.0, 1.25):
                            for e1 in (12.0, 18.0):
                                d = build(kits, p1, m1, twr1, e1, p2, m2, twr2, 120.0)
                                if not vlib.check_limits(d):
                                    out.append(d)
    return out


def screen_one(d):
    a, b = vlib.programs(*vlib.scaled_programs(d))
    res = {}
    for model in vlib.MODELS:
        res[model] = vlib.fly(d, a, b, vlib.KIT_T * d["kits"], model, seed=None, wind=7.5)
    return d, res


def main():
    kits_list = [int(x) for x in sys.argv[1:]] or [2, 3]
    with Pool(8) as pool:
        for kits in kits_list:
            cands = grid(kits)
            rows = []
            for d, res in pool.imap_unordered(screen_one, cands, chunksize=4):
                c = vlib.costs(d)
                pr, pe = res["primary"], res["pessimistic"]
                ok = (pr["ok"] and pe["ok"] and pr["fuel_after_pc_t"] >= 2.0 and pr["g"] <= 5.8
                      and pe["g"] <= 5.8 and pr["qalpha_frac"] <= 0.12 and pe["qalpha_frac"] <= 0.12)
                keep = ("ok", "reason", "fuel_t", "fuel_after_pc_t", "g", "qalpha_frac", "maxq_kpa", "booster", "booster_q_kpa")
                rows.append({"design": d, "cost": c, "pass": ok, "primary": {k: pr[k] for k in keep},
                             "pessimistic": {k: pe[k] for k in keep}})
            rows.sort(key=lambda r: (not r["pass"], r["cost"]["rec_per_kit_usd"]))
            npass = sum(1 for r in rows if r["pass"])
            print("kits %d: %d candidates, %d pass the coarse screen" % (kits, len(rows), npass))
            for r in rows[:12]:
                d, c, pr, pe = r["design"], r["cost"], r["primary"], r["pessimistic"]
                print("  %s %s m1 %.0f %dx%.0f e%.0f | %s m2 %.0f %dx%.0f | twr %.2f/%.2f | dry %.1f | rec/kit $%d first/kit $%d"
                      " | fuel after PC %.1f/%.1f t g %.1f/%.1f q %.0f kPa | B %s/%s Q %.1f/%.1f" % (
                          "PASS" if r["pass"] else "fail", d["p1"][:4], d["m1"], d["n1"], d["f1"], d["e1"], d["p2"][:4],
                          d["m2"], d["n2"], d["f2"], d["twr1"], d["twr2"], c["dry_t"], c["rec_per_kit_usd"],
                          c["first_per_kit_usd"], pr["fuel_after_pc_t"], pe["fuel_after_pc_t"], pr["g"], pe["g"], pr["maxq_kpa"],
                          pr["booster"], pe["booster"], pr["booster_q_kpa"], pe["booster_q_kpa"]))
            vlib.dump(os.path.join(HERE, "screen_%dkit.json" % kits), rows, compact=True)


if __name__ == "__main__":
    main()
