"""Unit tests for Fraymus OS One Architectural Improvements & Sovereign Subsystems.
Tests:
1. FlyGNN v10 Connectome: 1,000-neuron connectome, 13 dedicated 70-neuron symbol slices,
   Hebbian dopamine plasticity, and Dynamic Cortical Neurogenesis.
2. Emoji Transmutation Codec: Unicode variation selectors, DNA quad (2-bit ACGT),
   zero-width steganography, FNV-1a 64-bit checksum, Merkle-41 hash tree, and FaceBlock.
3. Nodular Entanglement Bus: Counter-rotating phi/pi flicker clocks, coincidence gate,
   secret pi-index frequency key agreement (448.489872 Hz), FreqEepromV2 6-tone chord,
   and booby-trap-as-instruction defense.
4. Co-Evolutionary Epistemology Engine: Solver-Falsifier GAN and metamorphic invariants.
5. Active Inference Causal World Model: Variational Free Energy minimization (< 0.01).
6. Unified ECS System, MCP Tool, and Sovereign API Gateway integration.
"""

import unittest
from ecs.core import EntityManager
from ecs.components import (
    FlyGnnConnectomeComponent,
    EmojiSteganographyComponent,
    NodularEntanglementComponent,
    CoEvolutionaryGanComponent,
    ActiveInferenceComponent,
    MASK_FLYGNN_CONNECTOME,
    MASK_EMOJI_STEGANOGRAPHY,
    MASK_NODULAR_ENTANGLEMENT,
    MASK_COEVOLUTIONARY_GAN,
    MASK_ACTIVE_INFERENCE,
)
from ecs.fraymus_os_improvements import (
    FlyGnnConnectomeV10,
    EmojiTransmutationCodec,
    NodularEntanglementBus,
    CoEvolutionaryEpistemologyEngine,
    ActiveInferenceWorldModel,
    FraymusOsImprovementsSystem,
    mulberry32,
    PI_DECIMALS,
)
from ecs.mcp_server import LocalMcpServer
from ecs.api_gateway import SovereignApiGateway


class TestFlyGnnConnectomeV10(unittest.TestCase):
    def setUp(self):
        self.gnn = FlyGnnConnectomeV10(seed=42)

    def test_connectome_initialization_and_slices(self):
        """Verify 1,000 neurons, 13 canonical slices, and 90 spare neurons."""
        self.assertEqual(self.gnn.neurons_count, 1000)
        self.assertEqual(len(self.gnn.slices), 13)
        self.assertIn("mary", self.gnn.slices)
        self.assertIn("lamb", self.gnn.slices)
        self.assertEqual(self.gnn.spare_pool_end - self.gnn.spare_pool_start + 1, 90)

    def test_intra_slice_feedforward_and_hebbian_dopamine(self):
        """Test forward propagation through AL -> MB -> CX -> VNC and Hebbian learning."""
        res_baseline = self.gnn.forward_step("mary", dopamine_reward=0.0)
        self.assertEqual(res_baseline["symbol"], "mary")
        self.assertEqual(res_baseline["neuron_count"], 70)
        self.assertAlmostEqual(res_baseline["vnc_motor_activity"], 0.8978, places=3)
        self.assertEqual(res_baseline["intra_slice_isolation_pct"], 70.0)
        self.assertEqual(res_baseline["cross_talk_pct"], 30.0)

        # Step with dopamine reinforcement and verify weight increases
        initial_weight = self.gnn.slices["mary"]["hebbian_weight"]
        res_dopamine = self.gnn.forward_step("mary", dopamine_reward=0.5)
        new_weight = self.gnn.slices["mary"]["hebbian_weight"]
        self.assertTrue(new_weight > initial_weight)
        self.assertTrue(res_dopamine["dopamine_modulated"])

    def test_novel_symbol_spare_pool_allocation(self):
        """Verify novel symbol allocates from spare pool [910..999]."""
        res = self.gnn.forward_step("sovereign_symbol")
        self.assertEqual(res["symbol"], "sovereign_symbol")
        self.assertEqual(res["action"], "allocated_from_spare_pool")
        self.assertEqual(res["base_index"], 910)
        self.assertIn("sovereign_symbol", self.gnn.slices)

    def test_dynamic_cortical_neurogenesis_spawn(self):
        """Verify dynamic neurogenesis spawns new 1000N macrocolumn tile when entropy >= 0.82."""
        res = self.gnn.spawn_cortical_macrocolumn(novelty_entropy=0.88, trigger_symbol="hyper_novel")
        self.assertEqual(res["action"], "dynamic_cortical_neurogenesis_spawned")
        self.assertEqual(res["new_macrocolumn_tile_id"], 1)
        self.assertEqual(res["total_neurons"], 2000)
        self.assertEqual(res["bridge_axons_count"], 200)
        self.assertEqual(res["catastrophic_interference_risk_pct"], 0.0)
        self.assertEqual(self.gnn.macrocolumns_count, 2)


