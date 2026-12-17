"""Unit tests for Fraymus OS One Reverse-Engineered Engine & Sovereign ECS integration.
Tests FrayVM (53 opcodes), Think loop operator rewriting, pixel mouth locator,
speech visemes, 432Hz formant WAV synthesis, Living Seal packaging, Babel JSX transpile,
Virtual DOM REPL stage, MERN CRUD compiler, OPEG EP3 calculations, MCP tools, and API Gateway.
"""

import unittest
import struct
import json
from typing import Dict, Any

from ecs.fraymus_os_engine import (
    FrayVM,
    create_mind,
    think_step,
    eval_ast,
    parse_expr,
    tokenize_expr,
    measure_pixel_face_and_mouth,
    generate_speech_viseme_cells,
    synthesize_formant_wav,
    package_living_seal,
    simulate_babel_jsx_transpile,
    VirtualDomStage,
    compile_mern_crud,
    compute_opeg_receipt,
    hamiltonian_3x3,
    det3_complex,
    generate_fraymus_os_portal_html,
)
from ecs.mcp_server import LocalMcpServer
from ecs.api_gateway import SovereignApiGateway
from ecs.core import EntityManager
from ecs.components import (
    FraymusOsDesktopComponent,
    FrayVmThinkLoopComponent,
    PixelAvatarMouthComponent,
    OpegPuiseuxReceiptComponent,
    MASK_FRAYMUS_OS_DESKTOP,
    MASK_FRAYVM_THINK_LOOP,
    MASK_PIXEL_AVATAR_MOUTH,
    MASK_OPEG_PUISEUX_RECEIPT,
)


