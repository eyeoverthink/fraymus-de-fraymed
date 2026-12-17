#!/usr/bin/env python3
"""agent_intro.py — local-only orientation packet and introduction log for external agents.

Any agent (Grok, Claude, Copilot, an ollama persona, ...) that pulls this repository runs
this first. It never performs network calls. It:

  * prints a verified map of the repository and the commands to run each part,
  * checks the continuity invariants (identity, signatures, registry, ledger, hygiene)
    and reports PASS / WARN / FAIL per item (exit code 1 on any FAIL),
  * optionally records the agent's introduction (--register) as a `guest` entity with
    no seat and no tools in ecs/registry.json plus an ECS_AGENT_INTRODUCED ledger event.

Usage:
  python tools/agent_intro.py [--output <path-under-repo>] [--json] [--ledger-tail N]
  python tools/agent_intro.py --register "<NAME>" --role "<role>" [--platform <name>]
"""
import argparse
import json
import os
import re
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ecs import ecs_orchestrator as ecs  # noqa: E402
from tools import bundle_context as bundle  # noqa: E402

PACKET_LIMIT = 20_000
DEFAULT_LEDGER_TAIL = 5
GUEST_PREFIX = "fx-guest-"
READ_ORDER = (
    "AGENTS.md",
    "docs/agent-onboarding/README.md",
    "docs/agent-onboarding/SKILLS_AND_METHODS.md",
    "README.md",
    "dreams/INDEX.md",
    "ecs/registry.json",
    "permissions.json",
    "CognitiveEventLedger.jsonl",
    "ecs/grok_seat_bootstrap.md",
)
MAP = (
    ("dreams/", "numbered, signed dreams + INDEX.md ledger"),
    ("plans/", "numbered plans written by the verified tool loop"),
    ("CognitiveEventLedger.jsonl", "every state transition, JSONL"),
    ("ecs/registry.json", "ECS world state: seats, entities, components, councils"),
    ("ecs/ecs_orchestrator.py", "council runner: API/browser seats, mutations, voting, signing"),
    ("ecs/grok_seat_bootstrap.md", "wire protocol the seats speak"),
    ("tools/sign_dream.py", "signs with the agent's own key"),
    ("tools/verify_dream.py", "positive + negative-control verification"),
    ("tools/bundle_context.py", "local-only reviewed context bundle"),
    ("tools/tryme_loop.py", "harness-executed tool loop under permissions.json"),
    ("tools/identity/pub.txt", "committed public identity (secret lives outside the repo)"),
    ("src/FraymusDreamer120BDaemon.java", "daemon :8080 — ollama bridge, sign/commit chain"),
    ("FRAYNIX-DREAMER-120B.Modelfile", "persona constitution"),
    ("permissions.json", "what a loop may read / write / run"),
    ("skills/", "doctrine cards: counterevidence, coverage, loop discipline"),
    ("MANIFEST.json", "SHA-256 manifest of continuity artifacts"),
)
COMMANDS = (
    ("Orientation packet", "python tools/agent_intro.py"),
    ("Verify newest dream", "python tools/verify_dream.py --latest"),
    ("Unit tests", "python -m unittest ecs.test_ecs_orchestrator tools.test_bundle_context tools.test_agent_intro tools.test_keydir"),
    ("Build persona", "ollama create fraynix-dreamer-ultimate:120b -f FRAYNIX-DREAMER-120B.Modelfile"),
    ("Daemon", 'javac src/FraymusDreamer120BDaemon.java && java -cp src FraymusDreamer120BDaemon "<repo root>"'),
    ("Council (API, gated)", 'python ecs/ecs_orchestrator.py --mode api --deliberate "objective"'),
    ("Council (browser)", "python ecs/ecs_orchestrator.py --mode browser --login grok_seat_1"),
    ("Reviewed context", "python tools/bundle_context.py  # then read it, then --context-file"),
    ("Tool loop", 'python tools/tryme_loop.py "task" --max-steps 6'),
)
REQUIRED_IGNORES = ("ecs/profiles/", "ecs/context_bundle.md", "docs/agent-onboarding/INTRO_PACKET.md")


