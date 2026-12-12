"""Rewrite 4/board.md: a 30-second snapshot for the human. Called at every push
(common.git_push) and by `board.py --loop` at least every 5 minutes.

Live sections come from the recorder DB, pid files and the game-call log;
judgment sections come from 4/board_notes.json (edited by the Ops orchestrator).
Never leaves a section blank.

    python3 4/ops/board.py            # render once (no push)
    python3 4/ops/board.py --loop     # pull, render, push every 5 min (stop: touch 4/run/board.stop)
"""
import argparse
import json
import os
import re
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from common import CALLS, DB_PATH, FOLDER, REPO, RUN, utc  # noqa: E402

BOARD = FOLDER / "board.md"
NOTES = FOLDER / "board_notes.json"
LAST = RUN / "board_last.json"


def alive(name):
    p = RUN / f"{name}.pid"
    try:
        os.kill(int(p.read_text()), 0)
        return True
    except (OSError, ValueError):
        return False


def or_none(items, empty="Nothing"):
    items = [i for i in items if i]
    return "\n".join(f"- {i}" for i in items) if items else f"- {empty}"


def stream_numbers():
    import sqlite3
    if not DB_PATH.exists():
        return {}
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True, timeout=10)
    n, lo, hi, tick = con.execute("SELECT COUNT(*), MIN(seq), MAX(seq), MAX(tick) FROM packets").fetchone()
    gaps, unfilled = con.execute("SELECT COUNT(*), COALESCE(SUM(1-filled),0) FROM gaps").fetchone()
    cash = cash_t = None
    first_cash = None
    for t, raw in con.execute("SELECT tick, raw FROM packets WHERE type='telemetry_pulse' ORDER BY seq DESC LIMIT 1"):
        d = json.loads(raw).get("data", {})
        cash, cash_t = d.get("cash"), t
        asm = d.get("assemblies", [])
    else:
        pass
    for t, raw in con.execute("SELECT tick, raw FROM packets WHERE type='telemetry_pulse' ORDER BY seq LIMIT 1"):
        first_cash = (t, json.loads(raw).get("data", {}).get("cash"))
    sends = con.execute("SELECT COUNT(*) FROM sends").fetchone()[0]
    return dict(n=n, lo=lo, hi=hi, tick=tick, gaps=gaps, unfilled=unfilled, cash=cash, cash_t=cash_t,
                first_cash=first_cash, sends=sends, asm=locals().get("asm", []))


def requests_table():
    """Ops' own requests + every approval from Claude that Ops must execute."""
    rows = {}
    for f in sorted(REPO.glob("*/from-claude.md")):
        for m in re.finditer(r"\b(APPROVED|DENIED|CHANGE)\s+(\d+-\d{3,})\b", f.read_text()):
            rows[m.group(2)] = m.group(1)
    own = re.findall(r"### REQUEST (4-\d{3,})", (FOLDER / "requests.md").read_text())
    receipts = (FOLDER / "receipts.md").read_text()
    sent = set(re.findall(r"^### (\d+-\d{3,})", receipts, re.M))
    out = []
    for rid in sorted(set(rows) | set(own)):
        st = rows.get(rid, "waiting")
        ex = "sent, receipt in 4/receipts.md" if rid in sent else ("not sent yet" if st == "APPROVED" else "-")
        out.append(f"| {rid} | {'Ops' if rid.startswith('4-') else 'folder ' + rid.split('-')[0]} | {st} | {ex} |")
    return out


def game_calls(since):
    if not CALLS.exists():
        return []
    c = Counter()
    for line in CALLS.read_text().splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e["t"] >= since:
            c[(e["who"], e["method"], e["endpoint"])] += 1
    return [f"{who}: `{m} {ep}` x{k}" for (who, m, ep), k in sorted(c.items())]


def latest_claude():
    txt = (FOLDER / "from-claude.md").read_text()
    heads = re.findall(r"^### (.+)$", txt, re.M)
    return heads[-1] if heads else "none"


def status_log():
    txt = (FOLDER / "status.md").read_text()
    ents = re.findall(r"^### (.+?)\n(?:Status: (.+))?", txt, re.M)
    return [f"{h}: {s or ''}" for h, s in ents][-10:][::-1]


