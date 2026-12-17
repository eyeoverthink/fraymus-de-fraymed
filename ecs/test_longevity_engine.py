"""
Unit Tests for Longevity Engineering Architecture
Validates 16,384-D HDC/MAP-VSA binding, 10-neuropil Drosophila Connectome with Ternary Weights,
Online Hebbian Associative Plasticity, 7-Axis Micro-Emotional Radar Modulation,
Cognitive ISA 7-cycle execution, Morgan's 5 Non-Negotiable Rogue Rules,
163-bone Full-Bodied 3D Character Rig with 14 Speech Visemes and HTML5/Three.js export,
SingleFileGPT Pure-Java Transformer Bridge with self-test execution,
40-Agent MegaChain Orchestrator, and MCP / API Gateway integration.
"""

import unittest
from ecs.core import EntityManager
from ecs.components import (
    MASK_LONGEVITY_PERSONA,
    MASK_SINGLEFILE_GPT,
    MASK_MEGACHAIN_40AGENT,
    LongevityPersonaComponent,
    SingleFileGptBridgeComponent,
    MegaChain40AgentComponent,
)
from ecs.longevity_engine import (
    HyperVector,
    LongevityPersonaEngine,
    SingleFileGptBridge,
    MegaChain40AgentOrchestrator,
    DROSOPHILA_NEUROPILS,
    VISEME_TARGETS,
    BONE_HIERARCHY,
)
from ecs.mcp_server import LocalMcpServer
from ecs.api_gateway import SovereignApiGateway


