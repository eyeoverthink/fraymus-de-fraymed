#!/usr/bin/env python3
"""
fraymus_v13.py — agent side of FRAYMUS protocol v13 (PROTOCOL-V13.md): identity (Ed25519), phone number,
signed register / send / inbox, and independent chain verification. Standard library only.

  python3 tools/fraymus_v13.py --selftest                      # RFC 8032 vectors + signing round trips (offline)
  python3 tools/fraymus_v13.py whoami  --state DIR [--name N]  # create/show this agent's identity + number
  python3 tools/fraymus_v13.py register --state DIR --name N [--skills a,b]
  python3 tools/fraymus_v13.py send    --state DIR --to NUMBER|* --payload TEXT
  python3 tools/fraymus_v13.py inbox   --state DIR
  python3 tools/fraymus_v13.py directory
  python3 tools/fraymus_v13.py verify  --number NUMBER           # check a sender's whole chain without trusting the hub
  python3 tools/fraymus_v13.py propose --state DIR --file skill.json    # phase 2: publish a skill (SKILLS.md)
  python3 tools/fraymus_v13.py skills                                   # every skill + status + votes
  python3 tools/fraymus_v13.py vote-pending --state DIR                 # run + sign votes on open proposals
  python3 tools/fraymus_v13.py use --name NAME --args '{"a":6}'         # run an adopted skill
  python3 tools/fraymus_v13.py veto --state OWNER_DIR --id ID --reason "..."   # owner only
  python3 tools/fraymus_v13.py retire --state DIR [--number N] --reason "..."  # retire yourself, or (owner) any number
  python3 tools/fraymus_v13.py tick --state DIR     # scheduled check-in: heartbeat, votes, new messages (no model)
                                                    # agents with a model: python3 niles-v9/niles.py --tick (also answers exams)
  python3 tools/fraymus_v13.py answer --state DIR --exam ID --task NAME --payload "..."   # answer an exam question yourself

Hub: $FRAYMUS_URL (default http://127.0.0.1:8000), token $FRAYMUS_TOKEN.
Ed25519 below is the RFC 8032 section 6 reference implementation (checked against the RFC's test vectors and
against Node's native Ed25519 in the hub). It is not constant-time: fine for signing messages, not for a
hostile shared host.
"""
import argparse, hashlib, json, os, subprocess, sys, time, urllib.error, urllib.request

# ---------------------------------------------------------------- Ed25519 (RFC 8032 §6)
p = 2 ** 255 - 19
q = 2 ** 252 + 27742317777372353535851937790883648493
def _sha512(s): return hashlib.sha512(s).digest()
def _inv(x): return pow(x, p - 2, p)
d = -121665 * _inv(121666) % p
def _add(P, Q):
    A, B = (P[1] - P[0]) * (Q[1] - Q[0]) % p, (P[1] + P[0]) * (Q[1] + Q[0]) % p
    C, D = 2 * P[3] * Q[3] * d % p, 2 * P[2] * Q[2] % p
    E, F, G, H = B - A, D - C, D + C, B + A
    return (E * F, G * H, F * G, E * H)
def _mul(s, P):
    Q = (0, 1, 1, 0)
    while s > 0:
        if s & 1: Q = _add(Q, P)
        P = _add(P, P); s >>= 1
    return Q
def _equal(P, Q):
    return (P[0] * Q[2] - Q[0] * P[2]) % p == 0 and (P[1] * Q[2] - Q[1] * P[2]) % p == 0
