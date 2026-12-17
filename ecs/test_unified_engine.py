"""
Comprehensive Unit Tests for Unified FRAYMUS Master Engine & 5 Pillars
Part of DE-FRAYMED: Sovereign Entity-Component System for Agentic Systems.
"""

import unittest
from ecs.transmuter_emotion import TransmuterEmotionEngine, BodyVector, CoreFeeling
from ecs.fraymus_logic_chain import FraymusLogicChain
from ecs.persona_forge_hermes import PersonaForge
from ecs.dynamic_learning_quantum import DynamicLearningNotebook, OuroborosQuantumBridge
from ecs.nodular_studio_executor import NodularStudioExecutor
from ecs.unified_engine import UnifiedFraymusMasterEngine


class TestTransmuterEmotionEngine(unittest.TestCase):
    def setUp(self):
        self.engine = TransmuterEmotionEngine()

    def test_body_vector_setpoints_and_decay(self):
        bv = BodyVector()
        self.assertAlmostEqual(bv.values["energy"], 0.70)
        self.assertAlmostEqual(bv.values["integrity"], 0.90)
        self.assertEqual(bv.distance_from_setpoint(), 0.0)

        # Perturb energy and integrity
        bv.update({"energy": -0.4, "integrity": -0.3})
        self.assertLess(bv.values["energy"], 0.70)
        self.assertGreater(bv.distance_from_setpoint(), 0.0)

        # Decay returns towards setpoint
        old_dist = bv.distance_from_setpoint()
        bv.decay_towards_setpoint(0.2)
        new_dist = bv.distance_from_setpoint()
        self.assertLess(new_dist, old_dist)

    def test_core_feeling_prediction_error(self):
        cf = CoreFeeling()
        err = cf.process_reward_signal(actual_reward=1.0)
        self.assertGreater(err, 0.0)
        self.assertGreater(cf.dopamine_level, 0.5)

    def test_48_micro_affects_radar(self):
        state = self.engine.tick(
            deltas={"novelty": 0.5, "energy": 0.2},
            context={"goal_relevance": 0.9, "caused_by_self": 0.8, "control": 0.7, "novelty": 0.8},
            perceived_user_valence=0.5,
        )
        top_affects = state["layer3_appraisal"]["top_affects"]
        self.assertTrue(len(top_affects) > 0)
        affect_names = [a[0] for a in top_affects]
        # High novelty and positive context should excite or spark interest/surprise/joy
        self.assertTrue(any(a in affect_names for a in ["interest", "awe", "surprise_positive", "joy", "triumph"]))

    def test_behavior_dials_and_somatic_markers(self):
        state = self.engine.tick(
            context={"label": "test_marker", "novelty": 0.7},
            perceived_user_valence=0.4,
        )
        dials = state["layer4_dials"]
        self.assertIn("verbosity", dials)
        self.assertIn("warmth", dials)
        self.assertIn("risk_tolerance", dials)
        self.assertGreaterEqual(self.engine.layer5_somatic.count(), 1)


class TestFraymusLogicChain(unittest.TestCase):
    def setUp(self):
        self.chain = FraymusLogicChain()

    def test_16_stage_distillation(self):
        res = self.chain.distill("Design a sovereign zero-stub offline media agency")
        self.assertEqual(res["status"], "COMPLETED")
        self.assertEqual(res["total_stages"], 16)
        self.assertGreater(res["verified_propositions_count"], 0)
        self.assertTrue(len(res["implementation_steps"]) > 0)
        self.assertTrue(len(res["test_specifications"]) > 0)
        self.assertTrue(len(res["receipt"]) == 64)

    def test_candidate_skill_export(self):
        self.chain.distill("Implement deterministic biometric facial rig")
        skill = self.chain.export_candidate_skill("sovereign_face_rig", "rigging")
        self.assertEqual(skill["name"], "sovereign_face_rig")
        self.assertTrue(skill["skill_id"].startswith("candidate-"))
        self.assertEqual(skill["provenance_chain_stages"], 16)


class TestPersonaForge(unittest.TestCase):
    def setUp(self):
        self.forge = PersonaForge()

    def test_canonical_archetypes_and_selection(self):
        active = self.forge.get_active_persona()
        self.assertEqual(active["archetype"], "Architect")

        ok = self.forge.set_active_persona("Jarek Vance")
        self.assertTrue(ok)
        self.assertEqual(self.forge.get_active_persona()["archetype"], "Catalyst")

    def test_voice_modulation(self):
        self.forge.set_active_persona("Mara Thorne")
        base_text = "The ledger requires verification. Every deliverable must be hashed. Stubs are rejected."
        
        # Test low verbosity
        terse = self.forge.modulate_voice(base_text, {"verbosity": 0.2, "warmth": 0.3, "risk_tolerance": 0.1})
        self.assertTrue(len(terse.split(".")) <= 3)

        # Test high warmth and risk
        resonant = self.forge.modulate_voice("Deploying pipeline.", {"verbosity": 0.8, "warmth": 0.9, "risk_tolerance": 0.8})
        self.assertIn("Resonant grounding", resonant)
        self.assertIn("Mara Thorne", resonant)

    def test_verbal_kit_protocols(self):
        kickoff = self.forge.get_protocol("kickoff")
        self.assertIn("App 1 Studio", kickoff["script"])
        self.assertIn("App 2 Agency", kickoff["script"])

        human_gate = self.forge.get_protocol("human_gate")
        self.assertIn("green tests plus a SHA-256 receipt", human_gate["script"])


