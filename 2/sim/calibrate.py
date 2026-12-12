"""Calibrate the folder-2 twin against real game numbers. No game calls.

Real numbers:
- Stand 1-002 (tick 3225, Tanegashima az 134.0, 12.6 t, live pad wind): success,
  172.2 x 235.3 km, Max-Q 25.1 kPa, 4.0 g, booster landed 0.79 m/s, 6.6 t left.
- co-38275 live launches (Wenchang az 138.79, to leo_return), receipts in
  1/shared-for-folder-2/receipts_ticks_2699_2750.json:
    12.9 t: T+671.0 s, 159.4 x 504.7 km, Max-Q 21.3 kPa, 3.6 g, dv 10536, 1.8 t left
    13.5 t: T+666.5 s, 160.2 x 440.3 km, Max-Q 21.4 kPa, 3.5 g, dv 10483, 1.6 t left
    13.5 t: T+668.5 s, 158.1 x 439.6 km, Max-Q 22.7 kPa, 3.5 g, dv 10502, 1.5 t left
    13.5 t: T+676.5 s, 155.5 x 559.9 km, Max-Q 22.3 kPa, 3.6 g, dv 10580, 1.0 t left
    13.5 t: T+678.0 s, 157.1 x 584.1 km, Max-Q 22.4 kPa, 3.6 g, dv 10598, 0.8 t left
Usage: python3 2/sim/calibrate.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import twin  # noqa: E402

FLIGHT = os.path.join(os.path.dirname(HERE), "flight")
ASC = os.path.join(FLIGHT, "ascent_uav_v1.py")
BOO = os.path.join(FLIGHT, "booster_uav_v1.py")


def show(tag, r):
    if not r["ok"]:
        print("%-44s FAIL %s at t=%.1f maxq=%.1f kPa g=%.2f" % (tag, r["reason"], r.get("t", -1), r["max_q"] / 1e3, r["peak_g"]))
        return
    b = r.get("booster")
    bs = ""
    if b:
        bs = " | booster %s v_td=%.2f dr=%.0f km fuel=%.1f" % (b["reason"], b.get("v_td", -1), b.get("downrange_km", -1), b.get("fuel", -1))
    print("%-44s T+%.1f %5.1f x %5.1f km e=%.3f maxq=%.1f kPa g=%.2f dv=%.0f fuel=%.2f t %s%s" % (
        tag, r["t"], r["peri"] / 1e3, r["apo"] / 1e3, r["ecc"], r["max_q"] / 1e3, r["peak_g"], r["dv"],
        r["fuel"], r["reason"], bs))


def main():
    veh = twin.starter_lifter()
    s1, s2 = veh["stages"]
    print("S1 dry %.2f t, S2 dry %.2f t, S1 isp_vac %.1f, S2 isp_vac %.1f" % (s1.dry, s2.dry, s1.isp_vac, s2.isp_vac))
    for tgt in (220_000.0, 400_000.0):
        a = twin.load_program(ASC)
        b = twin.load_program(BOO)
        r = twin.fly_ascent(a, veh, 12.6, "earth_tanegashima", 134.0, tgt, live_shear=7.06, bus_t=1.2, booster_fn=b)
        show("stand-like Tane 12.6t tgt=%dkm" % (tgt / 1e3), r)
    for pay in (12.9, 13.5):
        for tgt in (220_000.0, 400_000.0):
            a = twin.load_program(ASC)
            b = twin.load_program(BOO)
            r = twin.fly_ascent(a, veh, pay, "earth_wenchang", 138.79, tgt, live_shear=7.0, bus_t=1.2, booster_fn=b)
            show("live-like Wen %.1ft tgt=%dkm" % (pay, tgt / 1e3), r)


if __name__ == "__main__":
    main()
