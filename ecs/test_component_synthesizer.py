"""
Unit tests for ComponentSynthesizer (Identify, Atomize, Compose, Forge, Mint)
Part of DE-FRAYMED: Sovereign Entity-Component System for Agentic Systems.
"""

import unittest
from ecs.component_synthesizer import ComponentSynthesizer, ComponentSchema


class TestComponentSynthesizer(unittest.TestCase):
    def setUp(self):
        self.synthesizer = ComponentSynthesizer()

    def test_component_schema_json_schema(self):
        schema = ComponentSchema("ObsidianAffect", {"valence": "float", "arousal": "float"})
        js = schema.to_json_schema()
        self.assertEqual(js["title"], "ObsidianAffect")
        self.assertEqual(js["properties"]["valence"]["type"], "number")
        self.assertIn("arousal", js["required"])

    def test_stage1_identify_defrayme(self):
        res = self.synthesizer.identify(
            "RadarToCameraRig",
            {"valence": "float", "arousal": "float"},
            {"spline_speed": "float", "crane_height": "float"},
        )
        self.assertTrue(res["is_pure_functional"])
        self.assertIn("input_schema", res)
        self.assertIn("output_schema", res)

    def test_stage2_create_atomize(self):
        atom = self.synthesizer.atomize("ParallaxSplineRig", {"spline_speed": "float", "crane_height": "float"})
        self.assertEqual(atom["component_name"], "ParallaxSplineRig")
        self.assertEqual(len(atom["dependencies"]), 0)  # Zero dependencies
        self.assertIn("class TestParallaxSplineRig", atom["unit_test_code"])

    def test_stage3_mix_match_compose(self):
        src = self.synthesizer.atomize("ObsidianRadar", {"valence": "float", "arousal": "float"})
        tgt = self.synthesizer.atomize("CameraSpline", {"spline_speed": "float", "crane_height": "float"})
        composed = self.synthesizer.compose(
            "RadarDrivenCamera",
            src,
            tgt,
            {"valence": "spline_speed", "arousal": "crane_height"},
        )
        self.assertEqual(composed["source"], "ObsidianRadar")
        self.assertEqual(composed["target"], "CameraSpline")

    def test_stage4_synthesize_forge(self):
        composite_spec = {
            "composite_name": "AffectCameraBridge",
            "source": "ObsidianRadar",
            "target": "CameraSpline",
            "pipes": {"valence": "spline_speed", "arousal": "crane_height"},
        }
        forged = self.synthesizer.forge(composite_spec)
        self.assertEqual(forged["name"], "affectcamerabridge")
        self.assertIn("inputSchema", forged)
        self.assertIn("outputSchema", forged)
        self.assertGreater(forged["verified_invariants"], 0)

    def test_stage5_implement_mint(self):
        tool_def = {
            "name": "minted_test_tool",
            "description": "A minted sovereign tool",
            "inputSchema": {"type": "object", "properties": {"val": {"type": "number"}}, "required": ["val"]},
            "outputSchema": {"type": "object", "properties": {"res": {"type": "number"}}},
        }
        minted = self.synthesizer.mint(tool_def)
        self.assertTrue(minted["tool_id"].startswith("mcp_minted_test_tool_"))
        self.assertEqual(len(minted["sha256"]), 64)
        self.assertEqual(len(self.synthesizer.ledger_events), 1)

    def test_full_end_to_end_synthesis_loop(self):
        result = self.synthesizer.run_synthesis_loop(
            concept="ObsidianToParallax",
            input_fields={"valence": "float", "arousal": "float"},
            output_fields={"camera_speed": "float", "crane_elevation": "float"},
            mapping_rules={"valence": "camera_speed", "arousal": "crane_elevation"},
        )
        self.assertEqual(result["status"], "MINTED")
        self.assertTrue(result["tool_id"].startswith("mcp_obsidiantoparallax_bridge_"))
        self.assertEqual(len(result["sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
