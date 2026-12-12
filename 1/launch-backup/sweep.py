"""Local ascent sweep on the rk4 twin (swarm-rocket/src/swarm_rocket/spacerace/rk4_twin.py, a
local copy of the game's published 0.5 s RK4 flight model). No game calls.
Usage: python3 1/launch-backup/sweep.py [n_seeds]
"""
import json, os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "swarm-rocket", "src"))
from swarm_rocket.spacerace import rk4_twin as tw

SH = os.path.join(HERE, "..", "shared-for-folder-2")
ASC = open(os.path.join(SH, "uav_ascent.py")).read()
BOO = open(os.path.join(SH, "uav_booster.py")).read()
STARTER = dict(name='starter', bus_dry_mass_t=4.212, fairing=dict(diameter_m=4.8, length_m=12.5, mass_t=1.6153846, max_q_pa=54000.0), stages=[
    dict(name='S1', propellant='methalox', propellant_mass_t=410.0, engine_count=9, thrust_per_engine_kn=890.0, nozzle_expansion_ratio=16.0, reusable=True, dry_mass_t=31.62721739),
    dict(name='S2', propellant='hydrolox', propellant_mass_t=110.0, engine_count=2, thrust_per_engine_kn=580.0, nozzle_expansion_ratio=78.0, reusable=False, dry_mass_t=9.98869565)])


def fly(lat, elev, az, payload, wind, seed=None, target=400000.0):
    return tw.simulate_flight_rk4(ASC, STARTER, phase='ascent', body_id='earth', lat_deg=lat, elevation_m=elev,
        launch_azimuth_deg=az, payload_mass_t=payload, wind_shear_ms=wind, dispersion_seed=seed,
        booster_source=BOO, record_trace=False, max_time_s=1500.0, target_alt_m=target)


def row(r):
    b = r.booster_result
    return dict(ok=bool(r.success), outcome=r.outcome, peri_km=r.periapsis_m / 1000, apo_km=r.apoapsis_m / 1000, ecc=r.eccentricity,
                maxq_kpa=r.max_q_pa / 1000, g=r.max_g_load, fuel_left_t=r.remaining_fuel_t, ops=r.max_ops_per_step, err=r.error,
                booster_ok=(bool(b.success) if b is not None else None), booster_outcome=(b.outcome if b is not None else None))


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    out = {}
    v = row(fly(19.614, 25.0, 138.79, 12.9, 7.0))
    out["validation_wenchang_12.9t_az138.79"] = v
    print("VALIDATION Wenchang 12.9 t az 138.79 (live game: 160.8 x 453.7 km, Max-Q 21.6 kPa, 3.6 g, fuel left 1.9 t, booster recovered)")
    print("  twin:", json.dumps(v))
    for label, payload, wind in (("nominal", 12.60, 7.0), ("heavy 13.0 t", 13.0, 7.0), ("windy 14 m/s", 12.60, 14.0)):
        v = row(fly(30.4, 35.0, 134.0, payload, wind))
        out["tanegashima_az134_" + label] = v
        print("TANEGASHIMA az 134.0, %s:" % label, json.dumps(v))
    runs = []
    for seed in range(1, n + 1):
        wind = 3.0 + (seed * 7 % 13)          # 3 to 15 m/s across seeds
        d = row(fly(30.4, 35.0, 134.0, 12.60, float(wind), seed)); d["seed"] = seed; d["wind"] = wind
        runs.append(d)
    okc = sum(r["ok"] for r in runs); bok = sum(1 for r in runs if r["booster_ok"])
    print("SWEEP %d seeds, 12.60 t, az 134.0, wind 3-15 m/s: orbit %d/%d, booster landed %d/%d" % (n, okc, n, bok, n))
    for k in ("peri_km", "apo_km", "maxq_kpa", "g", "fuel_left_t"):
        xs = [r[k] for r in runs if r["ok"]]
        if xs:
            print("  %-12s min %.1f  median %.1f  max %.1f" % (k, min(xs), statistics.median(xs), max(xs)))
    bad = [r for r in runs if not r["ok"] or not r["booster_ok"]]
    for r in bad[:8]:
        print("  not clean:", json.dumps(r))
    out["sweep"] = runs
    json.dump(out, open(os.path.join(HERE, "sweep_result.json"), "w"), indent=1)
