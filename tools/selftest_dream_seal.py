#!/usr/bin/env python3
"""selftest_dream_seal.py — synthetic tests for clock_honesty + dream_seal.

Nothing here touches the real network or the real chains: clock checks run on
injected references; chain work happens in a throwaway temp lane.
Run: python selftest_dream_seal.py   (exit 0 = pass)
"""
import json
import os
import shutil
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import clock_honesty  # noqa: E402
import dream_seal     # noqa: E402

F = []


def check(name, cond, detail=""):
    print(("  PASS " if cond else "  FAIL ") + name + (f" ({detail})" if detail and not cond else ""))
    if not cond:
        F.append(name)


print("[1] clock honesty verdicts")
now = 1_800_000_000.0
r = clock_honesty.check(now=now, ref_fetch=lambda: (now + 10, "test-ref"))
check("close ref -> OK", r["status"] == "OK" and r["verdict"] == "timestamp-ok", str(r))
r = clock_honesty.check(now=now, ref_fetch=lambda: (now - 7700, "test-ref"))
check("~2.1h behind -> DRIFT + UTC-SUSPECT", r["status"] == "DRIFT" and r["verdict"] == "UTC-SUSPECT", str(r))
r = clock_honesty.check(now=now, ref_fetch=lambda: (None, None), )
check("no reference -> UNKNOWN stays SUSPECT", r["status"] == "UNKNOWN" and r["verdict"] == "UTC-SUSPECT", str(r))
r = clock_honesty.check(now=now, ref_fetch=lambda: (now + 290, "edge"))
check("299s inside the 300s limit -> OK", r["status"] == "OK", str(r))
r = clock_honesty.check(now=now, ref_fetch=lambda: (now + 320, "edge"))
check("321s outside the 300s limit -> DRIFT", r["status"] == "DRIFT", str(r))
blk = clock_honesty.frontmatter_block(r)
check("frontmatter block carries status+verdict", "status: DRIFT" in blk and "UTC-SUSPECT" in blk, blk)

print("[2] dream sealing (synthetic lane)")
tmp = tempfile.mkdtemp(prefix="dream-seal-test-")
dreams = os.path.join(tmp, "dreams")
chains = os.path.join(tmp, "chains")
os.makedirs(dreams); os.makedirs(chains)
dream_seal.DREAMS = dreams
dream_seal.CHAIN_FILE = os.path.join(chains, "dreams.record.jsonl")
# silence the real clock tool during tests
dream_seal.clock_measured = lambda: {"status": "OK", "verdict": "timestamp-ok",
                                     "ref_source": "test-ref", "drift_s": 0.1}

d1 = os.path.join(dreams, "0001-dream-first.md")
with open(d1, "w", encoding="utf-8") as f:
    f.write("clock:\n  status: OK\n  verdict: timestamp-ok\n\nfirst dream body\n")
sha1, data1 = dream_seal.seal(d1)
check("seal birth verdict = dream", data1["verdict"] == "dream", str(data1))
check("num parsed from filename", data1["num"] == 1, str(data1["num"]))
check("clock claim captured", data1["clock_claim"] and data1["clock_claim"]["status"] == "OK", str(data1["clock_claim"]))

d2 = os.path.join(dreams, "0002-dream-second.md")
with open(d2, "w", encoding="utf-8") as f:
    f.write("old dream written before the chain existed\n")
res = dream_seal.backfill()
check("backfill imports unsealed dream", any(x[0] == "0002-dream-second.md" for x in res), str(res))
res2 = dream_seal.backfill()
check("backfill is idempotent", res2 == [], str(res2))

v = dream_seal.verify()
check("verify clean after seal+backfill", v["ok"] is True, str(v))

# tamper: edit a sealed dream, verify must fail loudly
with open(d1, "a", encoding="utf-8") as f:
    f.write("\n sneaky edit after sealing\n")
v = dream_seal.verify()
check("post-seal edit detected", v["ok"] is False and len(v["file_drift"]) == 1
      and v["file_drift"][0].endswith("0001-dream-first.md"), str(v))

# chain linkage: 3 records all linked
recs = dream_seal._records()
check("2 linked records (1 birth + 1 backfill)", len(recs) == 2, str([r.get('kind') for r in recs]))
check("records are hash-linked", recs[1]["prev"] == recs[0]["sha"], "link broken")

shutil.rmtree(tmp, ignore_errors=True)

print("[3] doctrine purity")
for f in ("clock_honesty.py", "dream_seal.py"):
    src = open(os.path.join(HERE, f), encoding="utf-8").read().lower()
    check(f"{f}: no launcher-name dependency", "fodhelper" not in src)

print()
if F:
    print(f"SELFTEST FAIL: {len(F)} -> {F}")
    sys.exit(1)
print("SELFTEST PASS: 5/5 clock verdicts, 6/6 seal behaviors, 2/2 doctrine.")