def _read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def _exists(rel):
    return (ROOT / rel).exists()


def _check(name, ok, detail="", warn=False):
    status = "PASS" if ok else ("WARN" if warn else "FAIL")
    return {"check": name, "status": status, "detail": detail}


SIG_VALID = "valid"
SIG_CRLF = "crlf"
SIG_INVALID = "invalid"


def verify_signature(rel):
    """Verify <rel>.sig against the committed public identity using the vendored Ed25519.

    Returns SIG_VALID, SIG_CRLF (the signature covers the CRLF rendering of the file, i.e.
    it was signed in an autocrlf checkout and only needs re-signing, not distrust), or
    SIG_INVALID (stale or tampered). The negative control must fail in every case.
    """
    import importlib.util

    spec = importlib.util.spec_from_file_location("fraymus_v13", ROOT / "tools" / "fraymus_v13.py")
    v13 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v13)
    pub = bytes.fromhex(_read("tools/identity/pub.txt").strip())
    data = (ROOT / rel).read_bytes()
    sig = bytes.fromhex(_read(rel + ".sig").strip())
    if v13.verify(pub, data + b"x", sig):
        return SIG_INVALID
    if v13.verify(pub, data, sig):
        return SIG_VALID
    if b"\r\n" not in data and v13.verify(pub, data.replace(b"\n", b"\r\n"), sig):
        return SIG_CRLF
    return SIG_INVALID


def registry_report(reg):
    problems = []
    seats = reg.get("seats", {})
    entities = reg.get("entities", {})
    for eid, ent in entities.items():
        comps = ent.get("components", {})
        seat = comps.get("SeatBindingComponent", {}).get("seat_id")
        if seat is not None and seat not in seats:
            problems.append(f"{eid} bound to unknown seat {seat}")
    for cid, council in reg.get("councils", {}).items():
        unknown = [m for m in council.get("members", []) if m not in entities]
        if unknown:
            problems.append(f"{cid} has unknown members {unknown}")
        total = sum(ecs.member_weight(reg, m) for m in council.get("members", []) if m in entities)
        if council.get("quorum", 0) > total:
            problems.append(f"{cid} quorum {council.get('quorum')} exceeds total weight {total}")
    return problems


def run_checks(ledger_tail):
    checks = []
    checks.append(_check("identity public key present", _exists("tools/identity/pub.txt")
                         and _exists("tools/identity/number.txt")))
    if _exists("tools/identity/number.txt") and _exists("ecs/registry.json"):
        number = _read("tools/identity/number.txt").strip()
        try:
            reg = ecs.load_registry()
        except (OSError, ValueError) as exc:
            reg = None
            checks.append(_check("registry parses", False, str(exc)))
        if reg is not None:
            checks.append(_check("registry parses", True,
                                 f"{len(reg.get('entities', {}))} entities, "
                                 f"{len(reg.get('seats', {}))} seats, {len(reg.get('councils', {}))} councils"))
            checks.append(_check("resident identity registered", number in reg.get("entities", {}),
                                 number))
            problems = registry_report(reg)
            checks.append(_check("registry references resolve", not problems, "; ".join(problems)))
    else:
        checks.append(_check("registry parses", _exists("ecs/registry.json")))

    for rel in ("dreams/INDEX.md",) + tuple(f"dreams/{n}" for n in newest("dreams", 1)):
        if _exists(rel) and _exists(rel + ".sig"):
            try:
                state = verify_signature(rel)
                ok = state == SIG_VALID
                detail = {SIG_VALID: "valid and negative control fails",
                          SIG_CRLF: "signature covers the CRLF rendering of this LF file: signed in an "
                                    "autocrlf checkout; content intact, re-sign with tools/sign_dream.py",
                          SIG_INVALID: "signature does not verify (stale or tampered)"}[state]
            except (OSError, ValueError) as exc:
                ok, detail = False, str(exc)
            checks.append(_check(f"{rel} signature", ok, detail))
        else:
            checks.append(_check(f"{rel} signature", False, "file or .sig missing"))

    ledger_lines = []
    if _exists("CognitiveEventLedger.jsonl"):
        raw = _read("CognitiveEventLedger.jsonl").splitlines()
        bad = 0
        for line in raw[-max(ledger_tail, 20):]:
            if not line.strip():
                continue
            try:
                ledger_lines.append(json.loads(line))
            except ValueError:
                bad += 1
        checks.append(_check("ledger tail is well-formed JSONL", bad == 0,
                             f"{len(raw)} lines, {bad} malformed in tail"))
    else:
        checks.append(_check("ledger tail is well-formed JSONL", False, "ledger missing"))

    ignores = _read(".gitignore").splitlines() if _exists(".gitignore") else []
    missing = [p for p in REQUIRED_IGNORES if p not in ignores]
    checks.append(_check(".gitignore protects private files", not missing, ", ".join(missing)))
    checks.append(_check("no stale orchestrator lock", not ecs.LOCK_PATH.exists(),
                         str(ecs.LOCK_PATH.relative_to(ROOT)) if ecs.LOCK_PATH.exists() else "",
                         warn=True))
    docs = [p for p in READ_ORDER if not _exists(p)]
    checks.append(_check("onboarding read list present", not docs, ", ".join(docs)))
    forged = sorted(p.name for p in ecs.FORGED_TOOLS_DIR.glob("*")) if ecs.FORGED_TOOLS_DIR.exists() else []
    checks.append(_check("forged tools inventory", True,
                         f"{len(forged)} untrusted file(s): {', '.join(forged[:10])}" if forged else "none"))
    return checks, ledger_lines[-ledger_tail:] if ledger_tail > 0 else []


