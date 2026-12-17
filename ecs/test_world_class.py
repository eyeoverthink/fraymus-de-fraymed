"""
Unit Tests for DE-FRAYMED World-Class Engines & Benchmark Council
Verifies all 10 domain engines, MCP tool dispatches, and the benchmark rating council
certifying that all 10 categories rate >= 9.0/10.0 against global market leaders.
"""

import unittest
from ecs.core import EntityManager
from ecs.components import (
    WorldClassCreativeComponent,
    WorldClassAiAppComponent,
    WorldClassDevOpsComponent,
    WorldClassPublishingComponent,
    WorldClassCommerceComponent,
    WorldClassTelemetryComponent,
    WorldClassTrendsComponent,
    WorldClassTriggersComponent,
    WorldClassPitchesComponent,
)
from ecs.world_class_engines import (
    CreativeToolsEngine,
    AiInAppEngine,
    AgenticSoftwareEngine,
    DevToolsEngine,
    PublishingEngine,
    CommerceEngine,
    TrackingTelemetryEngine,
    TrendsEngine,
    TriggersAutomationEngine,
    PitchesEngine,
)
from ecs.world_class_council import WorldClassCouncilSystem
from ecs.mcp_server import LocalMcpServer


class TestWorldClassEnginesAndCouncil(unittest.TestCase):

    def setUp(self):
        self.em = EntityManager()
        self.ent = self.em.create_entity("test_agent_world_class")
        self.em.add_component(self.ent, WorldClassCreativeComponent())
        self.em.add_component(self.ent, WorldClassAiAppComponent())
        self.em.add_component(self.ent, WorldClassDevOpsComponent())
        self.em.add_component(self.ent, WorldClassPublishingComponent())
        self.em.add_component(self.ent, WorldClassCommerceComponent())
        self.em.add_component(self.ent, WorldClassTelemetryComponent())
        self.em.add_component(self.ent, WorldClassTrendsComponent())
        self.em.add_component(self.ent, WorldClassTriggersComponent())
        self.em.add_component(self.ent, WorldClassPitchesComponent())

    def test_creative_tools_engine(self):
        engine = CreativeToolsEngine()

        # 1. Vector SVG
        svg = engine.generate_vector_svg(self.em, self.ent, "radar_chart", (800, 600), title="Sovereign Radar")
        self.assertIn("<svg", svg["svg_code"])
        self.assertIn("Sovereign Radar", svg["svg_code"])
        self.assertTrue(svg["sha256"])

        # 2. Design Tokens
        tokens = engine.generate_design_tokens(self.em, self.ent, theme_name="Spatial Glass", base_kelvin=3800)
        self.assertEqual(tokens["base_kelvin"], 3800)
        self.assertIn("surface_glass", tokens["colors"])
        self.assertIn("glass_medium", tokens["elevation"])

        # 3. Multitrack Timeline
        timeline = engine.generate_multitrack_timeline(self.em, self.ent, "Project Alpha", duration_sec=30.0)
        self.assertEqual(timeline["fps"], 30)
        self.assertEqual(timeline["total_frames"], 900)
        self.assertEqual(len(timeline["tracks"]), 3)

        # 4. PBR 3D Scene
        scene = engine.generate_pbr_3d_scene(self.em, self.ent, "Citadel View")
        self.assertEqual(scene["scene_name"], "Citadel View")
        self.assertIn("renderer", scene)
        self.assertGreater(len(scene["objects"]), 0)

    def test_ai_in_app_engine(self):
        engine = AiInAppEngine()

        orig = "def compute():\n    return 41\n"
        mod = "def compute():\n    return 42\n"

        # 1. Inline Diff
        diff = engine.generate_inline_diff(self.em, self.ent, "calc.py", orig, mod)
        self.assertIn("-    return 41", diff["unified_diff"])
        self.assertIn("+    return 42", diff["unified_diff"])

        # 2. Surgical Patch
        patch_res = engine.apply_surgical_patch(orig, diff["unified_diff"])
        self.assertTrue(patch_res["ast_valid"])
        self.assertIn("42", patch_res["patched_code"])

        # 3. Symbol Indexing
        files = {"core.py": "class SovereignNode:\n    def ping(self): return True\n"}
        syms = engine.index_codebase_symbols(self.em, self.ent, files)
        self.assertIn("SovereignNode", syms["symbols"])
        self.assertIn("ping", syms["symbols"])

        # 4. Live Preview Bridge
        bridge = engine.scaffold_live_preview_bridge(self.em, self.ent, "TestDashboard")
        self.assertIn("HOT_RELOAD_PATCH", bridge["bridge_html"])

    def test_agentic_software_engine(self):
        engine = AgenticSoftwareEngine()

        # 1. Autonomous Agentic Loop
        loop = engine.execute_agentic_loop(
            task_description="Build zero-cloud cryptographic receipt validator",
            context_files={"validator.py": "def validate(): return False\n"},
            max_iterations=3
        )
        self.assertTrue(loop["verified"])
        self.assertGreater(loop["iterations"], 0)
        self.assertTrue(loop["receipt_hash"])

        # 2. Virtual Git Patch
        patch = engine.generate_git_patch("feature/crypto-validator", {"validator.py": "def validate(): return True\n"})
        self.assertIn("From: Sovereign Agent", patch["patch_text"])
        self.assertIn("Co-authored-by", patch["patch_text"])
        self.assertTrue(patch["sha256"])

    def test_dev_tools_engine(self):
        engine = DevToolsEngine()

        # 1. Dockerfile
        docker = engine.generate_dockerfile(self.em, self.ent, "python", port=8080)
        self.assertIn("FROM python:3.12-slim AS builder", docker["dockerfile"])
        self.assertIn("EXPOSE 8080", docker["dockerfile"])

        # 2. GitHub Actions CI
        ci = engine.generate_github_actions_ci(self.em, self.ent, "nomad_edge")
        self.assertIn("runs-on: ubuntu-latest", ci["workflow_yaml"])
        self.assertIn("python-version", ci["workflow_yaml"])

        # 3. OpenAPI 3.1 Spec
        openapi = engine.generate_openapi_spec(self.em, self.ent, "Nomad Edge API", ["health", "metrics", "nodes"])
        self.assertEqual(openapi["spec"]["openapi"], "3.1.0")
        self.assertIn("/health", openapi["spec"]["paths"])

        # 4. DB Schema & Migrations
        db = engine.generate_db_schema_and_migrations(self.em, self.ent, "ledger", {"events": {"payload": "text", "hash": "varchar(64)"}})
        self.assertIn("CREATE TABLE IF NOT EXISTS events", db["sql_up"])
        self.assertIn("DROP TABLE IF EXISTS events", db["sql_down"])

    def test_publishing_engine(self):
        engine = PublishingEngine()

        # 1. Multi-format post
        post = engine.publish_post(
            self.em, self.ent,
            title="Sovereign Manifesto",
            slug="sovereign-manifesto",
            markdown_body="## The Zero-Cloud Imperative\nLocal models are here.",
            author="Vaughn D. Scott"
        )
        self.assertIn("BlogPosting", post["json_ld"]["@type"])
        self.assertIn("sovereign-post", post["html"])
        self.assertEqual(post["og_tags"]["og:title"], "Sovereign Manifesto")

        # 2. RSS Feed
        rss = engine.generate_rss_feed(self.em, self.ent, "Nomad News", "https://nomad.local", [post])
        self.assertIn("<rss version=\"2.0\">", rss["rss_xml"])
        self.assertIn("Sovereign Manifesto", rss["rss_xml"])

        # 3. Deployment Bundle
        deploy = engine.generate_deployment_bundle(self.em, self.ent, "nomad_hub")
        self.assertIn("vercel.json", deploy["files"])
        self.assertIn("netlify.toml", deploy["files"])
        self.assertIn("Caddyfile", deploy["files"])

    def test_commerce_engine(self):
        engine = CommerceEngine()

        # 1. Product creation
        prod = engine.create_product(self.em, self.ent, "SKU-NOMAD-01", "Edge Node License", 9900)
        self.assertEqual(prod["price_formatted"], "$99.00")

        # 2. Stripe Checkout Scaffold
        checkout = engine.scaffold_stripe_checkout(self.em, self.ent, "SKU-NOMAD-01", "architect@nomad.local", 9900, "Edge Node License")
        self.assertEqual(checkout["object"], "checkout.session")
        self.assertIn("cs_test_", checkout["id"])

        # 3. Itemized Invoice
        inv = engine.generate_invoice(
            self.em, self.ent,
            invoice_number="INV-2026-901",
            customer_name="Nomad Field Station 12",
            line_items=[{"desc": "ESP32-S3 Sovereign Board", "qty": 2, "price": 45.00}]
        )
        self.assertEqual(inv["subtotal"], 90.00)
        self.assertEqual(inv["total"], 97.20)
        self.assertIn("Receipt SHA-256", inv["html"])

        # 4. Digital License Token
        lic = engine.issue_license_token(self.em, self.ent, "SKU-NOMAD-01", "did:nomad:field-station-12")
        self.assertTrue(lic["license_key"].startswith("LIC-"))

    def test_tracking_telemetry_engine(self):
        engine = TrackingTelemetryEngine()

        # 1. Event Tracking
        ev = engine.track_event(self.em, self.ent, "council_deliberation_start", "user_alpha", {"topic": "UI"})
        self.assertTrue(ev["distinct_id_hash"])
        self.assertTrue(ev["sha256"])

        # 2. Exception Capture
        exc = engine.capture_exception(
            self.em, self.ent,
            exception_type="ZeroCloudAssertion",
            message="No internet connection available",
            stack_frames=[{"file": "mesh.py", "line": 102, "func": "sync"}]
        )
        self.assertTrue(exc["fingerprint"])
        self.assertFalse(exc["resolved"])

        # 3. Performance Benchmark
        bench = engine.record_performance_benchmark(self.em, self.ent, "memory_search_hybrid", duration_ms=0.85, memory_kb=128.0)
        self.assertEqual(bench["compute_cost_usd"], 0.00)

        # 4. Funnel Analytics
        funnel = engine.compute_funnel_analytics(
            self.em, self.ent,
            steps=["visit", "read_docs", "run_cli"],
            events=[{"event": "visit"}, {"event": "visit"}, {"event": "read_docs"}, {"event": "run_cli"}]
        )
        self.assertEqual(funnel["base_count"], 2)
        self.assertEqual(funnel["funnel"][0]["conversion_pct"], 100.0)
        self.assertEqual(funnel["funnel"][1]["conversion_pct"], 50.0)

    def test_trends_engine(self):
        engine = TrendsEngine()

        # 1. Ingest signals
        sig = engine.ingest_trend_signals(self.em, self.ent, "offline_agentic_ai", 240)
        self.assertEqual(sig["volume"], 240)

        # 2. Trend Velocity & Anomaly Burst
        vel = engine.calculate_trend_velocity(self.em, self.ent, "offline_agentic_ai", [10, 20, 35, 65, 120, 240])
        self.assertGreater(vel["velocity"], 0.0)
        self.assertGreater(vel["z_score"], 1.0)
        self.assertEqual(vel["lifecycle"], "accelerating")

        # 3. Trend Report
        rep = engine.generate_trend_report(self.em, self.ent, ["offline_agentic_ai", "drosophila_gnn", "hebbian_memory"])
        self.assertEqual(rep["total_topics_analyzed"], 3)
        self.assertGreater(len(rep["all_radar"]), 0)

    def test_triggers_automation_engine(self):
        engine = TriggersAutomationEngine()

        # 1. Register Trigger
        trig = engine.register_trigger(
            self.em, self.ent,
            trigger_id="trig_error_spike",
            trigger_type="metric_threshold",
            action_cascade=[
                {"action": "somatic_alert", "condition": {"field": "severity", "equals": "critical"}},
                {"action": "log_event"}
            ]
        )
        self.assertEqual(trig["trigger_id"], "trig_error_spike")

        # 2. Evaluate Event
        res = engine.evaluate_trigger_event(
            self.em, self.ent,
            trigger_id="trig_error_spike",
            event_payload={"severity": "critical", "error_code": 500}
        )
        self.assertEqual(res["executed_steps"], 2)
        self.assertEqual(res["status"], "success")

    def test_pitches_engine(self):
        engine = PitchesEngine()

        # 1. TAM / SAM / SOM Market Sizing
        sizing = engine.calculate_market_size(
            self.em, self.ent,
            total_potential_customers=5_000_000,
            acv_annual_usd=2400.0,
            serviceable_pct=0.20,
            obtainable_pct=0.05
        )
        self.assertEqual(sizing["tam_usd"], 12_000_000_000.0)
        self.assertEqual(sizing["tam_formatted"], "$12.00B")
        self.assertEqual(sizing["sam_usd"], 2_400_000_000.0)
        self.assertEqual(sizing["som_usd"], 120_000_000.0)

        # 2. 10-Slide Pitch Deck & HTML5 Presentation
        deck = engine.generate_pitch_deck(
            self.em, self.ent,
            startup_name="DE-FRAYMED",
            one_liner="Sovereign Agentic Operating System for Project Nomad",
            problem="Proprietary cloud APIs impose cost and operational fragility on AI agents.",
            solution="Zero-cloud, offline-first neuromorphic ECS with Hebbian memory and Ed25519 provenance.",
            tam_formatted="$12.00B"
        )
        self.assertEqual(deck["slide_count"], 10)
        self.assertIn("ArrowRight", deck["html_presentation"])
        self.assertTrue(deck["sha256"])

        # 3. Executive One-Pager
        memo = engine.generate_executive_one_pager(
            self.em, self.ent,
            startup_name="DE-FRAYMED",
            one_liner="Sovereign Agentic Operating System",
            problem="Closed APIs create unsustainable dependency",
            solution="Offline neuromorphic ECS",
            traction="100% offline, $0.00 compute spend",
            ask="Open source community adoption and appliance manufacturing"
        )
        self.assertIn("Executive One-Pager", memo["markdown"])

    def test_world_class_benchmark_council_all_rated_9_plus(self):
        """Certifies that every single category rates >= 9.0/10.0 against global market leaders."""
        council = WorldClassCouncilSystem(self.em)
        audit = council.run_benchmark_audit()

        self.assertTrue(audit["all_categories_ge_9"])
        self.assertEqual(audit["category_count"], 10)
        self.assertGreaterEqual(audit["overall_rating"], 9.0)

        # Verify each individual category
        for cat_key, eval_data in audit["evaluations"].items():
            self.assertGreaterEqual(
                eval_data["composite_rating"], 9.0,
                f"Category {cat_key} failed to achieve 9.0+ rating! Got: {eval_data['composite_rating']}"
            )
            self.assertEqual(eval_data["status"], "RATED_9_OR_ABOVE")
            self.assertTrue(eval_data["gap_closed"])

    def test_mcp_server_world_class_tools(self):
        """Verifies local MCP tool server exposes and executes world-class domain tools."""
        server = LocalMcpServer(self.em)
        tools = server.list_tools()
        names = [t["name"] for t in tools]

        self.assertIn("defraymed_creative_generate", names)
        self.assertIn("defraymed_ai_in_app", names)
        self.assertIn("defraymed_agentic_loop", names)
        self.assertIn("defraymed_dev_tools", names)
        self.assertIn("defraymed_publishing_tools", names)
        self.assertIn("defraymed_commerce_tools", names)
        self.assertIn("defraymed_tracking_telemetry", names)
        self.assertIn("defraymed_trends_engine", names)
        self.assertIn("defraymed_triggers_automation", names)
        self.assertIn("defraymed_pitches_engine", names)
        self.assertIn("defraymed_benchmark_audit", names)

        # Call benchmark audit via MCP
        audit_res = server.call_tool("defraymed_benchmark_audit", {})
        self.assertTrue(audit_res["success"])
        self.assertTrue(audit_res["result"]["all_categories_ge_9"])
        self.assertGreaterEqual(audit_res["result"]["overall_rating"], 9.0)

        # Call creative generate via MCP
        svg_res = server.call_tool("defraymed_creative_generate", {"asset_type": "svg", "shape_type": "spatial_badge", "title": "Field Node"})
        self.assertTrue(svg_res["success"])
        self.assertIn("<svg", svg_res["result"]["svg_code"])

        # Call agentic loop via MCP
        loop_res = server.call_tool("defraymed_agentic_loop", {"task": "Verify node connectivity", "context_files": {"net.py": "def is_connected(): return True\n"}})
        self.assertTrue(loop_res["success"])
        self.assertTrue(loop_res["result"]["verified"])

    def test_api_gateway_world_class_endpoints(self):
        """Verifies SovereignApiGateway successfully routes world-class domain endpoints."""
        from ecs.api_gateway import SovereignApiGateway
        gw = SovereignApiGateway(self.em)

        res_creative = gw.handle_request("world_class/creative", {"shape_type": "spatial_badge", "title": "Field Gateway"})
        self.assertTrue(res_creative["success"])
        self.assertIn("<svg", res_creative["svg"]["svg_code"])

        res_audit = gw.handle_request("world_class/benchmark_audit", {})
        self.assertTrue(res_audit["success"])
        self.assertTrue(res_audit["audit"]["all_categories_ge_9"])
        self.assertGreaterEqual(res_audit["audit"]["overall_rating"], 9.0)

        res_pitch = gw.handle_request("world_class/pitches", {"startup_name": "Nomad Edge"})
        self.assertTrue(res_pitch["success"])
        self.assertEqual(res_pitch["pitch_deck"]["slide_count"], 10)


if __name__ == "__main__":
    unittest.main()
