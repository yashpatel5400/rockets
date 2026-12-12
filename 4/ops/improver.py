"""Ops improver: the continuous analyse -> cut -> experiment loop (user, 2026-12-12).

Every cycle (~60 ticks) it:
  1. ANALYSES every money line from our own free snapshots (score counters): revenue per tick of
     orbital compute, beamed power, pad/dish utility fees; DSN cost; revenue per station; NEV trend.
  2. CUTS: flags any line whose cost exceeds its revenue, or whose revenue per station fell > 30%
     two windows running, and posts the cut as a REQUEST for Claude (it never cuts on its own).
  3. EXPERIMENTS: keeps 3 experiments open at all times. Each is a REQUEST 4-X<n> with an exact
     apply batch, an exact rollback batch, a metric, a duration and a win rule, written to
     4/experiments/4-X<n>.json. It sends the apply batch only after "APPROVED 4-X<n>" (gate.py
     enforces: exact batch, max 2 sends). At the end it measures: win -> keep and report ADOPT;
     loss or harm (health drop, fault) -> send the rollback batch. Proposals expire after 400 ticks.
Results go to 4/improve.md and 4/experiments.md; Claude gets a line in 0/requests.md for each
new proposal and each verdict. Stop: touch 4/run/improver.stop (halt.sh does it).
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
import gate  # noqa: E402
from common import FOLDER, RUN, append, db, git_push, halt_reason, utc  # noqa: E402

STATE = RUN / "improver.json"
STOP = RUN / "improver.stop"
REPORT = FOLDER / "improve.md"
EXPLOG = FOLDER / "experiments.md"
REQS = FOLDER / "requests.md"
CLAUDE = FOLDER.parent / "0" / "requests.md"
gate.EXP_DIR.mkdir(exist_ok=True)

WINDOW = 80          # ticks per analysis window
OPEN_MAX = 3
EXPIRE = 400         # ticks a proposal may wait for approval


def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {"next": 1, "exps": {}, "cuts": {}, "slump": {}}


def save(s):
    STATE.write_text(json.dumps(s, indent=1))


def snaps(con, t0, t1):
    out = []
    for t, raw in con.execute("SELECT tick, raw FROM snapshots WHERE tick BETWEEN ? AND ? ORDER BY tick", (t0, t1)):
        try:
            out.append((t, json.loads(raw)))
        except ValueError:
            pass
    return out


def latest(con):
    r = con.execute("SELECT tick, raw FROM snapshots ORDER BY tick DESC LIMIT 1").fetchone()
    return (r[0], json.loads(r[1])) if r else (None, None)


def stations(d):
    return {k: a for k, a in d["assemblies"].items()
            if a.get("node_id") and not a["node_id"].startswith("earth") and not a.get("in_transit")}


LINES = {"compute": "orbital_compute_revenue_usd", "power": "beamed_power_revenue_usd",
         "utility": "utility_revenue", "dsn_cost": "dsn_downlink_cost"}


def rates(con, t0, t1):
    """Per-tick rate of each counter between ticks t0..t1, plus mean station count and NEV slope."""
    s = snaps(con, t0, t1)
    if len(s) < 2 or s[-1][0] - s[0][0] < 16:
        return None
    (ta, a), (tb, b) = s[0], s[-1]
    dt = tb - ta
    r = {k: (b["score"].get(f, 0) - a["score"].get(f, 0)) / dt for k, f in LINES.items()}
    r["nev"] = (b["score"]["net_economic_value"] - a["score"]["net_economic_value"]) / dt
    r["stations"] = sum(len(stations(d)) for _, d in s) / len(s)
    r["revenue"] = r["compute"] + r["power"] + r["utility"]
    r["per_station"] = (r["compute"] + r["power"]) / r["stations"] if r["stations"] else 0
    r["span"] = (ta, tb)
    return r


# ---------------------------------------------------------------- experiment library
def exp_duty(d, taken):
    """Raise duty cycle on ONE healthy pod (others are the control). Pods run at 0.55; power and
    thermal ratios are 1.0 (headroom); the pilot runs 1.0 without trouble."""
    for aid, a in sorted(stations(d).items()):
        p = a["policy"]
        if (f"asm:{aid}" in taken or not p.get("enabled") or p.get("duty_cycle", 1) >= 0.95
                or a["health"] < 0.97 or a.get("active_fault") or a.get("last_thermal_ratio", 1) < 1
                or a.get("last_power_ratio", 1) < 1):
            continue
        new = round(min(1.0, p["duty_cycle"] + 0.25), 2)
        return {"target": f"asm:{aid}", "title": f"duty cycle {p['duty_cycle']} -> {new} on {a['label']} ({aid})",
                "why": "pods run at 55% duty with power and thermal ratios at 1.0, so they may earn more running longer",
                "apply": [{"kind": "set_policy", "assembly_id": aid, "duty_cycle": new}],
                "rollback": [{"kind": "set_policy", "assembly_id": aid, "duty_cycle": p["duty_cycle"]}],
                "metric": "per_station", "duration": 60, "win": 0.03, "watch": aid}
    return None


def exp_pad_fee(d, taken):
    """Price test on our public pad and dish (utility revenue has been flat at $2,100)."""
    if "pad" in taken:
        return None
    pad = d["earth_pads"].get("earth_tanegashima")
    if not pad or not pad.get("public_access"):
        return None
    lf, df = pad.get("launch_fee_usd") or 2500, pad.get("dish_peering_fee_usd") or 25
    # flat revenue at the current price: try cheaper to win traffic (Bluehats charge $4,500 / $45)
    nlf, ndf = round(lf * 0.6), round(df * 0.6, 2)
    return {"target": "pad", "title": f"pad fee ${lf:,.0f} -> ${nlf:,.0f}, dish ${df} -> ${ndf}",
            "why": "pad/dish income is flat; a lower price may pull rival launches and passes to Tanegashima",
            "apply": [{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": True,
                       "launch_fee_usd": nlf, "dish_peering_fee_usd": ndf}],
            "rollback": [{"kind": "set_earth_pad_tariff", "spaceport_id": "earth_tanegashima", "public_access": True,
                          "launch_fee_usd": lf, "dish_peering_fee_usd": df}],
            "metric": "utility", "duration": 200, "win": 0.0, "abs": True}


def exp_power_tariff(d, taken):
    """Open ONE pod's power beamer to other companies at a tariff (strategy 4: be the utility)."""
    if "tariff" in taken:
        return None
    bps = {b.get("blueprint_id", b.get("id")): b for b in (d.get("blueprints") or [])} \
        if isinstance(d.get("blueprints"), list) else (d.get("blueprints") or {})
    for aid, a in sorted(stations(d).items()):
        if f"asm:{aid}" in taken:
            continue
        bp = json.dumps(bps.get(a.get("blueprint_id"), {}))
        if "power_beamer" not in bp or a["utility_tariff"].get("public_access"):
            continue
        return {"target": "tariff", "title": f"public power tariff on {a['label']} ({aid}) at $0.30/kWh",
                "why": "rivals moving to the clean orbit need power; a public tariff lets them buy ours automatically",
                "apply": [{"kind": "set_utility_tariff", "assembly_id": aid,
                           "tariff": {**a["utility_tariff"], "public_access": True, "power_price_per_kwh": 0.30}}],
                "rollback": [{"kind": "set_utility_tariff", "assembly_id": aid, "tariff": a["utility_tariff"]}],
                "metric": "utility", "duration": 200, "win": 0.0, "abs": True, "watch": aid}
    return None