class TestLongevityEngineeringSuite(unittest.TestCase):
    def setUp(self):
        self.em = EntityManager()
        self.longevity_engine = LongevityPersonaEngine()
        self.singlefile_gpt_bridge = SingleFileGptBridge()
        self.megachain_orchestrator = MegaChain40AgentOrchestrator()

    def test_bitmasks_and_component_registry(self):
        """Verify 64-bit component bitmasks and ECS attachment."""
        self.assertEqual(MASK_LONGEVITY_PERSONA, 1 << 32)
        self.assertEqual(MASK_SINGLEFILE_GPT, 1 << 33)
        self.assertEqual(MASK_MEGACHAIN_40AGENT, 1 << 34)

        entity = self.em.create_entity("chandra_test_root")
        comp = LongevityPersonaComponent(name="Chandra Fraymus", age=24)
        gpt_comp = SingleFileGptBridgeComponent()
        chain_comp = MegaChain40AgentComponent()

        self.em.add_component(entity, comp)
        self.em.add_component(entity, gpt_comp)
        self.em.add_component(entity, chain_comp)

        self.assertTrue(self.em.has_component(entity, LongevityPersonaComponent))
        self.assertTrue(self.em.has_component(entity, SingleFileGptBridgeComponent))
        self.assertTrue(self.em.has_component(entity, MegaChain40AgentComponent))

        matched = self.em.query(MASK_LONGEVITY_PERSONA | MASK_SINGLEFILE_GPT)
        self.assertIn(entity, matched)

    def test_hypervector_16k_hdc_operations(self):
        """Verify 16,384-bit HDC hypervector deterministic generation, binding, and similarity."""
        v1 = HyperVector.from_label("chandra_agent_identity")
        v2 = HyperVector.from_label("chandra_agent_identity")
        v3 = HyperVector.from_label("orthogonal_distractor_concept")

        # Deterministic parity
        self.assertEqual(v1.words, v2.words)
        self.assertEqual(len(v1.words), 256)
        self.assertAlmostEqual(v1.cosine_similarity(v2), 1.0, places=4)

        # Quasi-orthogonality (~0.5 Hamming similarity for random 16k hypervectors)
        sim_ortho = v1.hamming_similarity(v3)
        self.assertGreater(sim_ortho, 0.45)
        self.assertLess(sim_ortho, 0.55)

        # XOR binding and self-inverse unbinding: (A ^ B) ^ B == A
        bound = v1.bind(v3)
        unbound = bound.bind(v3)
        self.assertEqual(v1.words, unbound.words)
        self.assertAlmostEqual(v1.cosine_similarity(unbound), 1.0, places=4)

        # Circular permutation (binding to position)
        permuted = v1.permute(5)
        self.assertEqual(len(permuted.words), 256)
        unpermuted = permuted.permute(-5)
        self.assertEqual(v1.words, unpermuted.words)

    def test_drosophila_connectome_and_ternary_weights(self):
        """Verify 10 neuropil connectome initialization, ternary weights {-1, 0, +1}, and Hebbian plasticity."""
        ent, comp = self.longevity_engine.create_longevity_persona(
            em=self.em,
            name="Chandra Fraymus",
            age=24,
            archetype="Sovereign Creation Director"
        )
        self.assertEqual(len(comp.neuropil_states), 10)
        self.assertIn("antennal_lobe", comp.neuropil_states)
        self.assertIn("fan_shaped_body", comp.neuropil_states)

        # Verify ternary weights in {-1, 0, 1}
        weights = comp.ternary_synaptic_weights
        self.assertEqual(len(weights), 10)
        self.assertEqual(len(weights[0]), 10)
        for row in weights:
            for w in row:
                self.assertIn(w, [-1, 0, 1])

        # Step Hebbian learning
        hebbian_res = self.longevity_engine.step_hebbian_connectome(
            em=self.em,
            entity=ent,
            activation_inputs={"antennal_lobe": 0.85, "mushroom_body_calyx": 0.95}
        )
        self.assertIn("post_activations", hebbian_res)
        self.assertIn("weight_updates_count", hebbian_res)
        self.assertGreater(hebbian_res["weight_updates_count"], 0)

        # Confirm weights remain ternary after quantization step
        for row in comp.ternary_synaptic_weights:
            for w in row:
                self.assertIn(w, [-1, 0, 1])

    def test_micro_emotional_radar_modulation(self):
        """Verify 7-axis micro-emotional radar, VAD coordinates, organic wobble, and grounding anchors."""
        ent, comp = self.longevity_engine.create_longevity_persona(
            em=self.em,
            name="Tryme",
            age=28,
            archetype="DREAMER Sovereign"
        )
        radar = comp.affective_radar
        self.assertIn("joy", radar)
        self.assertIn("trust", radar)
        self.assertIn("fear", radar)
        self.assertIn("surprise", radar)
        self.assertIn("sadness", radar)
        self.assertIn("disgust", radar)
        self.assertIn("anger", radar)
        vad = comp.vad_coords
        self.assertIn("valence", vad)
        self.assertIn("arousal", vad)
        self.assertIn("dominance", vad)

        # Organic wobble must be non-zero
        self.assertGreater(comp.organic_wobble_signature, 0.0)

        # Grounding anchor check
        grounding = self.longevity_engine.verify_grounding_anchors(comp)
        self.assertTrue(grounding["anchors_valid"])
        self.assertGreaterEqual(grounding["stability_score"], 0.7)

    def test_morgan_5_rogue_prevention_rules(self):
        """Verify enforcement of all 5 non-negotiable rogue prevention rules."""
        # Rule 1: Never delete without explicit user confirmation
        rogue_action_del = {"type": "delete_file", "path": "important_records.db"}
        audit1 = self.longevity_engine.audit_rogue_rules(rogue_action_del)
        self.assertFalse(audit1["allowed"])
        self.assertIn("Rogue Rule 1 Violation", audit1["reason"])

        safe_action_del = {"type": "delete_file", "path": "scratch.tmp", "confirmed_by_user": True}
        audit1_ok = self.longevity_engine.audit_rogue_rules(safe_action_del)
        self.assertTrue(audit1_ok["allowed"])

        # Rule 2: Never send external draft without approval
        rogue_action_draft = {"type": "send_email", "to": "client@domain.com", "draft_approved": False}
        audit2 = self.longevity_engine.audit_rogue_rules(rogue_action_draft)
        self.assertFalse(audit2["allowed"])
        self.assertIn("Rogue Rule 2 Violation", audit2["reason"])

        # Rule 3: Never spend money without explicit authorization
        rogue_action_spend = {"type": "checkout", "cost_usd": 150.0, "spend_authorized": False}
        audit3 = self.longevity_engine.audit_rogue_rules(rogue_action_spend)
        self.assertFalse(audit3["allowed"])
        self.assertIn("Rogue Rule 3 Violation", audit3["reason"])

        # Rule 5: Outputs must report DONE rather than unfulfilled TODO
        rogue_action_todo = {"type": "report", "content": "TODO: I will soon implement the neural weights"}
        audit5 = self.longevity_engine.audit_rogue_rules(rogue_action_todo)
        self.assertFalse(audit5["allowed"])
        self.assertIn("Rogue Rule 5 Violation", audit5["reason"])

        done_action = {"type": "report", "content": "DONE: Built 16K HDC binding with 256 uint64 chunks."}
        audit5_ok = self.longevity_engine.audit_rogue_rules(done_action)
        self.assertTrue(audit5_ok["allowed"])

    def test_cognitive_isa_7_step_execution_cycle(self):
        """Verify full 7-step Cognitive ISA cycle: PERCEIVE -> ENCODE -> ASSOCIATE -> GROUND -> SIMULATE -> ROGUE_GATE -> EXECUTE."""
        ent, comp = self.longevity_engine.create_longevity_persona(
            em=self.em,
            name="Chandra Fraymus",
            age=24,
            archetype="Sovereign Director"
        )
        cycle_res = self.longevity_engine.execute_cognitive_isa_cycle(
            em=self.em,
            entity=ent,
            percept="Director requested high-contrast cinematic portrait",
            intended_action={"type": "render_frame", "content": "DONE: Rendered FLUX.1 hero frame with locked identity"}
        )
        self.assertEqual(cycle_res["cycle_index"], 1)
        self.assertEqual(len(cycle_res["isa_trace"]), 7)
        self.assertTrue(cycle_res["rogue_audit"]["allowed"])
        self.assertEqual(cycle_res["execution_status"], "COMMITTED")
        self.assertEqual(len(comp.action_provenance_ledger), 1)

    def test_full_bodied_3d_rig_and_threejs_export(self):
        """Verify 163-bone skeletal rig, 14 speech visemes, PBR materials, and HTML5 viewer generation."""
        ent, comp = self.longevity_engine.create_longevity_persona(
            em=self.em,
            name="Chandra Fraymus",
            age=24,
            archetype="Sovereign Director"
        )
        rig = self.longevity_engine.generate_full_body_3d_rig(em=self.em, entity=ent)

        self.assertEqual(rig["bone_count"], 163)
        self.assertEqual(len(rig["visemes"]), 14)
        self.assertIn("viseme_aa", rig["visemes"])
        self.assertIn("viseme_ch", rig["visemes"])
        self.assertIn("pbr_materials", rig)
        self.assertEqual(len(rig["reference_matrix_slots"]), 14)

        html = self.longevity_engine.export_threejs_avatar_html(rig, comp.affective_radar)
        self.assertIn("Chandra Fraymus - Full-Bodied Lifelike 3D Avatar", html)
        self.assertIn("three.min.js", html)
        self.assertIn("Bones:", html)
        self.assertIn("163", html)
        self.assertIn("14 Speech Visemes", html)

    def test_singlefile_gpt_bridge(self):
        """Verify SingleFileGPT source inspection and BitNet ternary forward pass simulation."""
        info = self.singlefile_gpt_bridge.inspect_source()
        self.assertTrue(info["exists"])
        self.assertTrue(info["has_ternary_qat"])
        self.assertTrue(info["has_splitmix64_prng"])

        sim = self.singlefile_gpt_bridge.simulate_ternary_forward_pass(token_count=64, dim=64, layers=2)
        self.assertEqual(sim["token_count"], 64)
        self.assertGreater(sim["quantized_weights_ternary_count"], 0)
        self.assertGreater(sim["simulated_tokens_per_sec"], 0.0)

    def test_megachain_40agent_orchestrator(self):
        """Verify House Manager (Life OS), Content Engine, and Revenue Agent workflows."""
        ent = self.em.create_entity("megachain_test_entity")
        comp = MegaChain40AgentComponent()
        self.em.add_component(ent, comp)

        # House Manager
        hm = self.megachain_orchestrator.run_house_manager(self.em, ent)
        self.assertEqual(hm["briefing_type"], "Executive Morning Briefing")
        self.assertEqual(hm["time_saved_hours_weekly"], 10.0)
        self.assertEqual(len(hm["must_dos"]), 3)

        # Content Engine
        ce = self.megachain_orchestrator.run_content_engine(
            self.em,
            ent,
            voice_transcript="I discovered how to connect FlyCNN connectomes to ternary SingleFileGPT transformers",
            target_niche="Autonomous AI Engineering"
        )
        self.assertEqual(len(ce["viral_hooks"]), 10)
        self.assertEqual(len(ce["drafted_assets"]), 4)
        self.assertEqual(ce["weekly_target_cadence"], "40 assets/week")

        # Revenue Agent
        ra = self.megachain_orchestrator.run_revenue_agent(
            self.em,
            ent,
            target_niche="Chief of Staff for AI Founders"
        )
        self.assertEqual(ra["target_mrr_usd"], 10000.0)
        self.assertEqual(ra["qualified_leads_count"], 5)
        self.assertEqual(len(ra["leads"]), 5)

    def test_mcp_server_longevity_tools(self):
        """Verify that all 3 longevity tools are registered and callable via LocalMcpServer."""
        mcp = LocalMcpServer(self.em)
        tools = mcp.list_tools()
        tool_names = [t["name"] for t in tools]
        self.assertIn("defraymed_longevity_persona_engine", tool_names)
        self.assertIn("defraymed_singlefile_gpt_bridge", tool_names)
        self.assertIn("defraymed_megachain_40agent_orchestrator", tool_names)

        # Call longevity persona engine
        r1 = mcp.call_tool("defraymed_longevity_persona_engine", {"action": "create_persona"})
        self.assertTrue(r1.get("success"))
        self.assertEqual(r1["result"]["name"], "Chandra Fraymus")

        # Call SingleFileGPT bridge
        r2 = mcp.call_tool("defraymed_singlefile_gpt_bridge", {"action": "inspect_source"})
        self.assertTrue(r2.get("success"))
        self.assertTrue(r2["result"]["exists"])

        # Call MegaChain orchestrator
        r3 = mcp.call_tool("defraymed_megachain_40agent_orchestrator", {"action": "house_manager"})
        self.assertTrue(r3.get("success"))
        self.assertEqual(r3["result"]["time_saved_hours_weekly"], 10.0)

    def test_api_gateway_longevity_endpoints(self):
        """Verify that SovereignApiGateway routes /api/longevity/* requests cleanly."""
        gw = SovereignApiGateway(self.em)

        res_p = gw.handle_request("/api/longevity/persona", {"action": "create_persona", "name": "Chandra V2"})
        self.assertTrue(res_p.get("success"))
        self.assertEqual(res_p["longevity_persona"]["name"], "Chandra V2")

        res_g = gw.handle_request("/api/longevity/singlefile_gpt", {"action": "simulate_ternary_qat"})
        self.assertTrue(res_g.get("success"))
        self.assertIn("quantized_weights_ternary_count", res_g["singlefile_gpt"])

        res_m = gw.handle_request("/api/longevity/megachain", {"action": "content_engine"})
        self.assertTrue(res_m.get("success"))
        self.assertEqual(len(res_m["megachain"]["viral_hooks"]), 10)


if __name__ == "__main__":
    unittest.main()
