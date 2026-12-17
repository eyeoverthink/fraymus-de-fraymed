#!/usr/bin/env python3
"""run_logic_chain.py — FRAYMUS 16-stage double-pass logic chain CLI & bridge."""
import sys, os, json

BASE = os.path.dirname(os.path.abspath(__file__))
CHAIN_DIR = os.path.join(BASE, "logic_chain")
sys.path.insert(0, CHAIN_DIR)

from app.engine import execute, export_skill

def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: run_logic_chain.py <request_text>"}))
        sys.exit(1)
    
    request = sys.argv[1].strip()
    config_path = os.path.join(CHAIN_DIR, "config", "providers.json")
    with open(config_path, "r", encoding="utf-8") as f:
        config = json.load(f)
    
    run = execute(request, config)
    candidate = export_skill(run)
    
    out = {
        "id": run.get("id"),
        "status": run.get("status"),
        "request": run.get("request"),
        "stages": len(run.get("stages", [])),
        "ledger": run.get("ledger", {}),
        "candidate_skill": candidate
    }
    print(json.dumps(out))

if __name__ == "__main__":
    main()
