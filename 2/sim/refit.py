# DO NOT USE for planning: the server does not price orbital transfers by Lambert phase (measured tick 5262: propellant by tof only).
"""Re-fit the GEO window model to the server's own numbers.
Input: JSON list of samples [{"tick": 5104, "tof": 6.35, "dv": 7012.0}, ...] from refusal or acceptance texts.
Tries: departure time offset d (depart = tick + d, d in -1..+1 tick), and two geometries (full 3D; same RAAN).
Prints the best fit and the next windows under that fit.
Run: /Users/pia/swarm-rocket/.venv/bin/python 2/sim/refit.py <catalog.json> <samples.json> [from_tick] [to_tick] [cap] [departure_node]"""
import sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "swarm-rocket", "src")))
from swarm_rocket.spacerace import astro as A
c = json.load(open(sys.argv[1])); N = {n["id"]: n for n in c["nodes"]}
S = json.load(open(sys.argv[2]))
t0 = int(sys.argv[3]) if len(sys.argv) > 3 else max(s["tick"] for s in S)
t1 = int(sys.argv[4]) if len(sys.argv) > 4 else t0 + 200
cap = float(sys.argv[5]) if len(sys.argv) > 5 else 5300.0
DEP = sys.argv[6] if len(sys.argv) > 6 else "leo_freeflyer"
def el(nid, same_raan=False):
    e = N[nid]["orbital_elements"]
    return {"semi_major_axis_km": e["a"], "eccentricity": e["e"], "inclination_deg": e["inc_deg"],
            "lon_asc_node_deg": 0.0 if same_raan else e["lon_asc_node_deg"], "arg_periapsis_deg": e["arg_periapsis_deg"],
            "mean_anomaly_epoch_deg": e["mean_anomaly_0_deg"], "orbital_period_hours": e.get("period_hours"), "parent_body": "Earth"}
def dv(dep, arr, t, tof):
    return A.compute_transfer_plan(dep, arr, t, tof, mu_central_km3_s2=A.MU_EARTH).dv_total_ms
fits = []
for geo in (False, True):
    dep, arr = el(DEP, geo), el("geo_ring", geo)
    for k in range(-100, 101, 2):
        d = k / 100.0
        err = sum(abs(dv(dep, arr, s["tick"] + d, s["tof"]) - s["dv"]) for s in S) / len(S)
        fits.append((err, d, geo))
fits.sort()
err, d, geo = fits[0]
print(f"best fit: offset {d:+.2f} tick, {'same-RAAN' if geo else 'full 3D'}, mean error {err:.0f} m/s  (next: {[(round(f[0]), f[1], f[2]) for f in fits[1:4]]})")
if err > 150:
    print("WARNING: no model fits within 150 m/s; treat windows below as rough")
dep, arr = el(DEP, geo), el("geo_ring", geo)
for t in range(t0, t1 + 1):
    pts = [(k / 20, dv(dep, arr, t + d, k / 20)) for k in range(60, 241)]
    ok = [p for p in pts if p[1] <= cap]
    if ok:
        b = min(ok, key=lambda p: p[1])
        print(f"  tick {t}: {b[1]:.0f} m/s at tof {b[0]:.2f} h (band {ok[0][0]:.2f}-{ok[-1][0]:.2f})")
