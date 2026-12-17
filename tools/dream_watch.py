#!/usr/bin/env python3
"""dream_watch.py — daemon-side sealer without touching the java (directive #4/#6 wiring).

Watches the lane's dreams/ for files that exist on disk but have no record in
chains/dreams.record.jsonl, and seals them within one pass: sha256 into the house
Chain (locked append), the MEASURED clock recorded next to whatever clock block
the model claimed. Dream FILES are never edited — .sig signatures and prose stay
intact; enforcement is evidence-shaped, not edit-shaped.

Thin by design: everything real lives in dream_seal.py (seal/backfill/verify).
A 5m cron runs `python dream_seal.py backfill` — empty output = nothing new
(silent-clean); a seal prints one line with the chain sha.

Selftest: sealing behavior is covered by selftest_dream_seal.py; this module adds
only the loop + notify formatting.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dream_seal  # noqa: E402


def watch_once():
    sealed = dream_seal.backfill()
    return sealed


def main(argv):
    once = "--once" in argv
    if once:
        for f, s in watch_once():
            print(f"sealed {f} -> {s}")
        return 0
    print("daemon mode: Ctrl+C to stop")
    while True:
        for f, s in watch_once():
            print(f"{time.strftime('%H:%M:%S')} sealed {f} -> {s}", flush=True)
        time.sleep(60)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))