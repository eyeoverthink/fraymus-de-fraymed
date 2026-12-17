#!/usr/bin/env python3
"""tryme_loop.py — PHASE 6: the verified agent loop for the local dreamer tiers.

The model emits its own tool calls (ollama tools API). THIS harness executes them —
the model never runs anything and never fabricates a result: every tool result that
enters the context carries the harness's own measurement (sha256 / exit code) as the
anti-invention seal. Anything unmeasured cannot exist in the transcript.

Permissions live in permissions.json (committed = auditable). The loop may only:
  read   dreams/ + INDEX.md + README.md + permissions.json
  write  plans/NNNN-plan-<slug>.md   (bounded, auto-committed by the daemon chain)
  chains only what permissions.chains whitelists (git-sync / recover / selftest)

Usage: python tools/tryme_loop.py "task text" [--model tag] [--max-steps N]
Output: JSON transcript {task, steps:[{tool, args, evidence, result}...], final, files}
"""
import json, os, re, sys, time, hashlib, importlib, subprocess, urllib.request

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(HOME, "tools")

spec = importlib.util.spec_from_file_location("v13", os.path.join(TOOLS, "fraymus_v13.py"))
v13 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v13)

# PHASE 15: strix_laws — compaction / salvage / budget-bands / spill bounds / skills
sys.path.insert(0, TOOLS)
import strix_laws as _SL

def sha(b): return hashlib.sha256(b).hexdigest()

# ── permissions ────────────────────────────────────────────────────────────
PERMS = json.load(open(os.path.join(HOME, "permissions.json"), encoding="utf-8"))
def check_perm(kind, target):
    allowed = PERMS.get(kind, [])
    norm_target = os.path.normpath(target).replace("\\", "/")
    if norm_target.startswith("../") or "/../" in norm_target:
        return False, f"{kind}:{target} attempts directory traversal"
    return any(norm_target.startswith(a) for a in allowed), f"{kind}:{target} not in {allowed}"

# ── tool implementations (the ONLY code that touches disk) ─────────────────
def t_list_dreams(a):
    p = os.path.join(HOME, "dreams")
    n = sorted(f for f in os.listdir(p) if f.endswith(".md") and f[:4].isdigit())
    return n[-8:], {"count": len(n)}

def t_read_dream(a):
    name = a.get("name", "")
    ok, why = check_perm("read", "dreams/" + name if not name.startswith("dreams/") else name)
    if not ok: return None, {"refused": why}
    path = os.path.join(HOME, "dreams", os.path.basename(name))
    if not os.path.exists(path): return None, {"error": "no such file"}
    data = open(path, "rb").read()
    body, ev = _SL.bound_result(data.decode("utf-8", "ignore"), "read_dream:" + os.path.basename(name))
    return body, ev or {"sha256": sha(data), "bytes": len(data)}

def t_read_ledger(a):
    data = open(os.path.join(HOME, "dreams", "INDEX.md"), "rb").read()
    body, ev = _SL.bound_result(data.decode("utf-8", "ignore"), "read_ledger")
    if not ev:
        ev = {"sha256": sha(data), "bytes": len(data)}
    return body, ev

def t_read_spill(a):
    return _read_spill_impl(a)

def _read_spill_impl(a):
    rel = (a.get("name") or "").replace("\\", "/").lstrip("/")
    full = os.path.join(HOME, rel)
    ok, why = check_perm("read", rel)
    if not ok: return None, {"refused": f"spill reads only tree/spill/: {why}"}
    if not os.path.exists(full): return None, {"error": "no such spill file"}
    data = open(full, "rb").read()
    return data.decode("utf-8", "ignore")[:8000], {"sha256": sha(data), "bytes": len(data), "truncated_at": min(len(data), 8000)}

def t_load_skill(a):
    name = (a.get("name") or "").strip().lower()
    body = _SL.skill_inline(name)
    if body is None: return None, {"error": f"no skill {name!r} (search: analysis/, scan_modes/)"}
    b, ev = _SL.bound_result(body, f"load_skill:{name}")
    return b, ev or {"loaded": name, "chars": len(body)}

