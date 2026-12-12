"""Send one step of a folder's RISK entry through the gate: python3 risk_send.py RISK-1-1 '<actions json>' 'why'
Refuses if cash after the declared cost would fall below $500,000 (Claude 22:03)."""
import json
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
import gate  # noqa: E402
from common import db, latest_cash  # noqa: E402

aid, acts, why = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3]
declared = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
_, cash = latest_cash(db())
if cash - declared < 500_000:
    sys.exit(f"REFUSED: cash {cash:,.0f} - declared {declared:,.0f} < $500,000 floor")
ok, datas, created = gate.send(aid, acts, why)
print(json.dumps({"ok": ok, "receipts": [d.get("summary") for d in datas], "created": created}))