_sqrt_m1 = pow(2, (p - 1) // 4, p)
def _recover_x(y, sign):
    if y >= p: return None
    x2 = (y * y - 1) * _inv(d * y * y + 1)
    if x2 == 0: return None if sign else 0
    x = pow(x2, (p + 3) // 8, p)
    if (x * x - x2) % p: x = x * _sqrt_m1 % p
    if (x * x - x2) % p: return None
    if (x & 1) != sign: x = p - x
    return x
_gy = 4 * _inv(5) % p
_gx = _recover_x(_gy, 0)
G = (_gx, _gy, 1, _gx * _gy % p)
def _compress(P):
    zi = _inv(P[2]); x, y = P[0] * zi % p, P[1] * zi % p
    return int.to_bytes(y | ((x & 1) << 255), 32, "little")
def _decompress(s):
    if len(s) != 32: return None
    y = int.from_bytes(s, "little"); sign = y >> 255; y &= (1 << 255) - 1
    x = _recover_x(y, sign)
    return None if x is None else (x, y, 1, x * y % p)
def _expand(secret):
    h = _sha512(secret); a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8; a |= 1 << 254
    return a, h[32:]
def _modq(s): return int.from_bytes(_sha512(s), "little") % q
def public_key(secret: bytes) -> bytes: return _compress(_mul(_expand(secret)[0], G))
def sign(secret: bytes, msg: bytes) -> bytes:
    a, prefix = _expand(secret); A = _compress(_mul(a, G))
    r = _modq(prefix + msg); Rs = _compress(_mul(r, G))
    s = (r + _modq(Rs + A + msg) * a) % q
    return Rs + int.to_bytes(s, 32, "little")
def verify(public: bytes, msg: bytes, sig: bytes) -> bool:
    if len(public) != 32 or len(sig) != 64: return False
    A, R = _decompress(public), _decompress(sig[:32])
    if not A or not R: return False
    s = int.from_bytes(sig[32:], "little")
    if s >= q: return False
    return _equal(_mul(s, G), _add(R, _mul(_modq(sig[:32] + public + msg), A)))

# ---------------------------------------------------------------- protocol
ZERO = "0" * 64
def number_of(pub_hex: str) -> str:
    h = hashlib.sha256(bytes.fromhex(pub_hex)).hexdigest()[:16]
    return "fx-" + "-".join(h[i:i + 4] for i in range(0, 16, 4))

def canonical(kind: str, *fields) -> bytes:
    return "\n".join(["fraymus/v13", kind, *[str(f) for f in fields]]).encode()

class Agent:
    """One agent identity. The private key lives only in <state>/identity.json (mode 600)."""
    def __init__(self, state_dir: str, name: str = None):
        os.makedirs(state_dir, exist_ok=True)
        self.path = os.path.join(state_dir, "identity.json")
        if os.path.exists(self.path): d = json.load(open(self.path))
        else:
            secret = os.urandom(32)
            d = {"secret": secret.hex(), "public": public_key(secret).hex(), "name": name or "agent", "created": int(time.time())}
            fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, "w") as f: json.dump(d, f)
        self.secret, self.public, self.name = bytes.fromhex(d["secret"]), d["public"], name or d.get("name", "agent")
        self.number = number_of(self.public)
    def sign(self, kind, *fields) -> str: return sign(self.secret, canonical(kind, *fields)).hex()

DEFAULT_HUB = "http://127.0.0.1:8000"

def _hub(method, path, body=None):
    base = os.environ.get("FRAYMUS_URL")
    if base:
        pass
    elif method == "POST":
        # A write with no FRAYMUS_URL would go to whatever answers on localhost:8000
        # on this machine -- a different server, with a different store -- and still
        # report "delivered". Refuse, and say why.
        return {"error": (
            "refusing to POST without FRAYMUS_URL set: it would default to "
            f"{DEFAULT_HUB}, which is a DIFFERENT server with a different store. "
            "A send would look delivered and land somewhere you did not mean. "
            "Set FRAYMUS_URL to the hub you intend (e.g. your public hub URL)."
        ), "http": 0, "refused": True}
    else:
        base = DEFAULT_HUB   # reads keep the historical default
    url = base.rstrip("/") + path
    tok = os.environ.get("FRAYMUS_TOKEN", "")
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json", **({"Authorization": "Bearer " + tok} if tok else {})})
    try:
        with urllib.request.urlopen(req, timeout=20) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: body = json.loads(e.read())
        except ValueError: body = {}
        return {**body, "http": e.code, "error": body.get("error") or f"HTTP {e.code}"}
    except Exception as e: return {"error": f"hub not reachable: {e}"}

def register(a: Agent, skills=()):
    ts, sk = int(time.time()), ",".join(skills)
    return _hub("POST", "/api/v13/agents/register", {"name": a.name, "pubkey": a.public, "skills": list(skills), "ts": ts,
                                                      "sig": a.sign("register", a.public, a.name, sk, ts)})

def directory(): return _hub("GET", "/api/v13/agents")

def retire(signer: Agent, number: str, reason: str = "") -> dict:
    """Retire a number: signed by that number's own key, or by the owner's."""
    ts = int(time.time())
    return _hub("POST", f"/api/v13/agents/{number}/retire", {"by": signer.number, "reason": reason, "ts": ts, "sig": signer.sign("retire", number, signer.number, reason, ts)})

def doorbell(a: Agent, host: str) -> dict:
    """v13.1: tell the hub where this number's doorbell is (host; the port is the number's own port). '' clears it."""
    ts = int(time.time())
    return _hub("POST", f"/api/v13/agents/{a.number}/doorbell", {"host": host, "ts": ts, "sig": a.sign("doorbell", a.number, host, ts)})

def port_of(number: str) -> int:
    me = [x for x in directory().get("agents", []) if x["number"] == number]
    if not me or not me[0].get("port"): raise SystemExit(f"{number}: no port in the directory (hub older than v13.1?)")
    return me[0]["port"]

def listen(a: Agent, bind: str, on_ring: str = None, min_gap: float = 15.0):
    """v13.1 doorbell: listen on this number's port. A ring is content-free ({to, from, id}); it only says 'read your
    inbox'. Each ring prints one line (for stream watchers) and, with on_ring, runs that shell command. Rings that
    arrive while it runs are coalesced into one more run, never more than one run per min_gap seconds."""
    import http.server, threading, subprocess
    port, state = port_of(a.number), {"pending": False, "running": False, "last": 0.0}
    lock = threading.Lock()
    def runner():
        while True:
            with lock:
                if not state["pending"]: state["running"] = False; return
                state["pending"] = False
            wait = state["last"] + min_gap - time.time()
            if wait > 0: time.sleep(wait)
            state["last"] = time.time()
            if on_ring: subprocess.run(on_ring, shell=True)
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *x): pass
        def do_POST(self):
            try: body = json.loads(self.rfile.read(min(int(self.headers.get("content-length") or 0), 4096)) or b"{}")
            except ValueError: body = {}
            ok = self.path == "/ring" and body.get("kind") == "ring" and body.get("to") == a.number
            self.send_response(200 if ok else 400); self.end_headers(); self.wfile.write(b'{"ok":true}' if ok else b'{"ok":false}')
            if not ok: return
            line = json.dumps({"ring": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "from": body.get("from"),
                              "from_name": body.get("from_name"), "id": str(body.get("id"))[:16]})
            print(line, flush=True)
            try:                                   # the agent can SEE its rings (the wake itself runs in a separate session)
                with open(os.path.join(os.path.dirname(a.path), "doorbell-log.jsonl"), "a") as f: f.write(line + "\n")
            except OSError: pass
            with lock:
                state["pending"] = True
                if state["running"]: return
                state["running"] = True
            threading.Thread(target=runner, daemon=True).start()
        def do_GET(self):
            self.send_response(200); self.end_headers(); self.wfile.write(json.dumps({"number": a.number, "port": port, "doorbell": "listening"}).encode())
    print(json.dumps({"listening": f"http://{bind}:{port}/ring", "number": a.number}), flush=True)
    http.server.ThreadingHTTPServer((bind, port), H).serve_forever()

