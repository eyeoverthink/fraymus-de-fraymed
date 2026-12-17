#!/usr/bin/env python3
"""Estate model comparison — decode every ollama manifest in the LaCie customs vault.
For each manifest: model name, params (temperature etc), system prompt (first 400 chars),
base-model (the 'FROM' layer), and a comparison verdict."""
import json, pathlib, sys, hashlib

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
VAULT = pathlib.Path("/Volumes/LaCie/Ollama-Models-2026-10-15")
BLOBS = VAULT / "blobs"

manifests = sorted(p for p in (VAULT / "manifests").rglob("*") if p.is_file() and not p.name.startswith("._"))
def model_name(p):
    rel = p.relative_to(VAULT / "manifests" / "registry.ollama.ai")
    parts = rel.parts
    return ("library/" + "/".join(parts[1:])) if parts[0] == "library" else "/".join(parts)

def blob_text(digest):
    h = digest.split(":")[1]
    f = BLOBS / f"sha256-{h}"
    if not f.exists():
        return None
    try:
        return f.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None

rows = []
for m in manifests:
    try:
        spec = json.loads(m.read_text())
        cfg = next((l for l in spec.get("layers", []) if "config" in l.get("mediaType", "")), None)
        cfg_digest = cfg["digest"] if cfg else None
        size = next((l.get("size", 0) for l in spec.get("layers", []) if "application/vnd.ollama.image.model" in l.get("mediaType", "")), 0)
        params, system, template_head = "", "", ""
        for l in spec.get("layers", []):
            mt = l.get("mediaType", "")
            d = l.get("digest")
            if not d:
                continue
            if "params" in mt:
                params = blob_text(d) or ""
            elif "system" in mt:
                system = blob_text(d) or ""
            elif "template" in mt:
                template = blob_text(d) or ""
                template = template[:120]
        cfg_json = json.loads(blob_text(cfg_digest)) if cfg_digest else {}
        rows.append({
            "name": model_name(m),
            "size_gb": round(size / 1073741824, 2),
            "arch": cfg_json.get("model_format", "?") + "/" + str(cfg_json.get("parameters", "?")),
            "ctx": cfg_json.get("context_length", "?"),
            "params": params.strip()[:260],
            "system_head": system.strip().replace("\n", " ")[:150],
        })
    except Exception as e:
        rows.append({"name": model_name(m), "size_gb": -1, "arch": repr(e)[:80], "ctx": "", "params": "", "system_head": ""})

print(f"{len(rows)} models in the customs registry:\n")
for r in rows:
    print(f"### {r['name']}  [{r['size_gb']}GB]  {r['arch']}  ctx={r['ctx']}")
    if r["params"]:
        print(f"   params: {r['params']}")
    if r["system_head"]:
        print(f"   system: {r['system_head']}")
    print()

# save full decode for the assembler
out = {"count": len(rows), "models": rows}
pathlib.Path("/tmp/ouro/estate_model_census.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print("saved -> /tmp/ouro/estate_model_census.json")