"""Local tests for 1/site_autonomy.py. Run: python3 1/tests/test_site_autonomy.py
No network, no game calls. Exit code 0 means every check passed.
"""
import json, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import vm_lint
from station_model import PILOT, TICK_H

SRC = open(os.path.join(HERE, "..", "site_autonomy.py")).read()
ALLOWED = {"duty_cycle", "enabled", "priority", "recipe", "extract_target", "power_beam_target_node", "auto_repair",
           "repair_kw", "heater_kw", "cryocooler_kw", "coolant_loop", "drill_rpm", "bakeout_kw", "purge_valve_open",
           "eds_dust_sweep_kw", "gimbal_dither", "edac_scrub", "avionics_power_cycle", "evade_conjunction", "vent"}
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + ((" - " + detail) if detail else ""))


def load():
    def clamp(x, lo, hi):
        return max(lo, min(hi, x))
    safe = {"clamp": clamp, "min": min, "max": max, "abs": abs, "len": len, "int": int, "float": float, "bool": bool,
            "round": round, "range": range, "sum": sum}
    g = {"__builtins__": safe}
    exec(compile(SRC, "site_autonomy.py", "exec"), g)   # only the VM's builtins are visible
    return g["step_site"]


step_site = load()


def valid(cmd):
    if not isinstance(cmd, dict) or not set(cmd) <= ALLOWED:
        return "bad keys %r" % (cmd,)
    if not (0.0 <= cmd["duty_cycle"] <= 1.0):
        return "duty %r" % cmd["duty_cycle"]
    if not (0.0 <= cmd["heater_kw"] <= 150.0):
        return "heater %r" % cmd["heater_kw"]
    if cmd["cryocooler_kw"] != 0.0:
        return "cryocooler on"
    if cmd["coolant_loop"] not in ("dual", "loop_a", "loop_b", "stowed"):
        return "loop %r" % cmd["coolant_loop"]
    if cmd["evade_conjunction"] is not True or cmd["edac_scrub"] is not True or cmd["enabled"] is not True:
        return "evade/scrub/enabled not True"
    for v in cmd.values():
        if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
            return "nan/inf output"
    return ""


# 1. compiles under the VM's rules ------------------------------------------------------------
errs = vm_lint.lint_source(SRC, "step_site", strict=True)
check("lint: no errors or warnings under the VM grammar", errs == [], "; ".join(errs))
check("source size under 24,576 bytes", len(SRC.encode()) < 24576, "%d bytes" % len(SRC.encode()))

# 2. never raises, outputs always in range ----------------------------------------------------
KEYS = ["base_draw_kw", "bus_temp_k", "solar_flux", "health", "battery_cap_kwh", "battery_kwh", "loop_a_kpa", "loop_b_kpa",
        "repair_parts_needed_t", "inv_structural_parts", "cme_eta_ticks", "orbital_debris_t", "collision_risk_pct",
        "edac_seu_count", "sel_latched", "flare_active", "in_conjunction"]
rng = random.Random(7)
bad = ""
for i in range(20000):
    telem = {}
    for k in KEYS:
        r = rng.random()
        if r < 0.15:
            continue
        if r < 0.25:
            telem[k] = None
        elif r < 0.30:
            telem[k] = float("nan")
        elif k in ("sel_latched", "flare_active", "in_conjunction"):
            telem[k] = rng.random() < 0.3
        else:
            telem[k] = rng.choice([0.0, -5.0, 1.0, 50.0, 240.0, 1e6]) if rng.random() < 0.3 else rng.uniform(0.0, 450.0)
    mem = {} if rng.random() < 0.5 else {"n": 5, "tmax": 300.0, "tmin": 280.0}
    try:
        bad = valid(step_site(telem, mem))
    except Exception as ex:  # a raise in the VM latches the last commands at full power
        bad = "raised %r on %r" % (ex, telem)
    if bad:
        break
check("fuzz: 20,000 random, missing, None and NaN telemetry sets never raise and stay in range", not bad, bad)
check("empty telemetry gives a safe full command", valid(step_site({}, {})) == "")

# 3. lines executed per step (the VM allows 2,400 ops per tick) ---------------------------------
count = [0]


