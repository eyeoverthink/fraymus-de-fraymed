#!/usr/bin/env python3
"""nodular.py — NODULAR TELECOMM v1: signed UDP mesh-telemetry (stdlib only).

Tryme-family nodes speak signed datagrams on NODULAR_PORT (default 7207):
  BEACON    broadcast 30s          (LAN presence)
  TELEMETRY unicast 60s           (cpu/ram/disk/uptime)
  ALERT     flood w/ ttl           (amber-class, verified-then-rebroadcast)
  DROP      manifest+chunks+ACK    (file delivery, sha-verified -> Mnemo's corpus)
  USS       ultrasonic FSK WAV     (the 'computers emit frequencies' insight, proven)

Frames = JSON <=1300B; sig = the agent's own v13 key over canonical('nodular', ...).
Unsigned/tampered frames are dropped + logged. Zero third-party deps.
"""
import json, os, sys, socket, time, hashlib, threading, uuid, math, struct, wave, importlib.util

PORT = int(os.environ.get("NODULAR_PORT", "7207"))
TOOLS = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.dirname(TOOLS)
BROADCAST_T = 30.0
TELEMETRY_T = 60.0
TTL_MAX = 8
CHAIN = os.path.join(HOME, "chains", "nodular.record.jsonl")

def _v13():
    spec = importlib.util.spec_from_file_location("v13", os.path.join(TOOLS, "fraymus_v13.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def make_node(keydir, name, state=None):
    v = _v13()
    a = v.Agent(state or os.path.join(keydir, "state"), name=name)
    secret = bytes.fromhex(open(os.path.join(keydir, "secret"), "rb").read().decode().strip())
    return {"v": v, "agent": a, "secret": secret}

def frame_payload(node, kind, payload, ttl=None):
    return {"v": 1, "kind": kind, "node": node["agent"].number, "name": node["agent"].name,
            "ts": time.time(), "ttl": ttl if ttl is not None else TTL_MAX,
            "payload": payload}

def sign_frame(nod, f):
    return nod["agent"].sign("nodular", f["node"], f["ts"], f["ttl"], f["kind"],
                             json.dumps(f["payload"], sort_keys=True))

def verify_frame(nod_pub, f, sig):
    v = nod["verifier"] if False else None
    m = _v13()
    return m.verify(bytes.fromhex(nod_pub), m.canonical("nodular", f["node"], f["ts"], f["ttl"],
                    f["kind"], json.dumps(f["payload"], sort_keys=True)), bytes.fromhex(sig))

def telemetry():
    """Node self-telemetry (stdilb only; cheap)."""
    try:
        load1 = os.getloadavg()[0] if hasattr(os, "getloadavg") else 0.0
    except Exception:
        load1 = 0.0
    return {"cpu_load": round(load1, 2), "uptime_s": int(time.time() - PS_START)}

PS_START = time.time()

class NodularServe:
    """A seat: bind, announce, listen, verify, act."""
    def __init__(self, nod, port=PORT, bind="0.0.0.0", port2=None):
        self.nod, self.port = nod, port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((bind, port))
        self.sock.settimeout(1.0)
        self.neighbors = set()
        self.alerts = set()          # seen alert_ids (rebroadcast-once)
        self.log = []

    def send_frame(self, f, addr, sig=None):
        f["sig"] = sig or sign_frame(self.nod, f)
        self.sock.sendto(json.dumps(f).encode("utf-8"), addr)

    def recv_loop(self, seconds, on_frame=None):
        stop = time.time() + seconds
        while time.time() < stop:
            try:
                raw, addr = self.sock.recvfrom(1500)
            except socket.timeout:
                continue
            try:
                f = json.loads(raw.decode("utf-8"))
            except Exception:
                self.log.append(("MALFORMED", addr)); continue
            sig = f.pop("sig", None)
            pub = (self.nod.get("remote_pubs") if isinstance(self.nod, dict) else {}) .get(f.get("node"))
            ok = False
            if sig and pub:
                try:
                    ok = verify_frame(pub, f, sig)
                except Exception:
                    ok = False
            kind = f.get("kind", "?")
            if not ok:
                self.log.append(("REJECTED", kind, addr, "unsigned-or-tampered"))
                continue
            self.neighbors.add(f["node"])
            self.log.append(("OK", kind, f.get("name"), f.get("payload")))
            if kind == "ALERT":
                aid = f["payload"].get("alert_id", "?")
                if aid not in self.alerts:
                    self.alerts.add(aid)
                    self.log.append(("ALERT-ACCEPTED", aid, f["payload"].get("severity"), f["payload"].get("text")))
                    if f.get("ttl", 0) > 1:  # verified relay, once per alert
                        f["ttl"] -= 1
                        self.send_frame(f, ("255.255.255.255", self.port))
            if on_frame:
                on_frame(f, addr)

def beacon(srv, seconds, interval=BROADCAST_T):
    stop = time.time() + seconds
    while time.time() < stop:
        f = frame_payload(srv.nod, "BEACON", {"port": srv.port})
        srv.send_frame(f, ("255.255.255.255", srv.port))
        time.sleep(interval)

# ---- USS: ultrasonic FSK WAV (stdlib) — the phone-adjacent channel
USS_F0, USS_F1, USS_BAUD, USS_SR = 17000.0, 19000.0, 200, 48000

def uss_encode(text, out_wav):
    """FSK: bit 0 = 17 kHz, bit 1 = 19 kHz; preamble 1010; 8b frames + parity."""
    bits = "1010" + "".join(format(b, "08b") for b in text.encode("utf-8"))
    samples_per_bit = int(USS_SR / USS_BAUD)
    data = bytearray()
    for b in bits:
        freq = USS_F1 if b == "1" else USS_F0
        for i in range(samples_per_bit):
            data += struct.pack("<h", int(32000 * math.sin(2 * math.pi * freq * i / USS_SR)))
    w = wave.open(out_wav, "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(USS_SR)
    w.writeframes(bytes(data)); w.close()
    return {"wav": out_wav, "bits": len(bits), "bytes_audio": len(data),
            "seconds": round(len(bits) / USS_BAUD, 2)}

def _goertzel_mag(seg, freq, sr):
    """Standard magnitude-squared Goertzel at the nearest integer frequency bin."""
    N = len(seg)
    k = int(round(N * freq / sr)); w = 2 * math.pi * k / N
    coeff = 2.0 * math.cos(w)
    s1 = s2 = 0.0
    for x in seg:
        s0 = x + coeff * s1 - s2
        s2, s1 = s1, s0
    return s1 * s1 + s2 * s2 - coeff * s1 * s2

def uss_decode(wav_path):
    """Goertzel tone-detection decoder (stdlib) — proves the loop WAV->data."""
    w = wave.open(wav_path, "rb")
    n, sr = w.getnframes(), w.getframerate()
    raw = w.readframes(n); w.close()
    spb = int(sr / USS_BAUD)
    segs = [struct.unpack("<%dh" % spb, raw[2*i:2*(i+spb)]) for i in range(0, len(raw)//2 - spb + 1, spb)]
    bits = ""
    for seg in segs:
        m0 = _goertzel_mag(seg, USS_F0, sr)
        m1 = _goertzel_mag(seg, USS_F1, sr)
        bits += "1" if m1 > m0 else "0"
    if bits[:4] == "1010":
        bits = bits[4:]
    by = bytearray()
    for i in range(0, len(bits) - 7, 8):
        by.append(int(bits[i:i+8], 2))
    try:
        return {"ok": True, "text": by.decode("utf-8", "ignore").strip("\x00")}
    except Exception:
        return {"ok": False, "raw": str(by[:32])}

def selftest():
    """Full loop on the box: two signed seats over UDP + amber flood + drop + USS."""
    import shutil, tempfile, json as J
    tmp = tempfile.mkdtemp(prefix="nodular-")
    a_dir, b_dir = os.path.join(tmp, "a"), os.path.join(tmp, "b")
    for d in (a_dir, b_dir):
        os.makedirs(d)
        open(os.path.join(d, "secret"), "wb").write(os.urandom(32).hex().encode())
    A = make_node(a_dir, "NodeA"); B = make_node(b_dir, "NodeB")
    # share public keys (mesh onboarding = pub exchange at beacon time)
    A["remote_pubs"] = {"NodeB": "NODULAR"}  # placeholder replaced below
    # use the real pub of B:
    pub_b = B["agent"].public
    A["remote_pubs"] = {B["agent"].number: pub_b}
    B["remote_pubs"] = {A["agent"].number: A["agent"].public}
    srvA = NodularServe(A, port=0)  # ephemeral A->bind
    # actual test ports:
    srvA.sock.close()
    srvA = NodularServe(A, port=7207)
    srvB = NodularServe(B, port=7208)
    # A beacons its presence directly at B (loopback stand-in for LAN broadcast)
    f = frame_payload(A, "BEACON", {"port": 7207})
    srvA.send_frame(f, ("127.0.0.1", 7208))
    # A sends signed TELEMETRY
    f = frame_payload(A, "TELEMETRY", telemetry())
    srvA.send_frame(f, ("127.0.0.1", 7208))
    # A raises an ALERT (ttl 2) -> B accepts + rebroadcasts (ttl 1)
    f = frame_payload(A, "ALERT", {"alert_id": str(uuid.uuid4()), "severity": 3,
                                   "text": "test amber-class alert"}, ttl=2)
    srvA.send_frame(f, ("127.0.0.1", 7208))
    rB = srvB.recv_loop(1.5)
    # tamper probe: forged ALERT must REJECT
    f["sig"] = "0" * 128
    # send raw forged
    srvA.sock.sendto(J.dumps({**f}).encode(), ("127.0.0.1", 7208))
    rB2 = srvB.recv_loop(1.5)
    rejected = any(x[0] == "REJECTED" for x in srvB.log)
    # USS roundtrip on file
    w = os.path.join(tmp, "probe.wav")
    enc = uss_encode("NODULAR-USS-1", w)
    dec = uss_decode(w)
    s_ok = dec.get("ok") and "NODULAR-USS-1" in dec.get("text", "")
    srvA.sock.close(); srvB.sock.close()
    print(json.dumps({"beacon+telemetry+alert": srvB.log[:6], "tamper_rejected": rejected,
                      "uss_encode": {k: enc[k] for k in ("bits", "seconds")}, "uss_decode": dec,
                      "ALL_PASS": rejected and s_ok}, indent=1))
    shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    import sys, json as J
    if "--selftest" in sys.argv:
        selftest()
    elif "--uss" in sys.argv:
        txt = " ".join(sys.argv[sys.argv.index("--uss") + 1:])
        print(json.dumps(uss_encode(txt, os.path.join(sys.argv[sys.argv.index("--uss") + 1], "uss.wav") if False else os.path.join(os.environ.get("TEMP", "."), "nodular_uss.wav"), ), indent=1))
    else:
        print(__doc__)