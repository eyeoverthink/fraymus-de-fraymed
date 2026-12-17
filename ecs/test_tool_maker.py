"""
Unit tests for DE-FRAYMED Sovereign Tool Maker, Component Catalog, and Business Solution Recipes.
Tests:
1. Component Catalog Introspection (51 components across 10 tiers)
2. Solution Recipe Registry (8 turnkey hackathon & business recipes)
3. Solution Deployer (Live entity creation, WebContainers, audio prompts, SVG logos, invoices)
4. Sovereign Tool Maker (Natural language prompt synthesis & custom tool composition)
5. Standalone Dependency-Free Library Export (Pure Python 3 & standalone HTML)
6. MCP & REST API Gateway Endpoints Integration
"""

import unittest
import json
from ecs.core import EntityManager
from ecs.component_catalog import ComponentCatalog, ComponentMetadata
from ecs.solution_recipes import RecipeRegistry, SolutionDeployer, SolutionRecipe
from ecs.tool_maker import SovereignToolMaker, CustomToolDefinition
from ecs.mcp_server import LocalMcpServer
from ecs.api_gateway import SovereignApiGateway


class TestComponentCatalog(unittest.TestCase):
    """Validates the 51-component architectural matrix."""

    def setUp(self):
        self.catalog = ComponentCatalog()

    def test_catalog_size_and_tiers(self):
        self.assertGreaterEqual(self.catalog.total_components, 50)
        self.assertGreaterEqual(len(self.catalog.TIERS), 10)

    def test_lookup_by_name_and_bitmask(self):
        meta_id = self.catalog.get_by_name("IdentityComponent")
        self.assertIsNotNone(meta_id)
        self.assertEqual(meta_id.name, "IdentityComponent")
        self.assertEqual(meta_id.tier, "1_COGNITIVE_SUBSTRATE")

        meta_bm = self.catalog.get_by_bitmask(meta_id.bitmask)
        self.assertIsNotNone(meta_bm)
        self.assertEqual(meta_bm.name, "IdentityComponent")

    def test_tier_filtering(self):
        tier10 = self.catalog.list_by_tier("10_STUDIO_HYPERDRIVE")
        self.assertGreaterEqual(len(tier10), 6)
        names = [m.name for m in tier10]
        self.assertIn("CinemaContinuityDirectorComponent", names)
        self.assertIn("VectorTypographyCanvasComponent", names)
        self.assertIn("StemAudioEmpathicStudioComponent", names)

    def test_catalog_to_dict_json_serializable(self):
        d = self.catalog.to_dict()
        self.assertIn("total_components", d)
        self.assertIn("components", d)
        # Verify JSON serialization works without error
        serialized = json.dumps(d)
        self.assertIn("IdentityComponent", serialized)