def tracer(frame, event, arg):
    if event == "line":
        count[0] += 1
    return tracer


sys.settrace(tracer)
step_site({"bus_temp_k": 240.0, "sel_latched": False, "flare_active": True, "loop_a_kpa": 30.0, "health": 0.5,
           "repair_parts_needed_t": 1.0, "inv_structural_parts": 1.0, "battery_cap_kwh": 170.0, "battery_kwh": 100.0}, {})
sys.settrace(None)
check("worst path runs under 150 source lines (budget 2,400 ops)", count[0] < 150, "%d lines" % count[0])

# 4. replay of real test-stand traces -----------------------------------------------------------
def replay(name):
    d = json.load(open(os.path.join(HERE, "fixtures", name + ".json")))
    mem, out = {}, []
    for row in d["trace"]:
        telem = dict(row)
        telem["battery_cap_kwh"] = 850.0
        cmd = step_site(telem, mem)
        out.append((row, cmd))
    return out

for name in ("kessler_debris_no_evade", "kessler_debris_evade", "cme_storm", "high_heat_leak"):
    out = replay(name)
    check("replay %s: valid command on all %d ticks" % (name, len(out)), all(valid(c) == "" for _, c in out))
out = replay("kessler_debris_no_evade")
strikes = [r["tick"] for r, _ in out if "debris_strike" in r["note"]]
check("kessler trace: evade commanded on every tick the old program was struck (%d strikes)" % len(strikes),
      all(c["evade_conjunction"] for _, c in out))
out = replay("high_heat_leak")
hot = [(r["bus_temp_k"], c["duty_cycle"]) for r, c in out if r["bus_temp_k"] > 344.0]
check("high-heat trace: duty 0 on all %d ticks above 344 K" % len(hot), all(d == 0.0 for _, d in hot))
leak = [(r["loop_a_kpa"], c["coolant_loop"], c["duty_cycle"]) for r, c in out if r["loop_a_kpa"] < r["loop_b_kpa"] - 25.0]
check("high-heat trace: leaking loop A isolated and duty held to 0.55 or less on all %d leak ticks" % len(leak),
      all(l == "loop_b" and d <= 0.55 for _, l, d in leak))

# 5. closed loop on the pilot station model ------------------------------------------------------
def run(ticks, flux_fn, sink_fn, events=None, t0=290.0, batt0=None):
    s = PILOT
    t, mem = t0, {}
    batt = s.storage_kwh if batt0 is None else batt0
    log = []
    loops = {"a": 240.0, "b": 240.0}
    for k in range(ticks):
        ev = events(k) if events else {}
        if "loop_a_kpa" in ev:
            loops["a"] = ev["loop_a_kpa"]
        flux, sink = flux_fn(k), sink_fn(k)
        telem = {"tick": k, "bus_temp_k": t, "solar_flux": flux, "battery_kwh": batt, "battery_cap_kwh": s.storage_kwh,
                 "health": 1.0, "base_draw_kw": s.base_draw_kw, "loop_a_kpa": loops["a"], "loop_b_kpa": loops["b"], "orbital_debris_t": 0.01}
        telem.update({k2: v for k2, v in ev.items() if k2 != "loop_a_kpa"})
        cmd = step_site(telem, mem)
        assert valid(cmd) == "", valid(cmd)
        duty, heater, loop = cmd["duty_cycle"], cmd["heater_kw"], cmd["coolant_loop"]
        gen = s.bus_gen_kw * flux
        draw = s.base_draw_kw + duty * s.duty_draw_kw + heater
        net_kwh = (gen - draw) * TICK_H
        ratio = 1.0
        if net_kwh < 0 and batt + net_kwh < 0:
            ratio = max(0.0, (gen * TICK_H + batt) / (draw * TICK_H))
        batt = min(s.storage_kwh, max(0.0, batt + net_kwh))
        for _ in range(8):      # 8 thermal substeps per tick, each solved to its end state
            for _ in range(200):
                q = s.heat_in(duty * ratio, heater * ratio) - s.heat_out(t, sink, sink - 2.0, loop)
                t += q * (TICK_H / 8 / 200) / 3.0      # 3 kWh/K bus heat capacity (assumed)
        log.append({"t": t, "duty": duty, "batt": batt, "ratio": ratio, "heater": heater, "loop": loop})
    return log

