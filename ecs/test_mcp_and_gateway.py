"""
Unit Tests for DE-FRAYMED MCP Server & Sovereign API Gateway Extensions
Verifies Model Context Protocol tools, JSON-RPC 2.0 stdio handling, and REST dispatch
for Unified Master Engine, Component Synthesizer, Ouroboros Quantum Bridge, and Nodular Studio.
"""

import unittest
from ecs.core import EntityManager
from ecs.mcp_server import LocalMcpServer
from ecs.api_gateway import SovereignApiGateway


class TestMcpAndGatewayExtensions(unittest.TestCase):

    def setUp(self):
        self.em = EntityManager()
        self.mcp = LocalMcpServer(self.em)
        self.gw = SovereignApiGateway(self.em)

    def test_mcp_server_lists_new_tools(self):
        tools = self.mcp.list_tools()
        names = [t["name"] for t in tools]

        self.assertIn("defraymed_unified_master_cycle", names)
        self.assertIn("defraymed_component_synthesizer", names)
        self.assertIn("defraymed_ouroboros_quantum", names)
        self.assertIn("defraymed_nodular_studio_executor", names)

    def test_mcp_server_call_unified_cycle(self):
        res = self.mcp.call_tool("defraymed_unified_master_cycle", {
            "intent_text": "Synthesize a calm cinematic drone sequence",
            "persona_name": "Ines Halden",
            "perceived_user_valence": 0.3,
            "novelty": 0.4,
            "execute_studio_dag": True,
        })
        self.assertTrue(res.get("success"))
        cycle = res.get("result", {})
        self.assertEqual(cycle.get("status"), "CONVERGED")
        self.assertIn("cycle", cycle)
        self.assertIn("event_receipt", cycle)
        self.assertIn("persona", cycle)
        self.assertIn("emotion_telemetry", cycle)
        self.assertIn("logic_distillation", cycle)
        self.assertIn("quantum_consensus", cycle)
        self.assertIn("studio_deliverable", cycle)

    def test_mcp_server_call_component_synthesizer(self):
        res = self.mcp.call_tool("defraymed_component_synthesizer", {
            "action": "run_synthesis_loop",
            "concept": "AudioToLightingRig",
            "input_fields": {"lufs": "float", "bpm": "float"},
            "output_fields": {"light_strobe_hz": "float", "warmth_kelvin": "float"},
            "mapping_rules": {"lufs": "warmth_kelvin", "bpm": "light_strobe_hz"},
        })
        self.assertTrue(res.get("success"))
        synth = res.get("result", {})
        self.assertEqual(synth.get("status"), "MINTED")
        self.assertTrue(synth.get("tool_id", "").startswith("mcp_"))
        self.assertTrue(synth.get("sha256"))

    def test_mcp_server_call_quantum_bridge(self):
        # Consensus
        res_con = self.mcp.call_tool("defraymed_ouroboros_quantum", {
            "action": "consensus",
            "candidates": [
                {"text": "Proposal A", "confidence": 0.6, "uncertainty": 0.3},
                {"text": "Proposal B", "confidence": 0.95, "uncertainty": 0.05},
            ],
            "temperature": 1.0,
        })
        self.assertTrue(res_con.get("success"))
        self.assertEqual(res_con.get("result", {}).get("selected", {}).get("text"), "Proposal B")

        # Update tensor
        res_ten = self.mcp.call_tool("defraymed_ouroboros_quantum", {
            "action": "update_tensor",
            "tensor_key": "hebbian_learning_rate",
            "tensor_value": 0.05,
        })
        self.assertTrue(res_ten.get("success"))
        self.assertTrue(res_ten.get("result", {}).get("tensor_hash"))

    def test_mcp_server_call_nodular_studio_executor(self):
        res = self.mcp.call_tool("defraymed_nodular_studio_executor", {
            "action": "run_dag",
            "nodes": {
                "prompt_a": {"node_type": "prompt", "params": {"template": "Render cinematic {input}"}},
                "flux_a": {"node_type": "flux_image", "params": {"seed": 99}},
            },
            "edges": [
                {"from": "prompt_a", "to": "flux_a", "pipe": "output->prompt"},
            ],
        })
        self.assertTrue(res.get("success"))
        dag_res = res.get("result", {})
        self.assertEqual(dag_res.get("status"), "COMPLETED")
        self.assertIn("prompt_a", dag_res.get("execution_order", []))
        self.assertIn("flux_a", dag_res.get("execution_order", []))

    def test_mcp_jsonrpc_protocol_handling(self):
        # Initialize
        init_req = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}
        init_resp = self.mcp.handle_jsonrpc(init_req)
        self.assertEqual(init_resp["id"], 1)
        self.assertEqual(init_resp["result"]["serverInfo"]["name"], "de-fraymed-sovereign-ecs")

        # tools/list
        list_req = {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
        list_resp = self.mcp.handle_jsonrpc(list_req)
        self.assertEqual(list_resp["id"], 2)
        tool_names = [t["name"] for t in list_resp["result"]["tools"]]
        self.assertIn("defraymed_unified_master_cycle", tool_names)

        # tools/call
        call_req = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "defraymed_ouroboros_quantum",
                "arguments": {
                    "action": "update_tensor",
                    "tensor_key": "test_param",
                    "tensor_value": 3.14159,
                }
            }
        }
        call_resp = self.mcp.handle_jsonrpc(call_req)
        self.assertEqual(call_resp["id"], 3)
        self.assertFalse(call_resp["result"]["isError"])
        self.assertIn("test_param", call_resp["result"]["content"][0]["text"])

    def test_api_gateway_unified_cycle_endpoint(self):
        res = self.gw.handle_request("api/unified/cycle", {
            "intent": "Coordinate offline drone footage audio sync",
            "persona": "Ines Halden",
            "valence": 0.4,
            "novelty": 0.6,
            "execute_dag": True,
        })
        self.assertTrue(res.get("success"))
        self.assertIn("unified_cycle", res)
        self.assertEqual(res["unified_cycle"]["status"], "CONVERGED")
        self.assertIn("cycle", res["unified_cycle"])
        self.assertIn("event_receipt", res["unified_cycle"])

    def test_api_gateway_synthesizer_endpoint(self):
        res = self.gw.handle_request("api/synthesizer/loop", {
            "action": "run_synthesis_loop",
            "concept": "HdcToOllamaLlm",
            "input_fields": {"hdc_vector": "list", "dimension": "int"},
            "output_fields": {"prompt": "string", "tokens": "int"},
            "mapping_rules": {"hdc_vector": "prompt"},
        })
        self.assertTrue(res.get("success"))
        self.assertIn("synthesizer_result", res)
        self.assertEqual(res["synthesizer_result"]["status"], "MINTED")
        self.assertTrue(res["synthesizer_result"]["sha256"])

    def test_api_gateway_quantum_consensus_endpoint(self):
        res = self.gw.handle_request("api/quantum/consensus", {
            "action": "consensus",
            "candidates": [
                {"text": "Path 1", "confidence": 0.4, "uncertainty": 0.6},
                {"text": "Path 2", "confidence": 0.88, "uncertainty": 0.12},
            ],
            "temperature": 0.8,
        })
        self.assertTrue(res.get("success"))
        self.assertIn("quantum_result", res)
        self.assertEqual(res["quantum_result"]["selected"]["text"], "Path 2")

    def test_api_gateway_studio_execute_dag_endpoint(self):
        res = self.gw.handle_request("api/studio/execute_dag", {
            "action": "run_dag",
            "nodes": {
                "p1": {"node_type": "prompt", "params": {"template": "Hello {input}"}},
                "c1": {"node_type": "camera_spline", "params": {"fov": 50}},
            },
            "edges": [
                {"from": "p1", "to": "c1", "pipe": "output->trigger"},
            ],
        })
        self.assertTrue(res.get("success"))
        self.assertIn("studio_dag", res)
        self.assertEqual(res["studio_dag"]["status"], "COMPLETED")

    def test_mcp_server_call_tool_drawer(self):
        res = self.mcp.call_tool("defraymed_tool_drawer", {
            "action": "inspect_drawer",
            "format": "compact_markdown"
        })
        self.assertTrue(res.get("success"))
        self.assertGreater(res.get("count", 0), 20)
        self.assertIn("Sovereign Tool Drawer", res.get("markdown", ""))

    def test_mcp_server_recharge_context(self):
        res = self.mcp.call_tool("defraymed_tool_drawer", {
            "action": "recharge_context"
        })
        self.assertTrue(res.get("success"))
        self.assertEqual(res.get("action"), "recharge_context")
        self.assertGreater(res.get("total_count", 0), 20)
        self.assertGreater(res.get("forged_tools_count", 0), 0)
        self.assertIn("Sovereign Tool Drawer Auto-Recharge", res.get("markdown", ""))
        self.assertIn("No tool amnesia detected", res.get("markdown", ""))

    def test_mcp_server_ouroboros_workshop(self):
        # 1. Status
        res_status = self.mcp.call_tool("defraymed_ouroboros_workshop", {"action": "status"})
        self.assertTrue(res_status.get("success"))
        self.assertGreaterEqual(res_status["result"]["total_components"], 57)

        # 2. Combine & Simulate
        res_combine = self.mcp.call_tool("defraymed_ouroboros_workshop", {
            "action": "combine",
            "component_names": ["MicroEmotionComponent", "StemAudioEmpathicComponent"],
            "combo_name": "EmpathicAudioAgent",
            "pipeline_intent": "Real-time affective prosody synthesis"
        })
        self.assertTrue(res_combine.get("success"))
        combo = res_combine["result"]
        self.assertEqual(combo["status"], "PROTOTYPED")

        res_sim = self.mcp.call_tool("defraymed_ouroboros_workshop", {
            "action": "simulate",
            "combo_id": combo["combo_id"]
        })
        self.assertTrue(res_sim.get("success"))
        self.assertEqual(res_sim["result"]["status"], "VERIFIED")

        # 3. Evolve Cycle
        res_evolve = self.mcp.call_tool("defraymed_ouroboros_workshop", {
            "action": "evolve_cycle",
            "population_size": 3,
            "generations": 1
        })
        self.assertTrue(res_evolve.get("success"))
        self.assertIsNotNone(res_evolve["result"]["top_winner"])

    def test_mcp_server_component_registry(self):
        # 1. Discover
        res_disc = self.mcp.call_tool("defraymed_component_registry", {"action": "discover"})
        self.assertTrue(res_disc.get("success"))
        self.assertIn("registry_total", res_disc["result"])

        # 2. Validate Manifest
        manifest = {
            "schema_version": "1.0.0",
            "entity_type": "component",
            "component_id": "test.mcp.component",
            "name": "TestMcpComponent",
            "version": "1.0.0",
            "creator": "Vaughn D. Scott",
            "owner": "EyeOverThink Productions LLC",
            "architecture": "Entity Component System",
            "created_at": "2026-12-10T12:00:00Z",
            "status": "IMPLEMENTED",
            "entrypoint": "test_mcp.py",
            "interfaces": {
                "input": {"type": "object", "properties": {"payload": {"type": "string"}}},
                "output": {"type": "object", "properties": {"result": {"type": "string"}}},
            },
            "dependencies": [],
            "permissions": ["fs:read"],
            "composition": {
                "compatible_components": [],
                "parent_components": [],
            },
            "verification": {
                "certified": True,
                "tests_passed": 3,
                "tests_failed": 0,
                "evidence": {"receipt_id": "fx_mcp_rcpt_001", "spec": "SVA-ER/1"},
            },
            "evolution": {
                "generation": 1,
                "previous_version": None,
                "improvements": ["Initial MCP component"],
            },
            "repository": "eyeoverthink/de-fraymed",
        }
        res_val = self.mcp.call_tool("defraymed_component_registry", {"action": "validate_manifest", "manifest": manifest})
        self.assertTrue(res_val.get("success"))
        self.assertTrue(res_val["result"]["valid"])

        # 3. Register
        res_reg = self.mcp.call_tool("defraymed_component_registry", {"action": "register", "manifest": manifest})
        self.assertTrue(res_reg.get("success"))
        self.assertEqual(res_reg["result"]["status"], "REGISTERED")

        # 4. Resolve Dependencies
        res_deps = self.mcp.call_tool("defraymed_component_registry", {"action": "resolve_dependencies", "component_id": "test.mcp.component"})
        self.assertTrue(res_deps.get("success"))
        self.assertEqual(res_deps["result"]["status"], "RESOLVED")

        # 5. Audit
        res_audit = self.mcp.call_tool("defraymed_component_registry", {"action": "audit"})
        self.assertTrue(res_audit.get("success"))
        self.assertTrue(res_audit["result"]["audit_passed"])

    def test_mcp_server_universal_simulator(self):
        # 1. Catalog
        res_cat = self.mcp.call_tool("defraymed_universal_simulator", {"action": "catalog"})
        self.assertTrue(res_cat.get("success"))
        self.assertEqual(res_cat["result"]["total_components"], 100)
        self.assertEqual(res_cat["result"]["total_domains"], 10)

        # 2. Inspect Firm
        res_firm = self.mcp.call_tool("defraymed_universal_simulator", {"action": "inspect_firm", "company_id": "FIRMX-01"})
        self.assertTrue(res_firm.get("success"))
        self.assertEqual(res_firm["result"]["companyId"], "FIRMX-01")

        # 3. Trait Reducer
        res_tr = self.mcp.call_tool("defraymed_universal_simulator", {
            "action": "trait_reducer",
            "target_traits": ["mobile", "safety", "privacy", "truth"]
        })
        self.assertTrue(res_tr.get("success"))
        self.assertLessEqual(len(res_tr["result"]["chosenComponents"]), 4)

        # 4. Assemble Entity
        res_ent = self.mcp.call_tool("defraymed_universal_simulator", {
            "action": "assemble_entity",
            "entity_id": "mcp_ent_01",
            "component_ids": ["C001", "C009"]
        })
        self.assertTrue(res_ent.get("success"))
        self.assertEqual(res_ent["result"]["name"], "mcp_ent_01")
        self.assertEqual(res_ent["result"]["componentCount"], 2)
        self.assertIn("hash", res_ent["result"])

        # 5. Run Shields / Simulation
        res_sh = self.mcp.call_tool("defraymed_universal_simulator", {
            "action": "run_shields",
            "input_data": {"text": "Send email to user@test.com with token\u200B123 and 123-45-6789"}
        })
        self.assertTrue(res_sh.get("success"))
        self.assertTrue(res_sh["result"]["piiCleaned"])
        self.assertTrue(res_sh["result"]["stegoCleaned"])
        self.assertIsNotNone(res_sh["result"]["receipt"])

    def test_mcp_server_persona_forge_008d(self):
        # 1. Tools list contains defraymed_persona_forge
        tools = self.mcp.list_tools()
        names = [t["name"] for t in tools]
        self.assertIn("defraymed_persona_forge", names)

        # 2. Get Persona COR
        res_cor = self.mcp.call_tool("defraymed_persona_forge", {"action": "get_persona", "agency": "COR"})
        self.assertTrue(res_cor.get("success"))
        self.assertEqual(res_cor["result"]["name"], "COR Coordinator")

        # 3. Generate Modelfile KAI
        res_kai_mf = self.mcp.call_tool("defraymed_persona_forge", {"action": "generate_modelfile", "agency": "KAI"})
        self.assertTrue(res_kai_mf.get("success"))
        self.assertIn("FROM mistral", res_kai_mf["result"]["modelfile"])
        self.assertIn("PARAMETER temperature 0.3", res_kai_mf["result"]["modelfile"])

        # 4. Attach all 5 and check 008-D Ready
        for a in ["COR", "NEX", "KAI", "VEX", "AUM"]:
            att = self.mcp.call_tool("defraymed_persona_forge", {"action": "attach_to_session", "agency": a})
            self.assertTrue(att.get("success"))

        # 5. Integration Summary
        res_sum = self.mcp.call_tool("defraymed_persona_forge", {"action": "integration_summary"})
        self.assertTrue(res_sum.get("success"))
        self.assertEqual(res_sum["result"]["status"], "008-D READY")
        self.assertTrue(res_sum["result"]["all_attached"])
        self.assertIn("008-D Ready", res_sum["result"]["banner_text"])

        # 6. Ollama commands
        res_cmds = self.mcp.call_tool("defraymed_persona_forge", {"action": "ollama_commands", "agency": "COR"})
        self.assertTrue(res_cmds.get("success"))
        self.assertEqual(res_cmds["result"]["create"], "ollama create fraymus-cor -f ./modelfiles/fraymus-cor.Modelfile")

    def test_mcp_server_model_dispatch(self):
        # 1. Tools list contains defraymed_model_dispatch
        tools = self.mcp.list_tools()
        names = [t["name"] for t in tools]
        self.assertIn("defraymed_model_dispatch", names)

        # 2. Status
        res_stat = self.mcp.call_tool("defraymed_model_dispatch", {"action": "status"})
        self.assertTrue(res_stat.get("success"))
        self.assertTrue(res_stat["result"]["outcome_vector_enforced"])
        self.assertIn("reflex_models", res_stat["result"])

        # 3. Classify Only
        res_class = self.mcp.call_tool("defraymed_model_dispatch", {
            "action": "classify_only",
            "prompt": "status ping",
            "intent": "heartbeat"
        })
        self.assertTrue(res_class.get("success"))
        self.assertEqual(res_class["result"]["tier"].lower(), "reflex")

        # 4. Create Envelope
        res_env = self.mcp.call_tool("defraymed_model_dispatch", {
            "action": "create_envelope",
            "prompt": "Evaluate counterfactual Dream-RSI rollout with 16-stage distillation",
            "intent": "dream_rsi"
        })
        self.assertTrue(res_env.get("success"))
        self.assertEqual(res_env["result"]["tier"].lower(), "deliberate")
        self.assertTrue(res_env["result"]["receipt_hash"])

        # 5. Dispatch Reflex
        res_disp = self.mcp.call_tool("defraymed_model_dispatch", {
            "action": "dispatch",
            "prompt": "ping check",
            "intent": "ping"
        })
        self.assertTrue(res_disp.get("success"))
        self.assertTrue(res_disp["result"]["outcome_vector_valid"])
        self.assertLessEqual(res_disp["result"]["latency_ms"], 160.0)

    def test_api_gateway_model_dispatch(self):
        # 1. Classify endpoint
        res_c = self.gw.handle_request("api/model/classify", {
            "prompt": "Generate full multi-agent council deliberation and architecture",
            "intent": "council_deliberation"
        })
        self.assertTrue(res_c.get("success"))
        self.assertEqual(res_c["tier"].lower(), "deliberate")

        # 2. Status endpoint
        res_s = self.gw.handle_request("api/model/status", {})
        self.assertTrue(res_s.get("success"))
        self.assertTrue(res_s["outcome_vector_enforced"])

        # 3. Dispatch endpoint
        res_d = self.gw.handle_request("api/dispatch", {
            "prompt": "quick syntax check",
            "intent": "syntax_check",
            "priority": "HIGH"
        })
        self.assertTrue(res_d.get("success"))
        self.assertEqual(res_d["dispatch_result"]["tier"].lower(), "reflex")
        self.assertTrue(res_d["dispatch_result"]["outcome_vector_valid"])


if __name__ == "__main__":
    unittest.main()
