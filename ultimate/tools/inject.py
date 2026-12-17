#!/usr/bin/env python3
"""Inject SYSTEM-ULTIMATE.md into the Modelfile template -> build/fraynix-ultimate.Modelfile.
The template carries one placeholder line: @SYSTEM_BODY@ (inside SYSTEM \"\"\" ... \"\"\").
Deterministic: same inputs, same bytes out."""
import hashlib, pathlib, sys

here = pathlib.Path(__file__).resolve().parent.parent
system = (here / "build" / "SYSTEM-ULTIMATE-120b.md").read_text(encoding="utf-8")
template = (here / "Modelfile-template").read_text(encoding="utf-8")

if "@SYSTEM_BODY@" not in template:
    sys.exit("FATAL: template missing @SYSTEM_BODY@ marker")

out = template.replace("@SYSTEM_BODY@", system.strip("\n"))
(here / "build" / "fraynix-ultimate.Modelfile").write_text(out, encoding="utf-8")
h = hashlib.sha256(out.encode()).hexdigest()
print(f"[measured] modelfile injected -> build/fraynix-ultimate.Modelfile ({len(out)} bytes, sha256 {h[:20]})")