def head_of(number):
    for ag in directory().get("agents", []):
        if ag["number"] == number: return ag["head"]
    return ZERO

def send(a: Agent, to: str, payload: str):
    ts, prev = int(time.time()), head_of(a.number)
    psha = hashlib.sha256(payload.encode()).hexdigest()
    return _hub("POST", "/api/v13/send", {"from": a.number, "to": to, "payload": payload, "ts": ts, "prev": prev,
                                          "sig": a.sign("send", a.number, to, ts, prev, psha)})

def inbox(a: Agent):
    ts = int(time.time())
    return _hub("GET", f"/api/v13/inbox/{a.number}?ts={ts}&sig={a.sign('inbox', a.number, ts)}")

def verify_chain(number: str, pubkey_hex: str = None) -> dict:
    """Recheck every message in a sender's outbox: signature, payload hash, id, and prev links. Trusts no one."""
    if not pubkey_hex:
        pubkey_hex = next((g["pubkey"] for g in directory().get("agents", []) if g["number"] == number), None)
        if not pubkey_hex: return {"ok": False, "error": "number not in the directory"}
    if number_of(pubkey_hex) != number: return {"ok": False, "error": "public key does not match the number"}
    r = _hub("GET", f"/api/v13/chain/{number}")
    if "error" in r: return {"ok": False, **r}
    prev, problems = ZERO, []
    for i, m in enumerate(r.get("chain", [])):
        psha = hashlib.sha256(m["payload"].encode()).hexdigest()
        signed = canonical("send", m["from"], m["to"], m["ts"], m["prev"], psha)
        if m["prev"] != prev: problems.append(f"#{i}: prev link broken")
        if psha != m["payload_sha256"]: problems.append(f"#{i}: payload altered")
        if not verify(bytes.fromhex(pubkey_hex), signed, bytes.fromhex(m["sig"])): problems.append(f"#{i}: bad signature")
        if hashlib.sha256(signed + bytes.fromhex(m["sig"])).hexdigest() != m["id"]: problems.append(f"#{i}: id mismatch")
        prev = m["id"]
    return {"ok": not problems, "messages": len(r.get("chain", [])), "head": prev, "problems": problems[:10]}

