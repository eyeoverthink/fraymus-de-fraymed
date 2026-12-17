#!/usr/bin/env python3
"""Local-only context bundler.

Builds a reviewable, redacted Markdown bundle from explicitly selected repository
files so it can be inspected and then passed to ecs/ecs_orchestrator.py
--context-file. This script never performs network calls.
"""

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ecs.ecs_orchestrator import CONTEXT_LIMIT, redact_secrets  # noqa: E402

DEFAULT_FILES = ("dreams/INDEX.md", "ecs/registry.json")
LEDGER = "CognitiveEventLedger.jsonl"
DEFAULT_OUTPUT = "ecs/context_bundle.md"
DEFAULT_LEDGER_TAIL = 20
PROTECTED = (Path("ecs/profiles"), Path(".git"))
TRUNCATION_MARKER = "\n[TRUNCATED to fit --max-chars; review and narrow --files if needed]\n"


def repo_path(path, must_exist=True):
    root = ROOT.resolve()
    candidate = Path(path)
    if not candidate.is_absolute():
        candidate = root / candidate
    resolved = candidate.resolve(strict=must_exist)
    if resolved == root or not resolved.is_relative_to(root):
        raise ValueError(f"{path} is outside the repository")
    relative = resolved.relative_to(root)
    if any(relative == p or p in relative.parents for p in PROTECTED):
        raise ValueError(f"{path} is in a protected directory")
    return resolved, relative.as_posix()


def read_section(path, tail=None):
    resolved, label = repo_path(path)
    if not resolved.is_file():
        raise ValueError(f"{path} is not a regular file")
    try:
        text = resolved.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path} is not UTF-8 text") from exc
    if tail is not None:
        lines = text.splitlines()[-tail:] if tail > 0 else []
        text = "\n".join(lines) + ("\n" if lines else "")
        label += f" (last {tail} lines)"
    return label, redact_secrets(text)


def build_bundle(files, ledger_tail, max_chars):
    if max_chars <= len(TRUNCATION_MARKER) + 80:
        raise ValueError("--max-chars is too small to hold a bundle")
    sections = [read_section(f) for f in files]
    if ledger_tail > 0 and (ROOT / LEDGER).exists():
        sections.append(read_section(LEDGER, tail=ledger_tail))
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = ("# FRAYNIX context bundle — REVIEW BEFORE USE\n\n"
           f"Generated locally at {generated}. Redaction is basic pattern matching only; "
           "inspect every line before passing this file to --context-file.\n")
    truncated = False
    for label, text in sections:
        chunk = f"\n## {label}\n\n~~~~\n{text.rstrip()}\n~~~~\n"
        if len(out) + len(chunk) > max_chars:
            room = max_chars - len(out) - len(TRUNCATION_MARKER)
            out = out + chunk[:room] + TRUNCATION_MARKER if room > 0 else \
                out[:max_chars - len(TRUNCATION_MARKER)] + TRUNCATION_MARKER
            truncated = True
            break
        out += chunk
    if len(out) > max_chars:
        raise AssertionError("Bundle exceeds the configured cap")
    return out, [label for label, _ in sections], truncated


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--files", nargs="+", default=list(DEFAULT_FILES), metavar="PATH",
                        help="Repository files to include (replaces the defaults)")
    parser.add_argument("--output", default=DEFAULT_OUTPUT, metavar="PATH")
    parser.add_argument("--max-chars", type=int, default=CONTEXT_LIMIT)
    parser.add_argument("--ledger-tail", type=int, default=DEFAULT_LEDGER_TAIL,
                        help=f"Lines from the end of {LEDGER}; 0 disables")
    args = parser.parse_args(argv)
    try:
        if args.ledger_tail < 0:
            raise ValueError("--ledger-tail must be zero or positive")
        output, output_label = repo_path(args.output, must_exist=False)
        if output.is_dir():
            raise ValueError("--output must be a file path")
        bundle, labels, truncated = build_bundle(args.files, args.ledger_tail, args.max_chars)
        output.write_text(bundle, encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"[bundle_context] Error: {exc}\n")
    print(f"[bundle_context] Wrote {output_label} ({len(bundle)} chars"
          f"{', TRUNCATED' if truncated else ''}) from: {', '.join(labels)}")
    print("[bundle_context] Review the bundle manually before using --context-file.")


if __name__ == "__main__":
    main()
