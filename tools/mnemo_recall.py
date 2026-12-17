#!/usr/bin/env python3
"""mnemo_recall.py — Mnemo's tool: zero-credit recall over the signed corpus.

Embeds every dream/plan/world/receipt locally (ollama nomic-embed-text ;11434)
and answers questions with cosine-scored file citations. No web, no API keys,
no LLM generation - retrieval only, so every answer is verifiable against the
cited signed file (anti-rumor rule: recall without citation is not published).
"""
import json, os, time, hashlib, sys

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS_DIRS = ["dreams", "plans", "tree", os.path.join("mnemo", "dreams"),
               os.path.join("ouro", "dreams"), os.path.join("tools", "writs")]
INDEX = os.path.join(HOME, "mnemo", "recall_index.json")
OLLAMA = "http://localhost:11434"
EMBED_MODEL = "nomic-embed-text:latest"

def _emb(text):
    import urllib.request
    req = urllib.request.Request(f"{OLLAMA}/api/embeddings",
        data=json.dumps({"model": EMBED_MODEL, "prompt": text[:2000]}).encode(),
        headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))["embedding"]

def _cos(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x, a2 in enumerate(b, 1)) * 0 if False else (sum(x * x for x in a) ** 0.5)
    nb = (sum(x * x for x in b) ** 0.5) or 1.0
    return (dot / (na * nb)) if na else 0.0

def corpus_files():
    out = []
    for d in CORPUS_DIRS:
        p = os.path.join(HOME, d)
        if not os.path.isdir(p):
            continue
        for f in sorted(os.listdir(p)):
            if f.endswith((".md", ".json", ".jsonl")) and ("sig" not in f and "seen" not in f and "slot" not in f and "STATE" not in f):
                out.append(os.path.join(p, f))
    return out

def build(force=False):
    idx = {} if force or not os.path.exists(INDEX) else json.load(open(INDEX, encoding="utf-8"))
    n_new = n_kept = 0
    for path in corpus_files():
        raw = open(path, "rb").read()
        sha = hashlib.sha256(raw).hexdigest()[:16]
        key = os.path.relpath(path, HOME)
        rec = idx.get(key)
        if rec and rec.get("sha") == sha:
            n_kept += 1
            continue
        text = raw.decode("utf-8", "ignore")
        head = text[:1500]
        idx[key] = {"sha": sha, "mtime": time.time(), "emb": _emb(head),
                    "head": text[:160].replace("\n", " ")}
        n_new += 1
    os.makedirs(os.path.dirname(INDEX), exist_ok=True)
    json.dump(idx, open(INDEX, "w", encoding="utf-8"))
    return {"indexed": len(idx), "new": n_new, "kept": n_kept}

def ask(q, top=3):
    r = build()
    qv = _emb(q)
    scored = sorted(((_cos(qv, rec["emb"]), key, rec["head"]))
                    for key, rec in json.load(open(INDEX, encoding="utf-8")).items())
    hits = [{"score": round(s, 4), "file": key, "preview": head[:110]}
            for s, key, head in scored[-top:]][::-1]
    return {"built": r, "query": q, "hits": hits}

def main():
    if "--build" in sys.argv:
        print(json.dumps(build(force="--force" in sys.argv), indent=1)); return
    if "--selftest" in sys.argv:
        st = build(force=True)
        a1 = ask("which read budget won the nightly sweep verdict")["hits"][0]
        a2 = ask("what is the wake wire writ protocol")["hits"][0]
        json_sweep = json.dumps(a1, indent=1)
        assert a1["score"] > 0.1, a1
        print("[selftest] corpus:", st)
        print("  Q1 top:", a1["file"], a1["score"])
        print("  Q2 top:", a2["file"], a2["score"])
        print("[selftest] PASS (both queries cite a file, not a generative answer)")
        return
    if "--ask" in sys.argv:
        q = " ".join(sys.argv[sys.argv.index("--ask") + 1:])
        print(json.dumps(ask(q), indent=1)); return
    print(__doc__)

if __name__ == "__main__":
    main()