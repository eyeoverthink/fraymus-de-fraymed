"""keydir.py — OS-neutral location of the DREAMER's own v13 key material.

Resolution order:
  1. FRAYMUS_KEYDIR environment variable (explicit, absolute or ~-relative)
  2. <home>/.fraymus-v13/dreamer  (identical to %USERPROFILE%\\.fraymus-v13\\dreamer
     on Windows, so existing installs keep working unchanged)

The directory holds `secret` and `pub` (hex). It lives OUTSIDE the repo per the
owner-key-boundary doctrine; this module never reads, prints, or copies the secret.
"""
import os
from pathlib import Path

ENV_VAR = "FRAYMUS_KEYDIR"


def keydir() -> Path:
    override = os.environ.get(ENV_VAR, "").strip()
    if override:
        return Path(override).expanduser()
    return Path.home() / ".fraymus-v13" / "dreamer"


def key_path(name: str) -> Path:
    return keydir() / name


def read_hex_key(name: str) -> bytes:
    """Return the raw bytes of `secret` or `pub`; raises FileNotFoundError with a hint."""
    path = key_path(name)
    try:
        return bytes.fromhex(path.read_text(encoding="utf-8").strip())
    except FileNotFoundError:
        raise FileNotFoundError(
            f"key file not found: {path} (set {ENV_VAR} or create {keydir()})") from None