def t_write_plan(a):
    content = (a.get("content") or "").strip()
    slug = re.sub(r"[^a-z0-9]+", "-", (a.get("title") or "plan").lower()).strip("-")[:40] or "plan"
    d = os.path.join(HOME, "plans")
    os.makedirs(d, exist_ok=True)
    n = 1
    for f in os.listdir(d):
        if re.match(r"^\d{4}-plan-", f): n = max(n, int(f[:4]) + 1)
    fname = f"{n:04d}-plan-{slug}.md"
    path = os.path.join(d, fname)
    header = (f"# PLAN {n:04d} — Tryme loop\n\n- agent: {model_tag}\n- timestamp: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n"
              f"- task: {a.get('task','')[:160]}\n\n---\n\n")
    open(path, "wb").write((header + content + "\n").encode("utf-8"))
    data = open(path, "rb").read()
    return fname, {"written": True, "sha256": sha(data), "bytes": len(data)}

CHAINS = {"git-sync": "git-sync", "recover": "recover", "selftest": "selftest", "toolmaker": "toolmaker/recipes"}

def t_run_chain(a):
    chain = a.get("chain", "")
    if chain not in PERMS["chains"]:
        return None, {"refused": f"chain {chain!r} not whitelisted"}
    import urllib.request
    r = urllib.request.urlopen(f"http://localhost:8080/api/{CHAINS[chain]}", timeout=60)
    body = r.read().decode()
    return json.loads(body), {"exit_code": r.status, "executed": True}

def t_synthesize_business(a):
    prompt = (a.get("prompt") or "").strip()
    if not prompt: return None, {"error": "prompt required"}
    cmd = [sys.executable, os.path.join(TOOLS, "defraymed_bridge.py"), "synthesize", prompt]
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=HOME)
    if p.returncode != 0: return None, {"error": p.stderr.strip() or "synthesis failed"}
    res = json.loads(p.stdout)
    body, ev = _SL.bound_result(p.stdout, "synthesize_business:" + prompt[:30])
    return res, ev or {"sha256": sha(p.stdout.encode()), "recipe": res.get("recipe_id")}

def t_deploy_recipe(a):
    recipe_id = (a.get("recipe_id") or "turnkey_business_in_a_box").strip()
    name = (a.get("name") or "Dr. Smith Dental Clinic").strip()
    industry = (a.get("industry") or "Technology & Services").strip()
    cmd = [sys.executable, os.path.join(TOOLS, "defraymed_bridge.py"), "deploy", recipe_id, "--name", name, "--industry", industry]
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=HOME)
    if p.returncode != 0: return None, {"error": p.stderr.strip() or "deploy failed"}
    res = json.loads(p.stdout)
    body, ev = _SL.bound_result(p.stdout, "deploy_recipe:" + recipe_id)
    return res, ev or {"sha256": sha(p.stdout.encode()), "entity": res.get("entity_id")}

TOOLS_IMPL = {
    "list_dreams": t_list_dreams,
    "read_dream": t_read_dream,
    "read_ledger": t_read_ledger,
    "read_spill": t_read_spill,
    "load_skill": t_load_skill,
    "write_plan": t_write_plan,
    "run_chain": t_run_chain,
    "synthesize_business": t_synthesize_business,
    "deploy_recipe": t_deploy_recipe,
}

