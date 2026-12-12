"""Free-read sampler: logs debris tonnes and collision risk for each Earth orbit node
from the public catalog (GET /v1/catalog, no token, $0). Appends to 1/data/debris.csv.
Usage: python3 1/tools/debris_sampler.py [interval_s] [max_hours]
"""
import csv, gzip, json, os, sys, time, urllib.request

URL = "https://space-race.durableintel.com/v1/catalog"
NODES = ["leo_return", "leo_equatorial", "leo_freeflyer", "sso_polar", "meo_ring", "geo_ring",
         "lunar_gateway", "eml2_halo", "eml4_shipyard", "sel1_sentinel", "llo_depot"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "debris.csv")
IMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "impacts.jsonl")


def fetch():
    req = urllib.request.Request(URL, headers={"Accept-Encoding": "gzip", "User-Agent": "debris-sampler"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
    return json.loads(raw)


def main():
    interval = float(sys.argv[1]) if len(sys.argv) > 1 else 25.0
    max_h = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0
    end = time.time() + max_h * 3600
    new = not os.path.exists(OUT)
    seen = set()
    last_tick = -1
    while time.time() < end:
        try:
            c = fetch()
            tick = c.get("tick")
            if tick != last_tick:
                last_tick = tick
                by = {n["id"]: n for n in c["nodes"]}
                with open(OUT, "a", newline="") as f:
                    w = csv.writer(f)
                    if new:
                        w.writerow(["tick", "node", "orbital_debris_t", "collision_risk_pct", "solar_flux"])
                        new = False
                    for nid in NODES:
                        n = by.get(nid)
                        if n:
                            w.writerow([tick, nid, round(n.get("orbital_debris_t", 0.0), 5),
                                        round(n.get("collision_risk_pct", 0.0), 3), round(n.get("solar_flux", 0.0), 4)])
                with open(IMP, "a") as f:
                    for i in c.get("recent_impacts", []):
                        if i["id"] not in seen:
                            seen.add(i["id"])
                            f.write(json.dumps({k: i[k] for k in ("id", "tick", "node_id", "kind", "debris_added_t", "energy_gj", "rel_vel_kms")}) + "\n")
        except Exception as e:  # network hiccup: keep going
            sys.stderr.write("sample failed: %r\n" % (e,))
        time.sleep(interval)


if __name__ == "__main__":
    main()