class TestDynamicLearningQuantum(unittest.TestCase):
    def setUp(self):
        self.nb = DynamicLearningNotebook()
        self.qb = OuroborosQuantumBridge()

    def test_lexicon_and_rules(self):
        entry = self.nb.apply_teach_word("ouroboros", "🐍", "Infinite self-observing cognitive loop")
        self.assertEqual(entry["emoji"], "🐍")
        self.assertEqual(self.nb.lexicon.lookup("ouroboros")["meaning"], "Infinite self-observing cognitive loop")

        rule = self.nb.apply_teach_rule("if offline", "enforce local model execution", confidence=0.85)
        self.assertIn("rule_id", rule)

    def test_corrections_and_skill_approval(self):
        self.nb.apply_teach_rule("camera move", "use slow pan", confidence=0.7)
        self.nb.apply_correction("camera move", "use crash zoom with motion blur")
        self.assertTrue(self.nb.approve_skill("cinema_director_v1"))
        self.assertTrue(self.nb.is_skill_approved("cinema_director_v1"))

    def test_quantum_annealing_consensus(self):
        candidates = [
            {"text": "A", "confidence": 0.4, "uncertainty": 0.8},
            {"text": "B", "confidence": 0.95, "uncertainty": 0.1},
            {"text": "C", "confidence": 0.6, "uncertainty": 0.5},
        ]
        result = self.qb.quantum_annealing_consensus(candidates)
        self.assertEqual(result["selected"]["text"], "B")
        self.assertGreater(result["coherence"], 0.7)


class TestNodularStudioExecutor(unittest.TestCase):
    def setUp(self):
        self.executor = NodularStudioExecutor()

    def test_dag_topological_execution(self):
        self.executor.add_node("prompt_node", "prompt", {"template": "Render a sovereign portrait of {input}"})
        self.executor.add_node("flux_node", "flux_image", {"seed": 99})
        self.executor.add_edge("prompt_node", "flux_node", "output->prompt")
        self.executor.add_node("remover_node", "birefnet_remover")
        self.executor.add_edge("flux_node", "remover_node", "output->image")
        self.executor.add_node("upscaler_node", "sharp_upscaler", {"scale": 4})
        self.executor.add_edge("remover_node", "upscaler_node", "output->image")

        res = self.executor.run()
        self.assertEqual(res["status"], "COMPLETED")
        self.assertEqual(res["total_nodes"], 4)
        self.assertEqual(res["execution_order"], ["prompt_node", "flux_node", "remover_node", "upscaler_node"])
        
        upscaler_out = res["results"]["upscaler_node"]
        self.assertEqual(upscaler_out["resolution"], "4096x4096")
        self.assertEqual(upscaler_out["scale_factor"], "4x")

    def test_cinema_and_podcast_nodes(self):
        dag = NodularStudioExecutor()
        dag.add_node("cinema", "director_cinema", {"camera": "spline_reveal", "frames": 72})
        dag.add_node("podcast", "audio_podcast", {"hosts": ["Ines", "Fraymus"]})
        res = dag.run()
        self.assertEqual(res["results"]["cinema"]["camera_preset"], "spline_reveal")
        self.assertEqual(res["results"]["podcast"]["ducking_level"], "-18dB")

    def test_deploy_curl_generation(self):
        curl = self.executor.generate_deploy_curl("workflow_avatar_4k")
        self.assertIn("curl -X POST", curl)
        self.assertIn("/api/workflows/workflow_avatar_4k/run", curl)


class TestUnifiedFraymusMasterEngine(unittest.TestCase):
    def setUp(self):
        self.master = UnifiedFraymusMasterEngine()

    def test_end_to_end_synthesis_cycle(self):
        res = self.master.process_intent(
            intent_text="Create a high-impact cinematic trailer for FRAYMUS OS",
            affect_context={
                "novelty": 0.8,
                "energy": 0.4,
                "goal_relevance": 0.9,
                "perceived_user_valence": 0.6,
            },
            persona_name="Jarek Vance",
            execute_studio_dag=True,
        )
        self.assertEqual(res["status"], "CONVERGED")
        self.assertEqual(res["cycle"], 1)
        self.assertTrue(len(res["event_receipt"]) == 64)
        self.assertEqual(res["persona"]["archetype"], "Catalyst")
        self.assertIn("valence", res["emotion_telemetry"])
        self.assertIn("top_affects", res["emotion_telemetry"])
        self.assertGreater(res["logic_distillation"]["verified_count"], 0)
        self.assertIsNotNone(res["studio_deliverable"])
        self.assertIn("upscaler_1", res["studio_deliverable"])

    def test_telemetry_aggregation(self):
        self.master.process_intent("Analyze cryptographic receipts")
        telemetry = self.master.get_full_telemetry()
        self.assertEqual(telemetry["total_cycles"], 1)
        self.assertIn("emotion", telemetry)
        self.assertIn("learning", telemetry)
        self.assertEqual(telemetry["quantum_port"], 8766)


if __name__ == "__main__":
    unittest.main()
