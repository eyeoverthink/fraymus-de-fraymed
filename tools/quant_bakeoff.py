#!/usr/bin/env python3
"""quant_bakeoff.py — same-prompt measured comparison across dreamer tags (#2).

Fixed seed prompts, fixed generation params, every run recorded to
chains/bakeoff.record.jsonl (house Chain): {tag, seed, temp, prompt_sha,
response_sha, latency_s}. Raw outputs are the record; NO invented scores.
A --judge pass can be added later; until then the bakeoff is an honest corpus,
not a verdict. Runs ONLY on tags the operator names — spending a cloud-tier tag
or loading local weights is an explicit act.

Usage:
  python quant_bakeoff.py --tags fraynix-dreamer-ultimate:8b,fraynix-ultimate:120b \
      --prompts prompts.txt --seed 42 [--temp 0.8] [--rounds 1]
"""
import argparse
import hashlib
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "F:/ARENA")

OLLAMA = "http://127.0.0.1:11434/api/generate"


def gen(model, prompt, seed, temp, timeout=1800):
    body = {"model": model, "prompt": prompt, "stream": False,
            "options": {"seed": seed, "temperature": temp}}
    req = urllib.request.Request(OLLAMA, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as r:
        resp = json.loads(r.read()).get("response", "")
    return resp, round(time.time() - t0, 2)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tags", required=True, help="comma-separated ollama tags")
    ap.add_argument("--prompts", required=True, help="path; '---' separates prompts")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--temp", type=float, default=0.8)
    ap.add_argument("--rounds", type=int, default=1)
    a = ap.parse_args(argv)

    raw = open(a.prompts, encoding="utf-8").read()
    prompts = [p.strip() for p in raw.split("\n---\n") if p.strip()]
    from abstract.chain import Chain
    chp = os.path.join(os.path.dirname(HERE), "chains", "bakeoff.record.jsonl")
    os.makedirs(os.path.dirname(chp), exist_ok=True)
    ch = Chain(chp)
    tags = [t.strip() for t in a.tags.split(",") if t.strip()]
    n = 0
    for pi, p in enumerate(prompts):
        psha = hashlib.sha256(p.encode()).hexdigest()[:16]
        for tag in tags:
            for rnd in range(a.rounds):
                try:
                    s = f"{a.seed}+{rnd}"
                    resp, lat = gen(tag, p, seed=abs(hash(s)) % (2**31), temp=a.temp)
                    rec = {"prompt_sha": psha, "prompt_i": pi, "tag": tag, "round": rnd,
                           "seed_note": s, "temp": a.temp, "latency_s": lat,
                           "response_sha": hashlib.sha256(resp.encode()).hexdigest()[:16],
                           "response_head": resp[:400]}
                    print(json.dumps(rec, indent=1))
                    ch.append("bakeoff-run", rec)
                    n += 1
                except Exception as e:
                    print(f"FAIL {tag} prompt#{pi}: {type(e).__name__} {str(e)[:120]}")
    print(f"bakeoff: {n} runs recorded -> {chp}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))