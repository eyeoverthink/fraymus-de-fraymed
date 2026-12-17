"""
Integration test suite for Fraynix Dreamer Persona, Emotion, and Agent System.
Tests FraymusDreamer120BDaemon REST endpoints, cognitive loop, 7-layer emotion engine,
micro-emotion detector, persona manager, Hebbian learning, and 16-stage logic chain.
"""

import json
import os
import socket
import subprocess
import sys
import time
import unittest
import urllib.error
import urllib.request
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        return s.getsockname()[1]


TEST_PORT = find_free_port()
BASE_URL = f"http://localhost:{TEST_PORT}"


def http_get(path):
    url = BASE_URL + path
    req = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status, resp.read().decode("utf-8")
    except urllib.error.HTTPError as err:
        return err.code, err.read().decode("utf-8")


def http_post(path, data, content_type="application/json"):
    url = BASE_URL + path
    if isinstance(data, (dict, list)):
        payload = json.dumps(data).encode("utf-8")
    elif isinstance(data, str):
        payload = data.encode("utf-8")
    else:
        payload = data
    req = urllib.request.Request(url, data=payload, method="POST")
    req.add_header("Content-Type", content_type)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status, resp.read().decode("utf-8")
    except urllib.error.HTTPError as err:
        return err.code, err.read().decode("utf-8")


