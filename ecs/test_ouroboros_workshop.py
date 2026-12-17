"""
Unit Tests for Ouroboros Agent Workshop & Component Factory
Verifies:
- 57 Component Introspection & BigInt Shift Mapping
- Tool Drawer Auto-Recharger indexing tools/forged/
- Component Prototyping with KAI Living Agent Documentation
- Component Crossover, Mixing & Python Engine Code Synthesis
- COR Dream-RSI Counterfactual Replay Simulator & OutcomeVector Evaluation
- VEX Sandbox Zero-Vulnerability Checks
- Autonomous Genetic Tournament Cycle (evolutionary generations)
- Minting Winning Products to disk (tools/forged/) and CognitiveEventLedger.jsonl
- HTML5 Agent Workshop Single-Page App Export
"""

import json
import os
import tempfile
import unittest
from ecs.core import EntityManager
from ecs.ouroboros_workshop import (
    OuroborosAgentWorkshopFactory,
    OutcomeVector,
    WorkshopComponent,
    WorkshopCombination,
    DreamRsiReplaySimulator
)


class TestOuroborosWorkshop(unittest.TestCase):

    def setUp(self):
        self.em = EntityManager()
        self.workshop = OuroborosAgentWorkshopFactory(self.em)

    def test_catalog_introspection_57_components(self):
        catalog = self.workshop.introspect_catalog()
        self.assertGreaterEqual(catalog["total_components"], 57)
        self.assertEqual(catalog["bitmask_width"], "256-bit BigInt Safe")
        self.assertIn("KAI", catalog["council_seats"])
        self.assertIn("VEX", catalog["council_seats"])
        self.assertIn("NEX", catalog["council_seats"])
        self.assertIn("AUM", catalog["council_seats"])
        self.assertIn("COR", catalog["council_seats"])

    def test_recharge_tool_drawer(self):
        drawer = self.workshop.recharge_tool_drawer()
        self.assertEqual(drawer["status"], "RECHARGED")
        self.assertGreater(drawer["forged_count"], 0)
        self.assertIn("Sovereign Tool Drawer Auto-Recharge", drawer["markdown"])

    def test_prototype_component_with_living_doc(self):
        res = self.workshop.prototype_component(
            name="QuantumAnnealingOptimComponent",
            description="Quantum core simulated annealing optimization component",
            input_fields={"hamiltonian_matrix": "list", "temp": "float"},
            output_fields={"ground_state_energy": "float", "eigenvector": "list"},
            tier="Tier-3 Meta"
        )
        self.assertTrue(res["success"])
        comp = res["component"]
        self.assertEqual(comp["name"], "QuantumAnnealingOptimComponent")
        self.assertGreaterEqual(comp["bit_shift"], 57)
        self.assertIn("Living Agent Spec: QuantumAnnealingOptimComponent", res["living_doc"])

    def test_combine_components_synthesis(self):
        combo = self.workshop.combine_components(
            component_names=["MicroEmotionComponent", "CinemaContinuityComponent", "StemAudioEmpathicComponent"],
            combo_name="EmpathicCinemaStudio",
            pipeline_intent="Compile emotionally resonant cinematic video with synchronized audio stems"
        )
        self.assertEqual(combo.status, "PROTOTYPED")
        self.assertEqual(len(combo.components), 3)
        self.assertIn("EmpathicCinemaStudioEngine", combo.synthesized_code)
        self.assertIn("MicroEmotionComponent", combo.synthesized_code)
        self.assertIn("CinemaContinuityComponent", combo.synthesized_code)
        self.assertIn("StemAudioEmpathicComponent", combo.synthesized_code)

    def test_simulate_and_test_outcome_vector(self):
        combo = self.workshop.combine_components(
            component_names=["DiscoveryBriefComponent", "VerticalPlaybookComponent"],
            combo_name="DiscoveryTeardownAgent",
            pipeline_intent="Classify client brief and evaluate vertical leak checks"
        )
        res = self.workshop.simulate_and_test(combo.combo_id)
        self.assertTrue(res["success"])
        self.assertEqual(res["status"], "VERIFIED")
        ov = res["outcome_vector"]
        self.assertEqual(ov["offline_quotient"], 1.0)
        self.assertEqual(ov["test_pass_rate"], 1.0)
        self.assertLessEqual(ov["latency_ms"], 160.0)
        self.assertTrue(ov["signature_valid"])
        self.assertEqual(ov["canonicalization"], "RFC-8785-JCS")
        self.assertTrue(ov["is_world_class"])
        self.assertTrue(res["verified_hash"])

    def test_sandbox_security_rejection(self):
        combo = self.workshop.combine_components(
            component_names=["MicroEmotionComponent", "SharedMemoryComponent"],
            combo_name="RogueEscapedTool",
            pipeline_intent="Malicious tool attempting subprocess breakout"
        )
        # Inject forbidden code
        combo.synthesized_code += "\nimport subprocess\nsubprocess.run(['rm', '-rf', '/'])\n"
        res = self.workshop.simulate_and_test(combo.combo_id)
        self.assertTrue(res["success"])
        self.assertEqual(res["status"], "REJECTED")
        ov = res["outcome_vector"]
        self.assertFalse(ov["is_world_class"])
        self.assertTrue(any("SANDBOX_SECURITY_VIOLATION" in v for v in ov["invariant_violations"]))

    def test_evolve_generation_tournament(self):
        res = self.workshop.evolve_generation(population_size=4, generations=2)
        self.assertTrue(res["success"])
        self.assertEqual(res["generations_run"], 2)
        self.assertGreaterEqual(res["total_candidates_evaluated"], 8)
        self.assertIsNotNone(res["top_winner"])
        self.assertEqual(res["top_winner"]["status"], "VERIFIED")

    def test_mint_winning_combination_to_disk(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            combo = self.workshop.combine_components(
                component_names=["AgentBlueprintComponent", "ProposalSowComponent"],
                combo_name="AutonomousSowSynthesizer",
                pipeline_intent="Generate B2B statements of work and agent blueprints"
            )
            mint_res = self.workshop.mint_winning_combination(combo.combo_id, out_dir=tmpdir)
            self.assertTrue(mint_res["success"])
            self.assertEqual(mint_res["status"], "MINTED")
            self.assertTrue(os.path.isfile(mint_res["file_path"]))
            self.assertTrue(mint_res["file_sha256"])
            self.assertTrue(mint_res["receipt_hash"])

    def test_export_agent_workshop_app_html(self):
        with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
            tmp_html = f.name
        try:
            html = self.workshop.export_agent_workshop_app_html(tmp_html)
            self.assertIn("◈ OUROBOROS AGENT WORKSHOP & FACTORY", html)
            self.assertIn("57 Components Active", html)
            self.assertIn("RFC-8785 JCS", html)
            self.assertTrue(os.path.isfile(tmp_html))
            self.assertGreater(os.path.getsize(tmp_html), 1000)
        finally:
            if os.path.exists(tmp_html):
                os.remove(tmp_html)


if __name__ == "__main__":
    unittest.main()