class TestRecipeRegistryAndDeployer(unittest.TestCase):
    """Validates the 8 pre-engineered turnkey business recipes."""

    def setUp(self):
        self.em = EntityManager()
        self.registry = RecipeRegistry()
        self.deployer = SolutionDeployer(self.em, self.registry)

    def test_recipe_registry_all_registered(self):
        recipes = self.registry.list_recipes()
        self.assertGreaterEqual(len(recipes), 8)
        ids = [r.recipe_id for r in recipes]
        self.assertIn("turnkey_business_in_a_box", ids)
        self.assertIn("empathic_voice_receptionist", ids)
        self.assertIn("viral_marketing_agency", ids)
        self.assertIn("prompt_to_app_factory", ids)
        self.assertIn("spatial_3d_product_studio", ids)
        self.assertIn("ghost_sentinel_vault", ids)
        self.assertIn("epistemic_longevity_sentinel", ids)
        self.assertIn("comfy_visual_pipeline_builder", ids)

    def test_deploy_turnkey_business_in_a_box(self):
        res = self.deployer.deploy("turnkey_business_in_a_box", {
            "business_name": "Apex Dental Clinic",
            "industry": "Healthcare",
            "services": ["Teeth Whitening", "Orthodontics", "Checkup"]
        })
        self.assertTrue(res["success"])
        self.assertEqual(res["business_name"], "Apex Dental Clinic")
        self.assertIn("turnkey_artifacts", res)
        self.assertIn("<html", res["turnkey_artifacts"]["website_html"])
        self.assertIn("Apex Dental Clinic", res["turnkey_artifacts"]["receptionist_voice_prompt"])
        self.assertIn("<svg", res["turnkey_artifacts"]["brand_logo_svg"])
        self.assertEqual(res["turnkey_artifacts"]["invoice_sample"]["amount_usd"], 450.0)
        self.assertEqual(res["cloud_cost_saved_per_month_usd"], 380.0)
        self.assertEqual(res["offline_quotient"], 1.00)

    def test_deploy_empathic_voice_receptionist(self):
        res = self.deployer.deploy("empathic_voice_receptionist", {
            "business_name": "Calm Horizon Counseling"
        })
        self.assertTrue(res["success"])
        self.assertLessEqual(res["time_to_first_audio_ms"], 85.0)
        self.assertIn("safe, expert hands", res["grounding_phrase"])

    def test_deploy_viral_marketing_agency(self):
        res = self.deployer.deploy("viral_marketing_agency", {
            "business_name": "HyperViral Media"
        })
        self.assertTrue(res["success"])
        self.assertIn("HyperViral Media", res["top_trend_hook"])
        self.assertGreaterEqual(res["video_shots_count"], 1)

    def test_deploy_prompt_to_app_factory(self):
        res = self.deployer.deploy("prompt_to_app_factory", {
            "business_name": "Nomad Notes"
        })
        self.assertTrue(res["success"])
        self.assertEqual(res["metamorphic_invariants_pass_rate"], 100.0)
        self.assertEqual(res["webcontainer_status"], "COMPILED_LIVE")

    def test_deploy_spatial_3d_product_studio(self):
        res = self.deployer.deploy("spatial_3d_product_studio", {
            "business_name": "AeroForm 3D"
        })
        self.assertTrue(res["success"])
        self.assertEqual(res["gaussian_splat_points"], 250000)
        self.assertTrue(res["watertight_3d_print_ready"])

    def test_deploy_ghost_sentinel_vault(self):
        res = self.deployer.deploy("ghost_sentinel_vault", {
            "business_name": "ShadowKey Vault"
        })
        self.assertTrue(res["success"])
        self.assertEqual(res["steganography_carrier"], "🧩")
        self.assertAlmostEqual(res["zero_wire_carrier_freq_hz"], 448.489872, places=4)

    def test_deploy_epistemic_longevity_sentinel(self):
        res = self.deployer.deploy("epistemic_longevity_sentinel", {
            "business_name": "Sovereign Mind"
        })
        self.assertTrue(res["success"])
        self.assertTrue(res["hdc_16k_vector_active"])
        self.assertTrue(res["morgan_rogue_gate_passed"])

    def test_deploy_comfy_visual_pipeline_builder(self):
        res = self.deployer.deploy("comfy_visual_pipeline_builder", {
            "business_name": "MultiModal Flow"
        })
        self.assertTrue(res["success"])
        self.assertTrue(res["is_valid_dag"])
        self.assertEqual(res["topological_execution_order"], ["n1", "n2", "n3", "n4"])


