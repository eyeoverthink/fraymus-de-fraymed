#!/usr/bin/env python3
"""record.py — PHASE 12a: the unified episodic chain (doc-seal) for every agent.

One append-only JSONL per agent: each entry hashes (prev_hash + payload) so any
tampering breaks the whole chain after that point (selftest proves it). All
agents share this shape; the daemon's dream/plan/receipt/writ events and the
loop's world records hang off it. Zero dependencies.
"""
import json, os, time, hashlib, sys

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENESIS = "0" * 64

def chain_path(agent="tryme"):
    return os.path.join(HOME, "chains", f"{agent}.record.jsonl")

def _h(prev, payload):
    return hashlib.sha256((prev + json.dumps(payload, sort_keys=True, default=str)).encode()).hexdigest()

def append(agent, kind, payload, prev_hash=None):
    p = chain_path(agent)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if prev_hash is None:
        prev_hash = GENESIS
        if os.path.exists(p):
            last = open(p, encoding="utf-8").read().strip().splitlines()[-1]
            prev_hash = json.loads(last)["self_hash"]
    entry = {"ts": time.time(), "agent": agent, "kind": kind, "payload": payload,
             "prev_hash": prev_hash}
    entry["self_hash"] = _h(prev_hash, {k: entry[k] for k in ("ts", "agent", "kind", "payload")})
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")
    return entry["self_hash"]

def verify(agent="tryme"):
    """Returns {"ok": bool, "n": entries, "broken_at": index or None}."""
    p = chain_path(agent)
    if not os.path.exists(p):
        return {"ok": True, "n": 0, "broken_at": None}
    prev = GENESIS
    for i, line in enumerate(open(p, encoding="utf-8")):
        e = json.loads(line)
        expect = _h(e["prev_hash"], {k: e[k] for k in ("ts", "agent", "kind", "payload")})
        if e["prev_hash"] != prev or e["self_hash"] != expect:
            return {"ok": False, "n": i, "broken_at": i}
        prev = e["self_hash"]
    return {"ok": True, "n": i + 1, "broken_at": None}

def selftest():
    a = "selftest"
    p = chain_path(a)
    if os.path.exists(p):
        os.remove(p)
    h1 = append(a, "test", {"x": 1})
    h2 = append(a, "test", {"x": 2})
    v = verify(a)
    assert v["ok"] and v["n"] == 2, v
    # tamper mid-entry -> chain must break
    lines = open(p, encoding="utf-8").read().splitlines()
    e0 = json.loads(lines[0]); e0["payload"]["x"] = 999
    lines[0] = json.dumps(e0)
    open(p, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    v2 = verify(a)
    assert not v2["ok"] and v2["broken_at"] == 0, v2
    os.remove(p)
    print("[selftest] chain ok n=2; tamper -> broken_at=0: PASS")

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    elif "--verify" in sys.argv:
        agent = sys.argv[sys.argv.index("--verify") + 1] if len(sys.argv) > sys.argv.index("--verify") + 1 else "tryme"
        print(json.dumps(verify(agent)))
    elif "--append" in sys.argv:
        i = sys.argv.index("--append")
        agent = sys.argv[i + 1]; kind = sys.argv[i + 2]
        payload = json.loads(sys.argv[i + 3])
        print(json.dumps({"self_hash": append(agent, kind, payload)}))
    else:
        print(__doc__)