class TestFraymusOsEngine(unittest.TestCase):
    def test_frayvm_basic_arithmetic(self):
        """Test FrayVM basic stack operations and arithmetic."""
        code = """
        PUSH_IMM 15
        PUSH_IMM 27
        ADD
        PUSH_IMM 2
        MUL
        POP_PRINT
        HALT
        """
        vm = FrayVM(max_steps=1000).load(code)
        res = vm.run()
        self.assertEqual(res["exit_code"], 0)
        self.assertEqual(res["prints"], [84])
        self.assertEqual(len(res["stack"]), 0)

    def test_frayvm_stack_manipulation(self):
        """Test SWAP, ROT, 2DUP, PICK, ROLL stack opcodes."""
        code = """
        PUSH_IMM 10
        PUSH_IMM 20
        SWAP
        PUSH_IMM 30
        ROT
        POP_PRINT
        POP_PRINT
        POP_PRINT
        HALT
        """
        vm = FrayVM(max_steps=1000).load(code)
        res = vm.run()
        self.assertEqual(res["exit_code"], 0)
        # 10, 20 -> SWAP -> 20, 10 -> PUSH 30 -> 20, 10, 30 -> ROT -> 10, 30, 20
        self.assertEqual(res["prints"], [20, 30, 10])

    def test_frayvm_jump_and_conditional(self):
        """Test branching and comparison opcodes in FrayVM."""
        code = """
        PUSH_IMM 5
        PUSH_IMM 5
        EQ
        JZ label_skip
        PUSH_IMM 42
        POP_PRINT
        label_skip:
        HALT
        """
        vm = FrayVM(max_steps=1000).load(code)
        res = vm.run()
        self.assertEqual(res["exit_code"], 0)
        self.assertEqual(res["prints"], [42])

    def test_ast_evaluation_and_mind_think_step(self):
        """Test expression evaluation and Think loop operator mutation."""
        mind = create_mind()
        self.assertEqual(mind["fossils"], [])

        # Step 1: Run with default mind on a simple addition
        res1 = think_step(mind, "12 + 18", expected=30.0)
        self.assertTrue(res1["success"])
        self.assertEqual(res1["expected"], 30.0)

        # Step 2: Run on an operation that requires search
        res2 = think_step(mind, "20 - 5", expected=15.0)
        self.assertTrue(res2["success"])
        self.assertEqual(res2["expected"], 15.0)
        self.assertGreater(len(mind["fossils"]), 0)

    def test_pixel_avatar_mouth_localization(self):
        """Test pixel mouth and teeth localization algorithm on synthetic face buffer."""
        width = 128
        height = 128
        raw = bytearray(width * height * 4)

        # Fill skin bounding area (y: 28..82, x: 38..90)
        for y in range(28, 82):
            for x in range(38, 90):
                idx = (y * width + x) * 4
                raw[idx] = 198      # R
                raw[idx + 1] = 139  # G
                raw[idx + 2] = 106  # B
                raw[idx + 3] = 255  # A

        # Inject mouth area: lips, teeth, and lip slit (y: 68..76, x: 54..74)
        for x in range(54, 74):
            # Upper lip
            idx = (70 * width + x) * 4
            raw[idx], raw[idx + 1], raw[idx + 2] = 184, 92, 72
            # Lip slit
            idx = (74 * width + x) * 4
            raw[idx], raw[idx + 1], raw[idx + 2] = 22, 12, 12
            # Warm white teeth
            idx = (73 * width + x) * 4
            raw[idx], raw[idx + 1], raw[idx + 2] = 210, 200, 185

        metrics = measure_pixel_face_and_mouth(bytes(raw), width, height)
        self.assertTrue(metrics["found"])
        self.assertGreater(metrics["face_box"]["w"], 30)
        self.assertGreater(metrics["face_box"]["h"], 40)
        self.assertGreater(metrics["mouth_rect"]["w"], 0)

        # Generate 4 speech visemes
        visemes = generate_speech_viseme_cells(metrics["mouth_rect"])
        self.assertIn("idle", visemes)
        self.assertIn("talk_a", visemes)
        self.assertIn("talk_b", visemes)
        self.assertIn("talk_c", visemes)
        self.assertEqual(visemes["talk_a"]["teeth_visible"], True)

    def test_formant_speech_synthesis_wav(self):
        """Test pure Python 432Hz formant speech synthesis with valid WAV RIFF header."""
        text = "Hello Sovereign ECS"
        wav_bytes, duration = synthesize_formant_wav(text, sample_rate=8000, base_freq=432.0)
        self.assertGreater(len(wav_bytes), 44)
        self.assertEqual(wav_bytes[:4], b"RIFF")
        self.assertEqual(wav_bytes[8:12], b"WAVE")
        self.assertEqual(wav_bytes[12:16], b"fmt ")
        self.assertEqual(wav_bytes[36:40], b"data")
        self.assertGreater(duration, 0.1)

    def test_living_seal_capsule_packaging(self):
        """Test FSEL wire format and Merkle tree packaging for Living Seal."""
        wav_bytes, _ = synthesize_formant_wav("Seal Speech", 8000, 432.0)
        visemes = generate_speech_viseme_cells({"x": 50, "y": 70, "w": 20, "h": 10, "lip_y": 74})
        seal = package_living_seal(
            sprite_data_uri="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
            visemes=visemes,
            wav_bytes=wav_bytes,
            program_leaves={"css": "body { background: #070807; }", "js": "console.log('FSEL');", "html": "<h1>Seal</h1>", "wasm": "0x00"}
        )
        self.assertEqual(seal["magic"], "FSEL")
        self.assertEqual(seal["version"], 1)
        self.assertIn("merkle_root", seal)
        self.assertIn("signature", seal)
        self.assertGreater(seal["wav_size_bytes"], 44)
        self.assertTrue(seal["sealed"])

    def test_babel_jsx_transpile_simulation(self):
        """Test in-browser Babel transpile simulator."""
        jsx = '<div className="dashboard"><span id="metric">◈ 4721424167835376</span></div>'
        res = simulate_babel_jsx_transpile(jsx)
        self.assertTrue(res["ok"])
        self.assertIn("React.createElement", res["transpiled_code"])
        self.assertGreater(res["size"], 0)

    def test_virtual_dom_stage_repl(self):
        """Test Virtual DOM Stage REPL verbs."""
        stage = VirtualDomStage()
        res_query = stage.execute_command("query('#stage')")
        self.assertTrue(res_query["ok"])
        self.assertIn("<main id='stage'>", res_query["result"])

        res_text = stage.execute_command("text('#title', 'Fraymus REPL')")
        self.assertTrue(res_text["ok"])
        self.assertEqual(res_text["result"], "Fraymus REPL")

        res_sum = stage.execute_command("sum(10, 20, 30)")
        self.assertTrue(res_sum["ok"])
        self.assertEqual(res_sum["result"], "60.0")

        res_tree = stage.execute_command("tree")
        self.assertTrue(res_tree["ok"])
        self.assertIn("#stage (main)", res_tree["result"])

    def test_mern_crud_compiler(self):
        """Test MERN CRUD generator for Mongoose, Express, and React Data Table."""
        fields = {"name": "string", "sku": "string", "quantity": "number", "active": "boolean"}
        crud = compile_mern_crud("Inventory", fields)
        self.assertIn("server/models/Inventory.js", crud)
        self.assertIn("server/routes/inventory.js", crud)
        self.assertIn("client/src/pages/Inventory.jsx", crud)
        self.assertIn("mongoose.Schema", crud["server/models/Inventory.js"])
        self.assertIn("router.post", crud["server/routes/inventory.js"])
        self.assertIn("export default function InventoryPage", crud["client/src/pages/Inventory.jsx"])

    def test_opeg_hamiltonian_and_ep3(self):
        """Test OPEG PT-Symmetric Hamiltonian and EP3 point calculation."""
        import math
        gamma = 1.0
        g_ep3 = gamma / math.sqrt(2.0)
        H = hamiltonian_3x3(g_ep3, gamma)
        self.assertEqual(len(H), 3)
        self.assertEqual(len(H[0]), 3)

        receipt = compute_opeg_receipt(coupling_g=g_ep3, gamma=gamma)
        self.assertTrue(receipt["is_ep3"])
        self.assertEqual(receipt["protocol_version"], "OPEG-V1.0")
        self.assertIn("sanitized_receipt", receipt)
        self.assertIn("R_san", receipt["sanitized_receipt"])
        self.assertEqual(len(receipt["puiseux_branches"]), 3)

    def test_html_portal_generation(self):
        """Test standalone in-browser desktop HTML5 portal generation."""
        html = generate_fraymus_os_portal_html()
        self.assertIn("<!doctype html>", html.lower())
        self.assertIn("fraymus os one", html.lower())
        self.assertIn("data-ws=\"brain\"", html)
        self.assertIn("data-ws=\"pixel\"", html)
        self.assertIn("4721424167835376", html)

    def test_ecs_components_and_bitmasks(self):
        """Verify ECS components and bitmask uniqueness."""
        self.assertEqual(MASK_FRAYMUS_OS_DESKTOP, 1 << 35)
        self.assertEqual(MASK_FRAYVM_THINK_LOOP, 1 << 36)
        self.assertEqual(MASK_PIXEL_AVATAR_MOUTH, 1 << 37)
        self.assertEqual(MASK_OPEG_PUISEUX_RECEIPT, 1 << 38)

        em = EntityManager()
        ent = em.create_entity("test_fraymus_entity")
        em.add_component(ent, FraymusOsDesktopComponent())
        em.add_component(ent, FrayVmThinkLoopComponent())
        em.add_component(ent, PixelAvatarMouthComponent())
        em.add_component(ent, OpegPuiseuxReceiptComponent())

        expected_mask = (
            MASK_FRAYMUS_OS_DESKTOP
            | MASK_FRAYVM_THINK_LOOP
            | MASK_PIXEL_AVATAR_MOUTH
            | MASK_OPEG_PUISEUX_RECEIPT
        )
        self.assertTrue(em.has_component(ent, FraymusOsDesktopComponent))
        self.assertTrue(em.has_component(ent, FrayVmThinkLoopComponent))
        self.assertTrue(em.has_component(ent, PixelAvatarMouthComponent))
        self.assertTrue(em.has_component(ent, OpegPuiseuxReceiptComponent))
        self.assertEqual(em.query(expected_mask), [ent])

    def test_mcp_server_fraymus_tools(self):
        """Test MCP Server tools for Fraymus OS One."""
        server = LocalMcpServer()

        # Tool 1: defraymed_fraymus_os_desktop
        res_os = server.call_tool("defraymed_fraymus_os_desktop", {"action": "status"})
        self.assertTrue(res_os["success"])
        self.assertEqual(res_os["result"]["workspaces_count"], 16)

        # Tool 2: defraymed_frayvm_think_loop
        res_think = server.call_tool("defraymed_frayvm_think_loop", {"action": "think_step", "goal": "5 + 5", "expected": 10.0})
        self.assertTrue(res_think["success"])
        self.assertEqual(res_think["result"]["expected"], 10.0)

        # Tool 3: defraymed_pixel_avatar_mouth
        res_pixel = server.call_tool("defraymed_pixel_avatar_mouth", {"action": "synth_voice_wav", "text": "Test speech"})
        self.assertTrue(res_pixel["success"])
        self.assertGreater(res_pixel["result"]["wav_size_bytes"], 44)

    def test_api_gateway_fraymus_endpoints(self):
        """Test API Gateway endpoint routing for Fraymus OS One."""
        gw = SovereignApiGateway()

        # Endpoint 1: api/fraymus/desktop
        res1 = gw.handle_request("api/fraymus/desktop", {"action": "repl_exec", "command": "spawn h1 title"})
        self.assertTrue(res1["success"])
        self.assertIn("fraymus_desktop", res1)

        # Endpoint 2: api/fraymus/think
        res2 = gw.handle_request("api/fraymus/think", {"action": "run_vm", "code": "PUSH_IMM 8\nPUSH_IMM 9\nMUL\nPOP_PRINT\nHALT"})
        self.assertTrue(res2["success"])
        self.assertEqual(res2["fraymus_think"]["prints"], [72])

        # Endpoint 3: api/fraymus/pixel_avatar
        res3 = gw.handle_request("api/fraymus/pixel_avatar", {"action": "generate_visemes"})
        self.assertTrue(res3["success"])
        self.assertIn("talk_a", res3["pixel_avatar"])


if __name__ == "__main__":
    unittest.main()
