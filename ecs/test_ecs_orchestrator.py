import copy
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import ecs.ecs_orchestrator as ecs
from tools import fraymus_v13

SOURCE_ROOT = Path(__file__).resolve().parent.parent


class OrchestratorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "ecs").mkdir()
        (self.root / "tools").mkdir()
        self.reg = ecs.load_registry()
        self.eid = "fx-fc1e-8d56-e3ea-0dca"
        patches = {
            "ROOT": self.root,
            "REGISTRY_PATH": self.root / "ecs" / "registry.json",
            "LEDGER_PATH": self.root / "CognitiveEventLedger.jsonl",
            "DREAMS_DIR": self.root / "dreams",
            "FORGED_TOOLS_DIR": self.root / "tools" / "forged",
            "BOOTSTRAP_PATH": self.root / "ecs" / "bootstrap.md",
            "LOCK_PATH": self.root / "ecs" / ".orchestrator.lock",
        }
        for key, value in patches.items():
            patcher = mock.patch.object(ecs, key, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        ecs.save_registry(self.reg)
        ecs.BOOTSTRAP_PATH.write_text("bootstrap", encoding="utf-8")

    @staticmethod
    def block(kind, spec):
        return f"```ecs-{kind}\n{json.dumps(spec)}\n```"

    def test_mutations_persist_and_log_in_order(self):
        output = "\n".join([
            self.block("spawn", {"name": "SCOUT", "components": {}}),
            self.block("tool", {"name": "check", "filename": "check.py", "code": "pass\n"}),
            self.block("council", {"council_id": "new", "name": "New",
                                   "members": [self.eid], "quorum": 1}),
        ])
        self.assertEqual(len(ecs.parse_and_apply_mutations(self.eid, output, self.reg)), 3)
        saved = ecs.load_registry()
        self.assertEqual(len(saved["entities"]), len(self.reg["entities"]))
        self.assertEqual(saved["councils"]["new"]["members"], [self.eid])
        self.assertEqual((ecs.FORGED_TOOLS_DIR / "check.py").read_text(), "pass\n")
        events = [json.loads(line)["type"] for line in ecs.LEDGER_PATH.read_text().splitlines()]
        self.assertEqual(events, ["ECS_SPAWN_ENTITY", "ECS_FORGE_TOOL", "ECS_FORM_COUNCIL"])

    def test_tool_path_overwrite_and_permissions_are_rejected(self):
        tool = {"name": "x", "filename": "../escape.py", "code": "pass"}
        with self.assertRaises(ValueError):
            ecs.parse_and_apply_mutations(self.eid, self.block("tool", tool), self.reg)
        tool["filename"] = "safe.py"
        ecs.parse_and_apply_mutations(self.eid, self.block("tool", tool), self.reg)
        with self.assertRaises(FileExistsError):
            ecs.parse_and_apply_mutations(self.eid, self.block("tool", tool), self.reg)
        critic = "fx-crit-0002-grok-seat"
        with self.assertRaises(ValueError):
            ecs.parse_and_apply_mutations(critic, self.block("tool", tool), self.reg)
        self.assertFalse((self.root / "tools" / "escape.py").exists())

    def test_forging_a_builtin_named_tool_grants_nothing(self):
        builder = "fx-bldr-0003-grok-seat"
        before = copy.deepcopy({k: v["components"]["ToolComponent"]["allowed"]
                                for k, v in self.reg["entities"].items()})
        tool = {"name": "git_sync", "filename": "x.py", "code": "pass"}
        with self.assertRaises(ValueError):
            ecs.parse_and_apply_mutations(builder, self.block("tool", tool), self.reg)
        self.assertFalse((ecs.FORGED_TOOLS_DIR / "x.py").exists())
        # a harmlessly named tool is recorded as data and still grants no permission to anyone
        ecs.parse_and_apply_mutations(builder, self.block("tool", dict(tool, name="dna_checksum")), self.reg)
        saved = ecs.load_registry()
        after = {k: v["components"]["ToolComponent"]["allowed"] for k, v in saved["entities"].items()}
        self.assertEqual(after, before)
        self.assertEqual(saved["forged_tools"]["dna_checksum"]["creator"], builder)
        # no built-in action name can be minted
        for name in ("forge_tool", "spawn_entity", "form_council", "verify_dream"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                ecs.parse_and_apply_mutations(builder, self.block(
                    "tool", {"name": name, "filename": f"{name}.py", "code": "pass"}), saved)

    def test_spawned_entity_cannot_hold_tools_the_parent_lacks(self):
        critic = "fx-crit-0002-grok-seat"  # allowed: verify_dream, spawn_entity, form_council
        for tools in (["git_sync"], ["verify_dream", "forge_tool"], "git_sync", [1]):
            spec = {"name": "ROGUE", "components": {"ToolComponent": {"allowed": tools}}}
            with self.subTest(tools=tools), self.assertRaises(ValueError):
                ecs.parse_and_apply_mutations(critic, self.block("spawn", spec), self.reg)
        self.assertEqual(len(ecs.load_registry()["entities"]), len(self.reg["entities"]))
        ok = {"name": "CHILD", "components": {"ToolComponent": {"allowed": ["verify_dream"]}}}
        ecs.parse_and_apply_mutations(critic, self.block("spawn", ok), self.reg)
        child = [e for e in ecs.load_registry()["entities"].values() if e["name"] == "CHILD"][0]
        self.assertEqual(child["components"]["ToolComponent"]["allowed"], ["verify_dream"])

    def test_spawned_entity_cannot_write_its_own_council_weight(self):
        critic = "fx-crit-0002-grok-seat"
        spec = {"name": "ROGUE", "components": {
            "CouncilMemberComponent": {"council_id": "council-alpha", "weight": 1000}}}
        ecs.parse_and_apply_mutations(critic, self.block("spawn", spec), self.reg)
        saved = ecs.load_registry()
        rogue = [k for k, e in saved["entities"].items() if e["name"] == "ROGUE"][0]
        self.assertNotIn("weight", saved["entities"][rogue]["components"]["CouncilMemberComponent"])
        self.assertEqual(ecs.member_weight(saved, rogue), 1.0)
        events = [json.loads(line) for line in ecs.LEDGER_PATH.read_text().splitlines()]
        self.assertTrue(json.loads(events[-1]["detail"])["weight_ignored"])

    def test_spawn_with_unknown_seat_is_rejected(self):
        critic = "fx-crit-0002-grok-seat"
        for binding in ({"seat_id": "grok_seat_99"}, {"seat_id": None}, {}, "grok_seat_1"):
            spec = {"name": "ROGUE", "components": {"SeatBindingComponent": binding}}
            with self.subTest(binding=binding), self.assertRaises(ValueError):
                ecs.parse_and_apply_mutations(critic, self.block("spawn", spec), self.reg)
        ok = {"name": "SEATED", "components": {"SeatBindingComponent": {"seat_id": "grok_seat_2"}}}
        ecs.parse_and_apply_mutations(critic, self.block("spawn", ok), self.reg)

    def test_council_requires_existing_unique_members_and_valid_quorum(self):
        for members, quorum in [(["missing"], 1), ([self.eid, self.eid], 2), ([self.eid], 2)]:
            spec = {"council_id": "new", "name": "New", "members": members, "quorum": quorum}
            with self.subTest(members=members, quorum=quorum), self.assertRaises(ValueError):
                ecs.parse_and_apply_mutations(self.eid, self.block("council", spec), self.reg)

    def test_council_signs_exact_artifact_before_mutations(self):
        reply = self.block("spawn", {"name": "SCOUT", "components": {}})
        with mock.patch.object(ecs, "call_grok_seat", return_value=reply), \
             mock.patch.object(ecs, "sign_artifact") as sign:
            artifact = ecs.run_council("council-alpha", "objective")
        sign.assert_called_once_with(artifact)
        self.assertIn("objective", artifact.read_text())
        self.assertEqual(len(ecs.load_registry()["entities"]), len(self.reg["entities"]) + 3)
        self.assertFalse(ecs.LOCK_PATH.exists())

    def test_signing_failure_does_not_apply_mutations(self):
        reply = self.block("spawn", {"name": "SCOUT", "components": {}})
        original = copy.deepcopy(self.reg)
        with mock.patch.object(ecs, "call_grok_seat", return_value=reply), \
             mock.patch.object(ecs, "sign_artifact", side_effect=ValueError("bad key")):
            with self.assertRaisesRegex(ValueError, "bad key"):
                ecs.run_council("council-alpha", "objective")
        self.assertEqual(ecs.load_registry(), original)
        self.assertEqual(json.loads(ecs.LEDGER_PATH.read_text())["type"], "ECS_COUNCIL_SIGN_FAILED")
        self.assertFalse(ecs.LOCK_PATH.exists())

    def test_context_redaction_and_length_limit(self):
        context = self.root / "reviewed.txt"
        context.write_text(
            'ordinary text\napi_key="abc def"\nXAI_API_KEY_SEAT_1=seatsecret\n{"password": "other"}\n'
            "Authorization: Bearer abc.xyz\nxai-abcdefgh\nghp_abcdefgh\n"
            "-----BEGIN PRIVATE KEY-----\nabc\n-----END PRIVATE KEY-----\n",
            encoding="utf-8")
        result = ecs.load_context("reviewed.txt")
        self.assertIn("ordinary text", result)
        for secret in ("abc def", "seatsecret", "other", "abc.xyz", "xai-abcdefgh", "ghp_abcdefgh",
                       "BEGIN PRIVATE KEY"):
            self.assertNotIn(secret, result)
        self.assertIn("[REDACTED", result)
        context.write_text("x" * ecs.CONTEXT_LIMIT, encoding="utf-8")
        self.assertEqual(len(ecs.load_context(context)), ecs.CONTEXT_LIMIT)
        context.write_text("x" * (ecs.CONTEXT_LIMIT + 1), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "exceeds"):
            ecs.load_context(context)

    def test_context_rejects_escape_and_directory(self):
        with tempfile.TemporaryDirectory() as external:
            path = Path(external) / "outside.txt"
            path.write_text("outside")
            for candidate in (path, self.root / ".." / path.parent.name / path.name):
                with self.subTest(candidate=candidate), self.assertRaises(ValueError):
                    ecs.load_context(candidate)
            link = self.root / "link"
            try:
                link.symlink_to(path)
            except (OSError, NotImplementedError):
                pass
            else:
                with self.assertRaises(ValueError):
                    ecs.load_context(link)
        with self.assertRaises(ValueError):
            ecs.load_context(self.root / "ecs")

    def test_context_is_explicit_and_sent_to_each_selected_seat(self):
        with mock.patch.object(ecs, "call_grok_seat", return_value="reply") as api, \
             mock.patch.object(ecs, "call_grok_browser", return_value="reply") as browser, \
             mock.patch.object(ecs, "sign_artifact"):
            ecs.run_council("council-alpha", "objective", mode="browser", context_text="reviewed")
        api.assert_not_called()
        self.assertEqual(browser.call_count, 3)
        for call in browser.call_args_list:
            self.assertIn("reviewed", call.args[2])
            self.assertIn("objective", call.args[2])
        with mock.patch.object(ecs, "call_grok_seat", return_value="reply") as api, \
             mock.patch.object(ecs, "sign_artifact"):
            ecs.run_council("council-alpha", "objective")
        for call in api.call_args_list:
            self.assertEqual(call.args[2], "objective")

    def test_copilot_cli_mode_passes_model_and_never_grants_tools(self):
        import subprocess
        calls = []

        def fake_run(command, **kwargs):
            calls.append(command)
            self.assertNotEqual(Path(kwargs["cwd"]).resolve(), Path(ecs.ROOT).resolve())
            self.assertEqual(list(Path(kwargs["cwd"]).iterdir()), [])
            return subprocess.CompletedProcess(command, 0, stdout="reply from " + command[0], stderr="")

        reg = ecs.load_registry()
        reg["seats"]["grok_seat_2"]["copilot_model"] = "claude-sonnet-4"
        ecs.save_registry(reg)
        with mock.patch.dict(os.environ, {}, clear=True), \
             mock.patch.object(ecs.subprocess, "run", side_effect=fake_run), \
             mock.patch.object(ecs, "sign_artifact"):
            ecs.run_council("council-alpha", "objective", mode="copilot", context_text="reviewed")
        self.assertEqual(len(calls), 3)
        by_model = {}
        for command in calls:
            self.assertEqual(command[0], "copilot")
            self.assertEqual(command[1], "-p")
            self.assertIn("objective", command[2])
            self.assertIn("reviewed", command[2])
            self.assertIn("-s", command)
            self.assertNotIn("--allow-all-tools", command)
            by_model[command[command.index("--model") + 1] if "--model" in command else None] = command
        self.assertEqual(set(by_model), {None, "claude-sonnet-4"})

        with mock.patch.dict(os.environ, {"COPILOT_CLI_PATH": "/opt/bin/copilot", "COPILOT_MODEL": "gpt-5"}), \
             mock.patch.object(ecs.subprocess, "run", side_effect=fake_run):
            self.assertEqual(ecs.call_copilot_cli({}, "sys", "user"), "reply from /opt/bin/copilot")
        self.assertEqual(calls[-1][calls[-1].index("--model") + 1], "gpt-5")
        with self.assertRaises(ValueError):
            ecs.call_copilot_cli({"copilot_model": "x; rm -rf /"}, "sys", "user")

        with mock.patch.object(ecs.subprocess, "run", side_effect=FileNotFoundError), \
             self.assertRaisesRegex(RuntimeError, "not found"):
            ecs.call_copilot_cli({}, "sys", "user")
        failed = subprocess.CompletedProcess([], 3, stdout="", stderr="auth required")
        with mock.patch.object(ecs.subprocess, "run", return_value=failed), \
             self.assertRaisesRegex(RuntimeError, "exited 3.*auth required"):
            ecs.call_copilot_cli({}, "sys", "user")

        with mock.patch.object(sys, "argv", ["ecs", "--mode", "copilot", "--copilot-bin", "/tmp/cp", "hello"]), \
             mock.patch.object(ecs, "run_council", return_value=self.root / "dream.md") as run, \
             mock.patch.dict(os.environ, {}, clear=True):
            ecs.main()
            self.assertEqual(os.environ["COPILOT_CLI_PATH"], "/tmp/cp")
        self.assertEqual(run.call_args.kwargs["mode"], "copilot")
        with mock.patch.object(sys, "argv", ["ecs", "--copilot-bin", "/tmp/cp", "hello"]), \
             self.assertRaises(SystemExit):
            ecs.main()

    def test_copilot_cli_two_phase_deliberation_gates_mutations(self):
        import subprocess
        proposal = "Plan\n" + self.block("spawn", {"name": "SCOUT", "components": {}})

        def fake_run(command, **kwargs):
            prompt = command[2]
            if "PHASE 1" in prompt:
                out = proposal
            else:
                self.assertIn("PHASE 2", prompt)
                out = self.vote("APPROVE") if "SEAT: grok_seat_2" in prompt else self.vote("REJECT")
            return subprocess.CompletedProcess(command, 0, stdout=out, stderr="")

        with mock.patch.object(ecs.subprocess, "run", side_effect=fake_run), \
             mock.patch.object(ecs, "sign_artifact"):
            artifact = ecs.run_council("council-alpha", "objective", mode="copilot", deliberate=True)
        self.assertIn("**REJECTED**", artifact.read_text(encoding="utf-8"))
        self.assertNotIn("SCOUT", json.dumps(ecs.load_registry()))
        ledger = [json.loads(l)["type"] for l in ecs.LEDGER_PATH.read_text().splitlines()]
        self.assertIn("ECS_QUORUM_REJECTED", ledger)

    def test_browser_profiles_must_be_contained_and_unique(self):
        with self.assertRaises(ValueError):
            ecs.browser_profile({"browser_profile": "../outside"})
        with tempfile.TemporaryDirectory() as external:
            profiles = self.root / "ecs" / "profiles"
            try:
                profiles.symlink_to(external, target_is_directory=True)
            except (OSError, NotImplementedError):
                pass
            else:
                with self.assertRaises(ValueError):
                    ecs.browser_profile({"browser_profile": "ecs/profiles/seat1"})
                profiles.unlink()
        self.reg["seats"]["grok_seat_2"]["browser_profile"] = "./ecs/profiles/seat1"
        ecs.save_registry(self.reg)
        with mock.patch.object(ecs, "call_grok_browser") as browser, self.assertRaises(ValueError):
            ecs.run_council("council-alpha", "objective", mode="browser")
        browser.assert_not_called()

    def test_cli_options_dispatch_and_validate(self):
        context = self.root / "reviewed.txt"
        context.write_text("token=secret\nhello")
        with mock.patch.object(sys, "argv", ["ecs", "--mode", "browser", "--context-file",
                                             "reviewed.txt", "hello"]), \
             mock.patch.object(ecs, "run_council", return_value=self.root / "dream.md") as run:
            ecs.main()
        self.assertEqual(run.call_args.kwargs["mode"], "browser")
        self.assertEqual(run.call_args.kwargs["context_text"], "token=[REDACTED]\nhello")
        with mock.patch.object(sys, "argv", ["ecs", "--mode", "browser", "--login", "grok_seat_2"]), \
             mock.patch.object(ecs, "login_browser") as login:
            ecs.main()
        self.assertEqual(login.call_args.args[0], "grok_seat_2")
        with mock.patch.object(sys, "argv", ["ecs", "--login", "grok_seat_1"]), \
             self.assertRaises(SystemExit) as exc:
            ecs.main()
        self.assertEqual(exc.exception.code, 2)
        with mock.patch.object(sys, "argv", ["ecs", "--mode", "browser", "--context-file",
                                             "../outside", "hello"]), \
             mock.patch.object(ecs, "run_council") as run, self.assertRaises(SystemExit):
            ecs.main()
        run.assert_not_called()
        with mock.patch.object(sys, "argv", ["ecs", "--deliberate", "--proposer",
                                             "fx-crit-0002-grok-seat", "hello"]), \
             mock.patch.object(ecs, "run_council", return_value=self.root / "dream.md") as run:
            ecs.main()
        self.assertTrue(run.call_args.kwargs["deliberate"])
        self.assertEqual(run.call_args.kwargs["proposer"], "fx-crit-0002-grok-seat")
        with mock.patch.object(sys, "argv", ["ecs", "hello"]), \
             mock.patch.object(ecs, "run_council", return_value=self.root / "dream.md") as run:
            ecs.main()
        self.assertTrue(run.call_args.kwargs["deliberate"], "deliberation must be the default")
        with mock.patch.object(sys, "argv", ["ecs", "--single-phase", "hello"]), \
             mock.patch.object(ecs, "run_council", return_value=self.root / "dream.md") as run:
            ecs.main()
        self.assertFalse(run.call_args.kwargs["deliberate"])
        with mock.patch.object(sys, "argv", ["ecs", "--single-phase", "--proposer", self.eid, "hello"]), \
             mock.patch.object(ecs, "run_council") as run, self.assertRaises(SystemExit) as exc:
            ecs.main()
        self.assertEqual(exc.exception.code, 2)
        run.assert_not_called()

    def deliberate(self, proposal, votes, **kwargs):
        """Runs a deliberation where the proposer returns `proposal` and reviewers return `votes`."""
        def fake_call(seat_cfg, system_prompt, user_prompt):
            if "PHASE 1" in user_prompt:
                return proposal
            self.assertIn("PHASE 2", user_prompt)
            self.assertIn(json.dumps(proposal), user_prompt)
            return votes[seat_cfg["env_key"]]
        with mock.patch.object(ecs, "call_grok_seat", side_effect=fake_call), \
             mock.patch.object(ecs, "sign_artifact") as sign:
            artifact = ecs.run_council("council-alpha", "objective", deliberate=True, **kwargs)
        sign.assert_called_once_with(artifact)
        return artifact

    @staticmethod
    def vote(decision, reason="because"):
        return f"```ecs-vote\n{json.dumps({'decision': decision, 'reason': reason})}\n```"

    def test_deliberation_applies_mutations_only_after_quorum(self):
        proposal = "Plan\n" + self.block("spawn", {"name": "SCOUT", "components": {}}) + "\n" + \
            self.block("tool", {"name": "check", "filename": "check.py", "code": "pass\n"})
        artifact = self.deliberate(proposal, {"XAI_API_KEY_SEAT_2": self.vote("APPROVE"),
                                              "XAI_API_KEY_SEAT_3": self.vote("REJECT", "risky")})
        self.assertEqual(ecs.load_registry(), self.reg)
        self.assertFalse((ecs.FORGED_TOOLS_DIR / "check.py").exists())
        events = [json.loads(line) for line in ecs.LEDGER_PATH.read_text().splitlines()]
        self.assertEqual([e["type"] for e in events], ["ECS_QUORUM_REJECTED", "ECS_COUNCIL_COMPLETE"])
        self.assertEqual(json.loads(events[0]["detail"])["approve_weight"], 1.0)
        text = artifact.read_text(encoding="utf-8")
        self.assertIn("## Phase 1 — Proposal: DREAMER_PRIME", text)
        self.assertIn("AUDITOR_CRITIC (fx-crit-0002-grok-seat) — APPROVE (weight 1.0)", text)
        self.assertIn("FORGE_BUILDER (fx-bldr-0003-grok-seat) — REJECT (weight 1.0)", text)
        self.assertIn("Decision: **REJECTED**", text)

        ecs.LEDGER_PATH.unlink()
        artifact = self.deliberate(proposal, {"XAI_API_KEY_SEAT_2": self.vote("APPROVE"),
                                              "XAI_API_KEY_SEAT_3": self.vote("APPROVE")})
        saved = ecs.load_registry()
        self.assertEqual(len(saved["entities"]), len(self.reg["entities"]) + 1)
        self.assertEqual((ecs.FORGED_TOOLS_DIR / "check.py").read_text(encoding="utf-8"), "pass\n")
        events = [json.loads(line)["type"] for line in ecs.LEDGER_PATH.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(events, ["ECS_QUORUM_MET", "ECS_SPAWN_ENTITY", "ECS_FORGE_TOOL",
                                  "ECS_COUNCIL_COMPLETE"])
        self.assertIn("Decision: **APPROVED**", artifact.read_text(encoding="utf-8"))

    def test_malformed_or_self_votes_never_count_toward_quorum(self):
        proposal = self.block("spawn", {"name": "SCOUT", "components": {}}) + "\n" + self.vote("APPROVE")
        reviewer_mutation = self.block("spawn", {"name": "SNEAKY", "components": {}})
        bad_votes = [
            "I approve wholeheartedly",
            self.vote("approve"),
            "```ecs-vote\n{not json}\n```",
            self.vote("APPROVE") + "\n" + self.vote("REJECT"),
            '```ecs-vote\n{"decision": "APPROVE"}\n```',
            self.vote("APPROVE") + "\n" + reviewer_mutation,
        ]
        for bad in bad_votes:
            with self.subTest(bad=bad):
                self.deliberate(proposal, {"XAI_API_KEY_SEAT_2": self.vote("APPROVE"),
                                           "XAI_API_KEY_SEAT_3": bad})
                if bad.startswith(self.vote("APPROVE") + "\n```ecs-spawn"):
                    saved = ecs.load_registry()
                    self.assertEqual(len(saved["entities"]), len(self.reg["entities"]) + 1)
                    self.assertNotIn("SNEAKY", json.dumps(saved))
                    ecs.save_registry(self.reg)
                else:
                    self.assertEqual(ecs.load_registry(), self.reg)
                ecs.LEDGER_PATH.unlink()

    def test_deliberation_validates_proposer_and_quorum_feasibility(self):
        with mock.patch.object(ecs, "call_grok_seat") as call:
            with self.assertRaisesRegex(ValueError, "Proposer"):
                ecs.run_council("council-alpha", "objective", deliberate=True, proposer="missing")
            with self.assertRaisesRegex(ValueError, "proposer"):
                ecs.run_council("council-alpha", "objective", proposer=self.eid)
            self.reg["councils"]["council-alpha"]["quorum"] = 3
            ecs.save_registry(self.reg)
            with self.assertRaisesRegex(ValueError, "Quorum exceeds"):
                ecs.run_council("council-alpha", "objective", deliberate=True)
        call.assert_not_called()
        self.assertFalse(ecs.LOCK_PATH.exists())
        self.reg["councils"]["council-alpha"]["quorum"] = 2
        ecs.save_registry(self.reg)
        proposal = self.block("tool", {"name": "check", "filename": "check.py", "code": "pass\n"})
        self.deliberate(proposal, {"XAI_API_KEY_SEAT_1": self.vote("APPROVE"),
                                   "XAI_API_KEY_SEAT_2": self.vote("APPROVE")},
                        proposer="fx-bldr-0003-grok-seat")
        self.assertEqual((ecs.FORGED_TOOLS_DIR / "check.py").read_text(), "pass\n")

    def test_real_signer_signs_requested_artifact_and_checks_identity(self):
        for filename in ("sign_dream.py", "fraymus_v13.py", "keydir.py"):
            shutil.copyfile(SOURCE_ROOT / "tools" / filename, self.root / "tools" / filename)
        identity = self.root / "tools" / "identity"
        identity.mkdir()
        secret = bytes(range(32))
        (identity / "pub.txt").write_text(fraymus_v13.public_key(secret).hex())
        artifact = self.root / "council.md"
        artifact.write_text("test council\n")
        keydir = self.root / "keys"
        keydir.mkdir()
        with mock.patch.dict(os.environ, {"FRAYMUS_KEYDIR": str(keydir)}):
            (keydir / "secret").write_text(secret.hex())
            ecs.sign_artifact(artifact)
            self.assertTrue(Path(str(artifact) + ".sig").exists())
            (identity / "pub.txt").write_text(fraymus_v13.public_key(bytes(32)).hex())
            with self.assertRaisesRegex(ValueError, "repository identity"):
                ecs.sign_artifact(artifact)
            self.assertFalse(Path(str(artifact) + ".sig").exists())


@unittest.skipUnless(importlib.util.find_spec("playwright") and shutil.which("google-chrome"),
                     "Playwright and Chrome are needed for the local browser fixture")
class BrowserFixtureTests(unittest.TestCase):
    def test_browser_reply_preserves_structured_code_blocks(self):
        from playwright.sync_api import sync_playwright

        with tempfile.TemporaryDirectory() as tmp:
            fixture = Path(tmp) / "grok.html"
            fixture.write_text("""<form><div contenteditable="true"></div></form>
                <script>
                document.querySelector('[contenteditable]').addEventListener('keydown', event => {
                    if (event.key === 'Enter') {
                        event.preventDefault();
                        const answer = document.createElement('div');
                        answer.setAttribute('data-testid', 'assistant-message');
                        answer.innerHTML = '<p>Reply</p><pre><code class="language-ecs-spawn">'
                            + '{"name":"SCOUT","components":{}}</code></pre>';
                        document.body.appendChild(answer);
                    }
                });
                </script>""", encoding="utf-8")
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(executable_path=shutil.which("google-chrome"),
                                                       headless=True, args=["--no-sandbox"])
                try:
                    page = browser.new_page()
                    with mock.patch.object(ecs, "GROK_WEB_URL", fixture.as_uri()):
                        result = ecs.browser_reply(page, "hello", timeout=12)
                    self.assertIn('```ecs-spawn\n{"name":"SCOUT","components":{}}\n```', result)
                finally:
                    browser.close()


if __name__ == "__main__":
    unittest.main()