LIBRARY = [exp_duty, exp_power_tariff, exp_pad_fee, exp_duty]


# ---------------------------------------------------------------- lifecycle
def propose(st, d, tick):
    open_ = [e for e in st["exps"].values() if e["status"] in ("proposed", "running")]
    taken = {e["target"] for e in open_}
    new = []
    for f in LIBRARY:
        if len(open_) + len(new) >= OPEN_MAX:
            break
        spec = f(d, taken)
        if not spec:
            continue
        eid = f"4-X{st['next']}"
        st["next"] += 1
        spec.update({"id": eid, "status": "proposed", "proposed_tick": tick})
        (gate.EXP_DIR / f"{eid}.json").write_text(json.dumps({"apply": spec["apply"], "rollback": spec["rollback"]}, indent=1))
        st["exps"][eid] = spec
        taken.add(spec["target"])
        new.append(spec)
        append(REQS, f"\n## REQUEST {eid} (experiment, Ops improver, tick {tick})\n"
                     f"- Test: {spec['title']}. Why: {spec['why']}.\n"
                     f"- Apply batch: `{json.dumps(spec['apply'])}`\n"
                     f"- Rollback batch: `{json.dumps(spec['rollback'])}`\n"
                     f"- Measure: {spec['metric']} per tick over {spec['duration']} ticks against the {WINDOW} ticks before. "
                     f"Win: {'any gain' if spec.get('abs') else f'+{spec['win']:.0%}'}. Loss, any fault, or health -1 point: rollback is sent at once.\n"
                     f"- Ops sends only these two exact batches (gate-enforced, max 2 sends). Cost: $0 direct.\n")
    if new:
        append(CLAUDE, f"\n### {utc()} from Ops (4): {len(new)} new experiment REQUEST(s)\n" +
               "".join(f"- {e['id']}: {e['title']}. Approve with `APPROVED {e['id']}`; auto-rollback on loss.\n" for e in new))
    return new


