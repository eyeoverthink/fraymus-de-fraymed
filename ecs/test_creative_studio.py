"""
Unit Tests for Sovereign Creative Studio Suite
Validates DaVinci Cinema Director Deck, Multi-Reference Identity Locker, and Tripo3D Spatial Print Engine,
including camera vectors, Kelvin film looks, 14-slot reference matrix, mesh topology, 3D print validation,
offline HTML5 players, and integration with MCP Server and API Gateway.
"""

import unittest
from ecs.core import EntityManager
from ecs.components import (
    MASK_CINEMA_STUDIO,
    MASK_MULTI_REFERENCE_LOCK,
    MASK_SPATIAL_3D_PRINT,
    CinemaStudioDirectorComponent,
    MultiReferenceLockerComponent,
    Spatial3DPrintComponent,
)
from ecs.creative_studio import (
    CinemaStudioDirectorDeck,
    MultiReferenceIdentityLocker,
    SpatialTopology3DPrintEngine,
    CAMERA_MOTION_VECTORS,
    KELVIN_LIGHTING_PRESETS,
    ASPECT_RATIOS,
)
from ecs.world_class_engines import CreativeToolsEngine
from ecs.mcp_server import LocalMcpServer
from ecs.api_gateway import SovereignApiGateway


class TestCreativeStudioSuite(unittest.TestCase):
    def setUp(self):
        self.em = EntityManager()
        self.director_deck = CinemaStudioDirectorDeck()
        self.reference_locker = MultiReferenceIdentityLocker()
        self.spatial_3d_engine = SpatialTopology3DPrintEngine()
        self.creative_engine = CreativeToolsEngine()

    def test_studio_components_and_bitmasks(self):
        """Test component bitmasks and entity attachment."""
        self.assertEqual(MASK_CINEMA_STUDIO, 1 << 29)
        self.assertEqual(MASK_MULTI_REFERENCE_LOCK, 1 << 30)
        self.assertEqual(MASK_SPATIAL_3D_PRINT, 1 << 31)

        entity = self.em.create_entity("studio_master_entity")
        cinema_comp = CinemaStudioDirectorComponent(director_mode="cinema")
        ref_comp = MultiReferenceLockerComponent(deterministic_seed=12345)
        print_comp = Spatial3DPrintComponent()

        self.em.add_component(entity, cinema_comp)
        self.em.add_component(entity, ref_comp)
        self.em.add_component(entity, print_comp)

        self.assertTrue(self.em.has_component(entity, CinemaStudioDirectorComponent))
        self.assertTrue(self.em.has_component(entity, MultiReferenceLockerComponent))
        self.assertTrue(self.em.has_component(entity, Spatial3DPrintComponent))

        matched = self.em.query(CinemaStudioDirectorComponent.BITMASK | MultiReferenceLockerComponent.BITMASK)
        self.assertIn(entity, matched)

    def test_cinema_motion_prompt_compilation_seedance(self):
        """Test motion prompt compilation for Seedance 2.0 Fast with camera vectors and Kelvin lighting."""
        spec = self.director_deck.compile_motion_prompt(
            base_prompt="Brother and sister standing under gaslamp on London docks",
            engine="seedance_2.0_fast",
            camera_vector="dolly_in",
            kelvin_temperature=3200,
            aspect_ratio="2.39:1",
            duration_sec=4.0,
            lut_look="east_end_noir"
        )

        self.assertEqual(spec["engine"], "seedance_2.0_fast")
        self.assertIn("Seedance 2.0 Fast", spec["model_target"])
        self.assertIn("[Camera: Dramatic Slow Push-In Dolly Forward", spec["compiled_prompt"])
        self.assertIn("3200K", spec["compiled_prompt"])
        self.assertIn("2.39:1", spec["compiled_prompt"])
        self.assertIn("Kodak Vision3", spec["compiled_prompt"])
        self.assertIn("sha256", spec)

    def test_cinema_motion_prompt_compilation_wan(self):
        """Test motion prompt compilation for Wan 2.1 (HappyWan) offline diffusion."""
        spec = self.director_deck.compile_motion_prompt(
            base_prompt="High-speed pursuit through rain-slicked Victorian alley",
            engine="wan_2.1_offline",
            camera_vector="handheld_indie",
            kelvin_temperature=9000,
            aspect_ratio="16:9",
            duration_sec=5.0,
            lut_look="neo_tokyo_cyber"
        )

        self.assertEqual(spec["engine"], "wan_2.1_offline")
        self.assertIn("Wan 2.1", spec["model_target"])
        self.assertIn("Wan2.1 Flow-Matching parameters", spec["compiled_prompt"])
        self.assertIn("9000K", spec["compiled_prompt"])
        self.assertIn("16:9", spec["compiled_prompt"])

    def test_camera_motion_vectors_completeness(self):
        """Verify all essential cinema motion vectors are present with prompt syntax."""
        expected_vectors = ["pan_left", "pan_right", "tilt_up", "tilt_down", "dolly_in", "dolly_out", "crane_up", "orbit_clockwise", "handheld_indie", "fpv_drone"]
        for v in expected_vectors:
            self.assertIn(v, CAMERA_MOTION_VECTORS)
            vec = CAMERA_MOTION_VECTORS[v]
            self.assertIn("prompt_syntax", vec)
            self.assertIn("description", vec)

    def test_episodic_showcase_and_html_player_export(self):
        """Test DaVinci TV episodic showcase creation and self-contained HTML5 player export."""
        entity = self.em.create_entity("cinema_proj_entity")
        self.em.add_component(entity, CinemaStudioDirectorComponent())

        episodes = [
            {"title": "The Blind Tiger", "duration": "4:20", "shots": 8},
            {"title": "Kingpins of Bethnal Green", "duration": "5:45", "shots": 12}
        ]
        showcase = self.director_deck.create_episodic_showcase(
            em=self.em,
            entity=entity,
            series_title="The Siblings of Bethnal Green",
            genre="Crime, Drama, Thriller",
            logline="In 1960s East End London, siblings build an empire on loyalty and fear.",
            episodes=episodes
        )

        self.assertEqual(showcase["total_episodes"], 2)
        self.assertIn("sha256", showcase)

        motion = self.director_deck.compile_motion_prompt("Anamorphic low-angle dolly push-in")
        html = self.director_deck.export_cinema_player_html(showcase, motion)

        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("The Siblings of Bethnal Green", html)
        self.assertIn("The Blind Tiger", html)
        self.assertIn("director-dock", html)

    def test_multi_reference_14_slots_allocation(self):
        """Test OpenArt-grade 14-slot reference matrix allocation and consistency locks."""
        entity = self.em.create_entity("ref_lock_entity")
        self.em.add_component(entity, MultiReferenceLockerComponent())

        record = self.reference_locker.allocate_reference_slots(
            em=self.em,
            entity=entity,
            character_name="Arthur_Pendleton",
            face_spec={
                "facial_structure": "Sharp chiseled jawline, hazel eyes",
                "hair_style": "Wavy textured dark hair parted right",
                "expression": "Slight knowing half-smirk"
            },
            costume_spec={
                "coat": "Heavy vintage tweed trench coat with brass clockwork buttons",
                "accessory": "Amber circular wireframe sunglasses",
                "headwear": "Steampunk fedora with stitched leather trim"
            },
            world_spec={
                "architecture": "Victorian cobblestone alleys and brass clocktowers",
                "time_of_day": "Dusk gaslamp illumination"
            },
            style_spec={
                "style_name": "Retro Steampunk Anime",
                "linework": "Crisp dynamic ink linework, rich cel-shaded gradients"
            }
        )

        self.assertEqual(record["total_slots_allocated"], 14)
        self.assertEqual(record["max_slots"], 14)
        self.assertEqual(record["character_name"], "Arthur_Pendleton")
        self.assertIn("sha256", record)

        # Test conditioned prompt compilation
        cond = self.reference_locker.compile_conditioned_prompt(
            reference_record=record,
            shot_action="stepping out of a steam tram into rain"
        )
        self.assertIn("<arthur_pendleton_face>", cond["conditioned_prompt"])
        self.assertIn("<arthur_pendleton_coat>", cond["conditioned_prompt"])
        self.assertIn("<world_architecture>", cond["conditioned_prompt"])

    def test_spatial_3d_topology_inspection(self):
        """Test Tripo3D-grade 3D mesh topology analysis with exact face/vertex metrics."""
        entity = self.em.create_entity("mesh_3d_entity")
        self.em.add_component(entity, Spatial3DPrintComponent())

        topo = self.spatial_3d_engine.inspect_mesh_topology(
            em=self.em,
            entity=entity,
            model_name="Ice Wolf 3D Model",
            faces=4907326,
            vertices=2576064,
            topology_type="Triangle",
            bounding_box_mm=(142.5, 185.0, 120.2)
        )

        self.assertEqual(topo["model_name"], "Ice Wolf 3D Model")
        self.assertEqual(topo["faces_count"], 4907326)
        self.assertEqual(topo["vertices_count"], 2576064)
        self.assertTrue(topo["is_watertight_manifold"])
        self.assertEqual(topo["non_manifold_edges"], 0)
        self.assertIn("obsidian_gloss", topo["shading_passes_available"])
        self.assertIn("wireframe_overlay", topo["shading_passes_available"])

    def test_spatial_3d_printability_validation_and_turntable(self):
        """Test physical 3D print validation and standalone HTML5 turntable viewer export."""
        entity = self.em.create_entity("print_audit_entity")
        self.em.add_component(entity, Spatial3DPrintComponent())

        topo = self.spatial_3d_engine.inspect_mesh_topology(
            em=self.em,
            entity=entity,
            model_name="Ice Wolf 3D Model",
            faces=4907326,
            vertices=2576064
        )
        audit = self.spatial_3d_engine.validate_3d_printability(
            em=self.em,
            entity=entity,
            topology_report=topo,
            nozzle_size_mm=0.4,
            layer_height_mm=0.16,
            infill_percentage=15,
            material_type="PLA"
        )

        self.assertEqual(audit["fabrication_status"], "READY_FOR_3D_PRINT")
        self.assertTrue(audit["print_ready"])
        self.assertIn("Tree / Organic Supports", audit["recommended_supports"])
        self.assertGreater(audit["consumption_estimates"]["filament_weight_grams"], 10.0)

        html = self.spatial_3d_engine.export_turntable_viewer_html(topo, audit)
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("Ice Wolf 3D Model", html)
        self.assertIn("turntableCanvas", html)
        self.assertIn("sphere-obsidian", html)

    def test_mcp_server_creative_studio_tools(self):
        """Test MCP Server registration and execution of cinema, reference locker, and 3D print tools."""
        mcp = LocalMcpServer(self.em)
        tools = [t["name"] for t in mcp.list_tools()]

        self.assertIn("defraymed_cinema_director_deck", tools)
        self.assertIn("defraymed_multi_reference_locker", tools)
        self.assertIn("defraymed_spatial_3d_print_inspector", tools)

        # Call cinema director deck
        res1 = mcp.call_tool("defraymed_cinema_director_deck", {
            "action": "motion_prompt",
            "prompt": "Anamorphic night shot on London docks",
            "engine": "seedance_2.0_fast",
            "camera_vector": "dolly_in"
        })
        self.assertTrue(res1.get("success"))
        self.assertIn("dolly", res1["result"]["camera_vector"]["type"])

        # Call multi reference locker
        res2 = mcp.call_tool("defraymed_multi_reference_locker", {
            "action": "allocate_slots",
            "character_name": "Arthur_Pendleton"
        })
        self.assertTrue(res2.get("success"))
        self.assertEqual(res2["result"]["total_slots_allocated"], 14)

        # Call 3D print inspector
        res3 = mcp.call_tool("defraymed_spatial_3d_print_inspector", {
            "action": "validate_printability",
            "model_name": "Ice Wolf 3D Model",
            "faces": 4907326,
            "vertices": 2576064
        })
        self.assertTrue(res3.get("success"))
        self.assertTrue(res3["result"]["print_ready"])

    def test_api_gateway_creative_studio_routes(self):
        """Test API Gateway endpoint dispatch for cinema, reference locker, and 3D print routes."""
        gateway = SovereignApiGateway(self.em)

        health = gateway.handle_request("health", {})
        self.assertIn("/api/cinema/director", health["endpoints"])
        self.assertIn("/api/studio/reference_locker", health["endpoints"])
        self.assertIn("/api/studio/spatial_3d_print", health["endpoints"])

        # Route /api/cinema/director
        r1 = gateway.handle_request("cinema/director", {"action": "motion_prompt"})
        self.assertTrue(r1.get("success"))
        self.assertIn("compiled_prompt", r1["cinema_director"])

        # Route /api/studio/reference_locker
        r2 = gateway.handle_request("studio/reference_locker", {"action": "allocate_slots"})
        self.assertTrue(r2.get("success"))
        self.assertEqual(r2["reference_locker"]["total_slots_allocated"], 14)

        # Route /api/studio/spatial_3d_print
        r3 = gateway.handle_request("studio/spatial_3d_print", {"action": "validate_printability"})
        self.assertTrue(r3.get("success"))
        self.assertEqual(r3["spatial_3d"]["fabrication_status"], "READY_FOR_3D_PRINT")


if __name__ == "__main__":
    unittest.main()