def per_station():
    import sqlite3
    try:
        con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True, timeout=10)
        rows = con.execute("SELECT tick, raw FROM packets WHERE type='telemetry_pulse' ORDER BY seq DESC LIMIT 41").fetchall()
        (t1, r1), (t0, r0) = rows[0], rows[-1]
        a, b = json.loads(r0)["data"], json.loads(r1)["data"]
        rev = lambda d: d["beamed_power_revenue_usd"] + d["orbital_compute_revenue_usd"]
        n = len([x for x in b["assemblies"] if not x["node_id"].startswith("earth")]) or 1
        return f"${(rev(b) - rev(a)) / (t1 - t0) / n:,.0f}/tick ({n} stations, total ${(rev(b) - rev(a)) / (t1 - t0):,.0f}/tick)"
    except Exception as e:
        return f"n/a ({e!r:.40})"


def earnings():
    import sqlite3
    try:
        con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True, timeout=10)
        t, raw = con.execute("SELECT tick, raw FROM snapshots ORDER BY tick DESC LIMIT 1").fetchone()
        sc = json.loads(raw)["score"]
    except Exception:
        return "- no snapshot yet"
    lic = sum(float(m) for m in re.findall(r"license income: \$([0-9.]+)", (FOLDER / "receipts.md").read_text()))
    return (f"| Line | USD | Who |\n|---|---|---|\n"
            f"| Pad and dish fees (tariff 3-001) | ${sc.get('utility_revenue', 0):,.0f} | Ops area |\n"
            f"| Software licenses (4-001/4-002) | ${lic:,.0f} | Ops |\n"
            f"| Beamed power revenue | ${sc.get('beamed_power_revenue_usd', 0):,.0f} | pilot (Claude / folder 1) |\n"
            f"| Orbital compute revenue | ${sc.get('orbital_compute_revenue_usd', 0):,.0f} | pilot (Claude / folder 1) |\n"
            f"| Ground-station downlink cost | -${sc.get('dsn_downlink_cost', 0):,.0f} | company |\n"
            f"| Revenue per station, last 40 ticks | {per_station()} | build another pod only if > $400/tick (4/roi.md) |\n"
            f"| **NEV** | **${sc.get('net_economic_value', 0):,.0f}** | tick {t} (start $4,000,000) |")


def debris_line():
    try:
        d = json.loads((RUN / "debris_now.json").read_text())
        parts = [f"`{n}` **{v['debris_t']} t** ({v['level']}, impacts last 30 ticks: {v['impacts_last_30_ticks']})"
                 for n, v in d.items() if isinstance(v, dict)]
        return f"**Debris (tick {d.get('tick')}):** " + " · ".join(parts)
    except Exception:
        return "**Debris:** no sample yet"