class TestSovereignToolMaker(unittest.TestCase):
    """Validates the meta-tooling engine: synthesizing, composing, and exporting."""

    def setUp(self):
        self.em = EntityManager()
        self.tool_maker = SovereignToolMaker(self.em)

    def test_synthesize_from_business_prompt(self):
        # 1. Medical/Receptionist prompt -> turnkey business
        res1 = self.tool_maker.synthesize_from_business_prompt(
            "I need an instant enterprise for Dr. Emily Dental Care with phone receptionist and booking"
        )
        self.assertTrue(res1["success"])
        self.assertEqual(res1["matched_recipe"], "turnkey_business_in_a_box")
        self.assertEqual(res1["business_name"], "Dr. Emily Dental Care")

        # 2. Marketing prompt -> viral agency
        res2 = self.tool_maker.synthesize_from_business_prompt(
            "Create a viral ad campaign with shorts, trends, and multi-channel posting for EcoSneakers"
        )
        self.assertTrue(res2["success"])
        self.assertEqual(res2["matched_recipe"], "viral_marketing_agency")

        # 3. 3D Product mesh prompt -> spatial 3D studio
        res3 = self.tool_maker.synthesize_from_business_prompt(
            "I want a 3D product mesh with gaussian splatting and watertight 3D print check"
        )
        self.assertTrue(res3["success"])
        self.assertEqual(res3["matched_recipe"], "spatial_3d_product_studio")

    def test_compose_custom_tool(self):
        res = self.tool_maker.compose_custom_tool(
            tool_name="BrandedReceptionist",
            description="Empathic receptionist with SVG typography canvas",
            component_names=["IdentityComponent", "StemAudioEmpathicStudioComponent", "VectorTypographyCanvasComponent"]
        )
        self.assertTrue(res["success"])
        self.assertIn("tool_id", res)
        self.assertGreater(res["composite_bitmask"], 0)
        self.assertEqual(len(res["components_bound"]), 3)

    def test_export_standalone_library(self):
        export = self.tool_maker.export_standalone_lib("turnkey_business_in_a_box")
        self.assertTrue(export["success"])
        self.assertIn("standalone_python_module", export)
        self.assertIn("standalone_html_bundle", export)

        py_code = export["standalone_python_module"]
        self.assertIn("class SovereignTurnkeyBusinessInABoxEngine:", py_code)
        self.assertIn("def execute(self, inputs=None):", py_code)
        self.assertIn("cloud_fees_usd", py_code)

        html_code = export["standalone_html_bundle"]
        self.assertIn("<!doctype html>", html_code)
        self.assertIn("100% DEP-FREE SOVEREIGN LIB", html_code)


class TestToolMakerMcpAndApiGateway(unittest.TestCase):
    """Validates MCP and REST API Gateway exposure of the Tool Maker."""

    def setUp(self):
        self.mcp = LocalMcpServer()
        self.api = SovereignApiGateway()

    def test_mcp_tool_maker_catalog(self):
        res = self.mcp.call_tool("defraymed_tool_maker", {"action": "catalog"})
        self.assertTrue(res["success"])
        self.assertIn("result", res)
        self.assertGreaterEqual(res["result"]["total_components"], 50)

    def test_mcp_tool_maker_recipes(self):
        res = self.mcp.call_tool("defraymed_tool_maker", {"action": "list_recipes"})
        self.assertTrue(res["success"])
        self.assertGreaterEqual(res["result"]["total_recipes"], 8)

    def test_mcp_tool_maker_deploy(self):
        res = self.mcp.call_tool("defraymed_tool_maker", {
            "action": "deploy_recipe",
            "recipe_id": "turnkey_business_in_a_box",
            "business_name": "Test MCP Corp"
        })
        self.assertTrue(res["success"])
        self.assertEqual(res["result"]["business_name"], "Test MCP Corp")

    def test_api_gateway_toolmaker_routes(self):
        # Catalog route
        cat_res = self.api.handle_request("api/toolmaker/catalog")
        self.assertTrue(cat_res["success"])

        # Recipes route
        rec_res = self.api.handle_request("api/toolmaker/recipes")
        self.assertTrue(rec_res["success"])
        self.assertGreaterEqual(rec_res["recipes"]["total_recipes"], 8)

        # Deploy route
        dep_res = self.api.handle_request("api/toolmaker/deploy", {
            "recipe_id": "turnkey_business_in_a_box",
            "inputs": {"business_name": "API Gateway Enterprise"}
        })
        self.assertTrue(dep_res["success"])
        self.assertEqual(dep_res["deployment"]["business_name"], "API Gateway Enterprise")

        # Synthesize route
        syn_res = self.api.handle_request("api/toolmaker/synthesize", {
            "prompt": "Create an automated app factory for WebContainers"
        })
        self.assertTrue(syn_res["success"])
        self.assertEqual(syn_res["synthesis"]["matched_recipe"], "prompt_to_app_factory")

        # Compose route
        cmp_res = self.api.handle_request("api/toolmaker/compose", {
            "name": "CustomApiTool",
            "description": "Composed through REST API",
            "component_names": ["IdentityComponent", "MicroEmotionComponent"]
        })
        self.assertTrue(cmp_res["success"])

        # Export route
        exp_res = self.api.handle_request("api/toolmaker/export", {
            "recipe_id": "turnkey_business_in_a_box",
            "format": "python"
        })
        self.assertTrue(exp_res["success"])
        self.assertIn("class SovereignTurnkeyBusinessInABoxEngine", exp_res["code"])


if __name__ == "__main__":
    unittest.main()
