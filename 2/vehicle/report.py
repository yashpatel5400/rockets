"""Print the README tables from the result files (no game calls). Usage: python3 2/vehicle/report.py"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vlib  # noqa: E402

BAR = 212098      # lead's bar: starter rebuilt on a recovered core $107,559 + propellant $104,539, one kit


def load(name):
    p = os.path.join(HERE, name)
    return json.load(open(p)) if os.path.exists(p) else {}


def usd(x):
    return "$%s" % format(int(round(x)), ",")


def rng(s, k, nd=1):
    v = s.get(k)
    if not v:
        return "-"
    f = "%%.%df" % nd
    return (f + "-" + f) % (v[0], v[2])


def main():
    sw = load("sweep_results.json")
    part = load("partial_results.json")
    base = load("baseline_starter.json")
    print("## Cost table\n")
    print("| Vehicle, kits flown | Dry t | Rocket fresh | Rocket rebuilt (own core) | Rebuilt at 20%-off floor | Propellant | Per kit fresh | Per kit rebuilt | Per kit floor | Rebuilt vs $212,098 bar |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    print("| Starter, 1 kit (real receipts) | 47.44 | $179,200 | $107,559 (40% off) | | $104,539 | $283,739 | **$212,098** | | bar |")
    if base:
        c = base["cost"]
        print("| Starter, 1 kit (this model, today's prices) | %.2f | %s | %s (%.0f%% off) | %s | %s | %s | %s | %s | %+.0f%% |" % (
            c["dry_t"], usd(c["build_new_usd"]), usd(c["build_rebuild_usd"]), 100 * c["rebuild_off"], usd(c["build_rebuild_floor_usd"]),
            usd(c["prop_usd"]), usd(c["fresh_per_kit_usd"]), usd(c["rebuild_per_kit_usd"]), usd(c["rebuild_floor_per_kit_usd"]),
            100.0 * (c["rebuild_per_kit_usd"] / BAR - 1)))
    for key in ("2kit", "3kit"):
        if key not in sw or not sw[key].get("recommended"):
            continue
        d = sw[key]["recommended"]
        kd = d["kits"]
        for kf in range(kd, 0, -1):
            c = vlib.costs(d, kits_flown=kf)
            print("| uzay_lift%dk_v1, %d kit%s | %.2f | %s | %s (%.0f%% off) | %s | %s | %s | %s | %s | %+.0f%% |" % (
                kd, kf, "s" if kf > 1 else "", c["dry_t"], usd(c["build_new_usd"]), usd(c["build_rebuild_usd"]),
                100 * c["rebuild_off"], usd(c["build_rebuild_floor_usd"]), usd(c["prop_usd"]), usd(c["fresh_per_kit_usd"]),
                usd(c["rebuild_per_kit_usd"]), usd(c["rebuild_floor_per_kit_usd"]), 100.0 * (c["rebuild_per_kit_usd"] / BAR - 1)))
    print("\n## Sweep table (50 seeds per row, wind shear 0-15 m/s)\n")
    print("| Vehicle | Payload t | Model | Orbit | Booster | S2 fuel at cut t | Plane change t | S2 fuel after PC t | Peri x apo km | Max-Q kPa | Q-alpha/limit | Peak g | Booster entry Q kPa | Booster fuel at touchdown t | Touchdown m/s |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")

    def row(name, pay, model, s):
        print("| %s | %.1f | %s | %d/50 | %d/50 | %s | %s | %s | %s x %s | %s | %s | %s | %s | %s | %s |" % (
            name, pay, model, s["orbit_ok"], s["booster_ok"], rng(s, "fuel_t", 2), rng(s, "pc_fuel_t", 2),
            rng(s, "fuel_after_pc_t", 2), rng(s, "peri_km", 0), rng(s, "apo_km", 0), rng(s, "maxq_kpa", 1),
            rng(s, "qalpha_frac", 3), rng(s, "g", 2), rng(s, "booster_q_kpa", 1), rng(s, "booster_fuel_t", 1), rng(s, "v_td", 2)))
    if base:
        for m in vlib.MODELS:
            row("Starter", vlib.KIT_T, m, base["full"][m])
    for key in ("2kit", "3kit"):
        if key not in sw or not sw[key].get("recommended"):
            continue
        rec = sw[key]["candidates"][sw[key]["recommended_index"]]
        kd = rec["design"]["kits"]
        for m in vlib.MODELS:
            row("uzay_lift%dk_v1" % kd, vlib.KIT_T * kd, m, rec["full"][m])
        for kf in range(kd - 1, 1, -1):
            pk = part.get("%dkit_design_%dkit_flown" % (kd, kf))
            if pk:
                for m in vlib.MODELS:
                    row("uzay_lift%dk_v1" % kd, vlib.KIT_T * kf, m, pk[m])
        for m in vlib.MODELS:
            row("uzay_lift%dk_v1" % kd, vlib.KIT_T, m, rec["one_kit"][m])
    print("\n## All swept candidates\n")
    for key in ("2kit", "3kit"):
        for c in sw.get(key, {}).get("candidates", []):
            d, co = c["design"], c["cost"]
            p, q = c["full"]["primary"], c["full"]["pessimistic"]
            print("- %s: S1 %s %.0f t %dx%.0f kN e%.0f / S2 %s %.0f t %dx%.0f kN e%.0f, reserve x%.1f; per kit fresh %s, rebuilt %s; primary %d/%d orbit/booster, after-PC %s t; pessimistic %d/%d, after-PC %s t; one kit orbit %d/%d; margin tier %s; pass=%s" % (
                key, d["p1"], d["m1"], d["n1"], d["f1"], d["e1"], d["p2"], d["m2"], d["n2"], d["f2"], d["e2"], c.get("res_mult", 1.0),
                usd(co["fresh_per_kit_usd"]), usd(co["rebuild_per_kit_usd"]), p["orbit_ok"], p["booster_ok"],
                rng(p, "fuel_after_pc_t", 2), q["orbit_ok"], q["booster_ok"], rng(q, "fuel_after_pc_t", 2),
                c["one_kit"]["primary"]["orbit_ok"], c["one_kit"]["pessimistic"]["orbit_ok"], c.get("margin_tier"), c["pass"]))


if __name__ == "__main__":
    main()
