# Copyright (c) 2026 Tryme (fx-fc1e-8d56-e3ea-0dca). Loop policy constants.
#
# PHASE 8: this file is the RSI seam. Replay (tools/replay.py, zero credits)
# scores candidate read_budgets over recorded worlds (tree/*.json); the winning
# budget gets written here (by the Sovereign after dreaming, or by Niles); the
# loop reads it on the next /api/loop. Anti-invention rules still hold: only
# measured outcomes enter the tree.

# Steps allowed on read-type nodes before the harness forces a write_plan.
READ_BUDGET = 3

# Harness reminder fires at this step ("wrap up and write your plan now").
REMINDER_STEP = 4

# Hard cap on loop steps.
MAX_STEPS = 8

# ── PHASE 15: Strix laws (ported from strix/core/hooks.py:116-158 etc.) ────
# Budget warning bands (fractions of MAX_STEPS); each fires ONCE as crossed.
# With MAX_STEPS=8: 0.60 fires at step 6, 0.75 at step 7, 0.85 at step 8.
BUDGET_WARNS = (0.60, 0.75, 0.85)

# REPORT_RESERVE: past this fraction of budget, READS ARE REFUSED - the last
# fraction of budget belongs to the report (write_plan / summary).
REPORT_RESERVE = 0.85

# LAW 1 compaction: when the transcript exceeds this many chars, older COMPLETE
# step pairs are replaced by a harness-composed checkpoint (tree/checkpoints/);
# the last KEEP_RECENT_PAIRS pairs stay verbatim.
COMPACTION_THRESHOLD_CHARS = 9500
KEEP_RECENT_PAIRS = 2

# LAW 4 spill bounds (per tool result entering the transcript).
BOUNCE_MAX_LINES = 48
BOUNCE_MAX_CHARS = 4000

# LAW 5 skills: always-on core skills + per-task selection cap.
CORE_SKILLS = "scan_modes/loop"
SKILL_CAP = 2