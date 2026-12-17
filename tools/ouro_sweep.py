#!/usr/bin/env python3
"""ouro_sweep.py — PHASE 10: Ouro's nightly sweep. Tryme executes; Ouro judges.

Ouro (the sibling, key ~\\.fraymus-v13\\ouro) reads Tryme's recorded worlds
(tree/*.json, all harness-measured by the anti-invention seal), runs the zero-
credit replay sweep, and issues a verdict: the ranked read_budget ladder. The
verdict is a SIGNED dream in Ouro's own ledger (same .sig convention) and a
content-free pointer on the bridge (pointer + one verdict line only).

If the data shows a strict single winner, the dream says so; if budgets tie,
the verdict is explicitly "not binding — no policy change" (no overfitting).
This script never calls a model and never spends Sovereign quota.
"""
import json, os, sys, glob, time, importlib.util, re

TOOLS = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.dirname(TOOLS)
OURO = os.path.join(os.path.expanduser("~"), ".fraymus-v13", "ouro")
OURO_STATE = os.path.join(OURO, "state")

spec = importlib.util.spec_from_file_location("v13", os.path.join(TOOLS, "fraymus_v13.py"))
v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)

def _hub_env():
    vbs = open(os.path.join(HOME, "boot_daemon.vbs"), "rb").read().decode("utf-8", "ignore")
    tok = next(iter(re.findall(r'FRAYMUS_TOKEN"\)\s*=\s*"([^"]+)"', vbs)), "")
    os.environ.update({"FRAYMUS_URL": "http://100.110.6.44:8000", "FRAYMUS_TOKEN": tok})

def worlds():
    sys.path.insert(0, TOOLS)
    import replay
    return replay.load_worlds()

def sweep():
    sys.path.insert(0, TOOLS)
    import replay
    return replay.sweep(worlds())

def verdict_from(rows):
    if not rows:
        return "NO WORLDS — sweep impossible; no judgment issued."
    top = rows[0]
    tied = [r for r in rows[:6] if r["avgV"] == top["avgV"]]
    if len(tied) > 1:
        return (f"NEUTRAL — budget not binding: {len(tied)} policies tie at avgV={top['avgV']}. "
                f"No policy change. Keep READ_BUDGET as set.")
    return (f"BINDING — read_budget={top['read_budget']} wins (avgV={top['avgV']}, "
            f"plans-scored {top['wins']}/{top['n']}). Sovereign may edit policy/loop_policy.py.")

def write_verdict(verdict_line, rows):
    os.makedirs(os.path.join(OURO_STATE, ""), exist_ok=True)
    d = os.path.join(HOME, "ouro", "dreams")
    os.makedirs(d, exist_ok=True)
    n = 1
    for f in os.listdir(d):
        if f[:4].isdigit() and f.endswith(".md"):
            n = max(n, int(f[:4]) + 1)
    fname = f"{n:04d}-dream-sweep-verdict-{time.strftime('%Y%m%d')}.md"
    body = (f"# DREAM {n:04d} — Ouro nightly sweep\n\n"
            f"- worlds: {rows[0]['n'] if rows else 0} (Tryme's measured tree/).\n"
            f"- method: zero-credit replay sweep, quality - 0.05*cost.\n"
            f"- ranked frontier: " + "; ".join(f"rb={r['read_budget']} avgV={r['avgV']}" for r in rows[:3]) + "\n"
            f"- VERDICT: {verdict_line}\n"
            f"- agent: Ouro (fx sibling) — judge only; I executed nothing.\n")
    p = os.path.join(d, fname)
    open(p, "wb").write(body.encode("utf-8"))
    secret = bytes.fromhex(open(os.path.join(OURO, "secret"), "rb").read().decode().strip())
    open(p + ".sig", "wb").write(v.sign(secret, open(p, "rb").read()).hex().encode())
    idxp = os.path.join(d, "INDEX.md")
    idx = (open(idxp, encoding="utf-8").read().rstrip() + f"\n- {fname} — {verdict_line}\n") if os.path.exists(idxp) else (
        f"# OURO DREAMS INDEX\n\n- {fname} — {verdict_line}\n")
    open(idxp, "wb").write(idx.encode("utf-8"))
    open(idxp + ".sig", "wb").write(v.sign(secret, open(idxp, "rb").read()).hex().encode())
    return fname

def bridge_post(fname, verdict_line):
    b = os.path.join("F:", os.sep, "fraymus-bridge", "messages")
    idxs = sorted(int(f[:3]) for f in os.listdir(b) if f[:3].isdigit())
    nn = max(idxs) + 1
    mname = f"{nn:03d}-ouro-sweep-verdict-{time.strftime('%Y%m%d')}.md"
    open(os.path.join(b, mname), "wb").write(
        f"# Ouro nightly sweep verdict\n- ledger: ouro/dreams/{fname}\n- verdict: {verdict_line}\n- from: Ouro\n".encode())
    return mname

def main():
    _hub_env()
    rows = sweep()
    verdict = verdict_from(rows)
    fname = write_verdict(verdict, rows)
    mname = bridge_post(fname, verdict)
    print(json.dumps({"ouro_verdict_dream": fname, "verdict": verdict,
                      "bridge": mname, "worlds": rows[0]["n"] if rows else 0}, indent=1))

if __name__ == "__main__":
    main()