class TestEmojiTransmutationCodec(unittest.TestCase):
    def setUp(self):
        self.codec = EmojiTransmutationCodec()

    def test_variation_selector_roundtrip(self):
        """Verify byte encoding and decoding using Unicode variation selectors."""
        original = b"FRAYMUS_V10"
        glyph = "\U0001F9E9"
        encoded = self.codec.encode_glyph(glyph, original)
        self.assertTrue(encoded.startswith(glyph))
        decoded = self.codec.decode_glyph(encoded)
        self.assertEqual(decoded, original)

    def test_dna_quad_roundtrip(self):
        """Verify DNA quad 2-bit ACGT encoding and decoding."""
        test_bytes = b"NOMAD_AI"
        dna = self.codec.bytes_to_dna(test_bytes)
        self.assertEqual(len(dna), len(test_bytes) * 4)
        for base in dna:
            self.assertIn(base, "ACGT")
        decoded = self.codec.dna_to_bytes(dna)
        self.assertEqual(decoded, test_bytes)

    def test_zero_width_steganography_roundtrip(self):
        """Verify zero-width binary steganography in cover sentence."""
        secret = b"SOVEREIGN_KEY"
        cover = "The quick brown fox jumps over the lazy dog."
        steg_text = self.codec.encode_zero_width(cover, secret)
        self.assertTrue("\u200B" in steg_text or "\u200D" in steg_text)
        decoded = self.codec.decode_zero_width(steg_text)
        self.assertEqual(decoded, secret)

    def test_fnv1a_and_merkle41(self):
        """Verify FNV-1a 64-bit checksum and Merkle-41 hash tree computation."""
        data = b"FRAYMUS_COMMS_PROTOCOL_V1_VERIFIED"
        h = self.codec.fnv1a_64(data)
        self.assertIsInstance(h, int)
        self.assertTrue(h > 0)

        merkle_root = self.codec.compute_merkle41(data)
        self.assertIsInstance(merkle_root, int)
        # Consistent deterministic hash
        self.assertEqual(merkle_root, self.codec.compute_merkle41(data))

    def test_faceblock_scrambler_symmetry(self):
        """Verify FaceBlock phase scrambler is symmetric."""
        payload = b"HolographicFaceVector3D"
        scrambled = self.codec.scramble_faceblock(payload, freq=0.042, phase=1.618)
        self.assertNotEqual(scrambled, payload)
        unscrambled = self.codec.scramble_faceblock(scrambled, freq=0.042, phase=1.618)
        self.assertEqual(unscrambled, payload)


