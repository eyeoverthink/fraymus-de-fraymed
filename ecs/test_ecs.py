"""
Unit Tests for DE-FRAYMED ECS
Verifies Entity-Component System, Hebbian Learning, FlyGNN, Councils, and Provenance Receipts.
"""

import unittest
from ecs.core import EntityManager, Entity, SynapsePacket, SynapseBus
from ecs.components import (
    IdentityComponent,
    PsychologicalComponent,
    TraitVectorComponent,
    HebbianMemoryComponent,
    FlyGNNBrainComponent,
    ModelBindingComponent,
    ReceiptLedgerComponent,
    MicroEmotionComponent,
    EmpatheticGroundingComponent,
    ObsidianVaultComponent,
    RadarWobbleComponent,
    SharedMemoryComponent,
    ContentHarvesterComponent,
    MediaCreationComponent,
    SoftwareHardwareSpecComponent,
)
from ecs.systems import (
    IntentRouterSystem,
    HebbianLearningSystem,
    BabelTranslationSystem,
    FlyGNNNeuromorphicSystem,
    CouncilDeliberationSystem,
    ProvenanceReceiptSystem,
    MicroEmotionalDetectionSystem,
    EmpatheticContinuitySystem,
    ObsidianVaultLedgerSystem,
    RadarWobbleSystem,
)
from ecs.shared_memory import SharedMemorySystem
from ecs.content_tools import UniversalContentSystem, UniversalCreationSystem
from ecs.mcp_server import LocalMcpServer
from ecs.api_gateway import SovereignApiGateway


