#!/usr/bin/env python3
"""writ.py — PHASE 9: signed single-use Writs on the wake wire.

Pattern source: NVIDIA/Nomos (council -> signed, single-use writ -> enforcer runs
exactly that -> evidence receipt; read in code 2026-10-30). Adapted to Tryme's
doctrine: the council is DETERMINISTIC (permissions + allowlist, no LLM), the
signature is Tryme's own v13 Ed25519 key (agent-sovereign), and receipts chain
into the replay worlds.

Rules (in code, not in anybody's memory):
  TASK:<any>   -> GRANT, tier=local (the free 8b loop). No credits, ever.
  DREAM:<any>  -> GRANT only if the sender identity is in OWNER_ALLOW (the
                  Sovereign spends cloud quota; strangers don't). Empty list =
                  denied by default.
  anything else -> DENY (logged only).
A writ is Single-Use: consumed on first execution; expires in 10 minutes.
"""
import json, os, sys, time, hashlib, importlib.util

TOOLS = os.path.dirname(os.path.abspath(__file__))
KEYDIR = os.path.expanduser(r"~\.fraymus-v13\dreamer")
WRITS = os.path.join(KEYDIR, "writs")
POLICY = os.path.expanduser(r"~\.fraymus-v13\dreamer\owner_allow.json")
EXP_SEC = 600
# owner_writ.py lives in the hermes scripts dir (crons run it with their own cwd)
_HERMES_SCRIPTS = os.path.join(os.path.expandvars(r"%LOCALAPPDATA%"), "hermes", "scripts")
if _HERMES_SCRIPTS not in sys.path:
    sys.path.insert(0, _HERMES_SCRIPTS)

def _v13():
    spec = importlib.util.spec_from_file_location("v13", os.path.join(TOOLS, "fraymus_v13.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def owner_allow():
    if os.path.exists(POLICY):
        return set(json.load(open(POLICY, encoding="utf-8")))
    return set()

def council(payload, from_id):
    """Deterministic verdict. No model calls — governance must not cost tokens."""
    if payload.startswith("TASK:"):
        return {"verdict": "GRANT", "tier": "local",
                "reason": "TASK payload; executes on the free 8b tier"}
    if payload.startswith("IMAGE:"):
        return {"verdict": "GRANT", "tier": "image",
                "reason": "IMAGE payload; free-tier Gemini image engine, no quota"}
    if payload.startswith("DREAM:"):
        if from_id in owner_allow():
            return {"verdict": "GRANT", "tier": "sovereign",
                    "reason": "DREAM payload; sender is owner-approved"}
        # PHASE 10: an open owner slot (minted by a "go" from Vaughn's Telegram)
        # opens the sovereign tier for exactly one DREAM, regardless of sender.
        import owner_writ as _ow
        if _ow.slot_valid():
            return {"verdict": "GRANT", "tier": "sovereign", "via_owner_slot": True,
                    "reason": "DREAM payload; owner-presence slot is open (one run)"}
        return {"verdict": "DENY", "tier": "sovereign",
                "reason": "sovereign is owner-gated; sender fx-not in OWNER_ALLOW and no owner slot open"}
    return {"verdict": "DENY", "tier": None, "reason": "no recognized action prefix"}

def issue(payload, from_id):
    v = _v13()
    verdict = council(payload, from_id)
    if verdict["verdict"] != "GRANT":
        return {"issued": False, "denied": verdict,
                "writ_id": None}
    if verdict.get("via_owner_slot"):
        import owner_writ as _ow
        _ow.consume_slot()  # one slot = one sovereign dream
    os.makedirs(WRITS, exist_ok=True)
    now = int(time.time())
    w = {"writ_id": "wr-" + hashlib.sha256((payload + from_id + str(time.time())).encode()).hexdigest()[:16],
         "nonce": hashlib.sha256(os.urandom(32)).hexdigest()[:24],
         "intent_hash": hashlib.sha256(payload.encode()).hexdigest(),
         "from": from_id, "payload": payload, "tier": verdict["tier"],
         "iat": now, "exp": now + EXP_SEC}
    # signed by Tryme's own key (agent-sovereign; the secret never leaves the keydir)
    agent = v.Agent(os.path.join(KEYDIR, "state"), name="Tryme")
    w["sig"] = agent.sign("writ", w["writ_id"], w["nonce"], w["intent_hash"],
                          w["from"], w["payload"], w["tier"], w["iat"], w["exp"])
    w["signer"] = agent.number
    path = os.path.join(WRITS, w["writ_id"] + ".json")
    open(path, "w", encoding="utf-8").write(json.dumps(w, indent=2))
    return {"issued": True, "writ": w, "path": path}

def consume(writ_id):
    """Single use: valid signature + unexpired + unused, else refused."""
    path = os.path.join(WRITS, writ_id + ".json")
    if not os.path.exists(path):
        return {"ok": False, "reason": "no such writ"}
    w = json.load(open(path, encoding="utf-8"))
    if time.time() > w.get("exp", 0):
        return {"ok": False, "reason": "expired"}
    if w.get("used"):
        return {"ok": False, "reason": "single-use: already consumed"}
    v = _v13()
    agent = v.Agent(os.path.join(KEYDIR, "state"), name="Tryme")
    if w.get("signer") != agent.number:
        log_receipt(w, "REFUSED_UNKNOWNSIGNER")
        return {"ok": False, "reason": f"unknown signer {w.get('signer')}"}
    fields = (w["writ_id"], w["nonce"], w["intent_hash"], w["from"], w["payload"],
              w["tier"], w["iat"], w["exp"])
    msg = v.canonical("writ", *fields)
    if not v.verify(bytes.fromhex(agent.public), msg, bytes.fromhex(w.get("sig", ""))):
        log_receipt(w, "REFUSED_BADSIG")
        return {"ok": False, "reason": "signature invalid"}
    w["used"] = int(time.time())
    open(path, "w", encoding="utf-8").write(json.dumps(w, indent=2))
    log_receipt(w, "consumed")
    return {"ok": True, "writ": w}

def log_receipt(w, event, outcome=None):
    rec = {"ts": time.time(), "event": event, "writ_id": w.get("writ_id"),
           "tier": w.get("tier"), "from": w.get("from"),
           "intent_hash": w.get("intent_hash"), "outcome": outcome}
    os.makedirs(WRITS, exist_ok=True)
    open(os.path.join(WRITS, "receipts.jsonl"), "a", encoding="utf-8").write(json.dumps(rec) + "\n")

def selftest():
    print("[selftest] TASK: -> grant + consume + single-use enforcement")
    r = issue("TASK: selftest writ", "fx-selftest")
    assert r["issued"], r
    wid = r["writ"]["writ_id"]
    c1 = consume(wid); assert c1["ok"], c1
    c2 = consume(wid); assert not c2["ok"] and "single-use" in c2["reason"], c2
    print(f"  {wid}: consumed ok, second consume refused")
    print("[selftest] DREAM: from a non-owner -> DENY")
    d = issue("DREAM: test", "fx-stranger")
    assert not d["issued"] and d["denied"]["verdict"] == "DENY", d
    print("  refused:", d["denied"]["reason"])
    print("[selftest] unprefixed -> DENY")
    u = issue("just chatting", "fx-selftest")
    assert not u["issued"], u
    print("  refused:", u["denied"]["reason"])
    print("[selftest] ALL PASSED")

if __name__ == "__main__":
    import sys
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(__doc__)