#!/usr/bin/env python3
"""sign_dream.py — sign a dream file (or the newest one + INDEX) with the DREAMER's OWN v13 key.

Key location (per owner-key-boundary doctrine): $FRAYMUS_KEYDIR, else ~/.fraymus-v13/dreamer/
(%USERPROFILE%\\.fraymus-v13\\dreamer\\ on Windows) — see tools/keydir.py.
The agent's own key; the owner's keys are NEVER used by this tool.
Repo holds only the public identity (tools/identity/pub.txt + number.txt).
"""
import os, sys, json, hashlib, importlib.util

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HOME, "tools"))
from keydir import read_hex_key  # noqa: E402

spec = importlib.util.spec_from_file_location("v13", os.path.join(HOME, "tools", "fraymus_v13.py"))
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def get_secret_key():
    return read_hex_key("secret")


def canonicalize_jcs(data_or_obj, exclude_verification=False) -> bytes:
    """RFC 8785 JSON Canonicalization Scheme (JCS).
    Ensures deterministic, canonical representation of JSON payloads:
    - Object keys sorted lexicographically
    - Compact whitespace separators (',', ':')
    - UTF-8 encoding
    - Optional exclusion of 'verification' receipt block to prevent circular hashing
    """
    if isinstance(data_or_obj, (bytes, str)):
        raw_str = data_or_obj.decode("utf-8") if isinstance(data_or_obj, bytes) else data_or_obj
        obj = json.loads(raw_str)
    else:
        obj = data_or_obj

    if exclude_verification and isinstance(obj, dict) and "verification" in obj:
        obj = {k: v for k, v in obj.items() if k != "verification"}

    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def compute_jcs_sha256(data_or_obj, exclude_verification=False) -> str:
    """Computes SHA-256 digest of canonical JCS payload per RFC 8785."""
    canonical_bytes = canonicalize_jcs(data_or_obj, exclude_verification=exclude_verification)
    return hashlib.sha256(canonical_bytes).hexdigest()


def dream_targets():
    given = sys.argv[1] if len(sys.argv) > 1 else None
    if given and given not in ("--latest", "--jcs-hash"):
        yield given if os.path.isabs(given) else os.path.join(HOME, given)
        return
    d = os.path.join(HOME, "dreams")
    files = sorted(f for f in os.listdir(d) if f[:4].isdigit() and f.endswith(".md"))
    if files:
        yield os.path.join(d, files[-1])
    idx = os.path.join(d, "INDEX.md")
    if os.path.exists(idx):
        yield idx
    # PHASE 7: plans are first-class continuity artifacts — sign the newest plan too
    pdir = os.path.join(HOME, "plans")
    if os.path.isdir(pdir):
        plans = sorted(f for f in os.listdir(pdir) if f[:4].isdigit() and f.endswith(".md"))
        if plans:
            yield os.path.join(pdir, plans[-1])


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--jcs-hash":
        target_path = sys.argv[2]
        raw_data = open(target_path, "rb").read()
        print(compute_jcs_sha256(raw_data, exclude_verification=True))
        sys.exit(0)

    secret = get_secret_key()

    for path in dream_targets():
        data = open(path, "rb").read()
        if path.endswith(".json"):
            try:
                data = canonicalize_jcs(data, exclude_verification=False)
            except Exception:
                pass
        sig = v.sign(secret, data)
        out = path + ".sig"
        open(out, "wb").write(sig.hex().encode())
        print(os.path.relpath(path, HOME), "->", os.path.relpath(out, HOME))