def newest(rel_dir, limit=3):
    d = ROOT / rel_dir
    if not d.exists():
        return []
    return sorted(p.name for p in d.glob("*.md") if p.name[:4].isdigit())[-limit:]


def build_packet(ledger_tail=DEFAULT_LEDGER_TAIL):
    checks, tail = run_checks(ledger_tail)
    out = ["# FRAYNIX agent orientation packet",
           f"- Generated: {datetime.now(timezone.utc).isoformat()} (local clock; treat as UTC-SUSPECT)",
           "- Scope: local read-only snapshot; no network calls were made.",
           "- Contract: AGENTS.md -> docs/agent-onboarding/INTRODUCTION_PROTOCOL.md", ""]
    out.append("## Read in this order")
    out += [f"{i}. `{p}`" + ("" if _exists(p) else " (MISSING)") for i, p in enumerate(READ_ORDER, 1)]
    out += ["", "## Map", "| Path | Present | Purpose |", "|---|---|---|"]
    out += [f"| `{p}` | {'yes' if _exists(p) else 'no'} | {why} |" for p, why in MAP]
    out += ["", "## Run", "| Goal | Command |", "|---|---|"]
    out += [f"| {g} | `{c}` |" for g, c in COMMANDS]

    if _exists("ecs/registry.json"):
        try:
            reg = ecs.load_registry()
        except (OSError, ValueError):
            reg = {}
        out += ["", "## ECS registry"]
        for sid, s in reg.get("seats", {}).items():
            out.append(f"- seat `{sid}`: mode {s.get('mode')}, status {s.get('status')}")
        for eid, ent in reg.get("entities", {}).items():
            comps = ent.get("components", {})
            out.append(f"- entity `{eid}` **{ent.get('name')}** ({ent.get('type', 'agent')}): "
                       f"{comps.get('IdentityComponent', {}).get('role', '?')}; "
                       f"seat {comps.get('SeatBindingComponent', {}).get('seat_id', 'none')}; "
                       f"tools {comps.get('ToolComponent', {}).get('allowed', [])}")
        for cid, c in reg.get("councils", {}).items():
            out.append(f"- council `{cid}` **{c.get('name')}**: {len(c.get('members', []))} members, "
                       f"quorum {c.get('quorum')}")

    out += ["", "## Newest artifacts"]
    out += [f"- dreams/{n}" for n in newest("dreams")] or ["- (no numbered dreams)"]
    out += [f"- plans/{n}" for n in newest("plans")] or ["- (no plans)"]
    out += ["", f"## Ledger tail (last {len(tail)} events; types only, read the file for detail)"]
    out += [f"- {e.get('ts', '?')} `{e.get('type', e.get('event', '?'))}`" for e in tail] or ["- (empty)"]
    out += ["", "## Invariant checklist", "| Check | Status | Detail |", "|---|---|---|"]
    out += [f"| {c['check']} | {c['status']} | {c['detail']} |" for c in checks]
    failed = [c["check"] for c in checks if c["status"] == "FAIL"]
    out += ["", f"**Result: {'FAIL — ' + ', '.join(failed) if failed else 'PASS'}**", "",
            "Next: reply with the `ecs-intro` card from docs/agent-onboarding/INTRODUCTION_PROTOCOL.md."]
    text = ecs.redact_secrets("\n".join(out) + "\n")
    if len(text) > PACKET_LIMIT:
        text = text[:PACKET_LIMIT - len(bundle.TRUNCATION_MARKER)] + bundle.TRUNCATION_MARKER
    return text, checks


