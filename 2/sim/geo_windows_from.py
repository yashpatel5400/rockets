# DO NOT USE for planning: the server does not price orbital transfers by Lambert phase (measured tick 5262: propellant by tof only).
"""Cheapest leo_return -> geo_ring transfer per tick (true 3D node geometry; positions verified against the
catalog state vectors at tick 4613). The server's own Lambert is the judge; this only ranks ticks and tof.
Run: /Users/pia/swarm-rocket/.venv/bin/python 2/sim/geo_windows.py <catalog.json> <t0> <t1> [cap_ms]"""
import sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "swarm-rocket", "src")))
from swarm_rocket.spacerace import astro as A
c = json.load(open(sys.argv[1])); N = {n["id"]: n for n in c["nodes"]}
def el(nid):
    e = N[nid]["orbital_elements"]
    return {"semi_major_axis_km": e["a"], "eccentricity": e["e"], "inclination_deg": e["inc_deg"], "lon_asc_node_deg": e["lon_asc_node_deg"],
            "arg_periapsis_deg": e["arg_periapsis_deg"], "mean_anomaly_epoch_deg": e["mean_anomaly_0_deg"], "orbital_period_hours": e.get("period_hours"), "parent_body": "Earth"}
t0, t1 = int(sys.argv[2]), int(sys.argv[3]); cap = float(sys.argv[4]) if len(sys.argv) > 4 else 5250.0
dep, arr = el(sys.argv[5] if len(sys.argv) > 5 else "leo_return"), el("geo_ring")
tofs = [x / 10 for x in range(30, 141)]
good = []
for t in range(t0, t1 + 1):
    best = min(((A.compute_transfer_plan(dep, arr, t, tof, mu_central_km3_s2=A.MU_EARTH).dv_total_ms, tof) for tof in tofs))
    if best[0] <= cap:
        good.append((t, round(best[1], 1), round(best[0])))
print(f"ticks {t0}-{t1}: {len(good)} ticks with a window <= {cap:.0f} m/s")
for g in good: print("  tick", g[0], "tof", g[1], "h ->", g[2], "m/s")