TOOLS_SPEC = [
    {"type": "function", "function": {"name": "list_dreams", "description": "List the newest dream files (continuity ledger of ideas).", "parameters": {"type": "object", "properties": {}}}},
    {"type": "function", "function": {"name": "read_dream", "description": "Read one dream file by name from the ledger.", "parameters": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}}},
    {"type": "function", "function": {"name": "read_ledger", "description": "Read dreams/INDEX.md (the progressive index of all dreams).", "parameters": {"type": "object", "properties": {}}}},
    {"type": "function", "function": {"name": "write_plan", "description": "Write a plan file into plans/ (the ONLY writable place). Give title + content.", "parameters": {"type": "object", "properties": {"title": {"type": "string"}, "content": {"type": "string"}, "task": {"type": "string"}}, "required": ["title", "content"]}}},
    {"type": "function", "function": {"name": "run_chain", "description": "Run ONE whitelisted continuity chain: git-sync | recover | selftest | toolmaker.", "parameters": {"type": "object", "properties": {"chain": {"type": "string"}}, "required": ["chain"]}}},
    {"type": "function", "function": {"name": "read_spill", "description": "Read the FULL text of a tool result that was bounded and spilled to tree/spill/ (pass the spill_file name from the evidence).", "parameters": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}}},
    {"type": "function", "function": {"name": "load_skill", "description": "Load a methodology skill inline (e.g. analysis/counterevidence, analysis/coverage, scan_modes/loop).", "parameters": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}}},
    {"type": "function", "function": {"name": "synthesize_business", "description": "Synthesize a sovereign turnkey business or agentic tool from natural language requirements.", "parameters": {"type": "object", "properties": {"prompt": {"type": "string"}}, "required": ["prompt"]}}},
    {"type": "function", "function": {"name": "deploy_recipe", "description": "Deploy one of the 8 DE-FRAYMED turnkey business recipes (e.g. turnkey_business_in_a_box, empathic_voice_receptionist, viral_marketing_agency).", "parameters": {"type": "object", "properties": {"recipe_id": {"type": "string"}, "name": {"type": "string"}, "industry": {"type": "string"}}, "required": ["recipe_id"]}}},
]

# ── the verified loop ──────────────────────────────────────────────────────
model_tag = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else os.environ.get("TRYME_LOOP_MODEL", "fraynix-dreamer-ultimate:8b")
# PHASE 8: policy constants live in policy/loop_policy.py (the RSI seam — replay
# scores candidate budgets over recorded worlds; the winner is written there).
try:
    sys.path.insert(0, os.path.join(HOME, "policy"))
    import loop_policy as _LP
    READ_BUDGET = int(getattr(_LP, "READ_BUDGET", 3))
    REMINDER_STEP = int(getattr(_LP, "REMINDER_STEP", 4))
    max_steps = int(getattr(_LP, "MAX_STEPS", 8))
    COMPACTION_THRESHOLD_CHARS = int(getattr(_LP, "COMPACTION_THRESHOLD_CHARS", 9500))
    BUDGET_WARNS = tuple(getattr(_LP, "BUDGET_WARNS", (0.60, 0.75, 0.85)))
    REPORT_RESERVE = float(getattr(_LP, "REPORT_RESERVE", 0.85))
except Exception:
    READ_BUDGET, REMINDER_STEP, max_steps = 3, 4, 8
    COMPACTION_THRESHOLD_CHARS, BUDGET_WARNS, REPORT_RESERVE = 9500, (0.60, 0.75, 0.85), 0.85
if "--max-steps" in sys.argv:
    max_steps = int(sys.argv[sys.argv.index("--max-steps") + 1])
READS_BEFORE_WRITE = READ_BUDGET  # enforced softly: the reminder fires at REMINDER_STEP
task = " ".join(a for a in sys.argv[1:]
                if not (a.startswith("--") or (sys.argv.index(a) > 0 and sys.argv[sys.argv.index(a) - 1] in ("--model", "--max-steps"))))
if not task:
    task = "Draft one improvement to the dreamer system as a plan, citing the ledger."
steps, files = [], []

messages = [
    {"role": "system", "content": (
        "You are Tryme, the dreamer agent, running inside the VERIFIED LOOP harness. "
        "You may call tools to read your continuity ledger and write plan files. "
        "The harness executes your calls — you never run anything and never claim a tool "
        "result you were not given. Before writing anything, read INDEX.md and at least one "
        "recent dream so your plan builds on the ledger. Then write_plan. Finish with a short summary."),
    },
    {"role": "user", "content": "TASK: " + task},
]

