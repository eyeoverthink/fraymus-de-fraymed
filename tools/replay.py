#!/usr/bin/env python3
"""replay.py — PHASE 8: Tryme's replay simulator (Dream-RSI pattern, zero dependencies).

The paper: google-research/dream-rsi (verified 37/38 tests locally 2026-10-30).
Adaptation: Tryme's recorded loop runs (tree/*.json, written by tryme_loop.py)
are replay worlds. Every recorded node was MEASURED (anti-invention seal), so
replay = deterministic re-reading of real outcomes — no model calls, no credits.

A POLICY answers: how much reading is worth before forcing a write?
  {"read_budget": r} — allow at most r read-type nodes before a write_plan node.
Replay walks the recorded chain in order:
  - read nodes: revealed (real recorded outcome); budget counts them
  - write_plan node within remaining budget & step limit -> trajectory scored
  - budget/step exhausted before any write -> quality 0 (that policy would have
    stopped the loop before producing a plan)
Score (paper Eq. 1 shape, W=1 so the parallelism term is constant and folded out):
  V = quality - beta1 * (cost / steps_in_recorded_run)
Run:  python replay.py --selftest
      python replay.py --all --sweep          (score default budget ladder over every world)
      python replay.py --all --policy '{"read_budget": 3}'
Worlds live in F:\\FRAYNIX-DREAMER-120B\\tree\\run-*.json
"""
import json, os, sys, time, glob

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TREE_DIR = os.path.join(HOME, "tree")
READ_KINDS = ("read_ledger", "read_dream", "list_dreams", "chain", "reason")
WRITE_KIND = "write_plan"
BETA1 = 0.05  # cost penalty per executed step (tune later; small vs quality)


def world_scores(node):
    """Quality of a node = its recorded score (harness-measured), default 0."""
    return float(node.get("score", 0.0))


def replay(world, policy):
    """Deterministically replay one recorded chain under a policy.

    Returns {"quality", "cost", "V", "steps", "stopped_early", "outcome"}.
    Deterministic: same world + same policy -> same trajectory, always.
    """
    nodes = world.get("nodes", [])
    if not nodes:
        return {"quality": 0.0, "cost": 0, "V": 0.0, "steps": 0, "stopped_early": False, "outcome": "empty"}
    budget = int(policy.get("read_budget", 10 ** 9))
    max_steps = int(policy.get("max_steps", len(nodes)))
    reads = 0
    quality = 0.0
    cost = 0
    outcome = "no-write-in-budget"
    stopped_early = False
    for n in nodes[:max_steps]:
        cost += 1
        kind = n.get("kind", "reason")
        if kind == WRITE_KIND:
            quality = max(quality, world_scores(n))
            outcome = "wrote:" + os.path.basename(str(n.get("file", "")))
            break
        if kind in READ_KINDS:
            reads += 1
            if reads > budget:
                stopped_early = True
                outcome = "budget-exhausted-before-write"
                break
    n_total = max(1, len(nodes))
    V = quality - BETA1 * (cost / n_total) * (1.0 if stopped_early else 1.0)
    return {"quality": quality, "cost": cost, "V": V, "steps": len(nodes),
            "stopped_early": stopped_early, "outcome": outcome}


def record(run_id, task, model, nodes, out_dir=None):
    """Write one replay world. Called by tryme_loop.py at the end of a run."""
    d = out_dir or TREE_DIR
    os.makedirs(d, exist_ok=True)
    rec = {"run_id": run_id, "ts": time.time(), "task": task[:200], "model": model,
           "root": "root", "nodes": nodes, "measured": True}
    path = os.path.join(d, f"{run_id}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=2)
    return path


def load_worlds():
    worlds = []
    if os.path.isdir(TREE_DIR):
        for p in sorted(glob.glob(os.path.join(TREE_DIR, "*.json"))):
            try:
                with open(p, encoding="utf-8") as f:
                    w = json.load(f)
                w["_path"] = p
                worlds.append(w)
            except Exception as e:
                print(f"[skip] {p}: {e}")
    return worlds


def sweep(worlds, budgets=range(1, 13)):
    """Score every read_budget; return ranked [{"read_budget","avgV","wins","n"}]."""
    rows = []
    for r in budgets:
        pol = {"read_budget": r}
        vs = [replay(w, pol)["V"] for w in worlds]
        if vs:
            rows.append({"read_budget": r, "avgV": round(sum(vs) / len(vs), 4),
                         "wins": sum(1 for v in vs if v > 0), "n": len(vs)})
    rows.sort(key=lambda x: (-x["avgV"], x["read_budget"]))
    return rows


def selftest():
    """Measured assertions on a synthetic world — mechanics proof, zero model calls."""
    print("[selftest] building synthetic world: 3 reads then a write at step 4")
    w = {"run_id": "synthetic", "nodes": [
        {"id": "n1", "parent": "root", "kind": "read_ledger", "ok": True},
        {"id": "n2", "parent": "n1", "kind": "read_dream", "ok": True},
        {"id": "n3", "parent": "n2", "kind": "list_dreams", "ok": True},
        {"id": "n4", "parent": "n3", "kind": "write_plan", "ok": True,
         "file": "plans/9999-selftest.md", "score": 1.0},
    ]}
    a = replay(w, {"read_budget": 5})
    assert a["quality"] == 1.0 and a["outcome"].startswith("wrote:"), a
    b = replay(w, {"read_budget": 2})
    assert b["quality"] == 0.0 and b["stopped_early"], b
    c = replay(w, {"read_budget": 3})
    assert c["quality"] == 1.0, c
    d1 = replay(w, {"read_budget": 3}); d2 = replay(w, {"read_budget": 3})
    assert d1 == d2, "determinism violated"
    print(f"  budget=2  -> {b['outcome']} V={b['V']}")
    print(f"  budget=3  -> {c['outcome']} V={c['V']}")
    print(f"  budget=5  -> {a['outcome']} V={a['V']} (deterministic re-run ok)")
    print("[selftest] ALL ASSERTIONS PASSED")


def main():
    args = sys.argv[1:]
    if "--selftest" in args:
        selftest(); return
    if "--all" not in args:
        print(__doc__); return
    worlds = load_worlds()
    if not worlds:
        print("[replay] no worlds in", TREE_DIR, "- loop runs record them automatically")
        return
    pol_arg = None
    for i, a in enumerate(args):
        if a == "--policy" and i + 1 < len(args):
            pol_arg = json.loads(args[i + 1])
    if pol_arg:
        for w in worlds:
            r = replay(w, pol_arg)
            print(f"{w['run_id']}: V={r['V']:.4f} q={r['quality']} cost={r['cost']}/{r['steps']} {r['outcome']}")
        return
    rows = sweep(worlds)
    best = rows[0] if rows else None
    print(f"[replay] {len(worlds)} world(s); ranked read_budget policies (V=quality-{BETA1}*cost):")
    for row in rows[:6]:
        print(f"  read_budget={row['read_budget']:>2}  avgV={row['avgV']:>8}  plans-scored={row['wins']}/{row['n']}")
    if best:
        print(f"[replay] WINNER -> read_budget={best['read_budget']} (avgV={best['avgV']})")

if __name__ == "__main__":
    main()