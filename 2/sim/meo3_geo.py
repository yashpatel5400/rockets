"""3-stage uzay_meo3_v1 (bp-39579) from Tanegashima: stage-3 fuel in the parking orbit and the
velocity change left for a geo_ring transfer. Uses the swarm-rocket RK4 twin (same as 1/launch-backup/fly_meo3.py).
Run: /Users/pia/swarm-rocket/.venv/bin/python 2/sim/meo3_geo.py [n_seeds] [az] [payloads comma list]
No game calls."""
import sys, os, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.abspath(os.path.join(ROOT, "..", "swarm-rocket", "src")))
from swarm_rocket.spacerace import rk4_twin as tw

MEO3 = dict(name='meo3', bus_dry_mass_t=4.076, fairing=dict(diameter_m=5.4, length_m=14.0, mass_t=2.0353846, max_q_pa=54000.0), stages=[
    dict(name='S1', propellant='methalox', propellant_mass_t=650.0, engine_count=16, thrust_per_engine_kn=1200.0, nozzle_expansion_ratio=18.0, reusable=True, dry_mass_t=52.88565217),
    dict(name='S2', propellant='hydrolox', propellant_mass_t=300.0, engine_count=4, thrust_per_engine_kn=900.0, nozzle_expansion_ratio=85.0, reusable=False, dry_mass_t=26.38843478),
    dict(name='S3', propellant='hydrolox', propellant_mass_t=65.0, engine_count=1, thrust_per_engine_kn=360.0, nozzle_expansion_ratio=100.0, reusable=False, dry_mass_t=6.00604348)])
ASC = open(os.path.join(ROOT, "2", "flight", "ascent_3s_v1.py")).read()
BOO = open(os.path.join(ROOT, "1", "shared-for-folder-2", "uav_booster.py")).read()
S3_DRY, BUS, ISP3 = 6.00604348, 4.076, 469.2
G0 = 9.80665

def fly(az, payload, seed=None, wind=7.0, booster=True):
    return tw.simulate_flight_rk4(ASC, MEO3, phase='ascent', body_id='earth', lat_deg=30.4, elevation_m=35.0,
        launch_azimuth_deg=az, payload_mass_t=payload, wind_shear_ms=wind, dispersion_seed=seed,
        booster_source=(BOO if booster else None), record_trace=False, max_time_s=1500.0, target_alt_m=400000.0)

def dv_left(fuel, payload):
    mf = S3_DRY + BUS + payload
    return ISP3 * G0 * math.log((mf + fuel) / mf)

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    az = float(sys.argv[2]) if len(sys.argv) > 2 else 90.0
    pays = [float(x) for x in (sys.argv[3].split(",") if len(sys.argv) > 3 else ["12.9", "15.0", "18.0", "25.8"])]
    out = []
    for p in pays:
        rows = []
        for s in range(n):
            r = fly(az, p, seed=(None if n == 1 else 1000 + s), wind=3.0 + (s % 5) * 3.0)
            b = r.booster_result
            rows.append(dict(seed=s, ok=bool(r.success), outcome=str(r.outcome), peri_km=r.periapsis_m / 1e3, apo_km=r.apoapsis_m / 1e3,
                             maxq_kpa=r.max_q_pa / 1e3, g=r.max_g_load, left_t=r.remaining_fuel_t, stage=r.stage_idx,
                             dv=(dv_left(r.remaining_fuel_t, p) if r.success else 0.0), booster=(str(b.outcome) if b else None), err=r.error))
        ok = [x for x in rows if x["ok"]]
        lo = min((x["left_t"] for x in ok), default=0); hi = max((x["left_t"] for x in ok), default=0)
        dlo = min((x["dv"] for x in ok), default=0); dhi = max((x["dv"] for x in ok), default=0)
        bl = sum(1 for x in rows if x["booster"] and "land" in x["booster"].lower())
        print(f"az {az:5.1f} payload {p:5.1f} t: orbit {len(ok)}/{n}  stage-3 fuel {lo:5.1f}-{hi:5.1f} t  dv left {dlo:5.0f}-{dhi:5.0f} m/s  "
              f"peri {min((x['peri_km'] for x in ok), default=0):.0f}-{max((x['peri_km'] for x in ok), default=0):.0f} km  "
              f"maxQ {max((x['maxq_kpa'] for x in rows), default=0):.1f} kPa  g {max((x['g'] for x in rows), default=0):.1f}  booster-landed {bl}/{n}  "
              f"fails {[x['outcome'] for x in rows if not x['ok']][:3]}")
        out.append(dict(az=az, payload=p, rows=rows))
    json.dump(out, open(os.path.join(HERE, f"meo3_geo_az{int(az)}.json"), "w"), indent=1)
