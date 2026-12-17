"""verify_dream.py exit codes and clean JSON errors (proposal: verify_dream_exit)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import fraymus_v13 as v13

ROOT = Path(__file__).resolve().parent.parent
SECRET = bytes(range(7, 39))


class VerifyDreamExitTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.repo = self.tmp / "repo"
        for d in ("tools/identity", "dreams"):
            (self.repo / d).mkdir(parents=True)
        for name in ("fraymus_v13.py", "keydir.py", "verify_dream.py"):
            shutil.copy(ROOT / "tools" / name, self.repo / "tools" / name)
        (self.repo / "tools/identity/pub.txt").write_text(v13.public_key(SECRET).hex() + "\n")
        self.dream = self.repo / "dreams" / "0001-dreamer-x.md"
        self.dream.write_bytes(b"# dream\nline\n")
        self.sig = Path(str(self.dream) + ".sig")
        self.sig.write_text(v13.sign(SECRET, self.dream.read_bytes()).hex())
        self.env = {**os.environ, "FRAYMUS_KEYDIR": str(self.tmp / "nokey")}

    def run_verify(self, *args, env=None):
        p = subprocess.run([sys.executable, "tools/verify_dream.py", *args], cwd=self.repo,
                           env=env or self.env, capture_output=True, text=True)
        self.assertEqual(p.stderr, "", "verify_dream must keep stderr empty (daemon merges it)")
        return p.returncode, json.loads(p.stdout)

    def test_valid_exits_0_with_unchanged_shape(self):
        code, out = self.run_verify("--latest")
        self.assertEqual(code, 0)
        self.assertEqual(out, {"valid": True, "negative_control_fails": True, "keys_match": None})

    def test_tampered_exits_1(self):
        self.dream.write_bytes(b"# dream\nline edited\n")
        code, out = self.run_verify("--latest")
        self.assertEqual(code, 1)
        self.assertEqual(out, {"valid": False, "negative_control_fails": True, "keys_match": None})

    def test_crlf_rendering_exits_1(self):
        self.dream.write_bytes(b"# dream\r\nline\r\n")
        self.assertEqual(self.run_verify("dreams/0001-dreamer-x.md")[0], 1)

    def test_missing_sig_is_clean_json_and_exit_1(self):
        self.sig.unlink()
        code, out = self.run_verify("--latest")
        self.assertEqual(code, 1)
        self.assertEqual(out["error"], "missing_sig")
        self.assertIs(out["valid"], False)
        self.assertIn("keys_match", out)

    def test_bad_sig_hex_exit_1(self):
        self.sig.write_text("zz-not-hex")
        code, out = self.run_verify("--latest")
        self.assertEqual((code, out["error"]), (1, "bad_sig"))

    def test_no_dream_exit_1(self):
        self.dream.unlink()
        self.sig.unlink()
        self.assertEqual(self.run_verify("--latest"), (1, {"error": "no signed dream found"}))

    def test_bad_committed_pub_exit_2(self):
        (self.repo / "tools/identity/pub.txt").write_text("nothex")
        code, out = self.run_verify("--latest")
        self.assertEqual((code, out["error"]), (2, "pub_key_error"))

    def test_live_key_parity(self):
        keys = self.tmp / "keys"
        keys.mkdir()
        (keys / "pub").write_text(v13.public_key(SECRET).hex())
        env = {**os.environ, "FRAYMUS_KEYDIR": str(keys)}
        self.assertEqual(self.run_verify("--latest", env=env)[0], 0)
        (keys / "pub").write_text(v13.public_key(bytes(32)).hex())
        code, out = self.run_verify("--latest", env=env)
        self.assertEqual((code, out["keys_match"]), (1, False))
        (keys / "pub").write_text("garbage")
        code, out = self.run_verify("--latest", env=env)
        self.assertEqual((code, out["error"]), (2, "live_key_error"))


if __name__ == "__main__":
    unittest.main()
