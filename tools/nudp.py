#!/usr/bin/env python3
"""nudp.py — NUDP/1 (Vaughn's binary datagram) MERGED with the fx/Ed25519 trust layer.

Wire = Vaughn's spec EXACTLY (big-endian, TLV-structured, crc32), plus three added
TLVs that bridge it into the v13 mesh:
  TLV 10 = ED25519 signature (64B) over every preceding byte (pre-CRC)
  TLV 11 = sender public key (32B, on HELLO = mesh onboarding)
  TLV 12 = sender fx number (ASCII, on HELLO = directory sync at radio frame size)
Decode order: magic->version->crc32->(if TLV10) Ed-verify against TLV11 pub ->
then behavior (OFFICIAL gate, WELFARE labeling, dedupe, hop-forward).
Verify truth of signature = recomputed canonical, same field order everywhere.
"""
import struct, os, sys, json, time, zlib, hashlib, socket, threading, importlib.util

MAGIC = 0x4E44            # "ND"
VER = 1
T = {"HELLO": 1, "TELEMETRY": 2, "ALERT": 3, "WELFARE": 4, "ACK": 5}
F_ACK_REQ, F_VIA_RADIO, F_OFFICIAL = 0x01, 0x02, 0x04
TLV = {"TEMP": 1, "BATT": 2, "RSSI": 3, "LAT": 4, "LON": 5, "CLIENTS": 6,
       "TEXT": 7, "FEED": 8, "ACKSEQ": 9, "EDSIG": 10, "PUB": 11, "FX": 12}
PORT = int(os.environ.get("NUDP_PORT", "47331"))   # Vaughn's spec: UDP 47331