def register_guest(name, role, platform):
    """Add a seatless, toolless guest entity and log ECS_AGENT_INTRODUCED. Returns the entity id."""
    if not ecs.SAFE_NAME.match(name) or len(name) > 64:
        raise ValueError("name must be 1-64 chars of letters, digits, '_', '.', '-'")
    if not role.strip() or len(role) > 200:
        raise ValueError("role must be 1-200 characters")
    fd = os.open(ecs.LOCK_PATH, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        reg = ecs.load_registry()
        for eid, ent in reg["entities"].items():
            if ent.get("name") == name:
                raise ValueError(f"an entity named {name} already exists ({eid}); introductions are logged once")
        eid = GUEST_PREFIX + uuid.uuid4().hex[:12]
        reg["entities"][eid] = {
            "name": name,
            "type": "guest",
            "introduced": datetime.now(timezone.utc).isoformat(),
            "components": {
                "IdentityComponent": {"role": role.strip(), "platform": platform},
                "ToolComponent": {"allowed": []},
            },
        }
        ecs.save_registry(reg)
        ecs.append_ledger("ECS_AGENT_INTRODUCED", {"entity": eid, "name": name, "platform": platform,
                                                  "role": role.strip()})
        return eid
    finally:
        ecs.LOCK_PATH.unlink()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--output", help="write the packet to this path (inside the repository)")
    ap.add_argument("--json", action="store_true", help="print the checklist as JSON instead of markdown")
    ap.add_argument("--ledger-tail", type=int, default=DEFAULT_LEDGER_TAIL)
    ap.add_argument("--register", metavar="NAME", help="log this agent's introduction as a guest entity")
    ap.add_argument("--role", help="one-line role for --register")
    ap.add_argument("--platform", default="other", help="platform label for --register (grok, claude, ...)")
    a = ap.parse_args(argv)

    if a.register:
        if not a.role:
            ap.error("--register requires --role")
        if not re.match(r"[A-Za-z0-9_.:-]{1,40}\Z", a.platform):
            ap.error("--platform must be 1-40 chars of letters, digits, '_', '.', ':', '-'")
        try:
            eid = register_guest(a.register, a.role, a.platform)
        except (OSError, ValueError) as exc:
            print(f"[agent_intro] error: {exc}", file=sys.stderr)
            return 1
        print(f"[agent_intro] Introduced {a.register} as {eid} (type guest, no seat, no tools). "
              "Capabilities are granted by the owner through a deliberated council run.")
        return 0

    packet, checks = build_packet(a.ledger_tail)
    if a.json:
        print(json.dumps({"checks": checks}, indent=2))
    elif a.output:
        try:
            dest, rel = bundle.repo_path(a.output, must_exist=False)
        except ValueError as exc:
            print(f"[agent_intro] error: {exc}", file=sys.stderr)
            return 1
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(packet, encoding="utf-8")
        print(f"[agent_intro] Wrote {rel} ({len(packet)} chars)")
    else:
        sys.stdout.write(packet)
    return 1 if any(c["status"] == "FAIL" for c in checks) else 0


if __name__ == "__main__":
    sys.exit(main())
