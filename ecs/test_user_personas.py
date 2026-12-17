"""
Unit Tests for User Personas Simulation System, Cultural Aesthetic Benchmark & Adaptive Themes
Validates 10 demographic personas (ages 17-47) testing core workflows, cultural curve evaluation,
adaptive CSS themes, and integration with MCP Server and API Gateway.
"""

import unittest
from ecs.core import EntityManager
from ecs.components import (
    MASK_USER_PERSONA,
    MASK_AESTHETIC_CULTURE,
    UserPersonaComponent,
    AestheticCultureComponent,
)
from ecs.user_personas import (
    USER_PERSONAS_COHORT_SPEC,
    ADAPTIVE_DESIGN_THEMES,
    CulturalAestheticBenchmark,
    UserPersonaSimulationSystem,
    export_theme_css,
)
from ecs.mcp_server import LocalMcpServer
from ecs.api_gateway import SovereignApiGateway


class TestUserPersonasAndCulture(unittest.TestCase):
    def setUp(self):
        self.em = EntityManager()
        self.sim_system = UserPersonaSimulationSystem(self.em)
        self.cultural_benchmark = CulturalAestheticBenchmark()

    def test_persona_components_and_bitmasks(self):
        """Test UserPersonaComponent and AestheticCultureComponent bitmask allocation."""
        self.assertEqual(MASK_USER_PERSONA, 1 << 27)
        self.assertEqual(MASK_AESTHETIC_CULTURE, 1 << 28)

        entity = self.em.create_entity("test_user_maya")
        persona_comp = UserPersonaComponent(
            persona_id="persona_maya_17",
            name="Maya Lin",
            age=17,
            generation="Gen Z",
            role="Student / Creator",
            primary_goal="post",
            test_scenario="Create viral short",
            expectations=["preview"],
            friction_points=["terminal"],
            aesthetic_preference="Obsidian Cyber-Anime",
            satisfaction_score=9.7,
        )
        aesthetic_comp = AestheticCultureComponent(
            active_theme="Obsidian Cyber-Anime",
            curve_rating=9.75,
        )

        self.em.add_component(entity, persona_comp)
        self.em.add_component(entity, aesthetic_comp)

        self.assertTrue(self.em.has_component(entity, UserPersonaComponent))
        self.assertTrue(self.em.has_component(entity, AestheticCultureComponent))
        matched = self.em.query(MASK_USER_PERSONA | MASK_AESTHETIC_CULTURE)
        self.assertIn(entity, matched)

    def test_cohort_specifications_completeness(self):
        """Verify all 10 persona specifications exist spanning ages 17 to 47."""
        self.assertEqual(len(USER_PERSONAS_COHORT_SPEC), 10)
        expected_ages = [17, 20, 24, 27, 31, 34, 38, 41, 44, 47]
        actual_ages = [p["age"] for p in USER_PERSONAS_COHORT_SPEC]
        self.assertEqual(actual_ages, expected_ages)

        expected_goals = ["post", "play", "use", "sell", "fix", "email", "pitch", "ad", "automate", "audit"]
        actual_goals = [p["goal"] for p in USER_PERSONAS_COHORT_SPEC]
        self.assertEqual(actual_goals, expected_goals)

        for p in USER_PERSONAS_COHORT_SPEC:
            self.assertIn("demographic", p)
            self.assertIn("psychographic", p)
            self.assertIn("expectations", p)
            self.assertIn("friction_points", p)
            self.assertIn("aesthetic_preference", p)

    def test_full_cohort_simulation_execution(self):
        """Execute simulation over all 10 personas and verify all satisfaction scores >= 9.0."""
        report = self.sim_system.simulate_all_personas()

        self.assertEqual(report["cohort_size"], 10)
        self.assertGreaterEqual(report["average_satisfaction"], 9.0)
        self.assertGreaterEqual(report["ahead_of_curve_quotient"], 9.0)
        self.assertTrue(report["all_personas_ge_9_0"])
        self.assertIn("sha256", report)

        # Check each persona's result
        personas = report["personas"]
        self.assertEqual(len(personas), 10)
        for p in personas:
            self.assertGreaterEqual(p["satisfaction"], 9.0)
            self.assertIn(p["goal"], ["post", "play", "use", "sell", "fix", "email", "pitch", "ad", "automate", "audit"])
            self.assertIn("task_output", p)
            self.assertIn("design_theme", p)

    def test_cultural_aesthetic_benchmark(self):
        """Test multi-axis cultural benchmark comparing anime, cartoons, shorts, ads, commercials."""
        audit = self.cultural_benchmark.run_full_cultural_audit()

        self.assertIn("overall_curve_score", audit)
        self.assertGreaterEqual(audit["overall_curve_score"], 9.0)
        self.assertEqual(audit["verdict"], "Significantly Ahead of the Curve (2026-2028 Frontier)")

        axes = audit["benchmark_axes"]
        self.assertIn("anime_aesthetic", axes)
        self.assertIn("cartoon_comic_aesthetic", axes)
        self.assertIn("shorts_tiktok_aesthetic", axes)
        self.assertIn("commercial_brand_aesthetic", axes)
        self.assertIn("typography_hierarchy", axes)
        self.assertIn("color_harmony_contrast", axes)

        for axis_name, axis_data in axes.items():
            self.assertGreaterEqual(axis_data["score"], 9.0)

    def test_adaptive_design_themes_and_css_export(self):
        """Verify adaptive design themes exist and export valid CSS."""
        self.assertGreaterEqual(len(ADAPTIVE_DESIGN_THEMES), 4)
        for theme_id in ["obsidian_cyber_anime", "tactile_neo_brutalist", "kinetic_glass_studio", "sovereign_terminal_void"]:
            self.assertIn(theme_id, ADAPTIVE_DESIGN_THEMES)
            theme = ADAPTIVE_DESIGN_THEMES[theme_id]
            self.assertIn("palette", theme)
            self.assertIn("typography", theme)

            css = export_theme_css(theme_id)
            self.assertIn(":root[data-theme=", css)
            self.assertIn("--bg-void", css)
            self.assertIn("--font-display", css)

    def test_mcp_server_integration(self):
        """Test MCP Server registration and execution of persona and cultural audit tools."""
        mcp = LocalMcpServer(self.em)
        tool_names = [t["name"] for t in mcp.list_tools()]

        self.assertIn("defraymed_persona_simulate_cohort", tool_names)
        self.assertIn("defraymed_persona_cultural_audit", tool_names)
        self.assertIn("defraymed_persona_generate_theme", tool_names)

        # Call cohort simulation tool
        sim_res = mcp.call_tool("defraymed_persona_simulate_cohort", {})
        self.assertTrue(sim_res.get("success"))
        self.assertEqual(sim_res["result"]["cohort_size"], 10)

        # Call cultural audit tool
        audit_res = mcp.call_tool("defraymed_persona_cultural_audit", {})
        self.assertTrue(audit_res.get("success"))
        self.assertGreaterEqual(audit_res["result"]["overall_curve_score"], 9.0)

        # Call theme generation tool
        theme_res = mcp.call_tool("defraymed_persona_generate_theme", {"theme_id": "tactile_neo_brutalist", "format": "css"})
        self.assertTrue(theme_res.get("success"))
        self.assertIn(":root[data-theme=\"tactile_neo_brutalist\"]", theme_res["css"])

    def test_api_gateway_integration(self):
        """Test API Gateway endpoint dispatching for persona and aesthetic endpoints."""
        gateway = SovereignApiGateway(self.em)

        # Test health check lists new endpoints
        health = gateway.handle_request("health", {})
        self.assertIn("/api/personas/simulate", health["endpoints"])
        self.assertIn("/api/personas/audit", health["endpoints"])
        self.assertIn("/api/personas/theme", health["endpoints"])

        # Test /api/personas/simulate
        sim_res = gateway.handle_request("personas/simulate", {})
        self.assertTrue(sim_res.get("success"))
        self.assertEqual(sim_res["cohort_report"]["cohort_size"], 10)

        # Test /api/personas/audit
        audit_res = gateway.handle_request("personas/audit", {})
        self.assertTrue(audit_res.get("success"))
        self.assertGreaterEqual(audit_res["cultural_audit"]["overall_curve_score"], 9.0)

        # Test /api/personas/theme
        theme_res = gateway.handle_request("personas/theme", {"theme_id": "kinetic_glass_studio", "format": "css"})
        self.assertTrue(theme_res.get("success"))
        self.assertIn("Kinetic Glass Studio", theme_res["theme_name"])

    def test_persona_suggestions_spec(self):
        """Verify suggestion specifications exist for all 10 personas with >=9.9 resolved scores."""
        from ecs.user_personas import PERSONA_SUGGESTIONS_SPEC
        self.assertEqual(len(PERSONA_SUGGESTIONS_SPEC), 10)
        for persona_id, spec in PERSONA_SUGGESTIONS_SPEC.items():
            self.assertIn("suggestions", spec)
            self.assertIn("frictions", spec)
            self.assertIn("resolved_score", spec)
            self.assertIn("resolved_verdict", spec)
            self.assertGreaterEqual(spec["resolved_score"], 9.90)
            self.assertEqual(len(spec["frictions"]), 2)
            self.assertGreaterEqual(len(spec["suggestions"]), 2)

    def test_suggestion_enhancement_engine(self):
        """Verify PersonaSuggestionEnhancementEngine handles all 10 workflows."""
        from ecs.user_personas import PersonaSuggestionEnhancementEngine
        engine = PersonaSuggestionEnhancementEngine()
        entities = self.sim_system.instantiate_cohort()

        for e in entities:
            comp = self.em.get_component(e, UserPersonaComponent)
            enhancements = engine.enhance_workflow(self.em, e, comp.primary_goal)
            self.assertIsInstance(enhancements, dict)
            self.assertGreaterEqual(len(enhancements), 3)

    def test_cohort_remeasurement_simulation(self):
        """Verify that remeasuring cohort after suggestion incorporation achieves >=9.9 average satisfaction."""
        remeasurement = self.sim_system.simulate_remeasurement()

        self.assertEqual(remeasurement["cohort_size"], 10)
        self.assertEqual(remeasurement["audit_type"], "post_suggestion_remeasurement")
        self.assertGreaterEqual(remeasurement["remeasured_average_satisfaction"], 9.90)
        self.assertTrue(remeasurement["all_frictions_eliminated"])
        self.assertEqual(remeasurement["total_frictions_resolved"], 20)
        self.assertEqual(remeasurement["friction_resolution_rate_pct"], 100.0)
        self.assertTrue(remeasurement["all_personas_ge_9_9"])
        self.assertGreaterEqual(remeasurement["ahead_of_the_curve_quotient"], 9.80)
        self.assertIn("Unsurpassed Frontier Leader", remeasurement["ahead_of_the_curve_verdict"])

        for p in remeasurement["personas"]:
            self.assertGreaterEqual(p["remeasured_score"], 9.90)
            self.assertTrue(p["all_frictions_eliminated"])
            self.assertEqual(p["frictions_resolved"], 2)
            self.assertGreaterEqual(len(p["incorporated_suggestions"]), 2)

    def test_mcp_and_api_gateway_remeasurement(self):
        """Verify MCP Server and API Gateway expose and execute remeasurement successfully."""
        mcp = LocalMcpServer(self.em)
        mcp_res = mcp.call_tool("defraymed_persona_remeasure_cohort", {})
        self.assertTrue(mcp_res.get("success"))
        self.assertEqual(mcp_res["result"]["cohort_size"], 10)
        self.assertGreaterEqual(mcp_res["result"]["remeasured_average_satisfaction"], 9.90)

        gateway = SovereignApiGateway(self.em)
        health = gateway.handle_request("health", {})
        self.assertIn("/api/personas/remeasure", health["endpoints"])

        api_res = gateway.handle_request("personas/remeasure", {})
        self.assertTrue(api_res.get("success"))
        self.assertGreaterEqual(api_res["remeasurement_report"]["remeasured_average_satisfaction"], 9.90)

    def test_fraymus_os_cohort_evaluation(self):
        """Verify that Fraymus OS One integrated cohort simulation achieves >=9.9 on all personas with sub-160ms dopamine."""
        report = self.sim_system.simulate_fraymus_os_cohort_evaluation()

        self.assertEqual(report["cohort_size"], 10)
        self.assertEqual(report["audit_type"], "fraymus_os_one_cohort_evaluation")
        self.assertGreaterEqual(report["average_satisfaction"], 9.90)
        self.assertTrue(report["all_personas_ge_9_9"])
        self.assertEqual(report["ahead_of_the_curve_quotient"], 9.90)
        self.assertEqual(report["total_frictions_resolved"], 20)
        self.assertEqual(report["friction_resolution_rate_pct"], 100.0)
        self.assertLessEqual(report["average_time_to_first_dopamine_ms"], 160)
        self.assertIn("Unsurpassed Frontier Leader", report["ahead_of_the_curve_verdict"])

        for p in report["personas"]:
            self.assertGreaterEqual(p["satisfaction_score"], 9.90)
            self.assertLessEqual(p["time_to_first_dopamine_ms"], 180)
            self.assertTrue(bool(p["fraymus_os_workspace"]))
            self.assertGreaterEqual(len(p["artifacts"]), 1)
            self.assertEqual(p["friction_resolution_rate_pct"], 100.0)

    def test_mcp_and_api_gateway_fraymus_os_audit(self):
        """Verify MCP Server and API Gateway expose and execute Fraymus OS audit successfully."""
        mcp = LocalMcpServer(self.em)
        mcp_res = mcp.call_tool("defraymed_fraymus_os_cohort_audit", {})
        self.assertTrue(mcp_res.get("success"))
        self.assertEqual(mcp_res["result"]["cohort_size"], 10)
        self.assertGreaterEqual(mcp_res["result"]["average_satisfaction"], 9.90)

        gateway = SovereignApiGateway(self.em)
        health = gateway.handle_request("health", {})
        self.assertIn("/api/personas/fraymus_os_audit", health["endpoints"])

        api_res = gateway.handle_request("personas/fraymus_os_audit", {})
        self.assertTrue(api_res.get("success"))
        self.assertGreaterEqual(api_res["fraymus_os_audit_report"]["average_satisfaction"], 9.90)

        # Test Fraymus Golden Void theme
        theme_res = gateway.handle_request("personas/theme", {"theme_id": "fraymus_golden_void", "format": "css"})
        self.assertTrue(theme_res.get("success"))
        self.assertIn("Fraymus Golden Void", theme_res["theme_name"])
        self.assertIn("137.5077deg", theme_res["css"])


if __name__ == "__main__":
    unittest.main()
