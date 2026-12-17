#!/usr/bin/env python3
"""strix_laws.py — PHASE 15: the five Strix laws ported into the Tryme stack.

Source law (reverse-engineered 2026-10-30 from usestrix/strix, corpus readout in
hermes scratch strix_readout.md):
  1. EXHAUSTIVE COMPACTION  (strix/llm/compaction.py:96-143 + _open_calls_at:198)
     - checkpoint is composed by the HARNESS from measured steps only (never
       model-reported), values verbatim, dead ends preserved; the split is only
       ever made between complete assistant-tool-call/tool-result pairs.
  2. SALVAGE ON CRASH       (strix/core/execution.py:199-219)
     - a crashed run's partial history is persisted so the revived agent loses
       nothing.
  3. BUDGET PHASES + RESERVE (strix/core/hooks.py:116-158, 441-450)
     - warning bands injected into the next request at 70/85/95% of budget;
       the last RESERVE fraction is for the report only (reads refused).
  4. BOUNDED TOOL OUTPUTS + SPILL (strix/agents/factory.py:151-162 + output_store)
     - oversized results arrive head+tail; the FULL text is spilled to disk with
       its sha256, and the tool result names the spill path to read back.
  5. SKILLS AS TEMPLATES IN THE PROMPT (strix/skills/__init__.py:38-65, prompt.py:24-97)
     - markdown skills with frontmatter; user dirs shadow builtins; on-demand
       inline load; task-described selection; a small cap per agent.

Anti-invention is preserved everywhere: only harness-measured facts enter
checkpoints/spills; every written artifact carries a sha256 (and 8-char short).
Zero non-stdlib deps except jinja2 (already present, 3.1.6) for the template flag.
"""
import json, os, re, time, hashlib, sys

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# test-override root so selftest artifacts never land in the real repo tree
_ROOT = os.environ.get("STRIX_LAWS_ROOT") or HOME
TREE = os.path.join(_ROOT, "tree")
SPILL = os.path.join(TREE, "spill")
CKPT = os.path.join(TREE, "checkpoints")
SALVAGE = os.path.join(TREE, "salvage")
SKILLS_BUILTIN = os.path.join(HOME, "skills")

# ── LAW 4: bounded outputs with spill ─────────────────────────────────────
def sha(b): return hashlib.sha256(b).hexdigest()

