#!/usr/bin/env python3
"""wake_check.py — PHASE 7: the wake wire. A v13 ring means the mesh knocked.

On ring: sign in as Tryme, read the inbox, find messages not yet processed, and
route their payload through the PERMISSION SCHEMA:
  payload starts with "TASK:"  -> run the verified LOOP (local tier, no credits) with that task
  payload starts with "DREAM:" -> POST /api/dream (sovereign tier, cloud quota — explicit only)
  anything else                -> logged, not acted on (permission schema: no implicit autonomy)
Dedupe by message id (state kept in the keydir). Never runs more than the coalesced
ring rate (the listener caps at ~1 ring per 15 s).
"""
import json, os, time, importlib.util, urllib.request

TOOLS = r"F:\FRAYNIX-DREAMER-120B\tools"
KEYDIR = os.path.expanduser(r"~\.fraymus-v13\dreamer")
STATE = os.path.join(KEYDIR, "state")
SEEN = os.path.join(KEYDIR, "seen_ids.json")

def load_token():
    vbs = open(r"F:\FRAYNIX-DREAMER-120B\boot_daemon.vbs", "rb").read().decode("utf-8", "ignore")
    import re
    m = re.search(r'FRAYMUS_TOKEN"\)\s*=\s*"([^"]+)"', vbs)
    return m.group(1) if m else os.environ.get("FRAYMUS_TOKEN", "")

spec = importlib.util.spec_from_file_location("v13", os.path.join(TOOLS, "fraymus_v13.py"))
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)

seen = set(json.load(open(SEEN))) if os.path.exists(SEEN) else set()
os.environ.update({"FRAYMUS_URL": "http://100.110.6.44:8000", "FRAYMUS_TOKEN": load_token()})
a = v.Agent(STATE, name="Tryme")

inbox = v.inbox(a)
msgs = [(m.get("id"), m) for m in (inbox.get("inbox") or [])]
fresh = [(mid, m) for mid, m in msgs if mid not in seen]
log = lambda s: open(os.path.join(KEYDIR, "wake_log.jsonl"), "a").write(
    json.dumps({"ts": time.time(), "event": s}) + "\n")

for mid, m in fresh:
    payload = (m.get("payload") or "").strip()
    frm = m.get("from", "?")
    log(f"new message from {frm}: {payload[:80]}")
    # APPLY-BACK item 5: doorbell PRE-KILL guard (measured laws) - rejects
    # ungoverned/steering payloads BEFORE any drive. Kill lands in the log.
    import guard_tasks as _gd
    gok, greason = _gd.guard(payload)
    if not gok:
        log(f"GUARD REJECT ({frm}): {greason}")
        seen.add(mid)
        continue
    # PHASE 9: no action without a signed single-use writ (council = deterministic).
    import writ as _wr
    wr = _wr.issue(payload, frm)
    if not wr.get("issued"):
        log(f"writ DENIED: {wr.get('denied', {}).get('reason')}")
    else:
        wid = wr["writ"]["writ_id"]
        c = _wr.consume(wid)
        if not c.get("ok"):
            log(f"writ not consumable: {c.get('reason')}")
        else:
            tier = c["writ"]["tier"]
            log(f"writ {wid} consumed (tier={tier})")
            if tier == "local":
                task = urllib.parse.quote(payload[5:].strip())
                try:
                    r = urllib.request.urlopen(f"http://localhost:8080/api/loop?task={task}", timeout=900)
                    out = json.loads(r.read().decode())
                    _wr.log_receipt(c["writ"], "executed", f"loop files={out.get('files')}")
                    log(f"loop done: files={out.get('files')} model={out.get('model')}")
                except Exception as e:
                    log(f"loop failed: {e}")
            if tier == "image":
                prompt = urllib.parse.quote(payload[6:].strip())
                try:
                    r = urllib.request.urlopen(f"http://localhost:8080/api/image?prompt={prompt}", timeout=600)
                    out = json.loads(r.read().decode())
                    _wr.log_receipt(c["writ"], "executed", f"image {out.get('file')}")
                    log(f"image done: {out.get('file')}")
                except Exception as e:
                    log(f"image failed: {e}")
            elif tier == "sovereign":
                task = payload[6:].strip()
                try:
                    req = urllib.request.Request("http://localhost:8080/api/dream", data=task.encode(),
                                                 headers={"Content-Type": "application/json"})
                    r = json.load(urllib.request.urlopen(req, timeout=600))
                    _wr.log_receipt(c["writ"], "executed", f"dream {str(r)[:80]}")
                    log(f"dream done: {str(r)[:100]}")
                except Exception as e:
                    log(f"dream failed: {e}")
    seen.add(mid)

json.dump(sorted(seen), open(SEEN, "w"))
log(f"processed {len(fresh)} fresh message(s)")
print(f"wake_check: processed {len(fresh)} fresh")