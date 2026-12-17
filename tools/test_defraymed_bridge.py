#!/usr/bin/env python3
"""
test_defraymed_bridge.py — Unit tests for DE-FRAYMED Tool Maker Bridge.
Architect: Vaughn D. Scott / EYEOVERTHINK (US Reg #6098807)
"""

import json
import os
import subprocess
import sys
import unittest

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(HOME, "tools")
BRIDGE_PY = os.path.join(TOOLS, "defraymed_bridge.py")


class DefraymedBridgeTests(unittest.TestCase):

    def run_bridge(self, *args):
        cmd = [sys.executable, BRIDGE_PY] + list(args)
        proc = subprocess.run(cmd, capture_output=True, text=True, cwd=HOME)
        self.assertEqual(proc.returncode, 0, f"Bridge command failed: {proc.stderr}")
        return json.loads(proc.stdout)

    def test_catalog_returns_components_and_tiers(self):
        data = self.run_bridge("catalog")
        self.assertIn("total_components", data)
        self.assertGreaterEqual(data["total_components"], 50)
        self.assertIn("tiers", data)
        self.assertGreaterEqual(len(data["tiers"]), 10)
        self.assertIn("components", data)
        comp_names = [c["name"] for c in data["components"]]
        self.assertIn("IdentityComponent", comp_names)
        self.assertIn("MicroEmotionComponent", comp_names)
        self.assertIn("EmpatheticGroundingComponent", comp_names)
        self.assertIn("WorldClassCommerceComponent", comp_names)

    def test_recipes_returns_all_8_recipes(self):
        data = self.run_bridge("recipes")
        self.assertGreaterEqual(data["total_recipes"], 8)
        ids = [r["recipe_id"] for r in data["recipes"]]
        self.assertIn("turnkey_business_in_a_box", ids)
        self.assertIn("empathic_voice_receptionist", ids)
        self.assertIn("viral_marketing_agency", ids)
        self.assertIn("prompt_to_app_factory", ids)
        self.assertIn("spatial_3d_product_studio", ids)
        self.assertIn("ghost_sentinel_vault", ids)
        self.assertIn("epistemic_longevity_sentinel", ids)
        self.assertIn("comfy_visual_pipeline_builder", ids)

    def test_deploy_turnkey_business_box(self):
        data = self.run_bridge("deploy", "turnkey_business_in_a_box", "--name", "Vaughn Sovereign Lab", "--industry", "AI Engineering")
        self.assertTrue(data.get("success"))
        self.assertEqual(data.get("recipe_id"), "turnkey_business_in_a_box")
        self.assertEqual(data.get("business_name"), "Vaughn Sovereign Lab")
        artifacts = data.get("turnkey_artifacts", {})
        self.assertIn("website_html", artifacts)
        self.assertIn("receptionist_voice_prompt", artifacts)
        self.assertIn("brand_logo_svg", artifacts)
        self.assertIn("invoice_sample", artifacts)
        self.assertIn("Vaughn Sovereign Lab", artifacts["website_html"])

    def test_synthesize_from_prompt(self):
        data = self.run_bridge("synthesize", "I need an autonomous marketing agency for viral social media content")
        self.assertTrue(data.get("success"))
        self.assertIn("viral_marketing_agency", data.get("matched_recipe"))
        self.assertIn("entity_id", data)
        self.assertIn("top_trend_hook", data)

    def test_compose_and_execute_tool(self):
        tool_name = "test_sovereign_filter"
        data = self.run_bridge("compose", tool_name, "MicroEmotionComponent", "EmpatheticGroundingComponent")
        self.assertTrue(data.get("success"))
        self.assertIn("file_path", data)
        file_path = data["file_path"]
        self.assertTrue(os.path.exists(file_path))

        # Run forged tool
        proc = subprocess.run([sys.executable, file_path], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        tool_out = json.loads(proc.stdout)
        self.assertEqual(tool_out.get("status"), "SUCCESS")
        self.assertEqual(tool_out.get("offline_quotient"), 1.0)

    def test_export_standalone_lib(self):
        cmd = [sys.executable, BRIDGE_PY, "export", "turnkey_business_in_a_box", "python"]
        proc = subprocess.run(cmd, capture_output=True, text=True, cwd=HOME)
        self.assertEqual(proc.returncode, 0)
        self.assertIn("DE-FRAYMED Standalone Generated Library", proc.stdout)
        self.assertIn("class Sovereign", proc.stdout)

    def test_find_defraymed_root_defaults_to_in_repo(self):
        """Ensure bridge defaults to in-repo ecs/ without external checkout dependencies."""
        old_env = os.environ.pop("DEFRAYMED_ROOT", None)
        try:
            import tools.defraymed_bridge as bridge
            resolved = bridge.find_defraymed_root()
            self.assertEqual(os.path.abspath(resolved), os.path.abspath(HOME))
            self.assertTrue(os.path.exists(os.path.join(resolved, "ecs", "tool_maker.py")))
            self.assertNotIn("Users\\eyeka\\de-fraymed", resolved)
        finally:
            if old_env is not None:
                os.environ["DEFRAYMED_ROOT"] = old_env

    def test_find_defraymed_root_opt_in_env_var(self):
        """Ensure DEFRAYMED_ROOT is strictly opt-in and validates path."""
        import tools.defraymed_bridge as bridge
        old_env = os.environ.get("DEFRAYMED_ROOT")
        try:
            # Valid path
            os.environ["DEFRAYMED_ROOT"] = HOME
            self.assertEqual(os.path.abspath(bridge.find_defraymed_root()), os.path.abspath(HOME))

            # Invalid path raises FileNotFoundError
            os.environ["DEFRAYMED_ROOT"] = os.path.join(HOME, "non_existent_dir_12345")
            with self.assertRaises(FileNotFoundError):
                bridge.find_defraymed_root()
        finally:
            if old_env is not None:
                os.environ["DEFRAYMED_ROOT"] = old_env
            else:
                os.environ.pop("DEFRAYMED_ROOT", None)

    def test_load_defraymed_loads_in_repo_classes(self):
        """Verify load_defraymed cleanly imports all in-repo ECS classes."""
        import tools.defraymed_bridge as bridge
        classes = bridge.load_defraymed()
        self.assertIn("ComponentCatalog", classes)
        self.assertIn("RecipeRegistry", classes)
        self.assertIn("SovereignToolMaker", classes)
        self.assertIn("UnifiedFraymusMasterEngine", classes)
        self.assertIn("ComponentSynthesizer", classes)
        self.assertIn("NodularStudioExecutor", classes)
        self.assertIn("OuroborosQuantumBridge", classes)
        self.assertIn("ClientIntentClassifier", classes)
        # Verify classes come from in-repo ecs package
        self.assertTrue(classes["ComponentCatalog"].__module__.startswith("ecs."))


if __name__ == "__main__":
    unittest.main()