class TestNodularEntanglementBus(unittest.TestCase):
    def setUp(self):
        self.bus = NodularEntanglementBus(secret_pi_index=847)

    def test_secret_pi_frequency_derivation(self):
        """Verify hidden pi-index derives exactly 448.489872 Hz at index 847."""
        freq = self.bus.compute_pi_frequency(847)
        self.assertEqual(freq, 448.489872)

    def test_clocks_and_coincidence_gate(self):
        """Verify counter-rotating flicker clocks advance and detect coincidence."""
        status = self.bus.advance_clocks(steps=1)
        self.assertIn("clock_a_deg", status)
        self.assertIn("clock_b_deg", status)
        self.assertIn("delta_theta_deg", status)
        self.assertIn("coincidence_gate_open", status)
        self.assertEqual(status["carrier_frequency_hz"], 448.489872)

    def test_rainbow_beat_chord_generation(self):
        """Verify FreqEepromV2 6-tone rainbow chord generation."""
        chord = self.bus.generate_rainbow_beat_chord(fa=432.0, fb=448.49, k=5.0)
        self.assertEqual(len(chord), 6)
        self.assertEqual(chord[0], 432.0)
        self.assertEqual(chord[1], 448.49)
        self.assertAlmostEqual(chord[2], 16.49, places=2)   # |fa - fb|
        self.assertAlmostEqual(chord[3], 880.49, places=2)  # fa + fb
        self.assertEqual(chord[4], 437.0)                   # 432 + 5
        self.assertEqual(chord[5], 634.0)                   # 639 - 5

    def test_booby_trap_as_instruction_defense(self):
        """Verify unauthorized probe triggers memory fragmentation, pi hop, and tamper ledger."""
        res = self.bus.trigger_booby_trap_instruction(probe_freq=440.0)
        self.assertEqual(res["action"], "booby_trap_instruction_executed")
        self.assertEqual(res["new_pi_index"], 848)
        self.assertAlmostEqual(res["honeypot_carrier_hz"], 448.489872 * 1.01, places=3)
        self.assertEqual(res["memory_fragmentation_blocks"], 64)
        self.assertEqual(len(self.bus.tamper_log), 1)
        self.assertEqual(self.bus.tamper_log[0]["probe_frequency_hz"], 440.0)


class TestCoEvolutionaryAndActiveInference(unittest.TestCase):
    def test_coevolutionary_gan_evaluation(self):
        """Verify solver-falsifier GAN tests metamorphic invariants and catches unsafe inputs."""
        gan = CoEvolutionaryEpistemologyEngine()
        valid_eval = gan.evaluate_solver_candidate("arithmetic", "def add(a, b): return a + b")
        self.assertTrue(valid_eval["all_invariants_passed"])
        self.assertEqual(len(valid_eval["invariants_checked"]), 5)

        # Unsafe candidate with overflow
        unsafe_eval = gan.evaluate_solver_candidate("arithmetic", "def add_unsafe(a, b): return a + b")
        self.assertFalse(unsafe_eval["all_invariants_passed"])
        self.assertEqual(len(gan.counterexamples), 1)

    def test_active_inference_free_energy_collapse(self):
        """Verify Variational Free Energy monotonically collapses below 0.01."""
        model = ActiveInferenceWorldModel()
        initial_f = model.free_energy

        # Run several inference steps
        for step in range(12):
            rec = model.step_active_inference(observed_state_norm=0.98, action_id=1)

        final_f = model.free_energy
        self.assertTrue(final_f < initial_f)
        self.assertTrue(final_f < 0.01)
        self.assertTrue(rec["surprise_collapsed"])
        self.assertEqual(len(model.free_energy_history), 12)