def watch_harm(e, d):
    a = d["assemblies"].get(e.get("watch", ""), None)
    if e.get("watch") and a is None:
        return "assembly gone (packed or moved): experiment void"
    if a and (a.get("active_fault") or a["health"] < e.get("health0", 1) - 0.01):
        return f"harm: health {a['health']:.3f} (start {e.get('health0', 1):.3f}) fault={a.get('active_fault')}"
    return None


def step(st, con):
    tick, d = latest(con)
    if d is None:
        return []
    events = []
    for e in st["exps"].values():
        if e["status"] == "proposed":
            if tick - e["proposed_tick"] > EXPIRE:
                e["status"] = "expired"
                events.append(f"{e['id']} expired without approval")
                continue
            if gate.fast_approval(e["id"]) != "approved" or halt_reason():
                continue
            base = rates(con, tick - WINDOW, tick)
            if not base:
                continue
            ok, datas, _ = gate.send(e["id"], e["apply"], f"experiment apply: {e['title']}", fast=False)
            if not ok:
                e["status"] = "failed"
                events.append(f"{e['id']} apply NOT ok: {[x.get('summary') for x in datas]}")
                continue
            e.update({"status": "running", "start_tick": tick, "baseline": base[e["metric"]],
                      "health0": d["assemblies"].get(e.get("watch", ""), {}).get("health", 1)})
            events.append(f"{e['id']} STARTED at tick {tick}: {e['title']} (baseline {e['metric']} {base[e['metric']]:.2f}/tick)")
        elif e["status"] == "running":
            harm = watch_harm(e, d)
            done = tick - e["start_tick"] >= e["duration"]
            if not (harm or done):
                continue
            r = rates(con, e["start_tick"] + 4, tick)
            val = r[e["metric"]] if r else None
            e["result"] = val
            if harm and "void" in harm:
                e["status"], verdict = "void", harm
            else:
                won = (not harm and val is not None and
                       (val > e["baseline"] if e.get("abs") else val >= e["baseline"] * (1 + e["win"])))
                if won:
                    e["status"], verdict = "adopted", f"WIN: {e['metric']} {e['baseline']:.2f} -> {val:.2f}/tick; change kept"
                else:
                    ok, datas, _ = gate.send(e["id"], e["rollback"], f"experiment rollback: {e['title']}", fast=False)
                    e["status"] = "rolled_back" if ok else "rollback_failed"
                    verdict = (f"{harm or 'LOSS'}: {e['metric']} {e['baseline']:.2f} -> "
                               f"{(val if val is not None else float('nan')):.2f}/tick; rollback {'ok' if ok else 'NOT OK'}")
            e["verdict"] = verdict
            events.append(f"{e['id']} {e['status'].upper()}: {e['title']}. {verdict}")
    return events


def analyse(st, con):
    tick, d = latest(con)
    if d is None:
        return None, []
    now, prev = rates(con, tick - WINDOW, tick), rates(con, tick - 2 * WINDOW, tick - WINDOW)
    cuts = []
    if now:
        if now["dsn_cost"] > now["revenue"] > 0:
            cuts.append("DSN downlink cost exceeds revenue: review ground-station pass settings")
        if prev and prev["per_station"] > 0 and now["per_station"] < 0.7 * prev["per_station"]:
            st["slump"]["per_station"] = st["slump"].get("per_station", 0) + 1
        else:
            st["slump"]["per_station"] = 0
        if st["slump"].get("per_station", 0) >= 2:
            cuts.append(f"revenue per station fell >30% two windows running ({prev['per_station']:.0f} -> "
                        f"{now['per_station']:.0f}/tick): stop adding stations of this kind; shift to another product")
        for k in ("compute", "power"):
            if prev and prev[k] > 0 and now[k] < 0.5 * prev[k]:
                cuts.append(f"{k} revenue halved in one window ({prev[k]:.0f} -> {now[k]:.0f}/tick): market saturating")
    return (tick, d, now, prev), cuts


def pending(st, tick):
    """User (tick ~4300): notice our REQUESTs that Claude has not decided, and remind on a cycle."""
    import re
    ids = re.findall(r"^## (?:REQUEST|RISK) (4-[A-Za-z0-9]+)", REQS.read_text(), re.M)
    out = []
    for rid in dict.fromkeys(ids):
        stt = gate.fast_approval(rid)
        if stt.startswith("no "):
            seen = st.setdefault("req_seen", {}).setdefault(rid, tick)
            if st["exps"].get(rid, {}).get("status") in ("expired", "void"):
                continue
            out.append((rid, tick - seen))
    due = [r for r, age in out if age >= 100 and tick - st.setdefault("reminded", {}).get(r, -10**9) >= 300]
    if due:
        for r in due:
            st["reminded"][r] = tick
        append(CLAUDE, f"\n### {utc()} from Ops (4): reminder, undecided REQUESTs\n" +
               "".join(f"- {r}: waiting {dict(out)[r]} ticks. Please write APPROVED / DENIED {r} in 4/from-claude.md.\n" for r in due))
    return out, due


