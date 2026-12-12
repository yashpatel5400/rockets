"""Partial loads on a recommended design (e.g. 3-kit vehicle with 2 or 1 kits). No game calls.
Usage: python3 2/vehicle/partial.py <kits_design> <kits_flown> ; appends to partial_results.json"""
import json
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vlib  # noqa: E402


def main():
    kd, kf = int(sys.argv[1]), int(sys.argv[2])
    rec = json.load(open(os.path.join(HERE, "sweep_results.json")))["%dkit" % kd]
    row = rec["candidates"][rec["recommended_index"]]
    a = vlib.render("ascent_tmpl.py", row["asc_params"])
    b = vlib.render("booster_tmpl.py", row["boo_params"])
    out = {"design_kits": kd, "kits_flown": kf, "payload_t": round(vlib.KIT_T * kf, 2)}
    for model in vlib.MODELS:
        out[model] = vlib.summarize(vlib.sweep(row["design"], a, b, vlib.KIT_T * kf, model, 50))
        s = out[model]
        print(kd, "kit design,", kf, "kits:", model, "orbit", s["orbit_ok"], "booster", s["booster_ok"], "after-PC", s.get("fuel_after_pc_t"),
              "g", s.get("g"), "qa", s.get("qalpha_frac"), "boosterQ", s.get("booster_q_kpa"), s["fail_reasons"])
    c = vlib.costs(row["design"], kits_flown=kf)
    out["cost"] = c
    print("per kit: fresh $%d, rebuild $%d, rebuild at 20%%-off floor $%d" % (
        c["fresh_per_kit_usd"], c["rebuild_per_kit_usd"], c["rebuild_floor_per_kit_usd"]))
    p = os.path.join(HERE, "partial_results.json")
    allr = json.load(open(p)) if os.path.exists(p) else {}
    allr["%dkit_design_%dkit_flown" % (kd, kf)] = out
    vlib.dump(p, allr)


if __name__ == "__main__":
    main()
