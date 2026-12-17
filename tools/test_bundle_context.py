import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import ecs.ecs_orchestrator as ecs
from tools import bundle_context


class BundleContextTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for name in ("dreams", "ecs", "tools"):
            (self.root / name).mkdir()
        (self.root / "dreams" / "INDEX.md").write_text("# INDEX\n| 0001 | dream |\n", encoding="utf-8")
        (self.root / "ecs" / "registry.json").write_text(json.dumps({"schema": "test"}), encoding="utf-8")
        lines = [json.dumps({"type": f"EVENT_{i}", "detail": f"api_key=secret{i}"}) for i in range(30)]
        (self.root / "CognitiveEventLedger.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
        for module in (bundle_context, ecs):
            patcher = mock.patch.object(module, "ROOT", self.root)
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_default_bundle_is_redacted_and_limited_to_ledger_tail(self):
        bundle_context.main([])
        bundle = (self.root / "ecs" / "context_bundle.md").read_text(encoding="utf-8")
        self.assertIn("## dreams/INDEX.md", bundle)
        self.assertIn('"schema": "test"', bundle)
        self.assertIn("## CognitiveEventLedger.jsonl (last 20 lines)", bundle)
        self.assertIn("EVENT_29", bundle)
        self.assertIn("EVENT_10", bundle)
        self.assertNotIn("EVENT_9\"", bundle)
        self.assertNotIn("secret", bundle)
        self.assertIn("[REDACTED]", bundle)
        self.assertEqual(ecs.load_context("ecs/context_bundle.md"), bundle)

    def test_char_cap_truncates_visibly_and_never_exceeds_limit(self):
        (self.root / "big.txt").write_text("x" * 5000, encoding="utf-8")
        bundle_context.main(["--files", "big.txt", "--max-chars", "1000", "--ledger-tail", "0",
                             "--output", "out.md"])
        bundle = (self.root / "out.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(bundle), 1000)
        self.assertIn("TRUNCATED", bundle)
        self.assertNotIn("CognitiveEventLedger", bundle)
        bundle_context.main(["--files", "big.txt", "--ledger-tail", "0", "--output", "out.md"])
        self.assertNotIn("TRUNCATED", (self.root / "out.md").read_text(encoding="utf-8"))

    def test_paths_outside_repo_or_protected_are_rejected(self):
        with tempfile.TemporaryDirectory() as external:
            outside = Path(external) / "outside.txt"
            outside.write_text("outside")
            cases = [["--files", str(outside)],
                     ["--files", "../" + Path(external).name + "/outside.txt"],
                     ["--output", str(outside)],
                     ["--output", "../escaped.md"]]
            link = self.root / "link.txt"
            try:
                link.symlink_to(outside)
                cases.append(["--files", "link.txt"])
            except (OSError, NotImplementedError):
                pass
            for extra in cases:
                with self.subTest(extra=extra), self.assertRaises(SystemExit) as exc:
                    bundle_context.main(extra + ["--ledger-tail", "0"])
                self.assertEqual(exc.exception.code, 1)
            self.assertFalse((self.root.parent / "escaped.md").exists())
        profiles = self.root / "ecs" / "profiles" / "seat1"
        profiles.mkdir(parents=True)
        (profiles / "Cookies").write_text("session")
        for extra in (["--files", "ecs/profiles/seat1/Cookies"], ["--files", "ecs"],
                      ["--output", "ecs/profiles/bundle.md"]):
            with self.subTest(extra=extra), self.assertRaises(SystemExit):
                bundle_context.main(extra + ["--ledger-tail", "0"])
        self.assertFalse((self.root / "ecs" / "context_bundle.md").exists())


if __name__ == "__main__":
    unittest.main()