lit = run(200, lambda k: 0.66, lambda k: 265.0)
check("pilot, sunlit LEO, 200 ticks: bus stays 230-330 K at duty 1.0",
      all(230 <= r["t"] <= 330 for r in lit) and all(r["duty"] == 1.0 for r in lit[5:]),
      "range %.0f-%.0f K" % (min(r["t"] for r in lit), max(r["t"] for r in lit)))
check("pilot, sunlit LEO: no brownout, battery stays full", all(r["ratio"] == 1.0 for r in lit) and lit[-1]["batt"] == PILOT.storage_kwh)

dark = run(60, lambda k: 0.0 if 20 <= k < 26 else 0.66, lambda k: 195.0 if 20 <= k < 26 else 265.0)
check("pilot, 6 fully dark ticks (worse than LEO ever gets): bus never below 230 K, never above 330 K",
      all(230 <= r["t"] <= 330 for r in dark), "min %.0f K" % min(r["t"] for r in dark))
check("pilot, dark ticks: duty 0 while dark, back to 1.0 within 3 ticks of sunrise",
      all(r["duty"] == 0.0 for r in dark[20:26]) and dark[29]["duty"] == 1.0)
check("pilot, dark ticks: no brownout in the first 2 fully dark ticks", all(r["ratio"] == 1.0 for r in dark[20:22]),
      "battery after 2 dark ticks %.0f kWh" % dark[21]["batt"])
check("pilot, dark ticks: bus stays above the 218 K freeze line through all 6", min(r["t"] for r in dark) > 218.0)

hot = run(120, lambda k: 0.99, lambda k: 300.0)
check("pilot, hot case (sink 300 K, 35 K hotter than published LEO): never above 345 K, still beaming",
      max(r["t"] for r in hot) < 345 and hot[-1]["duty"] > 0.3,
      "peak %.0f K, settled duty %.2f" % (max(r["t"] for r in hot), hot[-1]["duty"]))

leak = run(120, lambda k: 0.66, lambda k: 265.0, events=lambda k: {"loop_a_kpa": 40.0} if k >= 30 else {})
check("pilot, coolant loop A fails at tick 30: loop isolated, bus stays under 330 K",
      all(r["loop"] == "loop_b" for r in leak[31:]) and max(r["t"] for r in leak) < 330,
      "peak %.0f K, duty %.2f" % (max(r["t"] for r in leak), leak[-1]["duty"]))

storm = run(40, lambda k: 0.66, lambda k: 265.0,
            events=lambda k: {"cme_eta_ticks": 12 - k} if k <= 12 else ({"flare_active": True, "edac_seu_count": 5} if k < 20 else {}))
check("pilot, storm: duty 0.10 from 2 ticks before arrival until it ends, then back to 1.0",
      storm[9]["duty"] == 1.0 and all(r["duty"] == 0.10 for r in storm[10:20]) and storm[25]["duty"] == 1.0)

sel = step_site({"sel_latched": True, "bus_temp_k": 290.0}, {})
check("latch-up: power cycle commanded with duty 0", sel.get("avionics_power_cycle") is True and sel["duty_cycle"] == 0.0)
rep = step_site({"health": 0.8, "repair_parts_needed_t": 0.4, "inv_structural_parts": 2.0}, {})
norep = step_site({"health": 0.8, "repair_parts_needed_t": 0.4, "inv_structural_parts": 0.0}, {})
check("auto-repair only when parts are at the node", rep.get("auto_repair") is True and "auto_repair" not in norep)
stage = step_site({"bus_temp_k": 278.0, "fuel_lox_t": 2.0, "fuel_lh2_t": 0.3, "lh2_ullage_kpa": 315.0, "battery_kwh": 60.0,
                   "battery_cap_kwh": 60.0, "edac_seu_count": 8}, {})
check("spent stage: evades, scrubs, cryocooler stays 0", stage["evade_conjunction"] and stage["edac_scrub"] and stage["cryocooler_kw"] == 0.0)

failed = [r for r in results if not r[1]]
print("\n%d checks, %d failed" % (len(results), len(failed)))
sys.exit(1 if failed else 0)
