# DO NOT USE for planning: the server does not price orbital transfers by Lambert phase (measured tick 5262: propellant by tof only).
"""Lambert cost of node-to-node transfers with the game's documented model (3D J2000 Kepler + Lambert,
dv = |v_transfer - v_node| at both ends; 1 tick = 8.64 sim hours). Uses swarm-rocket's astro module.
Run: /Users/pia/swarm-rocket/.venv/bin/python 2/sim/geo_lambert.py <catalog.json>   (no game calls)"""
import sys, os, json, math
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "swarm-rocket", "src")))
from swarm_rocket.spacerace import astro as A

cat = json.load(open(sys.argv[1]))
EL = {n["id"]: n["orbital_elements"] for n in cat["nodes"] if n.get("orbital_elements")}

def el(nid):
    e = EL[nid]
    return {"semi_major_axis_km": e["a"], "eccentricity": e["e"], "inclination_deg": e["inc_deg"],
            "lon_asc_node_deg": e["lon_asc_node_deg"], "arg_periapsis_deg": e["arg_periapsis_deg"],
            "mean_anomaly_epoch_deg": e["mean_anomaly_0_deg"], "orbital_period_hours": e.get("period_hours"),
            "parent_body": "Earth"}

def cost(dep, arr, tick, tof):
    p = A.compute_transfer_plan(el(dep), el(arr), tick, tof, mu_central_km3_s2=A.MU_EARTH)
    return p.dv_total_ms, p.dv_depart_kms * 1000, p.dv_arrive_kms * 1000

if __name__ == "__main__":
    # 1) calibration: co-38275 receipt "Lambert departure: leo_return -> meo_ring (4,467 m/s ...)" with tof_hours 6, ticks ~2740-2751
    print("calibration leo_return -> meo_ring, tof 6 h:")
    for t in range(2736, 2754):
        for frac in (0.0,):
            d = cost("leo_return", "meo_ring", t + frac, 6.0)
            print(f"  tick {t+frac:7.2f}: {d[0]:7.0f} m/s (dep {d[1]:5.0f}, arr {d[2]:5.0f})")
    # 2) geo_ring from leo_return and leo_freeflyer, next 120 ticks, tof grid
    for dep in ("leo_return", "leo_freeflyer", "leo_equatorial"):
        best = []
        t0 = int(cat["tick"])
        for t in range(t0, t0 + 120):
            row = min((cost(dep, "geo_ring", t, tof) + (tof,) for tof in [x * 0.25 for x in range(12, 49)]), key=lambda r: r[0])
            best.append((row[0], t, row[3], row[1], row[2]))
        best.sort()
        vals = sorted(b[0] for b in best)
        print(f"{dep} -> geo_ring, ticks {t0}-{t0+119}, best tof 3-12 h per tick: min {vals[0]:.0f}  median {vals[len(vals)//2]:.0f}  max {vals[-1]:.0f} m/s")
        print("   best 5 (dv, tick, tof, dep, arr):", [(round(b[0]), b[1], b[2], round(b[3]), round(b[4])) for b in best[:5]])
