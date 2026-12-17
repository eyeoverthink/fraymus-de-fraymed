#!/usr/bin/env python3
"""image_gen.py — PHASE 13: Tryme's real image pipeline (fabrication-proof).

Engine: Google's free-tier image model (gemini-2.5-flash-image) with YOUR
existing key (GEMINI_API_KEY env; zero new billing, zero marginal cost).
Output: assets/<date>-art-<slug>.png + assets/INDEX.md updated + ONE json line:
{"file", "sha256", "bytes", "mime"} - printed once, no side JSON lines.
The artifact is only 'shipped' when the file exists on disk with a sha.
"""
import json, os, sys, time, base64, hashlib, re, urllib.request, urllib.error

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(HOME, "assets")
ENGINE_MODEL = "gemini-2.5-flash-image"

def generate(prompt):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return {"error": "no GEMINI_API_KEY in env (boot vbs carries it)"}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{ENGINE_MODEL}:generateContent?key={key}"
    body = {"contents": [{"parts": [{"text": prompt + ". High-contrast black-and-white cartoon line art, print-ready, clean composition."}]}],
            "generationConfig": {"responseModalities": ["IMAGE"]}}
    img = None
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json"}, method="POST")
            r = json.load(urllib.request.urlopen(req, timeout=180))
            for p in r.get("candidates", [{}])[0].get("content", {}).get("parts", []):
                if "inlineData" in p:
                    img = base64.b64decode(p["inlineData"]["data"])
                    break
            if img:
                break
        except Exception as e:
            time.sleep(2)
    if not img:
        return {"error": "image generation failed after retries", "engine": ENGINE_MODEL}
    os.makedirs(ASSETS, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", prompt.lower())[:40].strip("-") or "art"
    fname = f"{time.strftime('%Y%m%d')}-art-{slug}.png"
    path = os.path.join(ASSETS, fname)
    open(path, "wb").write(img)
    sha = hashlib.sha256(img).hexdigest()
    ipath = os.path.join(ASSETS, "INDEX.md")
    line = f"- {fname} | sha256:{sha[:16]} | bytes:{len(img)} | prompt: {prompt[:80]}\n"
    idx = (open(ipath, encoding="utf-8").read() if os.path.exists(ipath) else "# ASSETS INDEX\n\n")
    open(ipath, "w", encoding="utf-8").write(idx.rstrip() + "\n" + line)
    return {"file": fname, "sha256": sha, "bytes": len(img), "mime": "image/png"}

if __name__ == "__main__":
    prompt = " ".join(a for a in sys.argv[1:] if not a.startswith("--"))
    if not prompt:
        print(__doc__); sys.exit(0)
    print(json.dumps(generate(prompt), indent=1))