"""Starter Lifter baseline under the same twin, target and criteria as the multi-kit study. No game calls.
Writes baseline_starter.json. Usage: python3 2/vehicle/baseline.py"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vlib  # noqa: E402


def main():
    d = vlib.starter_design()
    a, b = vlib.programs(vlib.STARTER_ASC, vlib.STARTER_BOO)
    out = {"design": d, "cost": vlib.costs(d), "full": {}}
    for model in vlib.MODELS:
        out["full"][model] = vlib.summarize(vlib.sweep(d, a, b, vlib.KIT_T, model, 50))
        s = out["full"][model]
        print(model, "orbit", s["orbit_ok"], "booster", s["booster_ok"], "fuel", s.get("fuel_t"), "after-PC", s.get("fuel_after_pc_t"), "g", s.get("g"),
              "qa", s.get("qalpha_frac"), "boosterQ", s.get("booster_q_kpa"), s["fail_reasons"])
    print(out["cost"])
    vlib.dump(os.path.join(HERE, "baseline_starter.json"), out)


if __name__ == "__main__":
    main()