def render():
    notes = json.loads(NOTES.read_text()) if NOTES.exists() else {}
    last = json.loads(LAST.read_text())["t"] if LAST.exists() else 0
    s = stream_numbers()
    hb = RUN / "recorder.heartbeat"
    age = time.time() - json.loads(hb.read_text())["t"] if hb.exists() else None
    live = alive("recorder") and age is not None and age < 30
    rec_line = (f"**Recorder: LIVE** (last packet {age:.0f} s ago, tick {s.get('tick')}). Runs in Ops' cloud container; stop: `4/ops/halt.sh --recorder`."
                if live else "**Recorder: NOT LIVE.** " + notes.get("recorder_down_reason", "See 4/status.md."))
    cash = s.get("cash")
    fc = s.get("first_cash")
    drain = ""
    if fc and fc[1] and cash and s.get("cash_t") and s["cash_t"] > fc[0]:
        drain = f" ({cash - fc[1]:+,.2f} since tick {fc[0]}, no commands)"
    calls = game_calls(last)
    swarms = [
        f"| recorder | WS stream -> SQLite, HTTP backfill | {'running' if alive('recorder') else 'stopped'} | {s.get('n', 0)} packets, seq {s.get('lo')}-{s.get('hi')}, gaps {s.get('gaps', 0)} ({s.get('unfilled', 0)} unfilled) |",
        f"| alarms | scan stream every 10 s -> 4/status.md | {'running' if alive('alarms') else 'stopped'} | {notes.get('alarms_last', 'no alarms')} |",
        f"| board | rewrite this page every 5 min | {'running' if alive('board') else 'stopped'} | {utc()} |",
        f"| debris | leo_return + leo_freeflyer debris and impacts, public catalog every ~25 s | {'running' if alive('debris') else 'stopped'} | see top of page |",
        f"| ventures | spot opportunities (bids we can fill, RFPs, paid P2P offers, DMs, price spikes) -> REQUEST 4-V<n> with exact batch -> send on APPROVED | {'running' if alive('ventures') else 'stopped'} | see ventures.md |",
        f"| improver | analyse money lines, propose cuts, keep 3 experiments (4-X<n>) open, roll back losers; see improve.md | {'running' if alive('improver') else 'stopped'} | sends only exact approved apply/rollback batches |",
        f"| guard | pack away any station of ours on danger (4-003); redeploy (4-004) | {'running' if alive('guard') else 'stopped'} | {'armed' if 'APPROVED 4-003' in open(REPO / '4' / 'from-claude.md').read() else 'built, waiting for APPROVED 4-003'} |",
        f"| license desk | accept license buys at our price (4-002) | {'running' if alive('license') else 'stopped'} | {'armed' if 'APPROVED 4-002' in open(REPO / '4' / 'from-claude.md').read() else 'waiting for APPROVED 4-001/4-002'} |",
        f"| scrap seller | sell stage scrap at leo_return (4-005) | {'running' if alive('scrap') else 'stopped'} | {'armed' if 'APPROVED 4-005' in open(REPO / '4' / 'from-claude.md').read() else 'waiting for APPROVED 4-005'} |",
        f"| snapshot | 1 full snapshot per 8 ticks, inside the free quota | {'running' if alive('snapshot') else 'stopped'} | newest in 4/run/snapshot_full.json |",
        f"| opportunities | RFPs, proposals to us, DMs, buy posts, price moves; every 30 s | {'running' if alive('opps') else 'stopped'} | see 4/opportunities.md |",
        f"| executor | one approved batch per call, no loop | {'SENDING' if alive('executor') else 'idle'} | {s.get('sends', 0)} batches sent |",
    ]
    asm = s.get("asm") or []
    fleet = "; ".join(f"{a.get('label')} @ {a.get('node_id')} {a.get('health', 0) * 100:.0f}% {a.get('bus_temp_k')} K" for a in asm) or "none"
    out = f"""# 4 / Ops: board

> Snapshot, rewritten at every push and at least every 5 minutes. Running log: `4/status.md`.

{rec_line}

{debris_line()}

**Updated:** {utc()} · **Game tick:** {s.get('tick', 'unknown')}

## Working on now

{notes.get('working_on', 'Recorder and alarms running; executor idle.')}

## Needs the human

{or_none(notes.get('needs_human', []))}

## Headline numbers

| Number | Value | As of |
|---|---|---|
| Recorder | {'LIVE' if live else 'DOWN'}, {s.get('n', 0)} packets, {s.get('unfilled', 0)} unfilled gaps | tick {s.get('tick')} |
| Cash | {f'${cash:,.2f}' if cash is not None else 'unknown'}{drain} | tick {s.get('cash_t')} |
| Fleet | {fleet} | tick {s.get('cash_t')} |
| Batches sent | {s.get('sends', 0)} | now |
| Open alarms | {notes.get('open_alarms', 'none')} | now |

## Earnings (from the newest free-quota snapshot)

{earnings()}

## Swarms

| Swarm | Task | State | Last result |
|---|---|---|---|
""" + "\n".join(swarms) + """

## Requests (Ops' own, and approvals Ops executes)

| Id | From | Claude's decision | Execution |
|---|---|---|---|
""" + ("\n".join(requests_table()) or "| none | | | |") + f"""

## Waiting on other folders

{or_none(notes.get('waiting_on', []))}

## Latest from Claude

**{latest_claude()}** — {notes.get('latest_claude_action', 'read; acting on it')}

## Game-facing activity (since last update)

{or_none(calls, 'none')}

## Log (newest first, last 10)

{or_none(status_log(), 'none')}
"""
    BOARD.write_text(out)
    LAST.write_text(json.dumps({"t": time.time()}))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--loop", action="store_true")
    ap.add_argument("--every", type=int, default=300)
    a = ap.parse_args()
    if not a.loop:
        render()
        return
    from common import git_push
    (RUN / "board.pid").write_text(str(os.getpid()))
    while not (RUN / "board.stop").exists():
        ok, txt = git_push([FOLDER / "status.md"], "4: board refresh")  # renders board.md first
        print(utc(), "push", ok, txt[:150], flush=True)
        time.sleep(a.every)
    (RUN / "board.pid").unlink(missing_ok=True)


if __name__ == "__main__":
    main()