def bound_result(text, name, *, max_lines=None, max_chars=None, spill_writer=None):
    """Cap a tool result before it enters the transcript; spill the full text.

    Returns (bounded_text, evidence_dict). The evidence carries the spill path +
    sha256 so the model can read the full text back (and the transcript can
    prove what was actually read).
    """
    text = text if isinstance(text, str) else json.dumps(text, default=str)
    max_lines = int(max_lines or _policy("BOUNCE_MAX_LINES", 48))
    max_chars = int(max_chars or _policy("BOUNCE_MAX_CHARS", 4000))
    lines = text.splitlines() or [""]
    spilled = None
    if len(lines) > max_lines or len(text) > max_chars:
        head = lines[: max_lines // 2]
        tail = lines[-(max_lines - len(head) - 1) :] if max_lines - len(head) - 1 > 0 else []
        omitted = len(lines) - len(head) - len(tail)
        body = (f"[{name}] {len(lines)} lines -> head {len(head)}/tail {len(tail)}, {omitted} omitted\n"
                + "\n".join(head)
                + f"\n... {omitted} lines spilled to disk; read them back from the spill file ...\n"
                + "\n".join(tail))
        try:
            os.makedirs(SPILL, exist_ok=True)
            fname = f"{sha(text.encode())[:8]}-{re.sub(r'[^a-z0-9_-]+', '-', name)[:32]}.txt"
            fpath = os.path.join(SPILL, fname)
            if spill_writer is not None:
                spill_writer(fpath, text)
            else:
                open(fpath, "wb").write(text.encode("utf-8"))
            spilled = {"spill_file": os.path.relpath(fpath, HOME), "sha256": sha(text.encode()),
                       "bytes": len(text.encode("utf-8"))}
        except Exception:
            spilled = {"spill_failed": True}
    else:
        body = f"[{name}] " + text
    ev = {}
    if spilled:
        ev["spilled"] = spilled
    return body, ev

# ── LAW 3: budget phases + report reserve ─────────────────────────────────
def budget_bands(step, max_steps, fired):
    """Laws fire ONCE as the budget crosses each threshold.

    fired: set of thresholds already injected this run. A step that jumps past
    two thresholds fires both (in threshold order). Returns
    (fired_now, in_reserve, new_fired).
    """
    warn_pcts = tuple(_policy("BUDGET_WARNS", (0.60, 0.75, 0.85)))
    reserve_p = float(_policy("REPORT_RESERVE", 0.85))
    frac = (step - 1) / float(max(max_steps, 1))
    fired_now = [w for w in warn_pcts if frac >= w and w not in fired]
    new_fired = set(fired) | set(fired_now)
    return fired_now, frac >= reserve_p, new_fired

def band_directive(band_pct):
    if band_pct == 0.60:
        return "BUDGET BAND 60% (harness): past half budget - start converging toward write_plan."
    if band_pct == 0.75:
        return "BUDGET BAND 75% (harness): call write_plan THIS turn if you have not yet."
    if band_pct == 0.85:
        return ("BUDGET BAND 85% (harness): reserve is in force - reads refuse from now on; "
                "call write_plan or finish with a summary. The report keeps this budget.")
    return None

# ── LAW 1: exhaustive compaction ──────────────────────────────────────────
_CHECKPOINT_SECTIONS = (
    "## Objective",
    "## Findings & Facts (verbatim values)",
    "## Ledger State",
    "## Work State",
    "## Failed Attempts & Dead Ends",
    "## Next Move",
    "## Relevant Files",
)

def _step_facts(step):
    """One line per harness-measured step. Verbatim, never merged (the law)."""
    tool = step.get("tool")
    if tool is None:
        tag = "reason/summary" if not step.get("forced_summary") else "forced-summary"
    elif tool == "write_plan":
        tag = f"write_plan -> {step.get('result_file')}"
    else:
        tag = f"{tool} args={json.dumps(step.get('args', {}), default=str)[:120]}"
    ev = step.get("evidence", {}) or {}
    bits = []
    if ev.get("sha256"):
        bits.append(f"sha256={ev['sha256'][:16]}")
    if ev.get("bytes"):
        bits.append(f"bytes={ev['bytes']}")
    if ev.get("refused"):
        bits.append(f"REFUSED={ev['refused']}")
    if ev.get("error"):
        bits.append(f"ERROR={ev['error']}")
    if ev.get("spilled"):
        bits.append(f"spill={ev['spilled'].get('spill_file')}")
    return f"- step {step.get('step')}: {tag}" + (f" [{'; '.join(bits)}]" if bits else "")

def checkpoint_md(task, model_tag, steps, files):
    dead_ends = [s for s in steps if (s.get("evidence", {}) or {}).get("refused")
                 or (s.get("evidence", {}) or {}).get("error")]
    wrote = any(s.get("tool") == "write_plan" for s in steps)
    comp = (f"# conversation-checkpoint {time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}\n\n"
            f"## Objective\nExhaust the loop budget productively for: {task} (model {model_tag})\n\n"
            f"## Findings & Facts (verbatim values)\n"
            + "\n".join(_step_facts(s) for s in steps) + "\n\n"
            f"## Ledger State\nfiles written so far: {json.dumps(files)}\n\n"
            f"## Work State\n- Completed: {len(steps)} harness-measured steps\n"
            f"- Active: {'plan WRITTEN' if wrote else 'plan NOT yet written'}\n"
            f"- Blocked: {'none' if not dead_ends else f'{len(dead_ends)} refused/errored calls (listed under dead ends)'}\n\n"
            f"## Failed Attempts & Dead Ends\n"
            + ("\n".join(_step_facts(s) for s in dead_ends) if dead_ends else "(none)") + "\n\n"
            f"## Next Move\n{'finish with a summary' if wrote else 'write the plan NOW (reserve is in force)'}\n\n"
            f"## Relevant Files\n" + "\n".join(f"- {f}" for f in (files or ["(none yet)"])))
    return comp

def maybe_compact(messages, steps, files, run_id, model_tag, task):
    """Compaction threshold law: replace OLDER complete step-pairs with a checkpoint.

    Returns (messages, checkpoint_relpath|None). Splits ONLY between complete
    assistant-tool_calls / tool-result pairs, and always keeps the last
    KEEP_RECENT_PAIRS exchanges verbatim.
    """
    threshold = int(_policy("COMPACTION_THRESHOLD_CHARS", 9500))
    keep_recent = int(_policy("KEEP_RECENT_PAIRS", 2))
    total = sum(len(str(m.get("content", ""))) for m in messages)
    if total <= threshold:
        return messages, None
    # collect compactable step blocks: [(assistant_idx, tool_idxs...)] in order
    blocks, i = [], 0
    while i < len(messages):
        m = messages[i]
        if m.get("role") == "assistant" and m.get("tool_calls"):
            j = i + 1
            pair = [i]
            while j < len(messages) and messages[j].get("role") == "tool":
                pair.append(j); j += 1
            blocks.append(pair)
            i = j
        else:
            i += 1
    if len(blocks) <= keep_recent:
        return messages, None
    comp_blocks = blocks[:-keep_recent]  # never the most recent pairs
    drop = set()
    for pair in comp_blocks:
        drop.update(pair)  # WHOLE pairs drop: never orphan a tool result
    ck_dir = os.path.join(TREE, "checkpoints")
    os.makedirs(ck_dir, exist_ok=True)
    ck_name = f"{re.sub(r'[^A-Za-z0-9_-]+', '-', str(run_id))[:24]}-ck{len(comp_blocks)}-{int(time.time())%100000}.json"
    ck_path = os.path.join(ck_dir, ck_name)
    md = checkpoint_md(task, model_tag, steps, files)
    data = {"checkpoint": md, "sections": _CHECKPOINT_SECTIONS,
            "replaced_pairs": len(comp_blocks), "law": "exhaustive-verbatim-deadends-preserved",
            "sha256": sha(md.encode())}
    open(ck_path, "wb").write(json.dumps(data, indent=1).encode("utf-8"))
    rel = os.path.relpath(ck_path, _ROOT)
    new_messages = []
    for idx, m in enumerate(messages):
        if idx in drop:
            if idx == comp_blocks[0][0]:
                ck_rel = os.path.relpath(ck_path, HOME)
                new_messages.append({"role": "user",
                                     "content": (f"[CHECKPOINT {ck_rel} (sha8 {sha(md.encode())[:8]})]: older "
                                                 "harness-measured steps compacted here. Law: EXHAUSTIVE, "
                                                 "verbatim, dead ends preserved - do not retry refused calls; "
                                                 "continue from Next Move.")})
            continue
        new_messages.append(m)
    # a compaction may not orphan a trailing tool pair: verify every remaining
    # assistant tool-call is still followed by its pair; if not, fail closed by
    # returning the ORIGINAL messages (compaction skipped, still measured).
    for k, m in enumerate(new_messages):
        if m.get("role") == "assistant" and m.get("tool_calls"):
            if not (k + 1 < len(new_messages) and new_messages[k + 1].get("role") == "tool"):
                return messages, {"skipped": "pair-integrity"}
    return new_messages, rel

# ── LAW 2: salvage on crash ───────────────────────────────────────────────
def salvage_on_crash(exc, task, model_tag, steps, files):
    os.makedirs(SALVAGE, exist_ok=True)
    path = os.path.join(SALVAGE, f"salvage-{int(time.time())}.json")
    payload = {"error_class": type(exc).__name__, "error": str(exc)[:400],
               "task": task, "model": model_tag, "steps": steps, "files": files,
               "law": "salvage-on-crash: revived agent loses nothing (strix execution.py:199)"}
    open(path, "wb").write(json.dumps(payload, indent=1, default=str).encode("utf-8"))
    return path

# ── LAW 5: skills as prompt templates with shadowing ──────────────────────
_FM = re.compile(r"^---\s*[\r\n]+(?P<body>.*?)[\r\n]+---\s*[\r\n]+", re.DOTALL)

def _parse_yamlish(fm):
    out = {}
    for line in fm.splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            out[k.strip()] = v.strip().strip('"\'')
    return out

def parse_skill(path):
    raw = open(path, "rb").read().decode("utf-8", "ignore")
    m = _FM.match(raw)
    meta = _parse_yamlish(m.group("body")) if m else {}
    body = raw[m.end():] if m else raw
    return meta, body

def skill_search_dirs():
    """User dirs shadow builtins (highest precedence first)."""
    dirs = []
    extra = os.environ.get("TRYME_SKILLS_EXTRA")
    if extra:
        for d in extra.split(os.pathsep):
            if os.path.isdir(d):
                dirs.append(d)
    user = os.path.join(HOME, "skills-user")
    if os.path.isdir(user):
        dirs.append(user)
    if os.path.isdir(SKILLS_BUILTIN):
        dirs.append(SKILLS_BUILTIN)
    return dirs

def iter_skills():
    seen = set()
    for sdir in skill_search_dirs():
        for root, _dirs, fns in os.walk(sdir):
            for fn in sorted(fns):
                if not fn.endswith(".md") or fn.startswith("_"):
                    continue
                rel = os.path.relpath(os.path.join(root, fn), sdir)
                rel_norm = rel.replace("\\", "/").lower()
                if rel_norm in seen:
                    continue  # shadowed by a higher-precedence dir
                seen.add(rel_norm)
                yield os.path.join(root, fn), rel_norm

def _render(body, ctx):
    if "{{" not in body:
        return body
    try:
        import jinja2
        return jinja2.Environment(autoescape=False, undefined=jinja2.Undefined).from_string(body).render(**ctx)
    except Exception:
        return body  # never fail a run on a template typo (anti-trap, readout R1)

def select_skills(task, *, is_write_stage=True):
    """Always-on core + task-matched extras; total cap SKILL_CAP. Returns [(full_name, text)]."""
    core = [s.strip().lower() for s in str(_policy("CORE_SKILLS", "scan_modes/loop")).split(",") if s.strip()]
    cap = int(_policy("SKILL_CAP", 2))
    ctx = {"task": task, "max_steps": _policy("MAX_STEPS", 8), "read_budget": _policy("READ_BUDGET", 3)}
    out, seen = [], set()
    for path, rel in iter_skills():
        name = rel[:-3]
        cat, _sep, stem = name.partition("/")
        full = (cat + "/" + stem) if (cat and stem) else name
        if (cat and stem) and cat == "tooling":
            continue
        want = full in core
        meta = None
        if not want and is_write_stage:
            meta, body = parse_skill(path)
            d = str(meta.get("description", "")).lower() + " " + name.lower()
            toks = set(re.findall(r"[a-z]{4,}", task.lower()))
            want = len([w for w in toks if w in d]) >= 2
        if want and name not in seen:
            if meta is None:
                meta, body = parse_skill(path)
            txt = f"<skill:{full}>\n" + _render(body, ctx).strip() + f"\n</skill:{full}>"
            out.append((full, txt))
            seen.add(name)
        if len(out) >= cap:
            break
    return out

def skill_inline(name):
    """load_skill on demand: return the body (bounded) or None."""
    for path, rel in iter_skills():
        if rel[:-3] == name:
            meta, body = parse_skill(path)
            return _render(body, {"task": "", "max_steps": _policy("MAX_STEPS", 8),
                                  "read_budget": _policy("READ_BUDGET", 3)}).strip()
    return None

# ── policy reader (the seam) ──────────────────────────────────────────────
def _policy(key, default):
    try:
        sys.path.insert(0, os.path.join(HOME, "policy"))
        import loop_policy as _lp
        return getattr(_lp, key, default)
    except Exception:
        return default

# ── selftest ──────────────────────────────────────────────────────────────
def _selftest():
    evd = []
    ok = True
    def label(name, cond, extra=""):
        nonlocal ok
        evd.append(f"{'PASS' if cond else 'FAIL'} {name} {extra}")
        ok = ok and cond

    # LAW 4: bound + spill
    big = "\n".join(f"line{i:03d} payload" for i in range(200))
    b, sp = bound_result(big, "test-read")
    label("bound+spill", len(b) < 6000 and sp.get("spilled")
          and os.path.exists(os.path.join(_ROOT, sp["spilled"]["spill_file"])),
          f"bounded={len(b)}B")
    # LAW 3: with MAX_STEPS=8 - bands fire at steps 6/7/8, reserve at step 8
    fired = set()
    seq = []
    for s in range(1, 9):
        now, in_res, fired = budget_bands(s, 8, fired)
        seq.append((s, now, in_res))
    fired_at = [s for s, now, _ in seq if now]
    label("bands-fire-once", fired_at == [6, 7, 8], f"fired_at={fired_at}")
    label("reserve-last-step", seq[-1][2] is True and seq[4][2] is False, f"res@8={seq[-1][2]}")
    # LAW 1: compaction - old pairs drop whole, last pairs verbatim, integrity held
    msgs = [{"role": "system", "content": "sys-prompt-" + "x" * 2000}]
    for i in range(9):
        msgs.append({"role": "assistant", "tool_calls": [{"function": {"name": "read_dream", "arguments": {"name": "d"}}}], "content": ""})
        msgs.append({"role": "tool", "content": "RESULT-" + "y" * 1500})
    steps = [{"step": i + 1, "tool": "read_dream", "args": {"name": "d"},
              "evidence": {"sha256": "ab" * 32, "bytes": 1500 + i}} for i in range(9)]
    new_msgs, ck = maybe_compact(list(msgs), steps, [], "selftest", "m", "t")
    pairs = [k for k, m in enumerate(new_msgs) if m.get("role") == "assistant" and m.get("tool_calls")]
    intact = all(new_msgs[k + 1].get("role") == "tool" for k in pairs)
    verbatim = new_msgs[-1].get("content") == msgs[-1].get("content")
    ck_ok = isinstance(ck, str) and os.path.exists(os.path.join(_ROOT, ck))
    label("compact-old-pairs-drop", len(pairs) <= 2 and verbatim and intact and ck_ok,
          f"pairs_left={len(pairs)} ck={ck}")
    if ck_ok:
        payload = json.load(open(os.path.join(_ROOT, ck), encoding="utf-8"))
        label("checkpoint-law", payload.get("replaced_pairs", 0) >= 5
              and payload.get("law") == "exhaustive-verbatim-deadends-preserved",
              f"replaced={payload.get('replaced_pairs')}")
    # dead ends preserved in the checkpoint (the law: never merged, never dropped)
    steps_de = steps[:3] + [{"step": 4, "tool": "read_dream", "args": {}, "evidence": {"refused": "x"}}]
    md_de = checkpoint_md("t", "m", steps_de, [])
    label("deadends-preserved", "REFUSED=x" in md_de, "")
    # LAW 2: salvage
    sp_path = salvage_on_crash(RuntimeError("boom"), "t", "m", steps[:2], [])
    label("salvage", os.path.exists(sp_path), os.path.basename(sp_path))
    # LAW 5: selection + inline + shadowing
    sk = select_skills("read the ledger and write an improvement plan citing INDEX.md")
    label("skills-select", 1 <= len(sk) <= int(_policy("SKILL_CAP", 2)), f"{[n for n, _ in sk]}")
    body = skill_inline("scan_modes/loop")
    label("skill-inline", bool(body) and "{{" not in body, f"len={len(body or '')}")
    shadow_root = os.path.join(_ROOT, "_shadowtest")
    sa = os.path.join(shadow_root, "analysis")
    os.makedirs(sa, exist_ok=True)
    open(os.path.join(sa, "counterevidence.md"), "wb").write(
        b"---\nname: c\ndescription: SHADOW-CANARY\n---\nSHADOW-WINS")
    prev = os.environ.get("TRYME_SKILLS_EXTRA")
    os.environ["TRYME_SKILLS_EXTRA"] = shadow_root
    try:
        inline = skill_inline("analysis/counterevidence")
        label("skill-shadowing", inline and inline.startswith("SHADOW-WINS"),
              f"got={ (inline or '')[:12] }")
    finally:
        if prev is None:
            os.environ.pop("TRYME_SKILLS_EXTRA", None)
        else:
            os.environ["TRYME_SKILLS_EXTRA"] = prev
    return ok, evd

if __name__ == "__main__":
    good, ev = _selftest()
    print("\n".join(ev))
    print("STRIX-LAWS SELFTEST:", "ALL_PASS" if good else "FAIL")
    sys.exit(0 if good else 1)