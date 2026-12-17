#!/usr/bin/env python3
"""dream_triage.py — tier routing for the dreamer (owner directive #1, 2026-11-02).

Draft on the small local organ, escalate only where it matters:

  1. draft via DRAFT_MODEL (local 8b) — the draft must end its output with a
     self-assessment line  CONF: <0..1>
  2. escalation when: conf < THRESHOLD, or the prompt is HIGH-STAKES
     (identity / memory / repair / protocol topics — stakes words, not model names)
  3. the deep model receives the draft AS MATERIAL (never discarded) and produces
     the final dream

Every decision record is engine-stamped: which tier answered, which models, the
reason (low-conf/stakes/deep-only), the measured clock at decision time. Honesty:
an escalated dream SAYS it was escalated; triage never silently spends the 120b.

The escalation CALL is never fired here without --allow-escalate (spending the
deep tier is the operator's resource); tools default to decision-only.

Usage:
  python dream_triage.py --prompt-file p.txt [--out out.json] [--allow-escalate]
Records land in chains/triage.record.jsonl (house Chain, locked append).
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "F:/ARENA")

import clock_honesty  # noqa: E402

OLLAMA = "http://127.0.0.1:11434/api/generate"
_CFG = {}
try:
    _CFG = json.load(open(os.path.join(HERE, "dreamer_config.json"), encoding="utf-8"))
except Exception:
    _CFG = {}  # config optional; defaults are the measured box values
DRAFT_MODEL = _CFG.get("draft_model", "fraynix-dreamer-ultimate:8b")
DEEP_MODEL = _CFG.get("deep_model", "fraynix-ultimate:120b")   # config, not a condition
THRESHOLD = float(_CFG.get("threshold", 0.7))
HIGH_STAKES_WORDS = ("identity", "memory", "repair", "protocol", "chain",
                     "continuity", "roster", "law", "clock", "guardrail")
MAX_DRAFT_CHARS = 20000


def gen(model, prompt, seed=None, timeout=300):
    body = {"model": model, "prompt": prompt, "stream": False}
    if seed is not None:
        body["seed"] = seed
    req = urllib.request.Request(OLLAMA, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read()).get("response", "")


def parse_conf(text):
    import re
    m = re.search(r"CONF:\s*([01](?:\.\d+)?)\s*$", text.strip(), re.M | re.I)
    try:
        return max(0.0, min(1.0, float(m.group(1)))) if m else None
    except ValueError:
        return None


def stakes(prompt):
    low = prompt.lower()
    return [w for w in HIGH_STAKES_WORDS if w in low]


def decide(prompt, conf, staked):
    if staked:
        return "high-stakes", True
    if conf is None:
        return "no-conf-stated", True     # a draft that cannot self-assess is suspect
    if conf < THRESHOLD:
        return "low-conf", True
    return "draft-sufficient", False


DRAFT_PREAMBLE = """You are drafting a dream for the Fraymus dreamer.
Draft the dream, then on the LAST line print exactly:
CONF: <number 0..1>   (your honest confidence this draft deserves the full organ)
Confidence law: an unmeasurable clock is SUSPECT; an unassessed draft is suspect too.
"""


def run(prompt_path, out_path=None, allow_escalate=False, seed=None):
    prompt = open(prompt_path, encoding="utf-8").read()[:MAX_DRAFT_CHARS]
    rec = {"prompt_sha": hashlib.sha256(prompt.encode()).hexdigest()[:16],
           "measured_clock": clock_honesty.check()}
    draft = gen(DRAFT_MODEL, DRAFT_PREAMBLE + prompt, seed=seed)
    conf = parse_conf(draft)
    staked = stakes(prompt)
    reason, escalate = decide(prompt, conf, bool(staked))
    rec.update({"draft_model": DRAFT_MODEL, "conf": conf, "stakes": staked,
                "decision": reason, "escalated": False, "seed": seed})
    rec["draft_sha"] = hashlib.sha256(draft.encode()).hexdigest()[:16]

    if escalate and allow_escalate:
        deep = gen(DEEP_MODEL,
                   "Upgrade this draft into the final dream using the draft as material.\n\n"
                   "DRAFT:\n" + draft + "\n\nCONTEXT:\n" + prompt, seed=seed)
        rec.update({"escalated": True, "deep_model": DEEP_MODEL,
                    "final_sha": hashlib.sha256(deep.encode()).hexdigest()[:16],
                    "final": deep, "tier_used": DEEP_MODEL})
    else:
        rec["tier_used"] = DRAFT_MODEL
    rec["draft"] = draft if len(draft) < 8000 else draft[:8000]

    from abstract.chain import Chain
    chp = os.path.join(os.path.dirname(HERE), "chains", "triage.record.jsonl")
    os.makedirs(os.path.dirname(chp), exist_ok=True)
    rec["chain_sha"] = Chain(chp).append("dream-triage", {
        k: rec[k] for k in ("prompt_sha", "draft_sha", "conf", "stakes", "decision",
                            "escalated", "tier_used", "measured_clock", "seed")
    })[:8]

    payload = json.dumps(rec, indent=1)
    if out_path:
        open(out_path, "w", encoding="utf-8").write(payload)
    print(payload)
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--out")
    ap.add_argument("--allow-escalate", action="store_true")
    ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args(argv)
    return run(a.prompt_file, a.out, a.allow_escalate, a.seed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))