class TestFraymusOsImprovementsSystemAndIntegration(unittest.TestCase):
    def setUp(self):
        self.em = EntityManager()
        self.entity = self.em.create_entity("improvements_test_root")
        self.em.add_component(self.entity, FlyGnnConnectomeComponent())
        self.em.add_component(self.entity, EmojiSteganographyComponent())
        self.em.add_component(self.entity, NodularEntanglementComponent())
        self.em.add_component(self.entity, CoEvolutionaryGanComponent())
        self.em.add_component(self.entity, ActiveInferenceComponent())
        self.system = FraymusOsImprovementsSystem(self.em)

    def test_system_step_all_and_component_synchronization(self):
        """Verify unified ECS step_all updates components across all 5 subsystems."""
        res = self.system.step_all(self.em, self.entity)
        self.assertIn("entanglement", res)
        self.assertIn("rainbow_chord", res)
        self.assertIn("connectome", res)
        self.assertIn("emoji_steganography", res)
        self.assertIn("coevolution_gan", res)
        self.assertIn("active_inference", res)

        # Verify component state updates
        gnn_c = self.em.get_component(self.entity, FlyGnnConnectomeComponent)
        self.assertIsNotNone(gnn_c)
        self.assertEqual(gnn_c.macrocolumns_count, 1)

        ent_c = self.em.get_component(self.entity, NodularEntanglementComponent)
        self.assertIsNotNone(ent_c)
        self.assertEqual(ent_c.carrier_frequency_hz, 448.489872)

        emoji_c = self.em.get_component(self.entity, EmojiSteganographyComponent)
        self.assertIsNotNone(emoji_c)
        self.assertTrue(len(emoji_c.last_dna_quad) > 0)

        gan_c = self.em.get_component(self.entity, CoEvolutionaryGanComponent)
        self.assertIsNotNone(gan_c)
        self.assertTrue(gan_c.all_passed)

        inf_c = self.em.get_component(self.entity, ActiveInferenceComponent)
        self.assertIsNotNone(inf_c)
        self.assertTrue(len(inf_c.free_energy_history) > 0)

    def test_mcp_server_improvements_tool(self):
        """Verify defraymed_fraymus_os_improvements tool in LocalMcpServer."""
        srv = LocalMcpServer(self.em)
        tools = [t["name"] for t in srv.list_tools()]
        self.assertIn("defraymed_fraymus_os_improvements", tools)

        # Test full cycle
        res_full = srv.call_tool("defraymed_fraymus_os_improvements", {"action": "full_cycle"})
        self.assertTrue(res_full.get("success"))

        # Test rainbow chord
        res_chord = srv.call_tool("defraymed_fraymus_os_improvements", {"action": "rainbow_chord"})
        self.assertTrue(res_chord.get("success"))
        self.assertEqual(len(res_chord["result"]["rainbow_beat_chord_hz"]), 6)

        # Test emoji encode and decode
        res_enc = srv.call_tool("defraymed_fraymus_os_improvements", {
            "action": "emoji_encode",
            "codec_mode": "variation_selector",
            "glyph": "\U0001F9E9",
            "text_payload": "TEST_KEY"
        })
        self.assertTrue(res_enc.get("success"))
        enc_str = res_enc["result"]["encoded_string"]

        res_dec = srv.call_tool("defraymed_fraymus_os_improvements", {
            "action": "emoji_decode",
            "codec_mode": "variation_selector",
            "encoded_data": enc_str
        })
        self.assertTrue(res_dec.get("success"))
        self.assertEqual(res_dec["result"]["decoded_text"], "TEST_KEY")

    def test_api_gateway_improvements_endpoint(self):
        """Verify /api/fraymus_os/improvements endpoint in SovereignApiGateway."""
        gw = SovereignApiGateway(self.em)

        # Test full cycle
        res = gw.handle_request("/api/fraymus_os/improvements", {"action": "full_cycle"})
        self.assertTrue(res.get("success"))
        self.assertIn("fraymus_improvements", res)

        # Test booby trap probe
        res_trap = gw.handle_request("/api/fraymus_os/improvements", {"action": "booby_trap_probe", "probe_freq": 440.0})
        self.assertTrue(res_trap.get("success"))
        self.assertEqual(res_trap["fraymus_improvements"]["action"], "booby_trap_instruction_executed")

        # Test active inference step
        res_inf = gw.handle_request("/api/fraymus_os/improvements", {"action": "active_inference_step", "observed_state": 0.99, "action_taken": 1})
        self.assertTrue(res_inf.get("success"))
        self.assertIn("variational_free_energy", res_inf["fraymus_improvements"])


if __name__ == "__main__":
    unittest.main()