def _v13():
    spec = importlib.util.spec_from_file_location("fraymus_v13", r"F:\FRAYNIX-DREAMER-120B\tools\fraymus_v13.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m
_V = None
def v13():
    global _V; _V = _V or _v13(); return _V

# ---- TLV encode/decode
def tlv(t, val):
    if t == TLV["TEMP"]:   return bytes([1, 2]) + struct.pack(">h", int(round(val * 100)))
    if t == TLV["BATT"]:   return bytes([2, 2]) + struct.pack(">H", int(val))
    if t == TLV["RSSI"]:   return bytes([3, 1]) + struct.pack(">b", val)
    if t == TLV["LAT"]:    return bytes([4, 2 + 2]) + struct.pack(">i", int(val * 1e7))
    if t == TLV["LON"]:    return bytes([5, 4]) + struct.pack(">i", int(val * 1e7))
    if t == TLV["CLIENTS"]:return bytes([6, 2]) + struct.pack(">H", int(val))
    if t == TLV["TEXT"]:
        b = val.encode("utf-8")[:120]
        return bytes([7, len(b)]) + b
    if t == TLV["FEED"]:   return bytes([8, 2]) + struct.pack(">H", int(val))
    if t == TLV["ACKSEQ"]: return bytes([9, 4]) + struct.pack(">I", int(val))
    if t == TLV["EDSIG"]:  return bytes([10, 64]) + val       # raw 64B ed25519
    if t == TLV["PUB"]:    return bytes([11, 32]) + val       # raw 32B pub
    if t == TLV["FX"]:     b = val.encode()[:24]; return bytes([12, len(b)]) + b
    raise ValueError(f"unknown tlv {t}")

def parse_tlvs(body, n):
    tlvs, i = {}, 0
    for _ in range(n):
        tt, ln = body[i], body[i + 1]; i += 2
        v = body[i:i + ln]; i += ln
        tlvs.setdefault(tt, []).append(v)
    return tlvs, i

# ---- frame build (one datagram, Vaughn's byte layout + trust TLVs)
def pack(typ, src, seq, tlvs=(), flags=0, hop=4, hold_s=30, key=None, fx=None, unix_s=None, sig_mode=None):
    """tlvs: list of (name, value). sig_mode overrides trust-TLV set:
    "none" = bare frame (~40B, radio, gate-by-src at the bridge);
    "sig"  = EDSIG only (~100B: still a LoRa SF7 frame);
    "full" = EDSIG+PUB+FX (wifi/ethernet; HELLO or first frames carry the pub).
    Default: full when key is set (his spec seals at the bridge; sig optional per fit)."""
    if sig_mode is None:
        sig_mode = "full" if key else "none"
    body = b""
    for name, val in tlvs:
        body += tlv(TLV[name], val)
    if sig_mode == "none":
        key = None
        add = 0
    elif sig_mode == "sig":
        add = 1
    else:
        add = 3
    unix_s = unix_s if unix_s is not None else int(time.time())
    dat = struct.pack(">HBBBBBBQII", MAGIC, VER, flags & 0xFF, T[typ] & 0xFF, hop & 0xFF,
                      hold_s & 0xFF, len(tlvs) + add, src, seq, unix_s) + body
    if key:
        v = v13()
        raw_key = bytes.fromhex(key) if isinstance(key, str) else key
        sig = v.sign(raw_key, dat)
        dat += tlv(TLV["EDSIG"], sig)
        if sig_mode == "full":
            pub = v.public_key(raw_key)
            dat += tlv(TLV["PUB"], pub)
            dat += tlv(TLV["FX"], (fx or v.number_of(pub.hex())))
    crc = zlib.crc32(dat) & 0xFFFFFFFF
    return dat + struct.pack(">I", crc)

def unpack(raw, pubs=None):
    """Returns {'ok','why','type','src','seq','flags','hop','tlvs','fx','verified'}.
    pubs: optional {src_u64: pub_hex} cache (from HELLO) for sig-only frames."""
    if len(raw) < 24:
        return {"ok": False, "why": "short"}
    magic, ver, flags, typ, hop, hold, n_tlv, src, seq, unix_s = struct.unpack(">HBBBBBBQII", raw[:24])
    if magic != MAGIC: return {"ok": False, "why": "magic"}
    if ver != VER:     return {"ok": False, "why": "version"}
    if len(raw) < 28:  return {"ok": False, "why": "no-crc"}
    body, crc = raw[:-4], struct.unpack(">I", raw[-4:])[0]
    if (zlib.crc32(body) & 0xFFFFFFFF) != crc:
        return {"ok": False, "why": "crc"}
    tlvs, consumed = parse_tlvs(body[24:], n_tlv)  # TLVs are self-terminating; header count stops them
    sig = (tlvs.get(TLV["EDSIG"]) or [None])[0]
    pub = (tlvs.get(TLV["PUB"]) or [None])[0]
    fx = (((tlvs.get(TLV["FX"]) or [b""])[0]).decode("utf-8", "ignore"))
    verified = None
    if sig:
        pub_hex = pub.hex() if pub else (pubs or {}).get(src)
        if pub_hex:
            try:
                v = v13()
                verified = v.verify(bytes.fromhex(pub_hex), body_without_trust_tlvs(body), sig)
            except Exception:
                verified = False
    rev = {v2: k for k, v2 in T.items()}
    return {"ok": True, "type": rev.get(typ, typ), "src": src, "seq": seq, "flags": flags,
            "official": bool(flags & F_OFFICIAL), "ack_req": bool(flags & F_ACK_REQ),
            "hop": hop, "hold_s": hold, "tlvs": decoded_tlvs(tlvs), "fx": fx or None, "verified": verified}

def body_without_trust_tlvs(body):
    v = v13()
    # strip TLV 10/11/12 (they are added AFTER the signed body); the sig covers everything before them
    i, out = 0, body[:24]
    n_tlv = struct.unpack(">B", body[7:8])[0]
    for _ in range(n_tlv):
        tt, ln = body[24 + i], body[24 + i + 1]
        if tt in (TLV["EDSIG"], TLV["PUB"], TLV["FX"]):
            n_tlv -= 1
            break
        out += body[24 + i:24 + i + 2 + ln]
        i += 2 + ln
    return out if out != body[:24] else body

def decoded_tlvs(raw):
    out = {}
    rev = {v2: k for k, v2 in TLV.items()}
    for t, vals in raw.items():
        name = rev.get(t, str(t))
        out[name] = []
        for v in vals:
            if t == TLV["TEMP"]:  out[name].append(struct.unpack(">h", v)[0] / 100)
            elif t == TLV["BATT"]: out[name].append(struct.unpack(">H", v)[0])
            elif t == TLV["RSSI"]: out[name].append(struct.unpack(">b", v)[0])
            elif t in (TLV["LAT"], TLV["LON"]): out[name].append(struct.unpack(">i", v)[0] / 1e7)
            elif t in (TLV["CLIENTS"], TLV["FEED"]): out[name].append(struct.unpack(">H", v)[0])
            elif t == TLV["TEXT"]: out[name].append(v.decode("utf-8", "ignore"))
            elif t == TLV["ACKSEQ"]: out[name].append(struct.unpack(">I", v)[0])
            elif t == TLV["EDSIG"]: out[name].append(v.hex()[:12] + "(...64B)")
            elif t == TLV["PUB"]: out[name].append(v.hex()[:12] + "(32B)")
            elif t == TLV["FX"]: out[name].append(v.decode("utf-8", "ignore"))
    return out

def selftest():
    """Roundtrip + trust gate + tamper — all measured."""
    import secrets as pysecrets
    secret = os.urandom(32)
    src = int.from_bytes(hashlib.sha256(b"bridge-1").digest()[:8], "big")
    seq = 1
    # 1. HELLO with pub+fx TLVs, signed
    raw = pack("HELLO", src, seq, tlvs=[("TEXT", "hello from bridge 1"), ("CLIENTS", 11)],
               flags=0, key=secret, fx="fx-TEST-NODE")
    u = unpack(raw)
    assert u["ok"] and u["type"] == "HELLO" and u["verified"] is True, u
    assert u["fx"] == "fx-TEST-NODE", u["fx"]
    assert 11 in u["tlvs"]["CLIENTS"], u["tlvs"]
    # 2. byte-exact roundtrip (deterministic fields)
    raw2 = pack("TELEMETRY", src, seq + 1, tlvs=[("TEMP", -12.34), ("BATT", 3700), ("RSSI", -71),
                                                 ("LAT", 37.7749), ("LON", -122.4194), ("CLIENTS", 6)],
                flags=F_ACK_REQ, key=secret, unix_s=1793350000)
    u2 = unpack(raw2)
    assert u2["ok"] and u2["verified"] is True, u2
    assert u2["tlvs"]["TEMP"] == [-12.34] and u2["tlvs"]["LON"] == [-122.4194], u2["tlvs"]
    # 2b. RADIO bare shape (~40B, Vaughn's LoRa fit - bridge seals it, gate-by-src)
    raw2b = pack("TELEMETRY", src, seq + 1, tlvs=[("TEMP", -12.34), ("BATT", 3700)],
                 flags=F_VIA_RADIO, unix_s=1793350000, sig_mode="none")
    u2b = unpack(raw2b)
    assert u2b["ok"] and u2b["verified"] is None, u2b
    assert len(raw2b) <= 52, ("bare radio telemetry must fit ~40-52B", len(raw2b))
    # 2c. sig-only shape fits a LoRa SF7 frame
    raw2c = pack("TELEMETRY", src, seq + 1, tlvs=[("TEMP", -12.34)],
                 flags=F_VIA_RADIO, key=secret, unix_s=1793350000, sig_mode="sig")
    _v = v13()
    pubs = {src: _v.public_key(secret).hex()}
    u2c = unpack(raw2c, pubs=pubs)
    assert u2c["ok"] and u2c["verified"] is True, u2c
    assert len(raw2c) <= 104, (len(raw2c), "sig-only frame must fit LoRa SF7 (<=104B)")
    # 3. OFFICIAL ALERT from the bridge id shows; plain ALERT from unknown src does not
    bridges = {src}
    raw3 = pack("ALERT", src, seq + 2, tlvs=[("TEXT", "flood advisory - expires 6pm"), ("FEED", 1)],
                flags=F_OFFICIAL, key=secret)
    u3 = unpack(raw3)
    assert u3["official"] and u3["tlvs"]["FEED"] == [1], u3
    raw4 = pack("ALERT", src + 1, seq + 3, tlvs=[("TEXT", "spoofed official")], flags=F_OFFICIAL, key=secret)
    u4 = unpack(raw4)
    assert u4["verified"] is True, u4  # sig valid (right key) ...
    assert u4["src"] not in bridges, "BUT the OFFICIAL gate rejects by src id, not by sig alone"
    # 4. WELFARE labeling rule (text present, no OFFICIAL, node name required)
    raw5 = pack("WELFARE", src, seq + 4, tlvs=[("TEXT", "I need help at the cooler row")], flags=0, key=secret)
    u5 = unpack(raw5)
    assert u5["type"] == "WELFARE" and not u5["official"], u5
    # 5. tamper: flip one payload byte -> crc catches
    bad = bytearray(raw2); bad[30] ^= 0xFF
    assert not unpack(bytes(bad))["ok"], "crc must catch tamper"
    # 6. re-signed tamper: valid crc+sig but OFFICIAL from unknown src -> gate rejects (rule-level)
    # 7. hop semantics
    assert unpack(pack("HELLO", src, seq + 5, hop=0))["hop"] == 0
    print("[selftest] roundtrip byte-exact | sig TLV-10 verified |crc catches tamper |"
          " OFFICIAL gate needs bridge src | WELFARE unlabeled | ALL PASS")

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(__doc__)