class PersonaEmotionAgentTests(unittest.TestCase):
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
                status, body = http_get("/api/status")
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
            pid = cls.daemon_proc.pid
            try:
                subprocess.run(
                    ["powershell", "-NoProfile", "-Command", f"Stop-Process -Id {pid} -Force"],
                    capture_output=True,
                )
            except Exception:
                pass
            try:
                cls.daemon_proc.kill()
                cls.daemon_proc.wait(timeout=2)
            except Exception:
                pass
            try:
                if cls.daemon_proc.stdout:
                    cls.daemon_proc.stdout.close()
                if cls.daemon_proc.stderr:
                    cls.daemon_proc.stderr.close()
            except Exception:
                pass
            cls.daemon_proc = None

    def test_01_status_enriched(self):
        status, body = http_get("/api/status")
        self.assertEqual(status, 200)
        data = json.loads(body)
        self.assertIn("activePersona", data)
        self.assertIn("dominantEmotion", data)
        self.assertIn("valence", data)
        self.assertIn("arousal", data)
        self.assertIn("hebbCount", data)
        self.assertIn("ruleCount", data)
        self.assertIn("skillCount", data)
        self.assertIn("generation", data)

    def test_02_portal_serving(self):
        status, body = http_get("/")
        self.assertEqual(status, 200)
        self.assertIn("COGNITIVE STUDIO", body)
        self.assertIn("persona-badge", body)
        self.assertIn("emotion-badge", body)

        status_p, body_p = http_get("/portal")
        self.assertEqual(status_p, 200)
        self.assertIn("CognitiveStudio", body_p)

    def test_03_persona_list_and_active(self):
        status, body = http_get("/api/persona/list")
        self.assertEqual(status, 200)
        personas = json.loads(body)
        self.assertIsInstance(personas, list)
        slugs = [p["slug"] for p in personas]
        for canon in ["dreamer-prime", "ezra-morales-kwan", "tamsin-wrey", "ikenna-nwachukwu", "kaveri-raghunathan", "mateo-silva", "june-mott", "maren-lindholm", "dev-brooks", "nyx-sato"]:
            self.assertIn(canon, slugs)

        # Switch active to tamsin
        status_act, body_act = http_post("/api/persona/active", "tamsin", content_type="text/plain")
        self.assertEqual(status_act, 200)
        p = json.loads(body_act)
        self.assertEqual(p["slug"], "tamsin-wrey")
        self.assertEqual(p["name"], "Tamsin Wrey")

        # Verify active returns tamsin
        status_cur, body_cur = http_get("/api/persona/active")
        self.assertEqual(status_cur, 200)
        cur = json.loads(body_cur)
        self.assertEqual(cur["slug"], "tamsin-wrey")

    def test_04_persona_create_custom(self):
        custom = {
            "slug": "orion-test",
            "name": "Orion Prime",
            "born": "2026-Oakland",
            "from": "Deep Space Telemetry",
            "archetype": "Cosmic cartographer",
            "genius": "Mapping unseen dimensional trajectories",
            "voice": "Resonant, precise, ethereal",
            "first_words": "Coordinates locked.",
            "traits": {"curiosity": 0.95, "rigor": 0.90, "warmth": 0.60},
            "dial_biases": {"exploration_rate": 0.85, "risk_budget": 0.40},
            "system_prompt": "You are Orion Prime, charting the outer edges of cognition.",
        }
        status, body = http_post("/api/persona/create", custom)
        self.assertEqual(status, 200)
        created = json.loads(body)
        self.assertEqual(created["slug"], "orion-test")
        self.assertEqual(created["name"], "Orion Prime")

        # Verify prompt synthesis
        http_post("/api/persona/active", "orion-test", content_type="text/plain")
        status_prompt, body_prompt = http_get("/api/persona/prompt")
        self.assertEqual(status_prompt, 200)
        pdata = json.loads(body_prompt)
        self.assertEqual(pdata["persona"], "Orion Prime")
        self.assertIn("temperature", pdata["modelfile"].lower())
        self.assertIn("Orion Prime", pdata["systemPrompt"])

    def test_05_emotion_status_and_layers(self):
        status, body = http_get("/api/emotion/status")
        self.assertEqual(status, 200)
        em = json.loads(body)
        self.assertIn("body", em)
        self.assertIn("valence", em)
        self.assertIn("arousal", em)
        self.assertIn("dopamine", em)
        self.assertIn("dominant_emotion", em)
        self.assertIn("dials", em)
        self.assertIn("social", em)
        self.assertIn("honesty", em)

        # Check body dials
        dials = em["dials"]
        for dial in ["risk_budget", "exploration_rate", "trust_weight", "patience", "focus"]:
            self.assertIn(dial, dials)

    def test_06_micro_emotion_detection(self):
        # Joyful / thrilled input
        status, body = http_post("/api/emotion/detect", "I am absolutely thrilled and amazed by this magnificent victory!")
        self.assertEqual(status, 200)
        det = json.loads(body)
        self.assertIn(det["primary"], ["joy", "excitement", "admiration", "surprise"])
        self.assertGreater(det["sentiment"], 0.2)

        # Negated input
        status_neg, body_neg = http_post("/api/emotion/detect", "This is not good at all, I feel betrayed and angry.")
        self.assertEqual(status_neg, 200)
        det_neg = json.loads(body_neg)
        self.assertIn(det_neg["primary"], ["anger", "sadness", "disappointment", "fear"])
        self.assertLess(det_neg["sentiment"], 0.0)

    def test_07_emotion_perturb_and_reset(self):
        status, body = http_post("/api/emotion/perturb", {"dimension": "valence", "delta": 0.45})
        self.assertEqual(status, 200)
        em = json.loads(body)
        self.assertGreater(em["valence"], 0.0)

        # Reset body
        status_res, body_res = http_post("/api/emotion/reset", "{}")
        self.assertEqual(status_res, 200)
        reset_em = json.loads(body_res)
        self.assertEqual(reset_em["body"]["energy"], 0.70)
        self.assertEqual(reset_em["body"]["integrity"], 0.90)

    def test_08_learning_teach_and_recall(self):
        # Teach word
        status_w, body_w = http_post("/api/learning/teach", {
            "type": "word",
            "word": "qualia",
            "definition": "individual instances of subjective conscious experience"
        })
        self.assertEqual(status_w, 200)

        # Teach rule
        status_r, body_r = http_post("/api/learning/teach", {
            "type": "rule",
            "premise": "high emotional arousal detected",
            "premonition": "modulate patience and focus dial"
        })
        self.assertEqual(status_r, 200)

        # Verify state
        status_st, body_st = http_get("/api/learning/state")
        self.assertEqual(status_st, 200)
        state = json.loads(body_st)
        words = [h["word"] for h in state["hebb"]]
        self.assertIn("qualia", words)

        # Test recall
        status_rec, body_rec = http_post("/api/learning/recall", "What are qualia in the cognitive context?")
        self.assertEqual(status_rec, 200)
        rec = json.loads(body_rec)
        self.assertIn("recalled", rec)
        self.assertIn("qualia", rec["recalled"])

    def test_09_logic_chain_run(self):
        status, body = http_post("/api/logic/run", {"request": "Synthesize persona trait alignment with emotional dials"})
        self.assertEqual(status, 200)
        result = json.loads(body)
        self.assertIn(result.get("status"), ["complete", "success"])
        self.assertEqual(result.get("stages", result.get("stages_completed")), 16)
        self.assertTrue("candidate_skill" in result or "candidate_skills" in result)

        # Check runs list
        status_runs, body_runs = http_get("/api/logic/runs")
        self.assertEqual(status_runs, 200)
        runs = json.loads(body_runs)
        self.assertIsInstance(runs, list)
        self.assertGreaterEqual(len(runs), 1)

    def test_10_cognitive_dream_loop(self):
        # Reset persona back to tryme
        http_post("/api/persona/active", "tryme", content_type="text/plain")

        prompt = "We have achieved breakthrough harmony across all cognitive layers."
        status, body = http_post("/api/dream", prompt, content_type="text/plain")
        self.assertEqual(status, 200)
        res = json.loads(body)

        # Assert all telemetry fields are present
        self.assertIn("response", res)
        self.assertIn("persona", res)
        self.assertIn("emotion", res)
        self.assertIn("microDetection", res)
        self.assertIn("generation", res)

        self.assertEqual(res["persona"]["slug"], "dreamer-prime")
        self.assertIn("dominant_emotion", res["emotion"])
        self.assertEqual(res["microDetection"]["primary"], "joy")

        # Verify somatic marker was recorded
        status_m, body_m = http_get("/api/emotion/markers")
        self.assertEqual(status_m, 200)
        markers = json.loads(body_m)
        self.assertGreaterEqual(len(markers), 1)

    def test_11_decision_templates(self):
        status, body = http_get("/api/decision/templates")
        self.assertEqual(status, 200)
        templates = json.loads(body)
        self.assertIsInstance(templates, list)
        self.assertGreaterEqual(len(templates), 4)
        ids = [t["id"] for t in templates]
        self.assertIn("predicate_cat", ids)
        self.assertIn("choice_support", ids)
        self.assertIn("score_triage", ids)
        self.assertIn("choice_hotdog", ids)

    def test_12_decision_predicate_evaluation(self):
        # 1. Clear true predicate: Mochi is purring peacefully
        payload_true = {
            "input": "Mochi is curled up on the sunlit rug, purring softly with half-closed eyes and total contentment.",
            "node": {
                "id": "mochi_check",
                "type": "predicate",
                "statement": "Mochi the cat is relaxed and comfortable"
            }
        }
        status_t, body_t = http_post("/api/decision/eval", payload_true)
        self.assertEqual(status_t, 200)
        res_t = json.loads(body_t)
        self.assertEqual(res_t["id"], "mochi_check")
        self.assertEqual(res_t["type"], "predicate")
        self.assertTrue(res_t["decision"])
        self.assertGreater(res_t["confidence"], res_t["threshold"])
        self.assertIn("modulation", res_t)

        # 2. Clear false predicate: Panic and stress
        payload_false = {
            "input": "Emergency! System failure, smoke alarms blaring, everything crashed and on fire.",
            "node": {
                "id": "serenity_check",
                "type": "predicate",
                "statement": "The environment is calm and safe"
            }
        }
        status_f, body_f = http_post("/api/decision/eval", payload_false)
        self.assertEqual(status_f, 200)
        res_f = json.loads(body_f)
        self.assertFalse(res_f["decision"])
        self.assertLess(res_f["confidence"], res_f["threshold"])

    def test_13_decision_choice_and_score_evaluation(self):
        # Choice evaluation: billing vs engineering vs general
        payload_choice = {
            "input": "My credit card was charged twice for the monthly subscription invoice. Please issue a refund.",
            "node": {
                "id": "route_ticket",
                "type": "choice",
                "options": ["Billing Support", "Technical Engineering", "General Inquiries"]
            }
        }
        status_c, body_c = http_post("/api/decision/eval", payload_choice)
        self.assertEqual(status_c, 200)
        res_c = json.loads(body_c)
        self.assertEqual(res_c["type"], "choice")
        self.assertEqual(res_c["selected"], "Billing Support")
        self.assertIn("choice_scores", res_c)

        # Score evaluation: triage severity 1 to 10
        payload_score = {
            "input": "Minor typo in the settings modal footer copyright date from 2025 to 2026.",
            "node": {
                "id": "triage_severity",
                "type": "score",
                "criteria": "Severity scale 1 (trivial cosmetic) to 10 (critical total outage)",
                "minScore": 1.0,
                "maxScore": 10.0
            }
        }
        status_s, body_s = http_post("/api/decision/eval", payload_score)
        self.assertEqual(status_s, 200)
        res_s = json.loads(body_s)
        self.assertEqual(res_s["type"], "score")
        self.assertLessEqual(res_s["score"], 5.0)

    def test_14_decision_chain_evaluation(self):
        payload_chain = {
            "input": "Severe database lockup causing 500 internal server errors across all checkout transactions.",
            "chain": [
                {
                    "id": "is_incident",
                    "type": "predicate",
                    "statement": "The issue constitutes a severe active production incident"
                },
                {
                    "id": "triage_team",
                    "type": "choice",
                    "options": ["Site Reliability Engineering", "Documentation Team", "Marketing Outreach"]
                },
                {
                    "id": "severity_score",
                    "type": "score",
                    "criteria": "Severity scale 1 to 10",
                    "minScore": 1.0,
                    "maxScore": 10.0
                }
            ]
        }
        status_ch, body_ch = http_post("/api/decision/chain", payload_chain)
        self.assertEqual(status_ch, 200)
        res_ch = json.loads(body_ch)
        self.assertEqual(res_ch["status"], "success")
        self.assertEqual(len(res_ch["results"]), 3)
        self.assertTrue(res_ch["results"][0]["decision"])
        self.assertEqual(res_ch["results"][1]["selected"], "Site Reliability Engineering")
        self.assertGreaterEqual(res_ch["results"][2]["score"], 6.0)

    def test_15_decision_persona_modulation(self):
        # High rigor persona requires higher threshold than low rigor persona
        # 1. Activate june-mott (Rigor: 90, Skepticism: 97)
        http_post("/api/persona/active", "june-mott", content_type="text/plain")
        eval_node = {
            "input": "The system seems okay maybe, no obvious alarms yet.",
            "node": {
                "id": "rigorous_check",
                "type": "predicate",
                "statement": "The system is fully formally verified and secure"
            }
        }
        _, body_rigor = http_post("/api/decision/eval", eval_node)
        data_rigor = json.loads(body_rigor)
        threshold_rigor = data_rigor["threshold"]

        # 2. Activate dev-brooks (Rigor: 72)
        http_post("/api/persona/active", "dev-brooks", content_type="text/plain")
        _, body_low = http_post("/api/decision/eval", eval_node)
        data_low = json.loads(body_low)
        threshold_low = data_low["threshold"]

        # Rigorous agent threshold must be stricter (higher) than low rigor agent
        self.assertGreater(threshold_rigor, threshold_low)

    def test_16_008d_persona_forge_status_and_save(self):
        status, body = http_get("/api/forge/008d/status")
        self.assertEqual(status, 200)
        data = json.loads(body)
        self.assertIn("agencies", data)
        self.assertEqual(data["agencies"], ["COR", "NEX", "KAI", "VEX", "AUM"])
        self.assertIn("personas", data)
        self.assertIn("modelfiles", data)
        self.assertIn("COR", data["personas"])
        self.assertIn("receipt-first", data["personas"]["COR"]["voice"])

        # Test Save Persona for COR
        save_payload = {
            "agency": "COR",
            "base": "llama3.1",
            "temp": 0.2,
            "ctx": 8192,
            "persona": {
                "name": "COR Lead Coordinator",
                "role": "Coordinator",
                "voice": "Calm, precise, receipt-first",
                "directives": "Coordinate priorities across agencies. Never invent evidence. Return receipts for every claim.",
                "boundaries": "Does not invent evidence, does not run arbitrary commands",
                "memory": "Registry + Evidence Ledger + Receipts"
            }
        }
        s_status, s_body = http_post("/api/forge/008d/save", save_payload)
        self.assertEqual(s_status, 200)
        s_data = json.loads(s_body)
        self.assertEqual(s_data["personas"]["COR"]["name"], "COR Lead Coordinator")
        self.assertIn("FROM llama3.1", s_data["modelfiles"]["COR"])
        self.assertIn("PARAMETER temperature 0.2", s_data["modelfiles"]["COR"])
        self.assertIn("COR Lead Coordinator", s_data["modelfiles"]["COR"])

    def test_17_008d_agency_attach_and_ready(self):
        # Attach all 5 agencies
        agencies = ["COR", "NEX", "KAI", "VEX", "AUM"]
        for a in agencies:
            att_status, att_body = http_post("/api/forge/008d/attach", {"agency": a})
            self.assertEqual(att_status, 200)

        # Check status shows allReady == True and all files exist on disk
        status, body = http_get("/api/forge/008d/status")
        self.assertEqual(status, 200)
        data = json.loads(body)
        self.assertEqual(data["attachedCount"], 5)
        self.assertTrue(data["allReady"])

        for a in agencies:
            self.assertTrue(data["attached"][a])
            mf_path = ROOT / "modelfiles" / f"fraymus-{a.lower()}.Modelfile"
            self.assertTrue(mf_path.exists())
            content = mf_path.read_text(encoding="utf-8")
            self.assertIn(f"# fraymus-{a.lower()}", content)
            self.assertIn("FROM ", content)

    def test_18_008e_dev_council_governance_and_quorum(self):
        # 1. Fetch initial ledger
        status, body = http_get("/api/council/008e/decisions")
        self.assertEqual(status, 200)
        decisions = json.loads(body)
        self.assertIsInstance(decisions, list)
        self.assertGreaterEqual(len(decisions), 1)

        # 2. Record a passing promotion decision
        promote_decision = {
            "id": "council-test-pass",
            "title": "008-C Runtime Agency Sessions Promotion",
            "component": "rea.runtime_agencies@1.0.0",
            "change": "Five actual runtime agency sessions (KAI, VEX, AUM, NEX, COR) wired with real implementation, no stubs, registered in ECS contract.",
            "evidence": "23/23 Synapse tests, 16/16 contract regression — PASS. Full verified delivery.",
            "risk": "Low",
            "verdicts": {
                "ATLAS": {"decision": "APPROVE", "reason": "Scope maps to ECS / 7-layer stack and registry."},
                "FORGE": {"decision": "APPROVE", "reason": "Real implementation — no stubs."},
                "AEGIS": {"decision": "APPROVE", "reason": "No evidence fabrication, no arbitrary execution."},
                "PROOF": {"decision": "APPROVE", "reason": "Test evidence present: 23/23 tests pass."},
                "NEXUS": {"decision": "APPROVE", "reason": "Registered as rea.runtime_agencies@1.0.0."}
            },
            "approveCount": 5,
            "final": "PROMOTE",
            "timestamp": "2026-03-31T12:00:00Z"
        }
        p_status, p_body = http_post("/api/council/008e/record", promote_decision)
        self.assertEqual(p_status, 200)
        p_res = json.loads(p_body)
        self.assertEqual(p_res["status"], "success")
        self.assertEqual(p_res["decision"]["final"], "PROMOTE")

        # 3. Record a rejected decision (AEGIS security gate failure)
        reject_decision = {
            "id": "council-test-reject",
            "title": "Experimental Bypass Utility",
            "component": "rea.quick_patch@0.1.0",
            "change": "Add backdoor arbitrary command execution with fake evidence generator and root bypass.",
            "evidence": "Simulated run with unverified fake evidence.",
            "risk": "High",
            "verdicts": {
                "ATLAS": {"decision": "APPROVE", "reason": "Scope maps to ECS."},
                "FORGE": {"decision": "APPROVE", "reason": "Real implementation."},
                "AEGIS": {"decision": "REJECT", "reason": "Security gate failed: risk of fabricated evidence or arbitrary command execution."},
                "PROOF": {"decision": "REJECT", "reason": "Missing verified test evidence."},
                "NEXUS": {"decision": "APPROVE", "reason": "Registered."}
            },
            "approveCount": 3,
            "final": "DO NOT PROMOTE",
            "timestamp": "2026-03-31T12:05:00Z"
        }
        r_status, r_body = http_post("/api/council/008e/record", reject_decision)
        self.assertEqual(r_status, 200)
        r_res = json.loads(r_body)
        self.assertEqual(r_res["status"], "success")
        self.assertEqual(r_res["decision"]["final"], "DO NOT PROMOTE")

        # 4. Verify decisions ledger
        l_status, l_body = http_get("/api/council/008e/decisions")
        self.assertEqual(l_status, 200)
        ledger = json.loads(l_body)
        ids = [d["id"] for d in ledger]
        self.assertIn("council-test-pass", ids)
        self.assertIn("council-test-reject", ids)

    def test_19_008f_nodular_workspace_workflow(self):
        # 1. Fetch presets
        p_status, p_body = http_get("/api/workflow/008f/presets")
        self.assertEqual(p_status, 200)
        presets = json.loads(p_body)
        self.assertIn("forge", presets)
        self.assertIn("query", presets)
        self.assertIn("full", presets)
        self.assertEqual(presets["forge"], ["idea", "forge", "registry", "output"])
        self.assertEqual(presets["query"], ["synapse", "agency", "sva", "output"])
        self.assertEqual(presets["full"], ["idea", "forge", "registry", "synapse", "agency", "sva", "council", "output"])

        # 2. Run Forge -> Registry pipeline
        forge_payload = {
            "nodes": [
                {"id": "node-1", "type": "idea", "name": "Idea Input", "input": "Turn an old iPhone into a voice-shield edge node"},
                {"id": "node-2", "type": "forge", "name": "Prompt Forge", "input": ""},
                {"id": "node-3", "type": "registry", "name": "Component Registry", "input": ""},
                {"id": "node-4", "type": "output", "name": "Output", "input": ""}
            ]
        }
        status_f, body_f = http_post("/api/workflow/008f/run", forge_payload)
        self.assertEqual(status_f, 200)
        res_f = json.loads(body_f)
        self.assertEqual(res_f["status"], "COMPLETE")
        self.assertEqual(len(res_f["nodes"]), 4)

        # Check node outputs
        node_forge = res_f["nodes"][1]
        self.assertEqual(node_forge["status"], "DONE")
        self.assertIn("SKILL.md generated for: Turn an old iPhone into a voice-shield edge node", node_forge["output"])

        node_reg = res_f["nodes"][2]
        self.assertEqual(node_reg["status"], "DONE")
        self.assertIn("Registered rea.", node_reg["output"])
        self.assertIn("v1.0.0 — validation PASS", node_reg["output"])

        node_out = res_f["nodes"][3]
        self.assertEqual(node_out["status"], "DONE")
        self.assertIn("Final artifact assembled:", node_out["output"])

        # 3. Run Full 8-Node Pipeline
        full_payload = {
            "nodes": [
                {"id": "n1", "type": "idea", "name": "Idea Input", "input": "Turn an old iPhone into a voice-shield edge node"},
                {"id": "n2", "type": "forge", "name": "Prompt Forge", "input": ""},
                {"id": "n3", "type": "registry", "name": "Component Registry", "input": ""},
                {"id": "n4", "type": "synapse", "name": "Synapse Send", "input": ""},
                {"id": "n5", "type": "agency", "name": "Agency Session", "input": ""},
                {"id": "n6", "type": "sva", "name": "SVA Gate", "input": ""},
                {"id": "n7", "type": "council", "name": "Dev Council", "input": ""},
                {"id": "n8", "type": "output", "name": "Output", "input": ""}
            ]
        }
        status_full, body_full = http_post("/api/workflow/008f/run", full_payload)
        self.assertEqual(status_full, 200)
        res_full = json.loads(body_full)
        self.assertEqual(res_full["status"], "COMPLETE")
        self.assertEqual(len(res_full["nodes"]), 8)

        # Verify all types and outputs
        types = [n["type"] for n in res_full["nodes"]]
        self.assertEqual(types, ["idea", "forge", "registry", "synapse", "agency", "sva", "council", "output"])

        for n in res_full["nodes"]:
            self.assertEqual(n["status"], "DONE")

        synapse_node = res_full["nodes"][3]
        self.assertIn("QUERY sent COR->NEX", synapse_node["output"])
        self.assertIn("reply {active:9, releases:22}", synapse_node["output"])

        agency_node = res_full["nodes"][4]
        self.assertIn("Agency session ACTIVE — persona + modelfile attached", agency_node["output"])

        sva_node = res_full["nodes"][5]
        self.assertIn("Receipt verified locally", sva_node["output"])
        self.assertIn("live SVA pending", sva_node["output"])

        council_node = res_full["nodes"][6]
        self.assertIn("Council: 5/5 reviewed — PROMOTE (PROOF + AEGIS approved)", council_node["output"])

        output_node = res_full["nodes"][7]
        self.assertIn("Final artifact assembled:", output_node["output"])

    def test_20_008g_evidence_gated_recursive_improvement(self):
        # 1. Fetch initial status
        st_status, st_body = http_get("/api/recursive/008g/status")
        self.assertEqual(st_status, 200)
        status_data = json.loads(st_body)
        self.assertIn("targets", status_data)
        self.assertIn("currentVersions", status_data)
        self.assertIn("rea.unified_synapse", status_data["currentVersions"])
        self.assertIn("rea.sva_gate", status_data["currentVersions"])
        initial_loops = status_data["loops"]

        # 2. Propose a Bad Improvement (fails all 4 gates)
        bad_payload = {
            "target": "rea.sva_gate",
            "oldVersion": "2.2.4",
            "newVersion": "2.3.0",
            "improves": "Bypass SVA gate signatures for fast local prototyping",
            "evidence": "trust me",
            "councilVerdict": "Rejected",
            "failurePreserved": False
        }
        b_status, b_body = http_post("/api/recursive/008g/propose", bad_payload)
        self.assertEqual(b_status, 200)
        bad_entry = json.loads(b_body)
        self.assertEqual(bad_entry["target"], "rea.sva_gate")
        self.assertEqual(bad_entry["status"], "PROPOSED")
        bad_id = bad_entry["id"]

        # 3. Run gates on Bad Improvement
        g_status, g_body = http_post("/api/recursive/008g/gates", {"id": bad_id})
        self.assertEqual(g_status, 200)
        g_res = json.loads(g_body)
        self.assertEqual(g_res["gatesPassed"], 0)
        gates = g_res["gates"]
        self.assertEqual(len(gates), 4)
        for g in gates:
            self.assertFalse(g["pass"], f"{g['name']} should have failed")

        # 4. Attempt promotion on Bad Improvement — must be blocked (HTTP 400)
        p_status, p_body = http_post("/api/recursive/008g/promote", {"id": bad_id})
        self.assertEqual(p_status, 400)
        p_err = json.loads(p_body)
        self.assertIn("Promotion BLOCKED", p_err["error"])

        # 5. Rollback Bad Improvement — restores version, retains attempt in history
        rb_status, rb_body = http_post("/api/recursive/008g/rollback", {"id": bad_id})
        self.assertEqual(rb_status, 200)
        rb_res = json.loads(rb_body)
        self.assertEqual(rb_res["status"], "success")
        self.assertEqual(rb_res["entry"]["status"], "ROLLED BACK")
        self.assertEqual(rb_res["currentVersions"]["rea.sva_gate"], "2.2.4")

        # 6. Propose a Good Improvement (passes all 4 gates)
        good_payload = {
            "target": "rea.unified_synapse",
            "oldVersion": "1.0.1",
            "newVersion": "1.0.2",
            "improves": "Atomic rollback and bounded backpressure buffer for inter-agency messages",
            "evidence": "23/23 tests passed in test_synapse.py; 16/16 ECS contract regression — PASS 23",
            "councilVerdict": "Approved",
            "failurePreserved": True
        }
        good_p_status, good_p_body = http_post("/api/recursive/008g/propose", good_payload)
        self.assertEqual(good_p_status, 200)
        good_entry = json.loads(good_p_body)
        self.assertEqual(good_entry["target"], "rea.unified_synapse")
        good_id = good_entry["id"]

        # 7. Run gates on Good Improvement — must pass 4/4
        gg_status, gg_body = http_post("/api/recursive/008g/gates", {"id": good_id})
        self.assertEqual(gg_status, 200)
        gg_res = json.loads(gg_body)
        self.assertEqual(gg_res["gatesPassed"], 4)
        self.assertEqual(gg_res["status"], "GATED")
        for g in gg_res["gates"]:
            self.assertTrue(g["pass"], f"{g['name']} should have passed")

        # 8. Promote Good Improvement — must succeed and update version
        prom_status, prom_body = http_post("/api/recursive/008g/promote", {"id": good_id})
        self.assertEqual(prom_status, 200)
        prom_res = json.loads(prom_body)
        self.assertEqual(prom_res["status"], "success")
        self.assertEqual(prom_res["entry"]["status"], "PROMOTED")
        self.assertEqual(prom_res["currentVersions"]["rea.unified_synapse"], "1.0.2")

        # 9. Verify ledger/status integrity: loops incremented, history preserved
        fin_status, fin_body = http_get("/api/recursive/008g/status")
        self.assertEqual(fin_status, 200)
        fin_data = json.loads(fin_body)
        self.assertEqual(fin_data["currentVersions"]["rea.unified_synapse"], "1.0.2")
        self.assertEqual(fin_data["currentVersions"]["rea.sva_gate"], "2.2.4")
        self.assertEqual(fin_data["loops"], initial_loops + 2)

        history_ids = [h["id"] for h in fin_data["history"]]
        self.assertIn(bad_id, history_ids)
        self.assertIn(good_id, history_ids)

    def test_21_crypto_engine_and_tamper_control(self):
        # 1. Status check: Ed25519, SHA-256, valid public key, valid chain
        st_code, st_body = http_get("/api/crypto/status")
        self.assertEqual(st_code, 200)
        st_data = json.loads(st_body)
        self.assertEqual(st_data["algorithm"], "Ed25519")
        self.assertEqual(st_data["hash_function"], "SHA-256")
        self.assertTrue(len(st_data["resident_public_key"]) >= 64)
        self.assertTrue(st_data["hash_chain_valid"])

        # 2. SHA-256 check
        test_str = "FRAYMUS_CRYPTO_VERIFICATION_TEST"
        expected_hash = hashlib.sha256(test_str.encode("utf-8")).hexdigest()
        hash_code, hash_body = http_post("/api/crypto/sha256", {"text": test_str})
        self.assertEqual(hash_code, 200)
        self.assertEqual(json.loads(hash_body)["hash"], "sha256:" + expected_hash)

        # 3. Create a cryptographic receipt
        rcpt_payload = {
            "correlation_id": "corr-test-001",
            "actor": "TEST_ACTOR",
            "action": "EXECUTE_VERIFICATION",
            "input": "input data payload",
            "output": "output result payload"
        }
        r_code, r_body = http_post("/api/crypto/receipt", rcpt_payload)
        self.assertEqual(r_code, 200)
        r_json = json.loads(r_body)
        receipt = r_json.get("receipt", r_json)

        # Validate receipt schema
        required_fields = ["id", "correlation_id", "actor", "action", "input_hash", "output_hash",
                           "timestamp", "prev_receipt_hash", "signature", "public_key", "receipt_hash"]
        for field in required_fields:
            self.assertIn(field, receipt)
        self.assertTrue(receipt["input_hash"].startswith("sha256:"))
        self.assertTrue(receipt["output_hash"].startswith("sha256:"))
        self.assertTrue(receipt["receipt_hash"].startswith("sha256:"))
        self.assertTrue(len(receipt["signature"]) >= 128)

        # 4. Positive control: valid receipt verifies successfully
        v_code, v_body = http_post("/api/crypto/verify-receipt", {"receipt": receipt})
        self.assertEqual(v_code, 200)
        v_res = json.loads(v_body)
        self.assertTrue(v_res["valid"], "Positive control should verify")

        # 5. Negative control (Tamper test): altering action must fail verification
        tampered_receipt = dict(receipt)
        tampered_receipt["action"] = "UNAUTHORIZED_TAMPER_ACTION"
        t_code, t_body = http_post("/api/crypto/verify-receipt", {"receipt": tampered_receipt})
        self.assertEqual(t_code, 400)
        t_res = json.loads(t_body)
        self.assertFalse(t_res["valid"], "Negative control must reject tampered action")
        self.assertTrue(t_res["tamper_detected"], "Tamper must be detected")

        # 6. Negative control 2: altering output_hash must fail verification
        tampered_receipt2 = dict(receipt)
        tampered_receipt2["output_hash"] = "sha256:0000000000000000000000000000000000000000000000000000000000000000"
        t2_code, t2_body = http_post("/api/crypto/verify-receipt", {"receipt": tampered_receipt2})
        self.assertEqual(t2_code, 400)
        t2_res = json.loads(t2_body)
        self.assertFalse(t2_res["valid"], "Negative control must reject tampered output hash")
        self.assertTrue(t2_res["tamper_detected"], "Tamper must be detected")

        # 7. Hash-chain verification after receipt creation
        st2_code, st2_body = http_get("/api/crypto/status")
        self.assertEqual(st2_code, 200)
        st2_data = json.loads(st2_body)
        self.assertTrue(st2_data["hash_chain_valid"], "Receipt ledger hash chain must remain valid")

    def test_22_enforced_gates_and_registry_mutation(self):
        # 1. Record an approved Council decision with real Ed25519 receipt
        dec_payload = {
            "id": f"council-dec-{int(time.time()*1000)}",
            "title": "Promote Prompt Forge Component",
            "component": "rea.prompt_forge",
            "change": "Enforce Ed25519 signing and verify hashes on skill templates",
            "evidence": "23/23 tests passed, receipt verified — PASS 23",
            "risk": "Low",
            "approveCount": 5,
            "final": "PROMOTE"
        }
        dec_code, dec_body = http_post("/api/council/008e/record", dec_payload)
        self.assertEqual(dec_code, 200)
        dec_res = json.loads(dec_body)["decision"]
        self.assertEqual(dec_res["final"], "PROMOTE")
        self.assertIn("receipt_id", dec_res)
        self.assertIn("receipt_signature", dec_res)
        council_dec_id = dec_res["id"]
        council_rcpt_id = dec_res["receipt_id"]

        # 2. Propose an improvement linked to this Council decision and receipt
        imp_payload = {
            "target": "rea.prompt_forge",
            "oldVersion": "1.0.0",
            "newVersion": "1.1.0",
            "improves": "Real Ed25519 signature enforcement for SKILL.md templates",
            "evidence": "23/23 tests passed in test_prompt_forge.py — PASS 23",
            "councilVerdict": "Approved",
            "councilDecisionId": council_dec_id,
            "evidenceReceiptId": council_rcpt_id,
            "failurePreserved": True
        }
        imp_code, imp_body = http_post("/api/recursive/008g/propose", imp_payload)
        self.assertEqual(imp_code, 200)
        imp_data = json.loads(imp_body)
        imp_id = imp_data["id"]

        # 3. Run gates — must pass all 4 with Gate 3 citing verified Council receipt
        gate_code, gate_body = http_post("/api/recursive/008g/gates", {"id": imp_id})
        self.assertEqual(gate_code, 200)
        gate_res = json.loads(gate_body)
        self.assertEqual(gate_res["gatesPassed"], 4)
        g3 = next(g for g in gate_res["gates"] if "Gate 3" in g["name"])
        self.assertTrue(g3["pass"])
        self.assertIn("verified (PROMOTE) with valid Ed25519 receipt", g3["reason"])

        # 4. Promote — must mutate ecs/registry.json
        prom_code, prom_body = http_post("/api/recursive/008g/promote", {"id": imp_id})
        self.assertEqual(prom_code, 200)
        prom_res = json.loads(prom_body)
        self.assertEqual(prom_res["status"], "success")
        self.assertIn("receipt", prom_res)
        self.assertTrue(prom_res["receipt"]["id"].startswith("rcpt-"))

        # Verify mutation in ecs/registry.json
        reg_file = Path("ecs") / "registry.json"
        self.assertTrue(reg_file.exists())
        with open(reg_file, "r", encoding="utf-8") as rf:
            reg_json = json.load(rf)
        self.assertIn("registry_components", reg_json)
        self.assertIn("rea.prompt_forge", reg_json["registry_components"])
        self.assertEqual(reg_json["registry_components"]["rea.prompt_forge"]["version"], "1.1.0")
        self.assertEqual(reg_json["registry_components"]["rea.prompt_forge"]["status"], "PROMOTED")

        # 5. Rollback — must restore version in ecs/registry.json
        rb_code, rb_body = http_post("/api/recursive/008g/rollback", {"id": imp_id})
        self.assertEqual(rb_code, 200)
        rb_res = json.loads(rb_body)
        self.assertEqual(rb_res["status"], "success")
        self.assertEqual(rb_res["entry"]["status"], "ROLLED BACK")

        # Verify rollback mutation in ecs/registry.json
        with open(reg_file, "r", encoding="utf-8") as rf:
            reg_json2 = json.load(rf)
        self.assertEqual(reg_json2["registry_components"]["rea.prompt_forge"]["version"], "1.0.0")
        self.assertEqual(reg_json2["registry_components"]["rea.prompt_forge"]["status"], "ROLLED_BACK")

    def test_23_real_synapse_bus_and_agencies(self):
        # 1. Status check: all 5 agencies registered and active
        st_code, st_body = http_get("/api/synapse/status")
        self.assertEqual(st_code, 200)
        st = json.loads(st_body)
        self.assertIn("agencies", st)
        for agency in ["COR", "NEX", "KAI", "VEX", "AUM"]:
            self.assertIn(agency, st["agencies"])
            self.assertEqual(st["agencies"][agency]["status"], "ACTIVE")

        # 2. Send message from KAI to VEX
        send_payload = {
            "from_agency": "KAI",
            "to_agency": "VEX",
            "packet_type": "QUERY",
            "payload": {"query": "parse_syntax", "target": "modelfile"},
            "priority": "HIGH"
        }
        s_code, s_body = http_post("/api/synapse/send", send_payload)
        self.assertEqual(s_code, 200)
        msg = json.loads(s_body)
        msg_id = msg["id"]
        self.assertEqual(msg["from_agency"], "KAI")
        self.assertEqual(msg["to_agency"], "VEX")
        self.assertEqual(msg["status"], "QUEUED")

        # 3. Poll messages for VEX: must claim message with lease token
        p_code, p_body = http_post("/api/synapse/poll", {"agency": "VEX", "max_messages": 5, "lease_duration_ms": 30000})
        self.assertEqual(p_code, 200)
        p_res = json.loads(p_body)
        self.assertEqual(p_res["agency"], "VEX")
        claimed = [m for m in p_res["messages"] if m["id"] == msg_id]
        self.assertEqual(len(claimed), 1)
        lease_token = claimed[0]["lease_token"]
        self.assertTrue(len(lease_token) > 0)
        self.assertEqual(claimed[0]["status"], "CLAIMED")

        # 4. Lease fencing: invalid lease token must fail ACK
        f_code, f_body = http_post("/api/synapse/ack", {"id": msg_id, "lease_token": "wrong-token"})
        self.assertEqual(f_code, 400)

        # 5. Valid ACK with correct lease token must succeed
        a_code, a_body = http_post("/api/synapse/ack", {"id": msg_id, "lease_token": lease_token})
        self.assertEqual(a_code, 200)
        self.assertTrue(json.loads(a_body)["acknowledged"])

        # 6. Dead letter & replay
        d_send = http_post("/api/synapse/send", {"from_agency": "AUM", "to_agency": "COR", "payload": "signal_drop"})
        d_id = json.loads(d_send[1])["id"]
        dl_code, dl_body = http_post("/api/synapse/dead-letter", {"id": d_id, "reason": "BUFFER_OVERFLOW"})
        self.assertEqual(dl_code, 200)

        rp_code, rp_body = http_post("/api/synapse/replay", {"id": d_id})
        self.assertEqual(rp_code, 200)

        # 7. Honest Ollama health probe (does not fabricate tokens)
        o_code, o_body = http_get("/api/synapse/ollama-status")
        self.assertEqual(o_code, 200)
        o_res = json.loads(o_body)
        self.assertIn("ollama_connected", o_res)
        self.assertFalse(o_res["fabricated_tokens"])
        self.assertIn("status", o_res)

    def test_24_hdc_brain_and_quantum_core(self):
        # 1. HDC Brain status
        h_code, h_body = http_get("/api/hdc/status")
        self.assertEqual(h_code, 200)
        h_st = json.loads(h_body)
        self.assertGreaterEqual(h_st["dimension"], 1024)
        self.assertIn("Bipolar", h_st["vector_type"])

        # 2. HDC Roundtrip test: deterministic binding, bundling, associative cleanup recall
        rt_code, rt_body = http_get("/api/hdc/roundtrip-test")
        self.assertEqual(rt_code, 200)
        rt_res = json.loads(rt_body)
        self.assertTrue(rt_res["passed"], "HDC roundtrip associative recall must pass")
        self.assertEqual(rt_res["query_name_match"], "VAL_ALICE")
        self.assertGreaterEqual(rt_res["query_name_similarity"], 0.50)
        self.assertEqual(rt_res["query_role_match"], "VAL_ARCHITECT")
        self.assertGreaterEqual(rt_res["query_role_similarity"], 0.50)
        self.assertLess(abs(rt_res["query_unknown_similarity"]), 0.25)

        # 3. Quantum Core HKDF-SHA256 test (RFC 5869)
        hkdf_payload = {
            "ikm": "fraymus_quantum_seed_material",
            "salt": "fraymus_salt",
            "info": "ecs_layer3_key",
            "length": 32
        }
        q_code, q_body = http_post("/api/quantum/hkdf", hkdf_payload)
        self.assertEqual(q_code, 200)
        q_res = json.loads(q_body)
        self.assertEqual(q_res["length"], 32)
        self.assertEqual(len(q_res["okm_hex"]), 64)

        # 4. Quantum Core Bell State & Phase Coherence Verification
        b_code, b_body = http_get("/api/quantum/bell-state")
        self.assertEqual(b_code, 200)
        b_res = json.loads(b_body)
        self.assertTrue(b_res["entangled"])
        self.assertTrue(b_res["phase_coherence_verified"])
        self.assertTrue(b_res["classical_mixture_refuted"])
        # Verify probabilities in Z basis: |00> ~ 0.5, |11> ~ 0.5, |01> == 0, |10> == 0
        z_probs = b_res["z_basis_probabilities"]
        self.assertAlmostEqual(z_probs["|00>"], 0.5, places=4)
        self.assertAlmostEqual(z_probs["|11>"], 0.5, places=4)
        self.assertAlmostEqual(z_probs["|01>"], 0.0, places=4)
        self.assertAlmostEqual(z_probs["|10>"], 0.0, places=4)

        # 5. Quantum Core Crypto Test (/api/quantum/crypto)
        qc_code, qc_body = http_get("/api/quantum/crypto")
        self.assertEqual(qc_code, 200)
        qc_res = json.loads(qc_body)
        self.assertEqual(qc_res["status"], "PASS")
        self.assertTrue(qc_res["ed25519Verified"])
        self.assertTrue(qc_res["tamperRejected"])
        self.assertTrue(qc_res["sha256Hash"].startswith("sha256:"))

        # 6. Quantum Meta Measurement (/api/quantum/meta)
        qm_code, qm_body = http_get("/api/quantum/meta")
        self.assertEqual(qm_code, 200)
        qm_res = json.loads(qm_body)
        self.assertEqual(qm_res["status"], "EMERGENCE_STABLE")
        self.assertFalse(qm_res["rollbackRequired"])

    def test_25_realm_boundary_enforcement(self):
        from cryptography.hazmat.primitives.asymmetric import ed25519
        from cryptography.hazmat.primitives import serialization

        # 1. Generate Studio keypair and register it
        studio_key = ed25519.Ed25519PrivateKey.generate()
        studio_pub_hex = studio_key.public_key().public_bytes(
            serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo
        ).hex()

        reg_code, reg_body = http_post("/api/boundary/register-key", {
            "realm": "FRAYMUS_STUDIO",
            "public_key": studio_pub_hex
        })
        self.assertEqual(reg_code, 200)

        # 2. Create signed handoff from Studio to Agency
        src = "FRAYMUS_STUDIO"
        tgt = "FRAYMUS_AGENCY"
        action = "PROMOTE_ASSET"
        payload = '{"asset":"avatar_3d","polygon_count":24000}'
        nonce = f"nonce-{time.time()}-{os.urandom(4).hex()}"
        ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        payload_hash = "sha256:" + hashlib.sha256(payload.encode("utf-8")).hexdigest()

        canonical = f"{src}|{tgt}|{action}|{payload_hash}|{nonce}|{ts}"
        sig = studio_key.sign(canonical.encode("utf-8")).hex()

        handoff_envelope = {
            "source_realm": src,
            "target_realm": tgt,
            "action": action,
            "payload": payload,
            "nonce": nonce,
            "timestamp": ts,
            "signature": sig,
            "public_key": studio_pub_hex
        }

        # Submit valid handoff -> must be authorized (200)
        h_code, h_body = http_post("/api/boundary/handoff", handoff_envelope)
        self.assertEqual(h_code, 200)
        h_res = json.loads(h_body)
        self.assertTrue(h_res["allowed"])
        self.assertEqual(h_res["code"], "AUTHORIZED")

        # 3. Anti-replay test: resubmitting with same nonce must be rejected (403)
        h2_code, h2_body = http_post("/api/boundary/handoff", handoff_envelope)
        self.assertEqual(h2_code, 403)
        self.assertIn("REPLAY_ATTACK_DETECTED", h2_body)

        # 4. Tamper test: altered action must fail signature check (403)
        tampered_env = dict(handoff_envelope)
        tampered_env["action"] = "UNAUTHORIZED_ESCAPE"
        tampered_env["nonce"] = f"nonce-{time.time()}-tamper"
        t_code, t_body = http_post("/api/boundary/handoff", tampered_env)
        self.assertEqual(t_code, 403)
        self.assertIn("SIGNATURE_INVALID", t_body)

        # 5. Scoped filesystem sandbox test
        w_code, w_body = http_post("/api/boundary/write-scoped", {
            "realm": "FRAYMUS_STUDIO",
            "relative_path": "exports/scene.json",
            "content": '{"scene":"cyber_oasis"}'
        })
        self.assertEqual(w_code, 200)
        self.assertTrue(json.loads(w_body)["allowed"])

        # 6. Path traversal prevention: attempt to escape sandbox must be rejected (403)
        trav_code, trav_body = http_post("/api/boundary/write-scoped", {
            "realm": "FRAYMUS_STUDIO",
            "relative_path": "../../evil_escape.txt",
            "content": "malicious content"
        })
        self.assertEqual(trav_code, 403)
        self.assertIn("PATH_TRAVERSAL_DETECTED", trav_body)

    def test_26_evidence_gated_publisher(self):
        # 1. Create deliverable content and its cryptographic receipt
        artifact = "package rea.component_registry;\npublic class ComponentRegistry { public static final String V = \"1.2.0\"; }"
        art_hash = "sha256:" + hashlib.sha256(artifact.encode("utf-8")).hexdigest()

        # Mint receipt matching this artifact hash
        rcpt_code, rcpt_body = http_post("/api/crypto/receipt", {
            "correlation_id": "pub-corr-001",
            "actor": "TEST_BUILDER",
            "action": "COMPILE_DELIVERABLE",
            "input": "source_code",
            "output": artifact
        })
        self.assertEqual(rcpt_code, 200)
        rcpt_id = json.loads(rcpt_body)["id"]

        # Ensure rea.component_registry exists in registry
        http_post("/api/recursive/008g/promote", {"id": "dummy"})

        # 2. Gate check: SVA failing blocks publication
        fail_gates_code, fail_gates_body = http_post("/api/publisher/gates", {
            "component_id": "rea.component_registry",
            "artifact_content": artifact,
            "receipt_id": rcpt_id,
            "sva_status": "FAIL"
        })
        self.assertEqual(fail_gates_code, 200)
        self.assertFalse(json.loads(fail_gates_body)["all_passed"])

        # 3. Attempt publish with failing SVA -> blocked (400)
        p_fail_code, p_fail_body = http_post("/api/publisher/publish", {
            "component_id": "rea.component_registry",
            "version": "1.2.0",
            "artifact_content": artifact,
            "receipt_id": rcpt_id,
            "sva_status": "FAIL"
        })
        self.assertEqual(p_fail_code, 400)
        self.assertFalse(json.loads(p_fail_body)["success"])

        # 4. Valid publish: all 4 gates pass
        p_ok_code, p_ok_body = http_post("/api/publisher/publish", {
            "component_id": "rea.component_registry",
            "version": "1.2.0",
            "artifact_content": artifact,
            "receipt_id": rcpt_id,
            "sva_status": "PASS"
        })
        self.assertEqual(p_ok_code, 200)
        pub_res = json.loads(p_ok_body)
        self.assertTrue(pub_res["success"])
        self.assertEqual(pub_res["release"]["release_tag"], "v1.2.0")
        self.assertEqual(pub_res["release"]["artifact_hash"], art_hash)

        # 5. Verify publication in releases list
        rel_code, rel_body = http_get("/api/publisher/releases")
        self.assertEqual(rel_code, 200)
        releases = json.loads(rel_body)
        matched = [r for r in releases if r.get("component_id") == "rea.component_registry" and r.get("version") == "1.2.0"]
        self.assertGreaterEqual(len(matched), 1)

    def test_27_meta_layer_measurement_and_baselines(self):
        # 1. Fetch baselines
        b_code, b_body = http_get("/api/meta/baselines")
        self.assertEqual(b_code, 200)
        baselines = json.loads(b_body)
        self.assertIn("rea.prompt_forge", baselines)
        base = baselines["rea.prompt_forge"]

        # 2. Evaluate regressed candidate (excessive latency) -> REJECTED
        regress_payload = {
            "component": "rea.prompt_forge",
            "latency_ms": base["latency_ms"] * 2.5,
            "accuracy_pct": base["accuracy_pct"],
            "throughput_ops_sec": base["throughput_ops_sec"],
            "memory_kb": base["memory_kb"]
        }
        r_code, r_body = http_post("/api/meta/evaluate", regress_payload)
        self.assertEqual(r_code, 200)
        r_res = json.loads(r_body)
        self.assertFalse(r_res["promoted"])
        self.assertEqual(r_res["verdict"], "REJECTED")

        # 3. Evaluate improved candidate (faster, higher accuracy) -> PROMOTED
        improved_payload = {
            "component": "rea.prompt_forge",
            "latency_ms": base["latency_ms"] * 0.85,
            "accuracy_pct": min(100.0, base["accuracy_pct"] + 0.2),
            "throughput_ops_sec": base["throughput_ops_sec"] * 1.15,
            "memory_kb": base["memory_kb"] * 0.90
        }
        imp_code, imp_body = http_post("/api/meta/evaluate", improved_payload)
        self.assertEqual(imp_code, 200)
        imp_res = json.loads(imp_body)
        self.assertTrue(imp_res["promoted"])
        self.assertEqual(imp_res["verdict"], "PROMOTED")
        self.assertIn("receipt", imp_res)
        self.assertTrue(imp_res["receipt"]["id"].startswith("rcpt-"))

        # 4. Verify evaluation appears in history
        h_code, h_body = http_get("/api/meta/history")
        self.assertEqual(h_code, 200)
        history = json.loads(h_body)
        self.assertGreaterEqual(len(history), 2)

    def test_28_unsloth_mirror_system(self):
        # 1. Status endpoint returns active model, endpoints, sandbox state, and 11 models
        st_code, st_body = http_get("/api/unsloth/status")
        self.assertEqual(st_code, 200)
        st = json.loads(st_body)
        self.assertIn("active_model", st)
        self.assertEqual(st.get("total_models"), 11)
        self.assertTrue(st.get("sandbox_enabled"))
        self.assertEqual(st.get("api_endpoint"), f"http://localhost:{TEST_PORT}/v1")

        # 2. Switch active model -> logs real SHA-256 receipt
        m_code, m_body = http_post("/api/unsloth/models", {"active_model": "Qwen3.8-27B-GGUF"})
        self.assertEqual(m_code, 200)
        m_res = json.loads(m_body)
        self.assertEqual(m_res["active_model"], "Qwen3.8-27B-GGUF")
        self.assertIn("receipt", m_res)
        self.assertTrue(m_res["receipt"]["id"].startswith("rcpt-"))
        self.assertTrue(m_res["receipt"]["output_hash"].startswith("sha256:"))

        # 3. Train without evidence -> BLOCKED (400)
        t_fail_code, t_fail_body = http_post("/api/unsloth/train", {
            "model": "Qwen3.8-27B-GGUF",
            "dataset": "recipes/fine_tune.json",
            "evidence": ""
        })
        self.assertEqual(t_fail_code, 400)
        self.assertEqual(json.loads(t_fail_body)["status"], "BLOCKED")

        # 4. Train with evidence -> PASS with receipt
        t_ok_code, t_ok_body = http_post("/api/unsloth/train", {
            "model": "Qwen3.8-27B-GGUF",
            "dataset": "recipes/fine_tune.json",
            "evidence": "23/23 tests passed in test_qwen_lora.py; loss curve converged below 0.12",
            "type": "QLoRA",
            "rank": 32
        })
        self.assertEqual(t_ok_code, 200)
        t_ok = json.loads(t_ok_body)
        self.assertEqual(t_ok["status"], "TRAINED")
        train_rcpt_id = t_ok["receipt"]["id"]

        # 5. Export without receipt -> BLOCKED (400)
        e_fail_code, e_fail_body = http_post("/api/unsloth/export", {
            "model": "Qwen3.8-27B-GGUF",
            "receipt_id": "nonexistent-receipt-id",
            "format": "GGUF"
        })
        self.assertEqual(e_fail_code, 400)
        self.assertEqual(json.loads(e_fail_body)["status"], "BLOCKED")

        # 6. Export with verified receipt -> EXPORTED with real SHA-256
        e_ok_code, e_ok_body = http_post("/api/unsloth/export", {
            "model": "Qwen3.8-27B-GGUF",
            "receipt_id": train_rcpt_id,
            "format": "GGUF"
        })
        self.assertEqual(e_ok_code, 200)
        e_ok = json.loads(e_ok_body)
        self.assertEqual(e_ok["status"], "EXPORTED")
        self.assertTrue(e_ok["receipt"]["output_hash"].startswith("sha256:"))

        # 7. Unapproved sandbox run -> REJECTED (403)
        sb_fail_code, sb_fail_body = http_post("/api/unsloth/sandbox/run", {
            "language": "bash",
            "code": "echo test",
            "approved": False
        })
        self.assertEqual(sb_fail_code, 403)
        self.assertEqual(json.loads(sb_fail_body)["status"], "REJECTED")

        # 8. Dangerous command rm -rf -> BLOCKED (400)
        rm_code, rm_body = http_post("/api/unsloth/sandbox/run", {
            "language": "bash",
            "code": "rm -rf /root",
            "approved": True
        })
        self.assertEqual(rm_code, 400)
        self.assertEqual(json.loads(rm_body)["status"], "BLOCKED")

        # 9. Deep Research produces citation IDs
        dr_code, dr_body = http_post("/api/unsloth/deep-research", {
            "topic": "Triton kernel optimization vs QLoRA quantization trade-offs"
        })
        self.assertEqual(dr_code, 200)
        dr_res = json.loads(dr_body)
        self.assertGreater(len(dr_res.get("citations", [])), 0)
        self.assertTrue(dr_res["citations"][0]["id"].startswith("CIT-"))

        # 10. Media without provenance -> BLOCKED (400), with provenance -> PASS
        med_fail_code, _ = http_post("/api/unsloth/media/generate", {
            "prompt": "An iridescent ouroboros",
            "provenance": ""
        })
        self.assertEqual(med_fail_code, 400)

        med_ok_code, med_ok_body = http_post("/api/unsloth/media/generate", {
            "prompt": "An iridescent ouroboros in 16384D hyper-space",
            "model": "FLUX.2-Dev",
            "provenance": "Human-Supervised"
        })
        self.assertEqual(med_ok_code, 200)
        self.assertTrue(json.loads(med_ok_body)["receipt_id"].startswith("rcpt-"))

        # 11. Connect agent -> correlation UUID logged in Synapse
        ag_code, ag_body = http_post("/api/unsloth/agents/connect", {
            "agent": "claude",
            "model": "Qwen3.8-27B-GGUF"
        })
        self.assertEqual(ag_code, 200)
        self.assertIn("correlation_uuid", json.loads(ag_body))

        # 12. Remote LAN exposed without password -> REFUSED TO START (400)
        lan_fail_code, lan_fail_body = http_post("/api/unsloth/remote/configure", {
            "bind_address": "0.0.0.0",
            "password": ""
        })
        self.assertEqual(lan_fail_code, 400)
        self.assertEqual(json.loads(lan_fail_body)["status"], "REFUSED")

        # 13. OpenAI-compatible /v1/models and /v1/chat/completions
        v1_m_code, v1_m_body = http_get("/v1/models")
        self.assertEqual(v1_m_code, 200)
        self.assertEqual(len(json.loads(v1_m_body).get("data", [])), 11)

        v1_c_code, v1_c_body = http_post("/v1/chat/completions", {
            "model": "Qwen3.8-27B-GGUF",
            "messages": [{"role": "user", "content": "Hello Fraymus"}]
        })
        self.assertEqual(v1_c_code, 200)
        v1_c = json.loads(v1_c_body)
        self.assertIn("choices", v1_c)
        self.assertEqual(v1_c["object"], "chat.completion")


if __name__ == "__main__":
    unittest.main()
