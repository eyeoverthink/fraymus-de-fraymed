#!/usr/bin/env python3
"""
Unit and integration test suite for Fraymus Unsloth Mirror Subsystem.
Verifies all 5 non-negotiable acceptance tests and subsystem invariants:
1. test_unsigned_handoff_rejected: Unsigned / unapproved execution rejected.
2. test_train_without_evidence_blocked: Training without verified evidence blocked.
3. test_tampered_receipt_fails: Altered receipt fails verification.
4. test_browser_without_permission_blocked: Browser action without permission blocked.
5. test_export_without_receipt_blocked: Export without receipt blocked.
Plus: Model Hub, OpenAI API, Dangerous Command Blocking, Self-Healing, Provenance, Remote Security.
"""

import unittest
import urllib.request
import urllib.error
import json
import uuid
import os
import socket
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        return s.getsockname()[1]

TEST_PORT = find_free_port()
DAEMON_URL = f"http://localhost:{TEST_PORT}"

def post(endpoint, data):
    url = f"{DAEMON_URL}{endpoint}"
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as res:
            return res.status, json.loads(res.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8")
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {"error": body}

def get(endpoint):
    url = f"{DAEMON_URL}{endpoint}"
    req = urllib.request.Request(url)
    try:
        with urllib.request.urlopen(req, timeout=5) as res:
            return res.status, json.loads(res.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8")
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {"error": body}

class TestUnslothMirror(unittest.TestCase):
    daemon_proc = None

    @classmethod
    def setUpClass(cls):
        # 1. Compile Java sources
        java_files = [str(p) for p in (ROOT / "src").rglob("*.java")]
        compile_cmd = ["javac", "-cp", str(ROOT / "src"), *java_files]
        res = subprocess.run(compile_cmd, cwd=str(ROOT), capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"Java compilation failed: {res.stderr}")

        # 2. Launch daemon on TEST_PORT
        env = os.environ.copy()
        env["DAEMON_PORT"] = str(TEST_PORT)
        cmd = ["java", "-cp", str(ROOT / "src"), "FraymusDreamer120BDaemon", str(ROOT), str(TEST_PORT)]
        cls.daemon_proc = subprocess.Popen(
            cmd, cwd=str(ROOT), env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
        )

        # 3. Wait for daemon to become ready
        ready = False
        deadline = time.time() + 15
        while time.time() < deadline:
            try:
                status, body = get("/api/status")
                if status == 200 and "activePersona" in body:
                    ready = True
                    break
            except Exception:
                time.sleep(0.3)

        if not ready:
            cls.tearDownClass()
            raise RuntimeError("Daemon failed to start on test port within 15 seconds")

    @classmethod
    def tearDownClass(cls):
        if cls.daemon_proc:
            try:
                cls.daemon_proc.terminate()
                cls.daemon_proc.wait(timeout=5)
            except Exception:
                cls.daemon_proc.kill()

    def test_01_unsigned_handoff_rejected(self):
        """Invariant 1: Unsigned / unapproved code execution must be REJECTED (403)."""
        status, data = post("/api/unsloth/sandbox/run", {
            "language": "bash",
            "code": "echo 'unapproved execution'",
            "approved": False
        })
        self.assertEqual(status, 403)
        self.assertEqual(data.get("status"), "REJECTED")
        self.assertIn("Permission Denied", data.get("error", ""))

    def test_02_train_without_evidence_blocked(self):
        """Invariant 2: Training without verified test evidence must be BLOCKED (400)."""
        status, data = post("/api/unsloth/train", {
            "model": "Qwen4-35B-A3B-GGUF",
            "dataset": "recipes/fine_tune_data.json",
            "evidence": ""  # Missing evidence
        })
        self.assertEqual(status, 400)
        self.assertEqual(data.get("status"), "BLOCKED")
        self.assertIn("Evidence Gate Failed", data.get("error", ""))

    def test_03_tampered_receipt_fails(self):
        """Invariant 3: Altering a receipt's signature or content must fail verification."""
        # First create a valid receipt
        status, trn = post("/api/unsloth/train", {
            "model": "Qwen4-35B-A3B-GGUF",
            "dataset": "recipes/fine_tune_data.json",
            "evidence": "27/27 integration tests PASS; coverage=100%"
        })
        self.assertEqual(status, 200)
        rcpt = trn.get("receipt")
        self.assertIsNotNone(rcpt)

        # Verify genuine receipt
        status, ver = post("/api/crypto/verify-receipt", {"receipt": rcpt})
        self.assertEqual(status, 200)
        self.assertTrue(ver.get("valid"))

        # Tamper with the receipt payload
        tampered = dict(rcpt)
        tampered["output_hash"] = "sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"
        status, tam_ver = post("/api/crypto/verify-receipt", {"receipt": tampered})
        self.assertEqual(status, 400)
        self.assertFalse(tam_ver.get("valid"))
        self.assertTrue(tam_ver.get("tamper_detected"))

    def test_04_browser_without_permission_blocked(self):
        """Invariant 4: Browser use without explicit operator permission must be BLOCKED (403)."""
        # Ensure browser permission is OFF
        post("/api/unsloth/permissions", {"browser_use": False, "network_access": False})

        status, data = post("/api/unsloth/browser/action", {
            "action": "NAVIGATE",
            "target": "https://unsloth.ai/docs"
        })
        self.assertEqual(status, 403)
        self.assertEqual(data.get("status"), "BLOCKED")
        self.assertIn("Permission Denied", data.get("error", ""))

        # Now grant permission and verify it passes
        post("/api/unsloth/permissions", {"browser_use": True})
        status, ok_data = post("/api/unsloth/browser/action", {
            "action": "NAVIGATE",
            "target": "https://unsloth.ai/docs"
        })
        self.assertEqual(status, 200)
        self.assertEqual(ok_data.get("status"), "SUCCESS")

        # Reset permission back to false
        post("/api/unsloth/permissions", {"browser_use": False})

    def test_05_export_without_receipt_blocked(self):
        """Invariant 5: Exporting model weights without a verified training receipt must be BLOCKED (400)."""
        status, data = post("/api/unsloth/export", {
            "model": "Qwen4-35B-A3B-GGUF",
            "format": "GGUF",
            "receipt_id": ""  # Missing receipt
        })
        self.assertEqual(status, 400)
        self.assertEqual(data.get("status"), "BLOCKED")
        self.assertIn("Evidence Gate Failed", data.get("error", ""))

        # Test with non-existent receipt
        status, data_fake = post("/api/unsloth/export", {
            "model": "Qwen4-35B-A3B-GGUF",
            "format": "GGUF",
            "receipt_id": "rcpt-non-existent-12345"
        })
        self.assertEqual(status, 400)
        self.assertEqual(data_fake.get("status"), "BLOCKED")

    def test_06_model_hub_and_active_switch(self):
        """Verify Model Hub catalog and active model switching with cryptographic receipt."""
        status, models = get("/api/unsloth/models")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(models), 10)
        model_ids = [m["id"] for m in models]
        self.assertIn("Qwen4-35B-A3B-GGUF", model_ids)
        self.assertIn("Qwen3.8-27B-GGUF", model_ids)
        self.assertIn("Wan-2.1-Video", model_ids)

        # Switch active model
        status, res = post("/api/unsloth/models", {"model_id": "Qwen4-35B-A3B-GGUF"})
        self.assertEqual(status, 200)
        self.assertEqual(res.get("active_model"), "Qwen4-35B-A3B-GGUF")
        self.assertTrue(res.get("receipt_id").startswith("rcpt-"))

    def test_07_openai_compatible_api(self):
        """Verify OpenAI-compatible endpoints: /v1/models and /v1/chat/completions."""
        status, m_list = get("/v1/models")
        self.assertEqual(status, 200)
        self.assertEqual(m_list.get("object"), "list")
        self.assertGreaterEqual(len(m_list.get("data", [])), 10)

        # Chat completion
        status, chat = post("/v1/chat/completions", {
            "model": "Qwen3.8-27B-GGUF",
            "messages": [{"role": "user", "content": "Explain hyperdimensional computing"}]
        })
        self.assertEqual(status, 200)
        self.assertEqual(chat.get("object"), "chat.completion")
        self.assertEqual(len(chat.get("choices", [])), 1)
        content = chat["choices"][0]["message"]["content"]
        self.assertIn("Fraymus Unsloth Mirror", content)

    def test_08_dangerous_commands_blocked_in_sandbox(self):
        """Verify dangerous bash commands (rm -rf, format, path traversal) are blocked."""
        dangerous_cmds = [
            "rm -rf /",
            "rm -r -f /etc",
            "format C:",
            "dd if=/dev/zero of=/dev/sda",
            "cat ../../../secret.txt"
        ]
        for cmd in dangerous_cmds:
            status, res = post("/api/unsloth/sandbox/run", {
                "language": "bash",
                "code": cmd,
                "approved": True
            })
            self.assertEqual(status, 400, f"Expected 400 for dangerous command: {cmd}")
            self.assertEqual(res.get("status"), "BLOCKED")

    def test_09_self_healing_code_execution(self):
        """Verify self-healing retry loop detects syntax error, repairs, and retries."""
        status, res = post("/api/unsloth/sandbox/run", {
            "language": "python",
            "code": "print 'legacy python2'",
            "approved": True
        })
        self.assertEqual(status, 200)
        self.assertEqual(res.get("status"), "SUCCESS")
        self.assertGreaterEqual(res.get("attempts", 0), 2)
        self.assertIn("repaired python3", res.get("output", ""))

    def test_10_deep_research_requires_citations(self):
        """Verify deep research plans first and returns report with verifiable citations."""
        status, res = post("/api/unsloth/deep-research", {
            "topic": "HDC Holographic Superposition"
        })
        self.assertEqual(status, 200)
        self.assertGreater(len(res.get("plan", [])), 0)
        self.assertGreater(len(res.get("citations", [])), 0)
        self.assertIn("CIT-RESEARCH-", res.get("report", ""))

    def test_11_media_generation_requires_provenance(self):
        """Verify media generation requires declared provenance (Human, AI, Licensed)."""
        # Missing provenance
        status, blocked = post("/api/unsloth/media/generate", {
            "media_type": "IMAGE",
            "prompt": "Cybernetic tiger",
            "provenance": ""
        })
        self.assertEqual(status, 400)
        self.assertEqual(blocked.get("status"), "BLOCKED")

        # Declared provenance
        status, ok = post("/api/unsloth/media/generate", {
            "media_type": "IMAGE",
            "prompt": "Cybernetic tiger",
            "provenance": "Human-Supervised Synthesis"
        })
        self.assertEqual(status, 200)
        self.assertEqual(ok.get("provenance"), "Human-Supervised Synthesis")
        self.assertTrue(ok.get("receipt_id").startswith("rcpt-"))

    def test_12_remote_exposed_without_password_refused(self):
        """Verify LAN 0.0.0.0 or Tunnel exposed without password is REFUSED."""
        status, res = post("/api/unsloth/remote/configure", {
            "bind_address": "0.0.0.0",
            "password": ""
        })
        self.assertEqual(status, 400)
        self.assertEqual(res.get("status"), "REFUSED")
        self.assertIn("MUST have a password", res.get("error", ""))

        # With password configured, passes
        status, ok = post("/api/unsloth/remote/configure", {
            "bind_address": "0.0.0.0",
            "password": "sovereign_pass_123"
        })
        self.assertEqual(status, 200)
        self.assertEqual(ok.get("status"), "CONFIGURED")

        # Reset back to local
        post("/api/unsloth/remote/configure", {
            "bind_address": "127.0.0.1",
            "password": ""
        })

    def test_13_agent_connect_correlation_uuid(self):
        """Verify agent connect creates correlation UUID and logs into Synapse bus."""
        status, res = post("/api/unsloth/agents/connect", {
            "agent": "codex",
            "model": "Qwen3.8-27B-GGUF"
        })
        self.assertEqual(status, 200)
        self.assertEqual(res.get("agent"), "codex")
        self.assertTrue(len(res.get("correlation_uuid", "")) > 10)
        self.assertIn("fraymus start", res.get("cli_command", ""))

if __name__ == "__main__":
    unittest.main()
