"""Refreshes the time, tick, debris figure and watch file on 1/board.md while the orchestrator
is waiting. Reads only the public /v1/health endpoint and local files."""
import datetime, json, os, re, subprocess, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
subprocess.run(["python3", os.path.join(HERE, "watch.py")], stdout=subprocess.DEVNULL)
tick = json.load(urllib.request.urlopen("https://space-race.durableintel.com/v1/health", timeout=15))["tick"]
now = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
last = [l for l in open(os.path.join(HERE, "..", "data", "debris.csv")) if ",leo_return," in l][-1].split(",")
p = os.path.join(HERE, "..", "board.md")
s = open(p).read()
s = re.sub(r"\*\*Updated:\*\*.*", "**Updated:** %s · **Game tick:** %s" % (now, tick), s)
s = re.sub(r"\| Debris at `leo_return`.*\n", "| Debris at `leo_return` (tick, tonnes) | %s, %s (safe below 0.05 t) | latest sample |\n" % (last[0], last[2]), s)
open(p, "w").write(s)