def fmt(x):
    return "n/a" if x is None else f"${x:,.0f}"


def report(a, cuts, st, events):
    tick, d, now, prev = a
    sc = d["score"]
    L = [f"# 4 / Improver: what works, what to cut, what we are testing (auto, tick {tick}, {utc()})",
         "", "Loop: analyse every ~60 ticks -> propose cuts -> keep 3 experiments open -> roll back losers, keep winners. "
         "Every change still needs `APPROVED 4-X<n>` from Claude; the gate allows only the exact apply or rollback batch.",
         "", f"NEV **{fmt(sc['net_economic_value'])}** · cash {fmt(sc['cash'])} · stations {len(stations(d))}", "",
         f"## Money lines, per tick (last {WINDOW} ticks vs the {WINDOW} before)", "",
         "| Line | Now | Before | Verdict |", "|---|---|---|---|"]
    for k, name in [("compute", "Orbital compute"), ("power", "Beamed power"), ("utility", "Pad + dish fees"),
                    ("dsn_cost", "DSN downlink (cost)"), ("per_station", "Revenue per station"), ("nev", "NEV change")]:
        n, p = (now or {}).get(k), (prev or {}).get(k)
        v = "-"
        if n is not None and p not in (None, 0):
            ch = (n - p) / abs(p)
            v = "growing" if ch > 0.05 else ("shrinking" if ch < -0.05 else "flat")
            if k == "dsn_cost":
                v = "cost " + v
        L.append(f"| {name} | {fmt(n)} | {fmt(p)} | {v} |")
    L += ["", "## Cut list (proposed to Claude, never cut automatically)", ""]
    L += [f"- {c}" for c in cuts] or ["- Nothing to cut this cycle: every line earns more than it costs."]
    L += ["", "## Experiments", "", "| Id | Test | Status | Result |", "|---|---|---|---|"]
    for e in sorted(st["exps"].values(), key=lambda e: int(e["id"][3:]), reverse=True)[:12]:
        L.append(f"| {e['id']} | {e['title']} | {e['status']} | {e.get('verdict', '-')} |")
    wins = [e for e in st["exps"].values() if e["status"] == "adopted"]
    L += ["", "## Our REQUESTs Claude has not decided (reminded every 300 ticks once 100 ticks old)", ""]
    L += [f"- {r}: waiting {age} ticks" for r, age in st.get("_pending", [])] or ["- None: every REQUEST has a decision."]
    L += ["", "## Learned so far", ""]
    L += [f"- {e['title']}: {e['verdict']}" for e in wins] or ["- No experiment finished yet."]
    REPORT.write_text("\n".join(L) + "\n")
    for ev in events:
        append(EXPLOG, f"- {utc()} tick {tick}: {ev}\n")


def main():
    (RUN / "improver.pid").write_text(str(os.getpid()))
    STOP.unlink(missing_ok=True)
    st = load()
    last_push = 0
    while not STOP.exists():
        try:
            con = db()
            events = [] if halt_reason() else step(st, con)
            a, cuts = analyse(st, con)
            if a:
                new = [] if halt_reason() else propose(st, a[1], a[0])
                events += [f"{e['id']} PROPOSED: {e['title']}" for e in new]
                newcuts = [c for c in cuts if c not in st["cuts"]]
                for c in newcuts:
                    st["cuts"][c] = a[0]
                if newcuts:
                    append(CLAUDE, f"\n### {utc()} from Ops (4) improver: cut proposal(s)\n" + "".join(f"- {c}\n" for c in newcuts))
                pend, due = pending(st, a[0])
                st["_pending"] = pend
                if due:
                    events.append(f"reminded Claude of {due}")
                save(st)
                report(a, cuts, st, events)
                if events or newcuts or time.time() - last_push > 600:
                    print(utc(), "push", git_push([REPORT, EXPLOG, REQS, CLAUDE, gate.EXP_DIR],
                                                  f"4: improver tick {a[0]}: {len(events)} event(s)"), events, flush=True)
                    last_push = time.time()
        except Exception as ex:  # keep the loop alive; log and continue
            print(utc(), "error", repr(ex)[:300], flush=True)
        for _ in range(30):      # ~60 s between cycles
            if STOP.exists():
                break
            time.sleep(2)
    (RUN / "improver.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
