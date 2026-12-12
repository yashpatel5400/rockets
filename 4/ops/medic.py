"""Medic (REQUEST 4-IMM3): backs up on-board auto_repair. For each of our deployed stations listed in
run/medic.json, sends repair_assembly (free when structural parts and a shipyard/fabricator are at the node)
whenever health < 0.97, at most once per 3 ticks per station. Needs "APPROVED 4-IMM3". Stop: run/medic.stop."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
import gate  # noqa: E402
from common import RUN, db, utc  # noqa: E402

CFG, STOP = RUN / "medic.json", RUN / "medic.stop"


def main():
    (RUN / "medic.pid").write_text(str(os.getpid()))
    con = db()
    last = {}
    while not STOP.exists():
        labels = set(json.loads(CFG.read_text()).get("labels", [])) if CFG.exists() else set()
        r = con.execute("SELECT tick, raw FROM packets WHERE type='telemetry_pulse' ORDER BY seq DESC LIMIT 1").fetchone()
        if r and labels:
            tick = r[0]
            for a in json.loads(r[1])["data"].get("assemblies", []):
                if a.get("label") in labels and a.get("health", 1) < 0.97 and tick - last.get(a["assembly_id"], -99) >= 3:
                    last[a["assembly_id"]] = tick
                    ok, d, _ = gate.send("4-IMM3", [{"kind": "repair_assembly", "assembly_id": a["assembly_id"]}],
                                         f"medic: {a['label']} health {a['health']:.3f}", fast=True)
                    print(utc(), a["label"], a["health"], ok, [x.get("summary") for x in d], flush=True)
        time.sleep(1)
    (RUN / "medic.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