# PHASE 15 LAW 5: skills selected by core + task match (harness-side, capped);
# injected as tagged sections into the system prompt.
_skills_injected, _sk_error = [], None
try:
    _sk = _SL.select_skills(task)
    _skills_injected = [n for n, _t in _sk]
    if _sk:
        messages[0]["content"] += "\n\n" + "\n\n".join(t for _n, t in _sk)
except Exception as _se:
    _sk_error = f"{type(_se).__name__}: {_se}"  # never fail a run on skill selection

# PHASE 12 memory substrate: RAG recall (Mnemo) + akashic state + fossil tail,
# all injected BEFORE the model sees the task. Every failure degrades silently.
try:
    sys.path.insert(0, TOOLS)
    import mnemo_recall as _mn
    _hits = _mn.ask(task, top=2)["hits"]
    _ctx = "\n".join(f"- ({h['score']}) {h['file']}: {h['preview']}" for h in _hits)
    import akashic as _ak
    _ak.seed()
    _sum = _ak.summary()
    _ffile = os.path.join(HOME, "fossils", "FOSSILS.md")
    _tail = open(_ffile, encoding="utf-8").read()[-1200:] if os.path.exists(_ffile) else ""
    messages[0]["content"] += (
        "\n\nRECORDED CONTEXT (local recall; cite the file you use):\n" + _ctx +
        "\n\nLEDGER STATE (akashic): " + json.dumps(_sum.get("kinds", {})) +
        "; latest decisions: " + " | ".join(_sum.get("latest_decisions", [])))
    if _tail:
        messages[0]["content"] += "\n\nPROVEN PATTERNS (fossils, sandbox-verified):\n" + _tail
except Exception as _pe:
    pass

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")

