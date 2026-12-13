"""Test-stand runs of our site programs under debris scenarios ($750 per run, POST /v1/company/test-stand/autonomy).
Needs a literal "APPROVED 4-IMM-TS" in a from-claude.md. Max 6 runs. Each run is posted ONCE: never retried
after an unclear network error (hard rule). Results go to 4/teststand.md.
Usage: python3 teststand.py <program file> <scenario> [seed]"""
import json
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(__file__))
from common import FOLDER, RUN, append, auth_headers, git_pull, git_push, halt_reason, load_env, log_call, utc  # noqa: E402
from execute import approval_state  # noqa: E402

USES = RUN / "teststand_uses.json"
OUT = FOLDER / "teststand.md"
CAP = 6


def main():
    src_file, scenario = sys.argv[1], sys.argv[2]
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 42
    if halt_reason():
        sys.exit(f"HALT: {halt_reason()}")
    git_pull()
    aid = sys.argv[4] if len(sys.argv) > 4 else "4-IMM-TS"
    if aid not in ("4-IMM-TS", "4-DD1"):
        sys.exit(f"NO RUN: unknown approval id {aid}")
    st = approval_state(aid)
    if st != "approved":
        sys.exit(f"NO RUN: {st}")
    used = json.loads(USES.read_text()) if USES.exists() else []
    if len(used) >= CAP and aid == "4-IMM-TS":
        sys.exit(f"NO RUN: cap {CAP} reached")
    if aid == "4-DD1" and len([u for u in used if u.get("aid") == "4-DD1"]) >= 2:
        sys.exit("NO RUN: 4-DD1 cap 2 runs reached")
    key = f"{os.path.basename(src_file)}|{scenario}|{seed}"
    if key in [u["key"] for u in used]:
        sys.exit("NO RUN: this exact run was already sent once")
    used.append({"key": key, "t": time.time(), "aid": aid})
    USES.write_text(json.dumps(used))            # count before sending: never exceed the cap, never resend
    env = load_env()
    body = {"code": open(src_file).read(), "scenario": scenario, "ticks": 72, "seed": seed}
    try:
        r = requests.post(env["SR_BASE_URL"] + "/v1/company/test-stand/autonomy", json=body, timeout=60,
                          headers=auth_headers(env))
        status, text = r.status_code, r.text
    except requests.RequestException as e:
        status, text = None, f"unclear network error, NOT retried: {e!r}"
    log_call("POST", "/v1/company/test-stand/autonomy", f"{key} {status}")
    summary = text[:3000]
    try:
        d = json.loads(text)
        hs = [x.get("health") for x in d.get("ticks", d.get("trace", [])) if isinstance(x, dict) and "health" in x]
        if hs:
            summary = f"health start {hs[0]} min {min(hs)} end {hs[-1]}; " + json.dumps({k: v for k, v in d.items() if k not in ("ticks", "trace")})[:1500]
    except ValueError:
        pass
    append(OUT, f"\n### {utc()} test stand {key}\n- HTTP {status}\n- {summary}\n")
    git_push([OUT], f"4: test stand {key}")
    print(status, summary[:800])


if __name__ == "__main__":
    main()