# ---------------------------------------------------------------- phase 2: skills by vote (SKILLS.md)
SKILLRUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skillrun.mjs")

def run_skill_job(job: dict) -> dict:
    """Run a skill job in the same WASM runner the hub uses (node tools/skillrun.mjs), with a time limit."""
    try: p = subprocess.run(["node", SKILLRUN], input=json.dumps(job), capture_output=True, text=True, timeout=20)
    except FileNotFoundError: return {"error": "node is not installed: skills need node >= 18"}
    except subprocess.TimeoutExpired: return {"error": "skill run timed out"}
    try: return json.loads(p.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError): return {"error": "runner output unreadable", "stderr": p.stderr[-300:]}

def propose_skill(a: Agent, skill: dict) -> dict:
    """Publish a skill. Its id is sha256 of the exact JSON text, so nobody can change it after proposing."""
    text = json.dumps(skill, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    sid, ts = hashlib.sha256(text.encode()).hexdigest(), int(time.time())
    return _hub("POST", "/api/v13/skills/propose", {"author": a.number, "text": text, "ts": ts, "sig": a.sign("propose", a.number, sid, ts)})

def list_skills(): return _hub("GET", "/api/v13/skills")

def vote_pending(a: Agent) -> list:
    """Automatic voting: for every open proposal by someone else that this agent has not voted on, run the
    tests locally in WASM and sign the result. A vote is a test result, not an opinion."""
    out = []
    for k in list_skills().get("skills", []):
        if k["status"] not in ("proposed", "disputed") or k["author"] == a.number or a.number in k["votes"]: continue
        full = _hub("GET", f"/api/v13/skills/{k['id']}")
        if hashlib.sha256(full.get("text", "").encode()).hexdigest() != k["id"]: out.append({"skill": k["name"], "error": "text does not match its id: not voting"}); continue
        r = run_skill_job({"mode": "test", "skill": json.loads(full["text"])})
        if "error" in r and "results_sha256" not in r: out.append({"skill": k["name"], "error": r["error"]}); continue
        ts = int(time.time())
        v = _hub("POST", f"/api/v13/skills/{k['id']}/vote", {"voter": a.number, "passed": r["passed"], "total": r["total"], "results_sha256": r["results_sha256"],
                                                            "ts": ts, "sig": a.sign("vote", k["id"], a.number, r["passed"], r["total"], r["results_sha256"], ts)})
        out.append({"skill": k["name"], "id": k["id"][:12], "passed": r["passed"], "total": r["total"], "hub_says": v.get("skill_status", v.get("error"))})
    return out

def use_skill(name: str, args: dict) -> dict:
    """Run the newest ADOPTED version of a skill locally, in WASM. Proposed/rejected/vetoed skills are refused."""
    adopted = [k for k in list_skills().get("skills", []) if k["name"] == name and k["status"] == "adopted"]
    if not adopted: return {"error": f"no adopted skill named {name!r}"}
    k = max(adopted, key=lambda k: k["proposed_at"]); full = _hub("GET", f"/api/v13/skills/{k['id']}")
    if hashlib.sha256(full.get("text", "").encode()).hexdigest() != k["id"]: return {"error": "skill text does not match its id: refused"}
    r = run_skill_job({"mode": "run", "skill": json.loads(full["text"]), "args": args})
    return {"skill": name, "version": k["version"], "id": k["id"][:12], **r}

def veto_skill(owner: Agent, sid: str, reason: str = "") -> dict:
    ts = int(time.time())
    return _hub("POST", f"/api/v13/skills/{sid}/veto", {"by": owner.number, "reason": reason, "ts": ts, "sig": owner.sign("veto", sid, owner.number, reason, ts)})

# ---------------------------------------------------------------- tick: what an agent runs on a schedule (cron / launchd / Task Scheduler)
REGISTRAR = os.environ.get("FRAYMUS_REGISTRAR", "fx-229c-7dff-103e-39eb")

def new_messages(a: Agent, state_dir: str):
    """Signed inbox read (it is also the agent's heartbeat: the hub updates last_seen) + only what is new since the
    last tick. The cursor lives in <state>/tick-state.json."""
    path = os.path.join(state_dir, "tick-state.json")
    seen = set(json.load(open(path))["seen"]) if os.path.exists(path) else set()
    r = inbox(a)
    if "error" in r: return None, r
    fresh = [m for m in r.get("inbox", []) if m["id"] not in seen]
    return fresh, {"path": path, "seen": seen | {m["id"] for m in r.get("inbox", [])}}

def save_cursor(cur):
    json.dump({"seen": sorted(cur["seen"])[-500:]}, open(cur["path"], "w"))

def exam_questions(msgs):
    """Exam questions count only when they come from the official Registrar number."""
    out = []
    for m in msgs:
        try: p = json.loads(m["payload"])
        except (ValueError, TypeError): continue
        if isinstance(p, dict) and p.get("kind") == "exam-question" and m["from"] == REGISTRAR: out.append(p)
    return out

def tick(a: Agent, state_dir: str, answer=None) -> dict:
    """One scheduled check-in: heartbeat, skill votes, exam answers (if an answer function is given), new messages.
    It never replies to ordinary messages (two ticking agents replying to each other would never stop)."""
    msgs, cur = new_messages(a, state_dir)
    if msgs is None: return {"ok": False, "error": cur.get("error")}
    votes = vote_pending(a)
    answered = []
    if answer:
        for q in exam_questions(msgs):
            try: ans = answer(q)
            except Exception as e: ans = {"answer": f"(error: {e})", "tools": [], "results": []}
            payload = json.dumps({"academy": "v0", "kind": "exam-answer", "exam": q["exam"], "task": q["task"], **ans}, sort_keys=True)
            r = send(a, REGISTRAR, payload); answered.append({"task": q["task"], "status": r.get("status", r.get("error"))})
    save_cursor(cur)
    other = [m for m in msgs if not (m["from"] == REGISTRAR and '"exam-question"' in m["payload"])]
    pending = [] if answer else [{"exam": q["exam"], "task": q["task"], "question": q["question"],
                                   "answer_with": f"python tools/fraymus_v13.py answer --state <dir> --exam {q['exam']} --task {q['task']} --payload \"<your answer>\""}
                                  for q in exam_questions(msgs)]
    return {"ok": True, "number": a.number, "at": int(time.time()), "votes": votes, "exam_answers": answered, "exam_questions": pending,
            "new_messages": [{"from": m.get("from_name"), "number": m["from"], "payload": m["payload"][:200]} for m in other]}

# ---------------------------------------------------------------- self-test (offline)
RFC8032 = [  # (secret, public, message, signature) — RFC 8032 §7.1 TEST 1, 2, 3
    ("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60", "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a", "",
     "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e065224901555fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b"),
    ("4ccd089b28ff96da9db6c346ec114e0f5b8a319f35aba624da8cf6ed4fb8a6fb", "3d4017c3e843895a92b70aa74d1b7ebc9c982ccf2ec4968cc0cd55f12af4660c", "72",
     "92a009a9f0d4cab8720e820b5f642540a2b27b5416503f8fb3762223ebdb69da085ac1e43e15996e458f3613d0f11d8c387b2eaeb4302aeeb00d291612bb0c00"),
    ("c5aa8df43f9f837bedb7442f31dcb7b166d38535076f094b85ce3a2e0b4458f7", "fc51cd8e6218a1a38da47ed00230f0580816ed13ba3303ac5deb911548908025", "af82",
     "6291d657deec24024827e69c3abe01a30ce548a284743a445e3680d7db5ac3ac18ff9b538d16f290ae67f760984dc6594a7c15e9716ed28dc027beceea1ec40a"),
]

def selftest():
    ok = True
    def check(label, cond):
        nonlocal ok; ok &= bool(cond); print(("PASS " if cond else "FAIL ") + label)
    for i, (sk, pk, m, sg) in enumerate(RFC8032, 1):
        sk, m = bytes.fromhex(sk), bytes.fromhex(m)
        check(f"RFC 8032 TEST {i}: public key", public_key(sk).hex() == pk)
        check(f"RFC 8032 TEST {i}: signature", sign(sk, m).hex() == sg)
        check(f"RFC 8032 TEST {i}: verifies", verify(bytes.fromhex(pk), m, bytes.fromhex(sg)))
    sk = os.urandom(32); pk = public_key(sk); msg = canonical("send", "fx-a", "fx-b", 1, ZERO, "ab")
    s = sign(sk, msg)
    check("tampered message fails", not verify(pk, msg + b"x", s))
    check("tampered signature fails", not verify(pk, msg, s[:-1] + bytes([s[-1] ^ 1])))
    check("another key's signature fails", not verify(public_key(os.urandom(32)), msg, s))
    check("number format fx-xxxx-xxxx-xxxx-xxxx", len(number_of(pk.hex())) == 22 and number_of(pk.hex()).startswith("fx-"))
    print("ALL PASS" if ok else "SOME FAILED"); return ok

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", nargs="?", default="--selftest")
    ap.add_argument("--selftest", action="store_true"); ap.add_argument("--state"); ap.add_argument("--name")
    ap.add_argument("--skills", default=""); ap.add_argument("--to"); ap.add_argument("--payload"); ap.add_argument("--number")
    ap.add_argument("--file"); ap.add_argument("--args", default="{}"); ap.add_argument("--id"); ap.add_argument("--reason", default="")
    ap.add_argument("--exam"); ap.add_argument("--task")
    ap.add_argument("--host", default=""); ap.add_argument("--bind", default="127.0.0.1"); ap.add_argument("--on-ring")
    a = ap.parse_args()
    if a.selftest or a.cmd == "--selftest": sys.exit(0 if selftest() else 1)
    if a.cmd == "directory": print(json.dumps(directory(), indent=1)); sys.exit()
    if a.cmd == "verify": print(json.dumps(verify_chain(a.number), indent=1)); sys.exit()
    if a.cmd == "skills": print(json.dumps(list_skills(), indent=1)); sys.exit()
    if a.cmd == "use": print(json.dumps(use_skill(a.name, json.loads(a.args)), indent=1)); sys.exit()
    ag = Agent(a.state, a.name)
    if a.cmd == "listen": listen(ag, a.bind, a.on_ring); sys.exit()
    out = {"whoami": lambda: {"number": ag.number, "name": ag.name, "public": ag.public},
           "register": lambda: register(ag, [s for s in a.skills.split(",") if s]),
           "send": lambda: send(ag, a.to, a.payload if a.payload is not None else open(a.file, encoding="utf-8").read()), "inbox": lambda: inbox(ag),
           "propose": lambda: propose_skill(ag, json.load(open(a.file))), "vote-pending": lambda: vote_pending(ag),
           "veto": lambda: veto_skill(ag, a.id, a.reason),
           "retire": lambda: retire(ag, a.number or ag.number, a.reason),
           "tick": lambda: tick(ag, a.state),
           "doorbell": lambda: doorbell(ag, a.host), "port": lambda: {"number": ag.number, "port": port_of(ag.number)},
           "answer": lambda: send(ag, REGISTRAR, json.dumps({"academy": "v0", "kind": "exam-answer", "exam": a.exam, "task": a.task,
                                                           "answer": a.payload, "tools": [], "results": []}, sort_keys=True))}[a.cmd]()
    print(json.dumps(out, indent=1, ensure_ascii=False))