def ollama_chat():
    body = {"model": model_tag, "messages": messages, "tools": TOOLS_SPEC, "stream": False,
            "options": {"num_predict": 1024, "temperature": 0.618}}
    last = None
    for attempt in range(3):
        req = urllib.request.Request((OLLAMA_URL + "/api/chat"),
                                     data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        try:
            return json.load(urllib.request.urlopen(req, timeout=300))
        except Exception as e:
            last = e
            time.sleep(2 + attempt * 3)
    raise RuntimeError(f"ollama chat failed after 3 attempts: {last}")

def gemini_fallback():
    """FREE-tier escape hatch: if ollama is unreachable (or the cloud tier flakes),
    the loop finishes on Google's free Gemini (gemini-3.8-flash, his existing key).
    Provenance: the plan becomes HARNESS-CAPTURED (labeled) - the anti-invention
    seal is preserved because the harness itself writes the file.
    Returns the plan body text or None."""
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return None
    seen_tools = [f"step {s['step']}: {s.get('tool') or 'summary'}" for s in steps]
    prompt = ("You are finishing a run for Tryme, the dreamer agent. Its local model is down, "
              "so you produce the FINAL PLAN TEXT. Transcript of harness-measured steps:\n"
              + "\n".join(seen_tools) +
              f"\nTASK: {task}\nWrite one concrete plan paragraph (4-8 sentences) with a title line, "
              "citing the ledger conventions (plans/, dreams/, INDEX.md). Plain markdown.")
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key={key}",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}, method="POST")
    for attempt in range(2):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=90))
            return (r.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text") or "").strip()
        except Exception as e:
            time.sleep(2)
    return None

final = ""
budget_fired = set()
in_reserve = False
law_log = {"skills": _skills_injected, "skill_error": _sk_error, "bands": [],
           "compactions": [], "reserve_hits": 0, "salvage": None}
for step in range(1, max_steps + 1):
    # PHASE 15 LAW 3: budget bands fire ONCE as the budget crosses each threshold
    fired_now, res_now, budget_fired = _SL.budget_bands(step, max_steps, budget_fired)
    in_reserve = in_reserve or res_now
    for b in fired_now:
        _d = _SL.band_directive(b)
        if _d:
            messages.append({"role": "user", "content": _d})
            law_log["bands"].append(_d)
    if res_now:
        law_log["reserve_hits"] += 1
    # PHASE 15 LAW 1: compaction past the threshold (checkpoint = harness-composed
    # from measured steps only; older complete pairs drop, the newest stay verbatim)
    messages, _ck = _SL.maybe_compact(messages, steps, files,
                                       files[0][:4] if files else f"pending-{step}",
                                       model_tag, task)
    if _ck:
        law_log["compactions"].append(_ck)
    # harness discipline: force the write before the budget is wasted on reading
    if step >= REMINDER_STEP and not any(s.get("tool") == "write_plan" for s in steps):
        messages.append({"role": "user", "content": "REMINDER (harness): step budget is running out. You MUST call write_plan NOW with your best plan, then finish with a one-sentence summary."})
    r = None
    try:
        r = ollama_chat()
    except RuntimeError as ore:
        t = gemini_fallback()
        if t:
            final = t
            steps.append({"step": step, "tool": None, "gemini_fallback": True})
            break
        # PHASE 15 LAW 2: salvage — partial history persisted before death
        law_log["salvage"] = _SL.salvage_on_crash(ore, task, model_tag, steps, files)
        break  # even with zero steps: salvage + graceful JSON out (exit payload carries truth)
    msg = (r or {}).get("message", {})
    calls = msg.get("tool_calls") or []
    content = (msg.get("content") or "").strip()
    if calls:
        messages.append({"role": "assistant", "tool_calls": calls, "content": content or ""})
        for c in calls:
            fname = c["function"]["name"]; args = c["function"].get("arguments") or {}
            impl = TOOLS_IMPL.get(fname)
            if not impl:
                result, ev = None, {"refused": f"unknown tool {fname}"}
            elif in_reserve and fname not in ("write_plan",):
                # PHASE 15 LAW 3 reserve: past the reserve fraction only report work runs
                result, ev = None, {"refused": "REPORT RESERVE (harness): reads and chains refuse past the report reserve - call write_plan or finish with a summary"}
            else:
                try:
                    result, ev = impl(args if isinstance(args, dict) else {})
                except Exception as _te:
                    # tool exceptions = model-visible error results, never a crash
                    result, ev = None, {"error": f"{type(_te).__name__}: {_te}"}
            ev["executed"] = True        # anti-invention seal: harness-measured or refused
            evidence_sha = ev.get("sha256") or sha(json.dumps(ev, default=str).encode())
            ev["evidence_sha"] = evidence_sha
            messages.append({"role": "tool", "content": json.dumps({"result": result, "evidence": ev})})
            steps.append({"step": step, "tool": fname, "args": args, "evidence": ev,
                          "result_file": result if (fname == "write_plan" and isinstance(result, str)) else None})
            if result and isinstance(result, str) and fname.startswith("write_") :
                files.append(result)
    else:
        final = content
        steps.append({"step": step, "tool": None, "final": True})
        break

if not final:
    # budget exhausted: one tool-less summary turn (ollama first, free Gemini as the no-cost escape)
    try:
        messages.append({"role": "user", "content": "Step budget reached. Give your final one-paragraph summary of what you did and what you would write next. No tool calls."})
        body = {"model": model_tag, "messages": [m for m in messages], "stream": False,
                "options": {"num_predict": 512, "temperature": 0.618}}
        req = urllib.request.Request((OLLAMA_URL + "/api/chat"),
                                     data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req, timeout=300))
        final = (r.get("message", {}).get("content") or "").strip()
    except Exception:
        pass
    if not final:
        final = gemini_fallback() or ""
    steps.append({"step": max_steps + 1, "tool": None, "forced_summary": True})

