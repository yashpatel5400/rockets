"""Seeded sweep of the flight package on the folder-2 twin. No game calls.

Two thrust models bracket reality (see 2/sim/README.md):
  stand : thrust x1.00 -> reproduces the real stand run 1-002 (172 x 235 km, 6.6 t left)
  live  : thrust x0.88 -> reproduces co-38275's 5 live launches (T+668 s, 162 x 441 km, 2.0 t left)
Usage: python3 2/sim/sweep.py [n_seeds] [payload_t] [max_wind_ms]
"""
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import twin  # noqa: E402

FLIGHT = os.path.join(os.path.dirname(HERE), "flight")
ASC = os.path.join(FLIGHT, "ascent_uav_v1.py")
BOO = os.path.join(FLIGHT, "booster_uav_v1.py")
BUS_T = 4.212            # calibrated: stand 1-002 matched to 0.2 t of fuel and 0.02 m/s of touchdown
FAIRING_T = 1.6153846
MODELS = {"stand": 1.00, "live": 0.88}


def vehicle():
    return twin.starter_lifter(fairing_t=FAIRING_T, max_q=54_000.0)


def one(seed, payload, wind, model, az=134.0, site="earth_tanegashima", target=220_000.0):
    r = twin.fly_ascent(twin.load_program(ASC), vehicle(), payload, site, az, target, live_shear=wind,
                        seed=seed, bus_t=BUS_T, booster_fn=twin.load_program(BOO), thrust_mult=MODELS[model])
    b = r.get("booster") or {}
    return {
        "seed": seed, "payload": payload, "wind": wind, "model": model, "ok": r["ok"], "reason": r["reason"],
        "peri_km": round(r.get("peri", 0) / 1e3, 1), "apo_km": round(r.get("apo", 0) / 1e3, 1),
        "ecc": round(r.get("ecc", 0), 4), "t": r.get("t"), "maxq_kpa": round(r["max_q"] / 1e3, 2),
        "qalpha_frac": round(r["max_qa"], 3), "g": round(r["peak_g"], 2), "fuel_t": round(r.get("fuel", 0), 2),
        "booster_ok": bool(b.get("ok")), "booster": b.get("reason"), "v_td": round(b.get("v_td", -1), 2),
        "booster_dr_km": round(b.get("downrange_km", -1), 0), "booster_fuel_t": round(b.get("fuel", -1), 2),
    }


def summarize(rows, label):
    n = len(rows)
    ok = [r for r in rows if r["ok"]]
    bok = [r for r in rows if r["booster_ok"]]
    out = {"label": label, "n": n, "orbit_ok": len(ok), "booster_ok": len(bok)}
    for k in ("peri_km", "apo_km", "fuel_t", "maxq_kpa", "qalpha_frac", "g", "v_td"):
        xs = [r[k] for r in ok]
        if xs:
            out[k] = [min(xs), round(statistics.median(xs), 2), max(xs)]
    out["fails"] = [r for r in rows if not (r["ok"] and r["booster_ok"])][:5]
    return out


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    payloads = [float(sys.argv[2])] if len(sys.argv) > 2 else [12.90, 13.50]
    wmax = float(sys.argv[3]) if len(sys.argv) > 3 else 15.0
    report = []
    for model in ("live", "stand"):
        for pay in payloads:
            rows = []
            for seed in range(1, n + 1):
                wind = round(wmax * ((seed * 37) % 101) / 100.0, 2)    # spread 0..wmax over seeds
                rows.append(one(seed, pay, wind, model))
            s = summarize(rows, "%s model, %.2f t, wind 0-%.0f m/s, %d seeds" % (model, pay, wmax, n))
            report.append(s)
            print(json.dumps({k: v for k, v in s.items() if k != "fails"}))
            for f in s["fails"]:
                print("   FAIL", json.dumps(f))
    with open(os.path.join(HERE, "sweep_result.json"), "w") as f:
        json.dump(report, f, indent=1)


if __name__ == "__main__":
    main()
