#!/usr/bin/env python3
"""owner_writ.py — PHASE 10: owner presence = sovereign permission, one run at a time.

Vaughn sends the word "go" from his phone (gateway home chat) — this poller
mints ONE sovereign slot: the next DREAM: that reaches the wake-wire council
executes on the 120b Sovereign, then the slot is spent. Slot expires unused
in 30 minutes. Everything is receipt-logged.

Poll-only, read-only against Telegram except an ack on mint. Runs silently
on cron every 5 minutes; prints nothing unless a slot was minted.
"""
import json, os, time, urllib.request, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TOKEN = None
for line in open(os.path.join(os.path.expandvars(r"%LOCALAPPDATA%"), "hermes", ".env"), encoding="utf-8", errors="ignore"):
    if line.startswith("TELEGRAM_BOT_TOKEN="):
        TOKEN = line.split("=", 1)[1].strip(); break
HOME_CHAT = 8035041944
WRITS = os.path.join(os.path.expanduser(r"~\.fraymus-v13"), "dreamer", "writs")
STATE = os.path.join(WRITS, "owner_seen.json")
SLOT = os.path.join(WRITS, "owner_slot.json")
WINDOW_MIN = 30

def _v13():
    import importlib.util
    spec = importlib.util.spec_from_file_location("v13", r"F:\FRAYNIX-DREAMER-120B\tools\fraymus_v13.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def tg(method, **params):
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{TOKEN}/{method}",
        data=json.dumps(params).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except Exception as e:
        return {"ok": False, "error": str(e)}

def latest_from_home():
    """Read the newest message Vaughn sent on the gateway home chat — from the
    session store (read-only sqlite). Does NOT touch getUpdates; the running
    gateway adapter owns that stream and a competing poller would fight it."""
    import sqlite3
    p = os.path.join(os.environ["LOCALAPPDATA"], "hermes", "state.db")
    con = sqlite3.connect(f"file:{p}?mode=ro&immutable=1", uri=True)
    try:
        row = con.execute("""
            SELECT m.id, m.timestamp, substr(m.content, 1, 200)
            FROM messages m JOIN sessions s ON s.id = m.session_id
            WHERE s.session_key = 'agent:main:telegram:dm:8035041944' AND m.role = 'user'
            ORDER BY m.id DESC LIMIT 1
        """).fetchone()
    finally:
        con.close()
    if not row:
        return None, None
    return row[0], (row[2] or "").strip()

def slot_valid():
    if not os.path.exists(SLOT):
        return False
    s = json.load(open(SLOT, encoding="utf-8"))
    return (not s.get("used")) and time.time() < s.get("exp", 0)

def mint(msg_id, sender_name="Vaughn"):
    os.makedirs(WRITS, exist_ok=True)
    now = time.time()
    slot = {"slot": True, "granted_by": sender_name, "msg_id": msg_id,
            "iat": int(now), "exp": int(now + WINDOW_MIN * 60), "used": False}
    # the slot carries its own signature so the council can trust a file
    v = _v13()
    agent = v.Agent(os.path.join(os.path.expanduser(r"~\.fraymus-v13"), "dreamer", "state"), name="Tryme")
    fields = ("slot", slot["granted_by"], slot["msg_id"], slot["iat"], slot["exp"])
    slot["sig"] = agent.sign(*fields)
    slot["signer"] = agent.number
    open(SLOT, "w", encoding="utf-8").write(json.dumps(slot, indent=2))
    seen = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    seen[str(msg_id)] = int(now)
    json.dump(seen, open(STATE, "w", encoding="utf-8"))
    rec = {"ts": now, "event": "SOVEREIGN_SLOT_MINTED", "msg_id": msg_id, "exp": slot["exp"]}
    open(os.path.join(WRITS, "receipts.jsonl"), "a", encoding="utf-8").write(json.dumps(rec) + "\n")
    return slot

def consume_slot():
    """Called when a DREAM: actually executes via the slot (single-use)."""
    if not slot_valid():
        return False
    s = json.load(open(SLOT, encoding="utf-8"))
    s["used"] = int(time.time())
    open(SLOT, "w", encoding="utf-8").write(json.dumps(s, indent=2))
    open(os.path.join(WRITS, "receipts.jsonl"), "a", encoding="utf-8").write(
        json.dumps({"ts": time.time(), "event": "SOVEREIGN_SLOT_SPENT", "msg_id": s.get("msg_id")}) + "\n")
    return True

def main():
    if "--selftest" in sys.argv:
        s = mint("test-msg-000")
        assert slot_valid()
        assert consume_slot() and not slot_valid()
        os.remove(SLOT)
        print("[selftest] mint -> valid -> consume -> gone: OK")
        return
    if not TOKEN:
        print("no TELEGRAM_BOT_TOKEN"); return
    msg_id, text = latest_from_home()
    if not text or msg_id is None:
        return
    seen = json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}
    if str(msg_id) in seen:
        return  # already processed; silent
    if slot_valid():
        seen[str(msg_id)] = int(time.time())
        json.dump(seen, open(STATE, "w", encoding="utf-8"))
        return  # slot already open; acknowledge silently
    if text.lower().strip(" !.") == "go":
        slot = mint(msg_id)
        tg("sendMessage", chat_id=HOME_CHAT,
           text=f"SOVEREIGN SLOT MINTED — the next DREAM: on the wake wire runs the 120b, then the slot is spent. Valid 30 min.\n— Niles")
        print(json.dumps({"minted": True, "exp": slot["exp"]}))

if __name__ == "__main__":
    main()