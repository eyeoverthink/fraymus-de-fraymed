#!/usr/bin/env python3
"""tryme_evolve.py — PHASE 12d: generator -> critic -> executor, with fossils.

The architect writes Python code for a small task; the harness RUNS it inside
sandbox/<id>/ (timeout, stdout/stderr captured - no docker needed on this box);
if it fails, the critic gets code+stderr and returns a fixed version; <=3
iterations. On pass: the fossil is committed to the git vault and appended to
fossils/FOSSILS.md, which the loop's system prompt reads at boot (the agent's
baseline rises). Everything else is bounded: writes go ONLY under sandbox/ and
fossils/; nothing is published; no owner keys are touched.

Uses the free tiers only: local 8b by default (GENESIS/CRITIC model via
TRYME_EVOLVE_MODEL env, default fraynix-dreamer-ultimate:8b).
"""
import json, os, sys, time, hashlib, subprocess, re, urllib.request

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(HOME, "tools")
SBX = os.path.join(HOME, "sandbox")
FOSSILS = os.path.join(HOME, "fossils", "FOSSILS.md")
GENESIS = os.path.join(TOOLS, "genesis_prompt.md")
MODEL = os.environ.get("TRYME_EVOLVE_MODEL", "fraynix-dreamer-ultimate:8b")
OLLAMA = os.environ.get("OLLAMA_URL", "http://localhost:11434")
CODE_FENCE = re.compile(r"```(?:python)?\s*\n(.*?)```", re.S)

def chat(prompt, temperature=0.4):
    body = {"model": MODEL, "stream": False, "options": {"num_predict": 1200, "temperature": temperature},
            "messages": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request(f"{OLLAMA}/api/chat",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    r = None
    last = None
    for attempt in range(3):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=240))
            break
        except Exception as e:
            last = e
            time.sleep(2 + attempt * 3)
    if r is None:
        raise RuntimeError(f"evolve chat failed after 3 attempts: {last}")
    return (r.get("message", {}).get("content") or "").strip()

def extract_code(text):
    m = CODE_FENCE.search(text)
    return (m.group(1) if m else text).strip() + "\n"

def run_sandbox(sbx):
    exe = os.environ.get("PY_EXE", "python")
    p = subprocess.run([exe, "gen.py"], cwd=sbx, capture_output=True, timeout=90)
    return {"exit": p.returncode, "out": p.stdout.decode("utf-8", "ignore")[:1500],
            "err": p.stderr.decode("utf-8", "ignore")[:1500]}

def evolve(task, max_iter=3):
    os.makedirs(SBX, exist_ok=True)
    sid = time.strftime("%H%M%S")
    sbx = os.path.join(SBX, sid); os.makedirs(sbx, exist_ok=True)
    gen_prompt = (open(GENESIS, encoding="utf-8").read() if os.path.exists(GENESIS) else "") + (
        f"\nTASK: {task}\nWrite ONLY a complete, runnable Python 3 script in one ```python block "
        "that accomplishes the task with no arguments, no network, no external packages beyond stdlib. "
        "It must print its result plainly.")
    code = extract_code(chat(gen_prompt, 0.6))
    history = []
    for it in range(1, max_iter + 1):
        open(os.path.join(sbx, "gen.py"), "w", encoding="utf-8").write(code)
        res = run_sandbox(sbx)
        history.append({"iter": it, "exit": res["exit"], "err": res["err"][:200]})
        if res["exit"] == 0:
            # verified -> fossil
            os.makedirs(os.path.dirname(FOSSILS), exist_ok=True)
            csha = hashlib.sha256(code.encode()).hexdigest()[:16]
            entry = (f"\n## FOSSIL {csha} - {time.strftime('%Y-%m-%d %H:%M')}\n"
                     f"- task: {task}\n- verified: exit 0 in sandbox/{sid} after {it} iteration(s)\n"
                     f"- pattern: retained in vault; architect prompt inherits it via GENESIS\n")
            open(FOSSILS, "a", encoding="utf-8").write(entry)
            open(os.path.join(sbx, "fossil_final.py"), "w", encoding="utf-8").write(code)
            g = "/c/Program Files/Git/cmd/git.exe"
            try:
                subprocess.run([g, "add", os.path.relpath(sbx, HOME).replace(os.sep, "/"),
                                os.path.relpath(FOSSILS, HOME).replace(os.sep, "/")],
                               cwd=HOME, capture_output=True, timeout=30)
                subprocess.run([g, "commit", "-m", f"[FOSSIL {csha}] verified pattern: {task[:60]}"],
                               cwd=HOME, capture_output=True, timeout=30)
            except Exception as e:
                entry += f"- (git commit deferred: {e})\n"
            return {"pass": True, "iterations": it, "fossil": csha, "outdir": sbx, "result": res, "history": history}
        critic_prompt = (
            f"The following Python failed to run.\nCODE:\n{code}\nSTDERR:\n{res['err']}\n\n"
            "TASK was: " + task + "\nAs the critic, return ONLY the corrected complete script in one ```python block.")
        code = extract_code(chat(critic_prompt, 0.3))
    return {"pass": False, "iterations": max_iter, "outdir": sbx, "history": history}

def selftest():
    r = evolve("Write a script that prints the numbers 1 to 5, one per line.", max_iter=2)
    print(json.dumps({k: r[k] for k in ("pass", "iterations", "fossil") if k in r}, indent=1))
    return r

if __name__ == "__main__":
    import argparse  # noqa
    if "--selftest" in sys.argv:
        selftest()
    elif len(sys.argv) > 1:
        print(json.dumps(evolve(" ".join(sys.argv[1:])), indent=1))
    else:
        print(__doc__)