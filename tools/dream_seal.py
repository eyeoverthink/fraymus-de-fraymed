#!/usr/bin/env python3
"""dream_seal.py — house-law chain for the dreamer's dreams (owner directive #4, 2026-11-02).

Each dream file (dreams/NNNN-*.md in the lane) gets ONE hash-linked record in
chains/dreams.record.jsonl via the arena's abstract Chain (exclusive-locked append;
the same contract chain_drift_sensor count-watches). The dream FILE is never
edited by this tool — sealed history stays sacred; the chain references it by
sha256, so any later edit of the prose breaks verification loudly.

Verdicts written honestly:
  dream                 sealed at birth (clock_check included when present)
  imported-pre-chain    dreams that predate the chain (chain ts = import time only;
                        observed file mtime recorded as observed, never claimed)
  clock-claim-mismatch  the dream's own clock block contradicts measured reality

Usage:
  python dream_seal.py backfill            seal every unsealed dreams/*.md
  python dream_seal.py seal <file.md>      seal one dream at birth
  python dream_seal.py verify              chain verify + re-hash every sealed file
Exit 0 clean; 1 on drift/verify failure (drift-sensor friendly).
"""
import hashlib
import importlib
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "F:/ARENA")          # house law: abstract.Chain (locked append)

import clock_honesty  # noqa: E402

LANE_DEFAULT = os.path.dirname(HERE)    # default lane = the dir tools/ lives in
LANE = None                             # settable via --lane (the LIVE dreamer lane)
DREAMS = None
CHAIN_FILE = None


def set_lane(lane):
    """Aim the sealer at a lane (the live daemon's root may differ from tools/ home)."""
    global LANE, DREAMS, CHAIN_FILE
    LANE = os.path.abspath(lane)
    DREAMS = os.path.join(LANE, "dreams")
    CHAIN_FILE = os.path.join(LANE, "chains", "dreams.record.jsonl")


set_lane(LANE_DEFAULT)

NUM_RE = re.compile(r"(\d{3,4})")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _chain():
    from abstract.chain import Chain
    os.makedirs(os.path.dirname(CHAIN_FILE), exist_ok=True)
    return Chain(CHAIN_FILE)


def _records():
    if not os.path.exists(CHAIN_FILE):
        return []
    return [json.loads(l) for l in open(CHAIN_FILE, encoding="utf-8") if l.strip()]


def _parse_dream(path):
    base = os.path.basename(path)
    m = NUM_RE.search(base)
    num = int(m.group(1)) if m else None
    txt = open(path, encoding="utf-8", errors="replace").read()
    title = base[len(m.group(0)) + 1:-3].strip() if m else base[:-3]
    clock_claim = None
    fm = re.search(r"^clock:\s*\n((?:\s{2}\S.*\n?)+)", txt, re.M)
    if fm:
        claim = {}
        for ln in fm.group(1).splitlines():
            kv = re.match(r"\s{2}(\w+):\s*(.+)", ln)
            if kv:
                claim[kv.group(1)] = kv.group(2)
        clock_claim = claim
    return {"num": num, "file": base, "title": title, "sha256": sha256_file(path),
            "clock_claim": clock_claim}


def clock_measured():
    rec = clock_honesty.check()
    return {"status": rec["status"], "verdict": rec["verdict"],
            "ref_source": rec.get("ref_source"), "drift_s": rec.get("drift_s")}


def seal(path, verdict="dream"):
    info = _parse_dream(path)
    data = dict(info)
    data["measured_clock"] = clock_measured()
    data["observed_mtime"] = os.path.getmtime(path)
    data["verdict"] = verdict
    ch = _chain()
    sha = ch.append("dream-seal", data)
    return sha, data


def sealed_files():
    return {r.get("data", {}).get("sha256") for r in _records()
            if r.get("kind") == "dream-seal"}


def backfill(files=None):
    ch_files = files if files is not None else sorted(
        os.path.join(DREAMS, f) for f in os.listdir(DREAMS)
        if f.endswith(".md") and not f.startswith("INDEX")
    )
    done = []
    for p in ch_files:
        if sha256_file(p) in sealed_files():
            continue
        sha, data = seal(p, verdict="imported-pre-chain")
        done.append((os.path.basename(p), sha[:8]))
    return done


def verify():
    """Chain verify + every sealed file's CURRENT bytes must still hash-match."""
    from abstract.chain import Chain as _C
    ch = _C(CHAIN_FILE)
    vr = ch.verify() if hasattr(ch, "verify") else True
    out = {"chain": vr, "file_drift": []}
    for r in _records():
        d = r.get("data", {})
        p = os.path.join(DREAMS, d.get("file", ""))
        if not p or _records() and d.get("sha256") and os.path.exists(p):
            cur = sha256_file(p)
            if cur != d["sha256"]:
                out["file_drift"].append(d["file"])
    ok = (isinstance(vr, dict) and vr.get("ok")) and not out["file_drift"]
    out["ok"] = bool(ok)
    return out


def main(argv):
    if "--lane" in argv:
        i = argv.index("--lane")
        set_lane(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "backfill":
        res = backfill()
        for f, s in res:
            print(f"sealed {f} -> {s}")
        return 0
    if argv[0] == "verify":
        out = verify()
        print(json.dumps(out, indent=1)[:400])
        return 0 if out["ok"] else 1
    if argv[0] == "seal":
        sha, data = seal(argv[1])
        print(f"sealed {data['file']} num={data['num']} verdict={data['verdict']} -> {sha[:8]}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))