class TestDeFraymedECS(unittest.TestCase):

    def setUp(self):
        self.em = EntityManager()

    def test_entity_manager_bitmask_query(self):
        ent = self.em.create_entity()
        self.em.add_component(ent, IdentityComponent(name="TestAgent", slug="test-agent", archetype="Architect"))
        self.em.add_component(ent, ModelBindingComponent())

        # Test query for identity
        matches = self.em.query(IdentityComponent.BITMASK)
        self.assertIn(ent, matches)

        # Test query for composite mask
        both_mask = IdentityComponent.BITMASK | ModelBindingComponent.BITMASK
        self.assertIn(ent, self.em.query(both_mask))

        # Test query for missing component
        self.assertEqual(len(self.em.query(HebbianMemoryComponent.BITMASK)), 0)

    def test_intent_router_system(self):
        router = IntentRouterSystem()
        
        res_studio = router.route_intent("Render a 3D PBR showroom with visemes")
        self.assertEqual(res_studio["target"], "STUDIO")

        res_agency = router.route_intent("Route council intent to agent mesh with ledger verification")
        self.assertEqual(res_agency["target"], "AGENCY")

        res_hybrid = router.route_intent("Dispatch show.json to studio from agency")
        self.assertEqual(res_hybrid["target"], "HYBRID_HANDOFF")

    def test_hebbian_learning_and_babel_prediction(self):
        ent = self.em.create_entity()
        hebb = HebbianMemoryComponent()
        self.em.add_component(ent, hebb)

        learn_sys = HebbianLearningSystem()
        babel_sys = BabelTranslationSystem()

        # Teach initial words
        learn_sys.teach_word(self.em, ent, "fire", "🔥", "move_hand")
        learn_sys.teach_word(self.em, ent, "hand", "✋", "move_hand")
        learn_sys.teach_word(self.em, ent, "rain", "🌧💧", "wet")

        # Initial prediction
        pred = babel_sys.predict(self.em, ent, "fire hand")
        self.assertEqual(pred["best"], "move_hand")
        self.assertGreater(pred["confidence"], 0.8)

        # Teach correction with semantic borrowing: "storm" shares 💧 with "rain"
        learn_sys.teach_word(self.em, ent, "storm", "⛈🌧💧💨", "")
        learn_sys.teach_correction(self.em, ent, "storm", "wet")

        # Predict with borrowed token
        pred_storm = babel_sys.predict(self.em, ent, "storm cloud")
        self.assertEqual(pred_storm["best"], "wet")
        self.assertGreater(pred_storm["confidence"], 0.4)

    def test_flygnn_connectome_step(self):
        ent = self.em.create_entity()
        brain = FlyGNNBrainComponent()
        self.em.add_component(ent, brain)

        fly_sys = FlyGNNNeuromorphicSystem()
        initial_coherence = brain.coherence

        res = fly_sys.step(self.em, ent, "fire")
        self.assertEqual(res["step"], 1)
        self.assertGreaterEqual(res["coherence"], initial_coherence)
        self.assertGreater(res["active_vnc_motor_neurons"], 0)

    def test_council_deliberation(self):
        # Create Ezra
        ezra = self.em.create_entity("ezra")
        self.em.add_component(ezra, IdentityComponent(name="Ezra Morales-Kwan", slug="ezra-morales-kwan", archetype="Architect"))
        self.em.add_component(ezra, PsychologicalComponent(
            genius="Silicon-to-pixel architecture",
            voice="zero-bloat",
            hook="decapped Intel 4004",
            secret="tuning one toggle",
            leak="touching glass",
            contradiction="obsesses over one detail",
            kill_switch="Would this still work if we deleted 80% of it?",
            council_role="Chief Architect"
        ))
        self.em.add_component(ezra, TraitVectorComponent(rigor=96, skepticism=88))

        # Create Dev
        dev = self.em.create_entity("dev")
        self.em.add_component(dev, IdentityComponent(name="Devin 'Dev' Brooks", slug="dev-brooks", archetype="Friction-Hunter"))
        self.em.add_component(dev, PsychologicalComponent(
            genius="Mass-market clarity",
            voice="bus-tested",
            hook="cracked Android at 6%",
            secret="hides difficulty",
            leak="stopwatch counting",
            contradiction="makes things easy for strangers",
            kill_switch="Can a stranger do it in 3s on a moving bus?",
            council_role="Common Appeal"
        ))
        self.em.add_component(dev, TraitVectorComponent(rigor=72, skepticism=72))

        council = CouncilDeliberationSystem()
        delib = council.deliberate(self.em, [ezra, dev], "Deploy new offline neural cache")
        self.assertEqual(len(delib["opinions"]), 2)
        self.assertIn("Ezra Morales-Kwan", delib["opinions"][0]["persona"])
        self.assertIn("KillSwitch Test", delib["opinions"][0]["verdict"])
        self.assertGreater(delib["avg_rigor"], 80.0)

    def test_provenance_receipt_system(self):
        ent = self.em.create_entity()
        ledger = ReceiptLedgerComponent()
        self.em.add_component(ent, ledger)

        prov = ProvenanceReceiptSystem()
        receipt = prov.issue_receipt(self.em, ent, "show_manifest.json", b'{"show": "Nomad Pilot"}', status="SHIP")

        self.assertEqual(receipt.status, "SHIP")
        self.assertEqual(receipt.asset_name, "show_manifest.json")
        self.assertTrue(receipt.sha256)
        self.assertTrue(receipt.signature.startswith("ed25519:"))
        self.assertEqual(len(ledger.receipts), 1)

    def test_synapse_bus(self):
        bus = SynapseBus()
        received = []

        bus.subscribe("EVENT", lambda p: received.append(p))
        pkt = SynapsePacket(source="KAI", destination="VEX", packet_type="EVENT", payload={"action": "CAPTURE_FRAME"})
        bus.send(pkt)
        bus.broadcast(pkt)

        self.assertEqual(len(received), 1)
        self.assertEqual(received[0].payload["action"], "CAPTURE_FRAME")
        flushed = bus.flush()
        self.assertEqual(len(flushed), 1)

    def test_micro_emotional_detection(self):
        ent = self.em.create_entity()
        emo = MicroEmotionComponent()
        self.em.add_component(ent, emo)

        detector = MicroEmotionalDetectionSystem()

        # 1. Pure Joy detection
        res_joy = detector.detect(self.em, ent, "I am so happy, excited, and joyful today! 😊")
        self.assertEqual(res_joy["primary"], "joy")
        self.assertGreater(res_joy["confidence"], 0.4)
        self.assertGreater(res_joy["sentiment"], 0.3)
        self.assertGreater(res_joy["intensity"], 0.2)
        self.assertFalse(res_joy["sarcasm"])

        # 2. Negation Inversion: "not happy" -> sadness
        res_neg = detector.detect(self.em, ent, "I am not happy, really disappointed and down")
        self.assertEqual(res_neg["primary"], "sadness")

        # 3. Sarcasm detection: "yeah right, just wonderful"
        res_sarcasm = detector.detect(self.em, ent, "Yeah right, just wonderful news")
        self.assertTrue(res_sarcasm["sarcasm"])
        self.assertGreater(res_sarcasm["scores"]["surprise"], 1.0)

        # 4. ALL-CAPS and punctuation intensity boost
        res_caps = detector.detect(self.em, ent, "I AM LIVID AND EXTREMELY FURIOUS!!!")
        self.assertEqual(res_caps["primary"], "anger")
        self.assertGreater(res_caps["intensity"], 0.6)

    def test_empathetic_grounding_and_continuity(self):
        ent = self.em.create_entity()
        emo = MicroEmotionComponent()
        grounding = EmpatheticGroundingComponent()
        self.em.add_component(ent, emo)
        self.em.add_component(ent, grounding)

        detector = MicroEmotionalDetectionSystem()
        empathy = EmpatheticContinuitySystem()

        # Step 1: Intense anxiety spike triggers box breathing
        detector.detect(self.em, ent, "I AM SO ANXIOUS AND STRESSED AND OVERTHINKING THE DEADLINE!!!")
        res1 = empathy.generate_response(self.em, ent, "I AM SO ANXIOUS AND STRESSED AND OVERTHINKING THE DEADLINE!!!")
        self.assertTrue(res1["grounding_triggered"])
        self.assertIn("box breathing", res1["response"])
        self.assertEqual(grounding.active_technique, "box_breathing")

        # Step 1b: Intense fear spike triggers frame rewind
        detector.detect(self.em, ent, "I AM TERRIFIED AND SCARED OF THE SHIPMENT FAILING!!!")
        res_fear = empathy.generate_response(self.em, ent, "I AM TERRIFIED AND SCARED OF THE SHIPMENT FAILING!!!")
        self.assertTrue(res_fear["grounding_triggered"])
        self.assertIn("rewind one frame", res_fear["response"])
        self.assertEqual(grounding.active_technique, "frame_rewind")

        # Step 2: Next turn, user follows up with calmer reflection
        detector.detect(self.em, ent, "Now I am reflecting on the architecture proposal")
        res2 = empathy.generate_response(self.em, ent, "Now I am reflecting on the architecture proposal")
        # Should bridge continuity thread from prior trigger
        self.assertIn("Earlier you mentioned", res2["response"])
        self.assertIn(res_fear["current_trigger"], res2["response"])

    def test_obsidian_vault_ledger(self):
        ent = self.em.create_entity()
        emo = MicroEmotionComponent()
        vault = ObsidianVaultComponent()
        ledger = ReceiptLedgerComponent()
        ident = IdentityComponent(name="TestAgent", slug="test-agent", archetype="Architect", did="did:nomad:test-001")
        self.em.add_component(ent, emo)
        self.em.add_component(ent, vault)
        self.em.add_component(ent, ledger)
        self.em.add_component(ent, ident)

        detector = MicroEmotionalDetectionSystem()
        detector.detect(self.em, ent, "I am truly grateful and delighted with these findings")

        receipt_sys = ProvenanceReceiptSystem()
        vault_sys = ObsidianVaultLedgerSystem()

        dialogue = [
            {"role": "user", "time": "12:00:00", "text": "I am truly grateful and delighted with these findings", "result": emo.__dict__},
            {"role": "assistant", "time": "12:00:02", "text": "I am glad to hear that clarity has been reached.", "result": None}
        ]

        note = vault_sys.record_note(self.em, ent, "Clarity Session", dialogue, receipt_system=receipt_sys)
        self.assertIn("model: obsidian-micro v1.0 • micro-ollama", note.markdown_content)
        self.assertIn("fingerprint: did:nomad:test-001", note.markdown_content)
        self.assertIn("primary_emotion: joy", note.markdown_content)
        self.assertTrue(note.receipt_hash)
        self.assertEqual(len(vault.notes), 1)
        self.assertEqual(len(ledger.receipts), 1)

    def test_radar_wobble_animation(self):
        ent = self.em.create_entity()
        emo = MicroEmotionComponent()
        radar = RadarWobbleComponent()
        self.em.add_component(ent, emo)
        self.em.add_component(ent, radar)

        detector = MicroEmotionalDetectionSystem()
        detector.detect(self.em, ent, "I am joyful and full of love! 😊")

        radar_sys = RadarWobbleSystem()
        wobble_res = radar_sys.update_wobble(self.em, ent, timestamp=100.0)

        self.assertEqual(len(wobble_res["wobble_offsets"]), 7)
        self.assertEqual(wobble_res["primary_color"], "#eaff8a") # Joy color
        self.assertGreater(radar.smoothed_scores["joy"], 0.14)

    def test_emotional_modulation_of_hebbian_and_flygnn(self):
        ent = self.em.create_entity()
        hebb = HebbianMemoryComponent()
        brain = FlyGNNBrainComponent()
        emo = MicroEmotionComponent()
        self.em.add_component(ent, hebb)
        self.em.add_component(ent, brain)
        self.em.add_component(ent, emo)

        detector = MicroEmotionalDetectionSystem()
        learn_sys = HebbianLearningSystem()
        fly_sys = FlyGNNNeuromorphicSystem()

        # Step 1: Detect high-intensity emotion
        detector.detect(self.em, ent, "I AM THRILLED AND OVERJOYED BY THIS SUCCESS!!!")
        self.assertGreater(emo.intensity, 0.4)

        # Step 2: Hebbian learning with emotional intensity boost
        learn_sys.teach_word(self.em, ent, "victory", "🏆", "celebrate")
        learn_sys.teach_word(self.em, ent, "victory", "🏆", "celebrate")
        weight_with_emotion = hebb.weights[("victory", "T1")]["celebrate"]
        # Increment with boost (0.025 * (1 + intensity)) > base 0.025
        self.assertGreater(weight_with_emotion, 1.025)

        # Step 3: Neuromorphic stepping with emotional modulation
        res_fly = fly_sys.step(self.em, ent, "victory")
        mb_offset = brain.neuropil_offsets["MB"]
        # Mushroom body associative memory neurons received emotional boost (+0.15 for joy)
        self.assertGreater(brain.activations[mb_offset], 0.20)

    def test_universal_shared_memory_lattice(self):
        ent = self.em.create_entity()
        mem = SharedMemoryComponent()
        self.em.add_component(ent, mem)
        mem_sys = SharedMemorySystem()

        # 1. Store into working memory blackboard
        rec1 = mem_sys.post_blackboard(self.em, ent, "ui_redesign", "Propose 60fps spatial glass tokens", author="vesper")
        self.assertEqual(rec1.category, "working")
        bb = mem_sys.read_blackboard(self.em, ent, "ui_redesign")
        self.assertIn("ui_redesign", bb)
        self.assertEqual(len(bb["ui_redesign"]), 1)

        # 2. Store episodic record
        rec2 = mem_sys.store(self.em, ent, "episodic", "milestone_1", "Shipped hardware spec for Nomad node", author="aria", tags=["hardware", "ship"])
        self.assertEqual(len(mem.episodic_ledger), 1)

        # 3. Store semantic concepts and associative link
        mem_sys.store(self.em, ent, "semantic", "three_js_canvas", "3D PBR WebGL rendering canvas", author="kael", tags=["graphics", "ui"])
        mem_sys.store(self.em, ent, "semantic", "radar_wobble", "7-axis emotional visualizer", author="orion", tags=["ui", "emotion"])
        rel = mem_sys.associate_concepts(self.em, ent, "three_js_canvas", "radar_wobble", relation="visualizes", weight=0.95)
        neighbors = mem_sys.query_semantic_neighbors(self.em, ent, "three_js_canvas")
        self.assertEqual(len(neighbors), 1)
        self.assertEqual(neighbors[0]["neighbor"], "radar_wobble")

        # 4. Hybrid search
        search_res = mem_sys.search(self.em, ent, "spatial glass canvas", top_k=3)
        self.assertGreater(len(search_res), 0)
        self.assertTrue(any("canvas" in r["content"].lower() or "glass" in r["content"].lower() for r in search_res))

    def test_universal_content_ingestion(self):
        ent = self.em.create_entity()
        harvester = ContentHarvesterComponent()
        mem = SharedMemoryComponent()
        self.em.add_component(ent, harvester)
        self.em.add_component(ent, mem)

        content_sys = UniversalContentSystem()
        mem_sys = SharedMemorySystem()

        # Ingest web article
        art = content_sys.ingest_article(
            em=self.em,
            entity=ent,
            url_or_id="https://nomad.org/field-report-42",
            title="Nomad Field Report 42",
            content="Deploying offline micro-controllers across high-altitude telemetry relay stations.",
            source_type="web",
            author="scout_lead",
            tags=["nomad", "telemetry"],
            shared_mem_system=mem_sys,
        )
        self.assertEqual(len(harvester.articles), 1)
        self.assertIn("micro-controllers", art.summary)

        # Ingest book chapter
        chap = content_sys.ingest_book_chapter(
            em=self.em,
            entity=ent,
            book_title="Sovereign Architectures",
            chapter_title="Chapter 1: Zero-Cloud Invariants",
            chapter_index=1,
            text="Every node must function autonomously without requiring remote telemetry or billing bridges.",
            shared_mem_system=mem_sys,
        )
        self.assertIn("Sovereign Architectures", harvester.books)

        # Ingest RSS feed items
        feed_count = content_sys.parse_feed_items(
            em=self.em,
            entity=ent,
            feed_title="Nomad Dispatches",
            items=[
                {"title": "Solar Array Online", "summary": "Full charge achieved in sector 7.", "link": "dispatch://001"},
                {"title": "LoRa Mesh Synchronized", "summary": "12 nodes responding to ping.", "link": "dispatch://002"},
            ],
            shared_mem_system=mem_sys,
        )
        self.assertEqual(feed_count, 2)
        self.assertEqual(len(harvester.articles), 3)

    def test_universal_creation_system(self):
        ent = self.em.create_entity()
        spec_comp = SoftwareHardwareSpecComponent()
        media_comp = MediaCreationComponent()
        self.em.add_component(ent, spec_comp)
        self.em.add_component(ent, media_comp)

        create_sys = UniversalCreationSystem()

        # 1. Site scaffolding
        site = create_sys.scaffold_site(self.em, ent, "Nomad Studio Portal", pages=["Dashboard", "Studio", "Vault"])
        self.assertIn("<!DOCTYPE html>", site["html_code"])
        self.assertIn("Nomad Studio Portal", site["html_code"])
        self.assertTrue(site["sha256"])
        self.assertEqual(len(spec_comp.site_scaffolds), 1)

        # 2. Software scaffolding
        sw = create_sys.scaffold_software(self.em, ent, "nomad_edge_daemon", endpoints=["health", "sync", "mesh"])
        self.assertIn("main.py", sw["files"])
        self.assertIn("test_suite.py", sw["files"])
        self.assertTrue(sw["sha256"])
        self.assertEqual(len(spec_comp.software_specs), 1)

        # 3. Hardware specification
        hw = create_sys.spec_hardware(self.em, ent, "Nomad Field Sensor V2", target_mcu="ESP32-S3")
        self.assertEqual(hw["target_mcu"], "ESP32-S3")
        self.assertGreater(hw["total_bom_cost_usd"], 10.0)
        self.assertIn("GPIO_21", hw["pinout_map"])
        self.assertIn("void setup()", hw["firmware_cpp"])
        self.assertEqual(len(spec_comp.hardware_specs), 1)

        # 4. Media Storyboard
        storyboard = create_sys.create_media_storyboard(self.em, ent, "Sovereign AI Documentary", duration_sec=120)
        self.assertEqual(len(storyboard["shots"]), 3)
        self.assertEqual(storyboard["target_lufs"], -14.0)
        self.assertEqual(len(media_comp.storyboards), 1)

    def test_local_mcp_server_tools(self):
        server = LocalMcpServer(self.em)
        tools = server.list_tools()
        tool_names = [t["name"] for t in tools]

        self.assertIn("defraymed_memory_store", tool_names)
        self.assertIn("defraymed_memory_search", tool_names)
        self.assertIn("defraymed_memory_blackboard", tool_names)
        self.assertIn("defraymed_scaffold_site", tool_names)
        self.assertIn("defraymed_spec_hardware", tool_names)
        self.assertIn("defraymed_media_generate", tool_names)
        self.assertIn("defraymed_affective_cope", tool_names)

        # Execute memory store via MCP
        res_store = server.call_tool("defraymed_memory_store", {
            "category": "semantic",
            "key": "mcp_protocol",
            "content": "Model Context Protocol for local offline tooling",
            "tags": ["mcp", "tooling"],
        })
        self.assertTrue(res_store["success"])
        self.assertTrue(res_store["sha256"])

        # Execute memory search via MCP
        res_search = server.call_tool("defraymed_memory_search", {"query": "context protocol"})
        self.assertTrue(res_search["success"])
        self.assertGreater(res_search["count"], 0)

        # Execute site scaffold via MCP
        res_site = server.call_tool("defraymed_scaffold_site", {"site_name": "Field Hub"})
        self.assertTrue(res_site["success"])
        self.assertTrue(res_site["sha256"])

        # Execute hardware spec via MCP
        res_hw = server.call_tool("defraymed_spec_hardware", {"device_name": "Weather Beacon"})
        self.assertTrue(res_hw["success"])
        self.assertEqual(res_hw["target_mcu"], "ESP32-S3")

        # Execute coping tool via MCP
        res_cope = server.call_tool("defraymed_affective_cope", {"text": "I AM DROWNING IN ANXIETY AND PANIC OVER THIS RELEASE!!!"})
        self.assertTrue(res_cope["success"])
        self.assertTrue(res_cope["grounding_triggered"])
        self.assertEqual(res_cope["technique"], "box_breathing")

    def test_master_design_council_deliberation(self):
        # Create entities for the 5 Master Council personas
        vesper = self.em.create_entity("vesper-thorne")
        self.em.add_component(vesper, IdentityComponent(name="Vespera 'Vesper' Thorne", slug="vesper-thorne", archetype="UX-Architect"))
        self.em.add_component(vesper, PsychologicalComponent(
            genius="Spatial cognitive ergonomics / 3-second crisis friction",
            voice="somatic, friction-hunting, grounding",
            hook="Refuses UI that cannot be operated with one trembling hand",
            secret="Simulated tremor testing",
            leak="taps 4-4-4-4 box breathing",
            contradiction="Designs for mass calm, lives on high alert",
            council_role="Master of UX Architecture & Coping",
            kill_switch="Can a stressed human in acute overload navigate this without deciphering an abstraction?",
        ))
        self.em.add_component(vesper, TraitVectorComponent(rigor=94, empathy=98, chaos=32, taste=88, speed=82, skepticism=86))

        kael = self.em.create_entity("kael-vance")
        self.em.add_component(kael, IdentityComponent(name="Kaelen 'Kael' Vance", slug="kael-vance", archetype="UI-Master"))
        self.em.add_component(kael, PsychologicalComponent(
            genius="Sub-pixel typographic rhythm / Kelvin spatial glass tokens",
            voice="wavelength-tuned, geometric, lacquered",
            hook="Calibrates contrast by starlight and candle flame",
            secret="Analog ink drafting table",
            leak="pocket brass calipers",
            contradiction="Obsesses over digital perfection, trusts brass calipers",
            council_role="Master of UI Systems & Generative Styling",
            kill_switch="Does every pixel earn its contrast ratio and 60fps frame budget?",
        ))
        self.em.add_component(kael, TraitVectorComponent(rigor=96, empathy=68, chaos=24, taste=99, speed=74, skepticism=89))

        orion = self.em.create_entity("dr-orion-sola")
        self.em.add_component(orion, IdentityComponent(name="Dr. Orion Sola", slug="dr-orion-sola", archetype="AI-Architect"))
        self.em.add_component(orion, PsychologicalComponent(
            genius="Bicameral cognitive routing / AST tool sandboxing",
            voice="mathematically verified, bicameral, bounded",
            hook="Traces transformer attention heads in notebook margins",
            secret="Faraday pouch for all storage",
            leak="checks token entropy bounds out loud",
            contradiction="Builds self-reflective loops, forbids recursive self-mod",
            council_role="Master of LLM & AI Design",
            kill_switch="Does this prompt call produce deterministic artifacts without cloud leaks?",
        ))
        self.em.add_component(orion, TraitVectorComponent(rigor=98, empathy=64, chaos=30, taste=85, speed=88, skepticism=98))

        aria = self.em.create_entity("aria-sterling")
        self.em.add_component(aria, IdentityComponent(name="Aria 'Hex' Sterling", slug="aria-sterling", archetype="Universal-Builder"))
        self.em.add_component(aria, PsychologicalComponent(
            genius="Polymath synthesis across sites, software, IoT BOMs, and -14 LUFS audio",
            voice="solder-smoke, full-stack, oscilloscope-calibrated",
            hook="Solders under microscope while mixing reference audio",
            secret="Solar radio repeater at 14",
            leak="hums -14 LUFS 440Hz reference pitch",
            contradiction="Masters digital worlds, judges by thermal dissipation",
            council_role="Master of Universal Media, Software & Hardware Creation",
            kill_switch="Can this scaffold generate real working code, valid BOM, and master media in one pass?",
        ))
        self.em.add_component(aria, TraitVectorComponent(rigor=92, empathy=70, chaos=62, taste=91, speed=96, skepticism=84))

        zephyr = self.em.create_entity("zephyr-cortex-cruz")
        self.em.add_component(zephyr, IdentityComponent(name="Zephyr 'Cortex' Cruz", slug="zephyr-cortex-cruz", archetype="Knowledge-Master"))
        self.em.add_component(zephyr, PsychologicalComponent(
            genius="MCP server design / 4-tier shared memory / universal content harvesting",
            voice="networked, hyper-indexed, provenance-obsessed",
            hook="Caches offline technical internet in backpack SSDs",
            secret="Remembers genesis SHA-256 hash",
            leak="mutters hexadecimal digests",
            contradiction="Ingests all knowledge, speaks in sparse phrases",
            council_role="Master of Tools, MCP, Universal Ingestion & Shared Memory",
            kill_switch="Is every document and tool output immutably indexed across all council members?",
        ))
        self.em.add_component(zephyr, TraitVectorComponent(rigor=95, empathy=72, chaos=45, taste=86, speed=92, skepticism=91))

        # Run Council Deliberation
        council_sys = CouncilDeliberationSystem()
        delib = council_sys.deliberate(self.em, [vesper, kael, orion, aria, zephyr], "Nomad Universal Design, Shared Memory & Tool Ingestion Framework")

        self.assertEqual(len(delib["opinions"]), 5)
        self.assertGreater(delib["avg_rigor"], 90.0)
        self.assertGreater(delib["avg_skepticism"], 85.0)
        self.assertIn("CONSENSUS EARNED", delib["synthesis"])

        # Verify Sovereign API Gateway routing
        gw = SovereignApiGateway(self.em)
        health = gw.handle_request("health", {})
        self.assertEqual(health["status"], "ONLINE")
        self.assertEqual(health["compute_cost"], "$0.00 / sec")

        site_res = gw.handle_request("create/site", {"site_name": "Gateway Portal"})
        self.assertTrue(site_res["success"])

        cope_res = gw.handle_request("cope/grounding", {"text": "I am so overwhelmed and terrified"})
        self.assertTrue(cope_res["success"])
        self.assertTrue(cope_res["grounding"]["grounding_triggered"])

    def test_bitvector256_and_js_bigint(self):
        from ecs.components import BitVector256, COMPONENT_SHIFTS, export_javascript_bigint_module, MASK_DISCOVERY_BRIEF, MASK_PROPOSAL_SOW
        bv = BitVector256()
        bv.set_bit(53) # MASK_DISCOVERY_BRIEF
        bv.set_bit(56) # MASK_PROPOSAL_SOW
        self.assertTrue(bv.test_bit(53))
        self.assertTrue(bv.test_bit(56))
        self.assertFalse(bv.test_bit(21)) # Must not collide with bit 21 (32-bit wrap)
        self.assertTrue(bv.has_mask(MASK_DISCOVERY_BRIEF))
        self.assertTrue(bv.has_mask(MASK_PROPOSAL_SOW))

        # Check export
        js_code = export_javascript_bigint_module()
        self.assertIn("export const MASK_DISCOVERY_BRIEF = 1n << 53n;", js_code)
        self.assertIn("export const MASK_PROPOSAL_SOW = 1n << 56n;", js_code)
        self.assertIn("hasComponent", js_code)


if __name__ == "__main__":
    unittest.main()
