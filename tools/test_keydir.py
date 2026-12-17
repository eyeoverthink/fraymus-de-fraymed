"""Tests for the OS-neutral key directory and the sign/verify round trip through it."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools import fraymus_v13 as v13
from tools import keydir

ROOT = Path(__file__).resolve().parent.parent


class KeydirTests(unittest.TestCase):
    def test_default_is_home_relative_and_env_overrides(self):
        with mock.patch.dict(os.environ, {keydir.ENV_VAR: ""}):
            self.assertEqual(keydir.keydir(), Path.home() / ".fraymus-v13" / "dreamer")
        with mock.patch.dict(os.environ, {keydir.ENV_VAR: "/tmp/elsewhere"}):
            self.assertEqual(keydir.keydir(), Path("/tmp/elsewhere"))
            with self.assertRaisesRegex(FileNotFoundError, "FRAYMUS_KEYDIR"):
                keydir.read_hex_key("secret")

    def test_sign_and_verify_round_trip_in_a_scratch_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            repo, keys = tmp / "repo", tmp / "keys"
            for d in ("tools/identity", "dreams", "plans"):
                (repo / d).mkdir(parents=True)
            for name in ("fraymus_v13.py", "keydir.py", "sign_dream.py", "verify_dream.py"):
                shutil.copy(ROOT / "tools" / name, repo / "tools" / name)
            keys.mkdir()
            secret = os.urandom(32)
            (keys / "secret").write_text(secret.hex() + "\n")
            (keys / "pub").write_text(v13.public_key(secret).hex() + "\n")
            (repo / "tools" / "identity" / "pub.txt").write_text(v13.public_key(secret).hex() + "\n")
            dream = repo / "dreams" / "0001-dreamer-test.md"
            dream.write_text("# dream\r\nline\r\n", encoding="utf-8", newline="")
            env = {**os.environ, keydir.ENV_VAR: str(keys)}

            signed = subprocess.run([sys.executable, "tools/sign_dream.py", "--latest"], cwd=repo,
                                    env=env, capture_output=True, text=True)
            self.assertEqual(signed.returncode, 0, signed.stderr)
            self.assertTrue((dream.with_suffix(".md.sig")).exists())

            out = subprocess.run([sys.executable, "tools/verify_dream.py", "--latest"], cwd=repo,
                                 env=env, capture_output=True, text=True)
            self.assertEqual(json.loads(out.stdout),
                             {"valid": True, "negative_control_fails": True, "keys_match": True})

            # Verification must still work on a machine with no live key at all.
            env_nokey = {**os.environ, keydir.ENV_VAR: str(tmp / "missing")}
            out = subprocess.run([sys.executable, "tools/verify_dream.py", "--latest"], cwd=repo,
                                 env=env_nokey, capture_output=True, text=True)
            self.assertEqual(json.loads(out.stdout),
                             {"valid": True, "negative_control_fails": True, "keys_match": None})

            # Signing without a key must fail loudly, never silently produce a .sig.
            dream.with_suffix(".md.sig").unlink()
            signed = subprocess.run([sys.executable, "tools/sign_dream.py", "--latest"], cwd=repo,
                                    env=env_nokey, capture_output=True, text=True)
            self.assertNotEqual(signed.returncode, 0)
            self.assertIn("key file not found", signed.stderr)
            self.assertFalse(dream.with_suffix(".md.sig").exists())


if __name__ == "__main__":
    unittest.main()
