#!/usr/bin/env python3
"""verify_dream.py — v13 signature verification + NEGATIVE CONTROL (flagship doctrine).

A verifier that only ever says "valid" is not trustworthy: this pairs a positive
check with a tamper test (modified bytes must FAIL). Verification is always done
against the repo's committed public identity (tools/identity/pub.txt), so it works
on any machine. When the live key ($FRAYMUS_KEYDIR or ~/.fraymus-v13/dreamer/pub,
see tools/keydir.py) is present, key parity is also reported.

Usage: python tools/verify_dream.py <path-under-repo> | --latest
Output: {"valid":bool,"negative_control_fails":bool,"keys_match":bool|null}
        keys_match is null when no live key is present on this machine.
        On a per-file problem the same keys are printed plus "error"
        ("missing_sig" | "bad_sig"); with no dream at all: {"error":"no signed dream found"}.
        On a key/root problem: {"error":"pub_key_error"|"live_key_error","detail":...}.
Exit:   0 = valid, negative control fails, and keys_match is not false
        1 = invalid / tampered / missing or malformed .sig / no dream / keys_match false
        2 = committed or live public key unreadable or malformed
All output is one JSON line on stdout; nothing is written to stderr (the daemon
merges stderr into the JSON it serves from /api/verify and /api/selftest).
"""
import os, sys, json, importlib.util

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HOME, "tools"))
from keydir import read_hex_key  # noqa: E402

spec = importlib.util.spec_from_file_location("v13", os.path.join(HOME, "tools", "fraymus_v13.py"))
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def emit(obj, code):
    print(json.dumps(obj))
    sys.exit(code)


def load_hex(path, nbytes):
    raw = open(path, "rb").read().decode("ascii").strip()
    key = bytes.fromhex(raw)
    if len(key) != nbytes:
        raise ValueError(f"expected {nbytes} bytes, got {len(key)}")
    return key


try:
    pub_repo = load_hex(os.path.join(HOME, "tools", "identity", "pub.txt"), 32)
except (OSError, ValueError) as exc:
    emit({"error": "pub_key_error", "detail": str(exc)}, 2)
try:
    pub_live = read_hex_key("pub")
except FileNotFoundError:
    pub_live = None
except (OSError, ValueError) as exc:
    emit({"error": "live_key_error", "detail": str(exc)}, 2)


def run(path):
    keys_match = None if pub_live is None else pub_live == pub_repo
    data = open(path, "rb").read()
    if path.endswith(".json"):
        try:
            # Deterministic RFC 8785 JSON canonicalization
            data = json.dumps(json.loads(data.decode("utf-8")), sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        except Exception:
            pass
    try:
        sig = load_hex(path + ".sig", 64)
    except FileNotFoundError:
        return {"valid": False, "negative_control_fails": None, "keys_match": keys_match,
                "error": "missing_sig"}
    except (OSError, ValueError, UnicodeDecodeError):
        return {"valid": False, "negative_control_fails": None, "keys_match": keys_match,
                "error": "bad_sig"}
    return {
        "valid": v.verify(pub_repo, data, sig),
        "negative_control_fails": not v.verify(pub_repo, data + b"x", sig),
        "keys_match": keys_match,
    }


def passed(result):
    return (result.get("valid") is True and result.get("negative_control_fails") is True
            and result.get("keys_match") is not False and "error" not in result)


target = sys.argv[1] if len(sys.argv) > 1 else "--latest"
if target == "--latest":
    d = os.path.join(HOME, "dreams")
    files = sorted(f for f in os.listdir(d) if f[:4].isdigit() and f.endswith(".md"))
    target = files[-1] if files else None
    if target:
        target = os.path.join(d, target)

if target and os.path.isfile(target):
    result = run(target)
    emit(result, 0 if passed(result) else 1)
else:
    emit({"error": "no signed dream found"}, 1)
