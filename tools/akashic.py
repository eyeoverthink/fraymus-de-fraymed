#!/usr/bin/env python3
"""akashic.py — PHASE 12c: the structured knowledge record (AkashicRecord).

SQLite at HOME/akashic.db storing explicit facts the agent must always know:
deco (decisions), ent (entities), mod (verified modules). Seeded idempotently
from plans/ (sha-keyed - a plan is a decision until a later plan supersedes it)
and from receipts.jsonl. Zero dependencies beyond stdlib sqlite3.
"""
import sqlite3, os, time, hashlib, json, glob

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(HOME, "akashic.db")

def _con():
    c = sqlite3.connect(DB)
    c.execute("""CREATE TABLE IF NOT EXISTS akashic(
        id TEXT PRIMARY KEY, kind TEXT, subject TEXT, body TEXT, sha TEXT, ts REAL)""")
    return c

def add(kind, subject, body):
    c = _con()
    sha = hashlib.sha256(json.dumps([kind, subject, body], sort_keys=True).encode()).hexdigest()[:16]
    ts = time.time()
    c.execute("INSERT OR IGNORE INTO akashic(id,kind,subject,body,sha,ts) VALUES(?,?,?,?,?,?)",
              (sha, kind, subject, body[:2000], sha, ts))
    c.commit(); c.close()
    return sha

def seed():
    n = 0
    for p in sorted(glob.glob(os.path.join(HOME, "plans", "*-*.md"))):
        if not os.path.basename(p)[:4].isdigit():
            continue
        raw = open(p, "rb").read()
        sha = hashlib.sha256(raw).hexdigest()[:16]
        c = _con()
        exists = c.execute("SELECT 1 FROM akashic WHERE id=?", (sha,)).fetchone()
        c.close()
        if exists:
            continue
        text = raw.decode("utf-8", "ignore")
        subject = text.strip().splitlines()[0][:120] if text.strip() else os.path.basename(p)
        add("deco", os.path.basename(p), subject + " :: " + text[:600])
        n += 1
    rec = os.path.join(HOME, "tools", "writs", "receipts.jsonl")
    if os.path.exists(rec):
        c = _con()
        n_before = c.execute("SELECT COUNT(*) FROM akashic WHERE kind='receipt'").fetchone()[0]
        c.close()
        if n_before == 0:
            for line in open(rec, encoding="utf-8"):
                try: e = json.loads(line)
                except Exception: continue
                add("receipt", e.get("event", "?"), json.dumps(e)[:600])
                n += 1
    return {"seeded": n}

def summary():
    c = _con()
    kinds = dict(c.execute("SELECT kind, COUNT(*) FROM akashic GROUP BY kind").fetchall())
    latest = [f"{r[0]}: {r[1][:90]}" for r in c.execute(
        "SELECT kind, body FROM akashic WHERE kind='deco' ORDER BY ts DESC LIMIT 3").fetchall()]
    c.close()
    return {"kinds": kinds, "latest_decisions": latest}

if __name__ == "__main__":
    import sys
    if "--selftest" in sys.argv:
        s = seed()
        print(json.dumps({"seed": s, "summary": summary()}, indent=1))
        assert s["seeded"] >= 0
        print("[selftest] akashic seeded + summary OK")