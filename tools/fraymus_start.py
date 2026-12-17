#!/usr/bin/env python3
"""
fraymus start — Connect local coding agents to Fraymus Sovereign Unsloth Mirror.
Architect: Vaughn D. Scott / EYEOVERTHINK (US Reg #6098807)

Supports:
- claude (Claude Code)
- codex (Codex CLI / OpenAI Codex)
- vscode (VS Code Continue / Copilot local endpoint)
- opencode (OpenCode interpreter)
- hermes (Hermes Agent / NousResearch)
- openclaw (OpenClaw autonomous agent)

Usage:
  python tools/fraymus_start.py <agent> [--model <model_id>] [--port <port>] [--api-base <url>]
"""

import sys
import os
import json
import argparse
import urllib.request
import urllib.error

SUPPORTED_AGENTS = ["claude", "codex", "vscode", "opencode", "hermes", "openclaw"]

def main():
    parser = argparse.ArgumentParser(description="Connect external agents to Fraymus Unsloth Mirror.")
    parser.add_argument("agent", choices=SUPPORTED_AGENTS, help="Agent to connect (e.g. claude, codex, hermes)")
    parser.add_argument("--model", default="Qwen3.8-27B-GGUF", help="Model ID to serve (default: Qwen3.8-27B-GGUF)")
    parser.add_argument("--port", type=int, default=8080, help="Fraymus Daemon port (default: 8080)")
    parser.add_argument("--api-base", default=None, help="Custom API Base URL")

    args = parser.parse_args()
    api_base = args.api_base or f"http://localhost:{args.port}/v1"

    print("=" * 68)
    print(" FRAYMUS SOVEREIGN UNSLOTH MIRROR // AGENT CONNECT")
    print(" Architect: Vaughn D. Scott / EYEOVERTHINK (US Reg #6098807)")
    print("=" * 68)

    # Attempt to notify Fraymus Daemon of connection event
    daemon_url = f"http://localhost:{args.port}/api/unsloth/agents/connect"
    payload = {
        "agent": args.agent,
        "model": args.model
    }

    corr_uuid = "local-offline-uuid"
    try:
        req = urllib.request.Request(
            daemon_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            corr_uuid = data.get("correlation_uuid", corr_uuid)
            print(f"[SYNAPSE BUS] Connected {args.agent.upper()} to model '{args.model}'")
            print(f"[CORRELATION] UUID: {corr_uuid}")
    except Exception as e:
        print(f"[SYNAPSE WARN] Daemon offline or unreachable ({e}); proceeding with offline config.")

    print("\n[ENVIRONMENT VARIABLES]")
    print(f"  export OPENAI_BASE_URL=\"{api_base}\"")
    print(f"  export OPENAI_API_KEY=\"fraymus-local\"")
    print(f"  export ANTHROPIC_BASE_URL=\"{api_base}\"")
    print(f"  export MODEL_NAME=\"{args.model}\"")

    print("\n[LAUNCH INSTRUCTIONS]")
    if args.agent == "claude":
        print(f"  claude --model \"{args.model}\"")
    elif args.agent == "codex":
        print(f"  codex --api-base \"{api_base}\" --model \"{args.model}\"")
    elif args.agent == "vscode":
        print(f"  Configure Continue in VS Code: apiBase=\"{api_base}\", model=\"{args.model}\"")
    elif args.agent == "opencode":
        print(f"  opencode --endpoint \"{api_base}\" --model \"{args.model}\"")
    elif args.agent == "hermes":
        print(f"  hermes run --model \"{args.model}\" --api-base \"{api_base}\"")
    elif args.agent == "openclaw":
        print(f"  openclaw run --endpoint \"{api_base}\" --model \"{args.model}\"")

    print("=" * 68)
    return 0

if __name__ == "__main__":
    sys.exit(main())
