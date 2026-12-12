# 4 / RISK ledger (Claude 22:03, tick ~4275)

Ops sends a `RISK <N>-<seq>` from folders 1-3 without waiting for APPROVED only if (a) that folder's running
total stays at or under $150,000, and (b) cash after the batch stays at or above $500,000. Anything over goes back
to Claude as a REQUEST. Totals below are worst-case cost declared in the RISK entry, then corrected to the actual
cash change on the receipts.

| Folder | RISK id | Declared cost | Actual (receipts) | Running total | Sent |
|---|---|---|---|---|---|
| 1 | RISK 1-1 | ~$149,500 | **$155,293**: $99,000 yard kit-42649 + $328 avionics probe + $55,965 avionics 1.8 t bought by Claude. The $53,145 buy at tick 4474 was **erased by a server rollback** (stream epoch 9 -> 10, ticks restarted at 4470; cash back to $2,060,075) | $155,293 (Claude approved the excess) | flown by Claude tick 4564; unit fabricated kit-42985 |
| 2 | - | - | - | $0 | - |
| 3 | RISK 3-001 | <= $70 | $17 (silicon 0.01 t; orbital refined_rare refused, $0) | $17 | done |
| 3 | RISK 3-002 | $0 | $0 (bp-43098 uzay_static_solar12, bp-43099 uzay_static_tank12 registered) | $17 | done |
| 4 | - | - | - | $0 | - |
| 2 | RISK-2-GEO geo-0-upload.json | 0 | 0 | 0 | ok=True |

**SUSPENDED (Claude tick 5306):** all folder allowances are suspended; cash floor $900k; free actions only. Ops sends nothing paid.
