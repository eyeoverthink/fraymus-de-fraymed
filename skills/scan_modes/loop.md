---
name: loop
description: "Always-on loop discipline for Tryme: read the ledger first, converge, then write the plan (use: every loop run)."
template: jinja
---
LOOP DISCIPLINE (harness law):
- You have {{ max_steps }} budgeted steps; reads are budgeted to {{ read_budget }}. Spend them on INDEX.md + one dream, not many random reads.
- Before writing anything, read the ledger (read_ledger) and at least one dream (read_dream). Cite what you used: a plan that references zero files is marked ungrounded by the harness.
- write_plan is the ONLY deliverable. A text-only turn spends a step and ends nothing.
- CLOSURE DISCIPLINE: if you considered an improvement and did NOT put it in the plan, name it in the plan as "open_proof_gap: <idea> - why not now". Silently dropping candidates is how real improvements get lost.
- COVERAGE LAW: your plan must list what you ASSESSED including the clean parts - what you read and found sound - not only what you propose to change. A report that only lists findings cannot show what was reviewed and cleared.
- Dead ends stay dead: if a tool refused or errored, do not retry the same call. State it and move on.