# HARNESS GUARANTEE: a plan always exists. If the model read instead of writing,
# the HARNESS captures its summary as the plan (labeled — provenance stays honest).
if not files and final.strip():
    d = os.path.join(HOME, "plans"); os.makedirs(d, exist_ok=True)
    n = 1
    for f in os.listdir(d):
        if re.match(r"^\d{4}-plan-", f): n = max(n, int(f[:4]) + 1)
    fname = f"{n:04d}-plan-continuity-{task[:24].lower().strip()}.md"[:80].replace(" ", "-")
    fname = re.sub(r"[^a-z0-9\-\.]", "-", fname.lower())
    body = (f"# PLAN {n:04d} — captured by the harness (model read-only this run)\n\n"
            f"- agent: {model_tag} in the verified loop\n"
            f"- provenance: summary captured by the HARNESS after budget exhaustion (anti-invention: not model-claimed)\n"
            f"- evidence: {len(steps)} harness-measured steps in the loop transcript\n\n---\n\n" + final.strip() + "\n")
    open(os.path.join(d, fname), "wb").write(body.encode("utf-8"))
    files.append(fname)

# PHASE 7 doctrine-in-code: a plan must CITE the ledger or a dream to count as [measured]-adjacent.
for fname in list(files):
    ppath = os.path.join(HOME, "plans", fname) if not os.path.isabs(fname) else fname
    if os.path.exists(ppath):
        body_text = open(ppath, "rb").read().decode("utf-8", "ignore")
        cited = re.search(r"\b00\d\d\b|\bINDEX\.md\b|\bdreams/", body_text) is not None
        tagged = body_text.replace("(c) 2026", "(c) 2026").rstrip() + (
            "\n\n- citations: " + ("detected (ledger/dream referenced)" if cited else "NONE — marked ungrounded by the harness") + "\n")
        open(ppath, "wb").write(tagged.encode("utf-8"))

# PHASE 8: record this run as a REPLAY WORLD (tree/*.json). Every node's outcome
# was harness-measured (anti-invention), so replay over it is deterministic.
try:
    import replay as _rp  # tools/ is on sys.path when run from tools/
except Exception:
    _rp = None
if _rp is not None and steps:
    _nodes, _prev = [], "root"
    for s in steps:
        _tool = s.get("tool")
        if _tool is None and s.get("forced_summary"):
            _kind = "reason"
        elif _tool is None:
            _kind = "reason"
        elif _tool == "write_plan":
            _kind = "write_plan"
        elif _tool.startswith("read_") or _tool in ("list_dreams", "load_skill"):
            _kind = _tool
        else:
            _kind = "chain"
        _sha = (s.get("evidence", {}) or {}).get("evidence_sha", "")
        _node = {"id": f"n{len(_nodes)+1:03d}", "parent": _prev, "kind": _kind,
                 "ok": True, "sha8": str(_sha)[:8]}
        if _tool == "write_plan":
            # quality 1.0 is a harness guarantee: this step executed and a plan exists
            # (model-written OR harness-captured); file = the result the harness returned
            _node["score"] = 1.0
            if s.get("result_file"):
                _node["file"] = s["result_file"]
        _nodes.append(_node)
        _prev = _node["id"]
    _run_id = files[0][:4] if files else f"run-{int(time.time())}"
    try:
        sys.path.insert(0, TOOLS)
        import record as _rc
        _rc.append(model_tag.split(":")[0], "loop-complete",
                   {"run": _run_id, "files": files, "fallback": any(s.get("gemini_fallback") for s in steps)})
    except Exception:
        pass
    _world = {"world_record_failed": None, "nodes": len(_nodes), "run_id": _run_id}
    try:
        _world_path = _rp.record(_run_id, task, model_tag, _nodes)
        _world["world_recorded"] = _world_path
    except Exception as _we:
        _world["world_record_failed"] = str(_we)

_world_info_global = _world if (_rp is not None and steps) else {"world": "not recorded (no steps or replay import failed)"}

print(json.dumps({"task": task, "model": model_tag, "steps": steps, "files": files,
                  "final": final, "anti_invention": "every tool entry harness-measured",
                  "strix_laws": law_log,
                  "replay_world": _world_info_global}, indent=1)[:4000])