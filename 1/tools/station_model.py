"""Local model of a station: mass, cost, power and heat, from the public catalog and the
published heat-balance equation (SKILL.md section 4.3). Used by the design notes and the tests.

Checked against live data: the same equation puts co-38275's pod (compute + transmitter +
2 arrays + 2 radiators) at 314 K at full duty; it flew at 315 K at leo_return and 319 K at meo_ring.

Assumptions (not published): module heat scales with duty; "stowed" leaves 5% of radiator
capacity; one coolant loop gives half of the radiator-module capacity.
"""
import json, os

_HERE = os.path.dirname(os.path.abspath(__file__))
CAT = json.load(open(os.path.join(_HERE, "..", "data", "modules.json")))
MODS = CAT["modules"]
TICK_H = 8.64
BEAM_EFF = CAT["physics"]["power_beam_efficiency"]  # 0.82
# coupling x sunlit fraction (SKILL.md 4.3); sink temperatures: hottest published value per orbit
ORBITS = {
    "leo_return": {"coupling": 0.62, "sunlit": 0.66, "sink_k": 265.0, "env_k": 263.0},
    "sso_polar": {"coupling": 0.88, "sunlit": 0.93, "sink_k": 265.0, "env_k": 263.0},
    # Docs give a 165-212 K sink for MEO/GEO, but co-38275's pod flew at 319 K in MEO (315 K in LEO),
    # so the hot LEO sink is used for the high orbits too.
    "meo_ring": {"coupling": 0.88, "sunlit": 0.86, "sink_k": 265.0, "env_k": 263.0},
    "geo_ring": {"coupling": 1.00, "sunlit": 0.96, "sink_k": 265.0, "env_k": 263.0},
}


def louver(t):
    return min(1.0, max(0.045, (t - 268.0) / 18.0))


class Station:
    def __init__(self, frame, modules):
        self.frame, self.modules = frame, list(modules)
        parts = [frame] + self.modules
        g = lambda k: sum(MODS[p].get(k, 0.0) for p in parts)
        self.mass_t = g("mass_t")
        self.import_cost = g("import_cost")
        self.storage_kwh = g("storage_kwh")
        self.base_draw_kw = MODS[frame].get("power_draw_kw", 0.0) + sum(MODS[m].get("power_draw_kw", 0.0) for m in self.modules if m == "radiator")
        self.duty_draw_kw = sum(MODS[m].get("power_draw_kw", 0.0) for m in self.modules if m != "radiator")
        self.array_kw = sum(MODS[m].get("power_gen_kw", 0.0) for m in self.modules if m == "solar_array")
        self.bus_gen_kw = sum(MODS[m].get("power_gen_kw", 0.0) for m in self.modules)  # arrays + transmitters
        self.beam_kw = sum(MODS[m].get("power_gen_kw", 0.0) for m in self.modules if m == "solar_power_transmitter")
        self.base_heat_kw = MODS[frame].get("heat_gen_kw", 0.0)
        self.duty_heat_kw = sum(MODS[m].get("heat_gen_kw", 0.0) for m in self.modules)
        self.rad_kw = sum(MODS[m].get("heat_reject_kw", 0.0) for m in self.modules if m == "radiator")
        self.fixed_reject_kw = g("heat_reject_kw") - self.rad_kw
        self.slots_used, self.slots = len(self.modules), MODS[frame]["slot_capacity"]

    def cost(self, mult=0.9, insured=False):
        return self.import_cost * mult * (1.08 if insured else 1.0)

    def reject_cap(self, loop="dual"):
        f = {"dual": 1.0, 3: 1.0, "loop_a": 0.5, "loop_b": 0.5, 1: 0.5, 2: 0.5, "stowed": 0.05, 0: 0.05}[loop]
        return (self.fixed_reject_kw + self.rad_kw) * f if f < 0.1 else self.fixed_reject_kw + self.rad_kw * f

    def heat_in(self, duty, heater=0.0, cryo=0.0):
        return self.base_heat_kw + duty * self.duty_heat_kw + heater + 1.15 * cryo

    def heat_out(self, t, sink, env, loop="dual"):
        q = self.reject_cap(loop) * louver(t) * (t ** 4 - sink ** 4) / 9.190e9
        return q + (0.011 + 0.00075 * self.mass_t) * (t - env)

    def equilibrium_k(self, duty, sink, env, loop="dual", heater=0.0):
        lo, hi = 40.0, 900.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if self.heat_out(mid, sink, env, loop) < self.heat_in(duty, heater):
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    def mwh_per_tick(self, orbit, duty=1.0):
        o = ORBITS[orbit]
        return self.beam_kw * TICK_H / 1000.0 * o["coupling"] * o["sunlit"] * BEAM_EFF * duty


# v2 (tick ~2920): the solar array is dropped for a second radiator. Two live pods ran loads above
# their arrays' output with power ratio 1.0 (Tau Ceti: 208 kW load on one 120 kW array; co-38275:
# 199 kW on 158 kW averaged), so the transmitters' own 420 kW each feeds the bus.
PILOT = Station("frame_orbital", ["solar_power_transmitter", "solar_power_transmitter", "radiator", "radiator"])
PILOT_V1 = Station("frame_orbital", ["solar_power_transmitter", "solar_power_transmitter", "radiator", "solar_array"])
UAV_POD = Station("frame_orbital", ["compute_cluster", "solar_power_transmitter", "solar_array", "solar_array", "radiator", "radiator"])

if __name__ == "__main__":
    for name, s in (("pilot v2", PILOT), ("pilot v1", PILOT_V1), ("uav_pod (reference)", UAV_POD)):
        print(name, "mass %.2f t" % s.mass_t, "cost@0.90 $%.0f" % s.cost(), "insured $%.0f" % s.cost(insured=True),
              "slots %d/%d" % (s.slots_used, s.slots), "storage %.0f kWh" % s.storage_kwh)
        print("  draw base %.1f kW, full duty %.1f kW; array %.0f kW; heat full duty %.0f kW; reject cap %.0f kW" % (
            s.base_draw_kw, s.base_draw_kw + s.duty_draw_kw, s.array_kw, s.heat_in(1.0), s.reject_cap()))
        for orb, o in ORBITS.items():
            print("  %-11s T(full duty) %.0f K  T(idle, umbra 195 K) %.0f K  %.2f MWh/tick" % (
                orb, s.equilibrium_k(1.0, o["sink_k"], o["env_k"]), s.equilibrium_k(0.0, 195.0, 195.0), s.mwh_per_tick(orb)))
