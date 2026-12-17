import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import ecs.ecs_orchestrator as ecs
from tools import agent_intro, bundle_context
from tools import fraymus_v13 as v13

SECRET = bytes(range(32))
PUB = v13.public_key(SECRET)
DREAMER = "fx-fc1e-8d56-e3ea-0dca"


class AgentIntroTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for name in ("dreams", "plans", "ecs", "tools/identity", "docs/agent-onboarding", "skills"):
            (self.root / name).mkdir(parents=True)
        (self.root / "tools" / "fraymus_v13.py").write_bytes(
            (Path(ecs.ROOT) / "tools" / "fraymus_v13.py").read_bytes())
        (self.root / "tools" / "identity" / "pub.txt").write_text(PUB.hex() + "\n", encoding="utf-8")
        (self.root / "tools" / "identity" / "number.txt").write_text(DREAMER + "\n", encoding="utf-8")
        self.sign("dreams/INDEX.md", "# INDEX\n| 0001 | dream |\n")
        self.sign("dreams/0001-dreamer-hello.md", "# dream\npassword: hunter2\n")
        for rel in agent_intro.READ_ORDER:
            if not (self.root / rel).exists():
                (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
                (self.root / rel).write_text("doc\n", encoding="utf-8")
        (self.root / ".gitignore").write_text("\n".join(agent_intro.REQUIRED_IGNORES) + "\n", encoding="utf-8")
        self.registry = {
            "seats": {"grok_seat_1": {"mode": "api_or_browser", "status": "idle"}},
            "entities": {DREAMER: {"name": "DREAMER_PRIME", "type": "agent", "components": {
                "IdentityComponent": {"role": "Architect"},
                "SeatBindingComponent": {"seat_id": "grok_seat_1"},
                "CouncilMemberComponent": {"council_id": "c", "weight": 1.0},
                "ToolComponent": {"allowed": ["spawn_entity"]}}}},
            "councils": {"c": {"name": "C", "members": [DREAMER], "quorum": 1}},
        }
        self.write_registry()
        lines = [json.dumps({"ts": f"t{i}", "type": f"EVENT_{i}", "detail": "token=abc123"}) for i in range(8)]
        (self.root / "CognitiveEventLedger.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
        real_root = Path(ecs.ROOT)
        for module, attrs in ((agent_intro, ("ROOT",)), (bundle_context, ("ROOT",)),
                              (ecs, ("ROOT", "REGISTRY_PATH", "LEDGER_PATH", "LOCK_PATH", "FORGED_TOOLS_DIR"))):
            for attr in attrs:
                value = self.root / Path(getattr(module, attr)).relative_to(real_root) if attr != "ROOT" else self.root
                patcher = mock.patch.object(module, attr, value)
                patcher.start()
                self.addCleanup(patcher.stop)

    def sign(self, rel, text):
        data = text.encode("utf-8")
        (self.root / rel).write_bytes(data)
        (self.root / (rel + ".sig")).write_text(v13.sign(SECRET, data).hex(), encoding="utf-8")

    def write_registry(self):
        (self.root / "ecs" / "registry.json").write_text(json.dumps(self.registry), encoding="utf-8")

    def run_main(self, argv):
        out = io.StringIO()
        with redirect_stdout(out):
            code = agent_intro.main(argv)
        return code, out.getvalue()

    def statuses(self, checks):
        return {c["check"]: c["status"] for c in checks}

    def test_packet_passes_on_healthy_repo_and_is_redacted(self):
        code, out = self.run_main([])
        self.assertEqual(code, 0)
        self.assertIn("**Result: PASS**", out)
        self.assertIn("DREAMER_PRIME", out)
        self.assertIn("`EVENT_7`", out)
        self.assertNotIn("abc123", out)
        self.assertNotIn("hunter2", out)
        code, out = self.run_main(["--json"])
        self.assertEqual(code, 0)
        statuses = self.statuses(json.loads(out)["checks"])
        self.assertEqual(statuses["dreams/INDEX.md signature"], "PASS")
        self.assertEqual(statuses["dreams/0001-dreamer-hello.md signature"], "PASS")

    def test_stale_signature_and_broken_registry_fail_the_checklist(self):
        (self.root / "dreams" / "INDEX.md").write_text("# INDEX edited after signing\n", encoding="utf-8")
        self.registry["councils"]["c"]["quorum"] = 5
        self.registry["entities"][DREAMER]["components"]["SeatBindingComponent"]["seat_id"] = "ghost"
        self.write_registry()
        code, out = self.run_main(["--json"])
        self.assertEqual(code, 1)
        statuses = self.statuses(json.loads(out)["checks"])
        self.assertEqual(statuses["dreams/INDEX.md signature"], "FAIL")
        self.assertEqual(statuses["registry references resolve"], "FAIL")
        self.assertEqual(statuses["dreams/0001-dreamer-hello.md signature"], "PASS")

    def test_crlf_signed_file_is_diagnosed_not_called_tampered(self):
        lf = "# INDEX\n| 0001 | dream |\n"
        (self.root / "dreams" / "INDEX.md").write_bytes(lf.encode())
        (self.root / "dreams" / "INDEX.md.sig").write_text(
            v13.sign(SECRET, lf.replace("\n", "\r\n").encode()).hex(), encoding="utf-8")
        code, out = self.run_main(["--json"])
        self.assertEqual(code, 1)
        check = next(c for c in json.loads(out)["checks"] if c["check"] == "dreams/INDEX.md signature")
        self.assertEqual(check["status"], "FAIL")
        self.assertIn("CRLF", check["detail"])
        self.assertNotIn("tampered", check["detail"])

    def test_output_stays_inside_repo(self):
        code, _ = self.run_main(["--output", "docs/agent-onboarding/INTRO_PACKET.md"])
        self.assertEqual(code, 0)
        self.assertIn("# FRAYNIX agent orientation packet",
                      (self.root / "docs/agent-onboarding/INTRO_PACKET.md").read_text(encoding="utf-8"))
        with redirect_stdout(io.StringIO()), mock.patch("sys.stderr", io.StringIO()):
            self.assertEqual(agent_intro.main(["--output", "../escape.md"]), 1)
            self.assertEqual(agent_intro.main(["--output", "ecs/profiles/x.md"]), 1)
        self.assertFalse((self.root.parent / "escape.md").exists())

    def test_register_adds_seatless_guest_once_and_logs_it(self):
        code, out = self.run_main(["--register", "CLAUDE_GUEST", "--role", "Reviewer", "--platform", "claude"])
        self.assertEqual(code, 0)
        reg = json.loads((self.root / "ecs" / "registry.json").read_text(encoding="utf-8"))
        guests = {k: v for k, v in reg["entities"].items() if v["type"] == "guest"}
        self.assertEqual(len(guests), 1)
        (eid, ent), = guests.items()
        self.assertTrue(eid.startswith(agent_intro.GUEST_PREFIX))
        self.assertIn(eid, out)
        self.assertNotIn("SeatBindingComponent", ent["components"])
        self.assertEqual(ent["components"]["ToolComponent"]["allowed"], [])
        self.assertEqual(ent["components"]["IdentityComponent"], {"role": "Reviewer", "platform": "claude"})
        last = json.loads((self.root / "CognitiveEventLedger.jsonl").read_text(encoding="utf-8").splitlines()[-1])
        self.assertEqual(last["type"], "ECS_AGENT_INTRODUCED")
        self.assertEqual(json.loads(last["detail"])["entity"], eid)
        self.assertFalse(ecs.LOCK_PATH.exists())

        with mock.patch("sys.stderr", io.StringIO()):
            code, _ = self.run_main(["--register", "CLAUDE_GUEST", "--role", "Again"])
        self.assertEqual(code, 1)
        reg = json.loads((self.root / "ecs" / "registry.json").read_text(encoding="utf-8"))
        self.assertEqual(sum(v["type"] == "guest" for v in reg["entities"].values()), 1)

    def test_register_validates_inputs_and_requires_role(self):
        for argv in (["--register", "ok", "--role", "x", "--platform", "bad platform"],
                     ["--register", "ok"]):
            with self.subTest(argv=argv), mock.patch("sys.stderr", io.StringIO()):
                with self.assertRaises(SystemExit):
                    agent_intro.main(argv)
        with mock.patch("sys.stderr", io.StringIO()):
            self.assertEqual(agent_intro.main(["--register", "bad name", "--role", "x"]), 1)
            self.assertEqual(agent_intro.main(["--register", "ok", "--role", "  "]), 1)
        reg = json.loads((self.root / "ecs" / "registry.json").read_text(encoding="utf-8"))
        self.assertEqual(len(reg["entities"]), 1)
        self.assertFalse(ecs.LOCK_PATH.exists())


if __name__ == "__main__":
    unittest.main()
