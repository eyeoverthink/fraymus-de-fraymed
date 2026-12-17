"""
DE-FRAYMED Sovereign API Gateway
Unified local-first API router managing $0.00 compute endpoints:
- Ollama local model bindings & deterministic failover
- REST/JSON-RPC endpoints for Memory, Ingestion, Creation, Coping, and Council
- Zero-cloud AST-sandboxed tool broker
"""

import json
import time
from typing import Dict, List, Any, Optional
from .core import EntityManager, Entity
from .components import (
    IdentityComponent,
    PsychologicalComponent,
    TraitVectorComponent,
    SharedMemoryComponent,
    ContentHarvesterComponent,
    MediaCreationComponent,
    SoftwareHardwareSpecComponent,
    MicroEmotionComponent,
    EmpatheticGroundingComponent,
    WorldClassCreativeComponent,
    WorldClassAiAppComponent,
    WorldClassDevOpsComponent,
    WorldClassPublishingComponent,
    WorldClassCommerceComponent,
    WorldClassTelemetryComponent,
    WorldClassTrendsComponent,
    WorldClassTriggersComponent,
    WorldClassPitchesComponent,
    CinemaStudioDirectorComponent,
    MultiReferenceLockerComponent,
    Spatial3DPrintComponent,
    LongevityPersonaComponent,
    SingleFileGptBridgeComponent,
    MegaChain40AgentComponent,
    FraymusOsDesktopComponent,
    FrayVmThinkLoopComponent,
    PixelAvatarMouthComponent,
    OpegPuiseuxReceiptComponent,
    FlyGnnConnectomeComponent,
    EmojiSteganographyComponent,
    NodularEntanglementComponent,
    CoEvolutionaryGanComponent,
    ActiveInferenceComponent,
    CinemaContinuityDirectorComponent,
    VectorTypographyCanvasComponent,
    StemAudioEmpathicStudioComponent,
    AgenticWorktreeWebRuntimeComponent,
    NeuralMeshGaussianSpatialComponent,
    ComfyEcsNodeGraphCanvasComponent,
    SpaceDominanceMatrixComponent,
)
from .shared_memory import SharedMemorySystem
from .content_tools import UniversalContentSystem, UniversalCreationSystem
from .systems import (
    MicroEmotionalDetectionSystem,
    EmpatheticContinuitySystem,
    CouncilDeliberationSystem,
    IntentRouterSystem,
)
from .fraymus_os_improvements import FraymusOsImprovementsSystem
from .sovereign_hyperdrive import SovereignHyperdriveSystem
from .creative_studio import (
    CinemaStudioDirectorDeck,
    MultiReferenceIdentityLocker,
    SpatialTopology3DPrintEngine,
)
from .longevity_engine import (
    LongevityPersonaEngine,
    SingleFileGptBridge,
    MegaChain40AgentOrchestrator,
)
from .fraymus_os_engine import (
    FrayVM,
    think_step,
    create_mind,
    measure_pixel_face_and_mouth,
    generate_speech_viseme_cells,
    synthesize_formant_wav,
    package_living_seal,
    simulate_babel_jsx_transpile,
    VirtualDomStage,
    compile_mern_crud,
    compute_opeg_receipt,
    generate_fraymus_os_portal_html,
)
from .world_class_engines import (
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
from .world_class_council import WorldClassCouncilSystem
from .user_personas import (
    UserPersonaSimulationSystem,
    CulturalAestheticBenchmark,
    ADAPTIVE_DESIGN_THEMES,
    export_theme_css,
)
from .tool_maker import SovereignToolMaker
from .unified_engine import UnifiedFraymusMasterEngine
from .component_synthesizer import ComponentSynthesizer
from .dynamic_learning_quantum import OuroborosQuantumBridge
from .nodular_studio_executor import NodularStudioExecutor
from .model_tier_dispatcher import (
    ModelTierDispatcher,
    ModelTier,
    DispatchPriority,
    ModelTierConfig,
)
from .discovery_copilot import (
    ClientIntentClassifier,
    PainGrounder,
    DiscoveryBriefSynthesizer,
    VerticalPlaybookEngine,
    AgentBlueprintGenerator,
    ProposalGenerator,
    ResearchCrawler,
    DiscoveryCopilotSystem,
)


class SovereignApiGateway:
    """Local offline API Gateway providing unified access to DE-FRAYMED capabilities."""

    def __init__(self, em: Optional[EntityManager] = None):
        self.em = em or EntityManager()
        self.gateway_entity = self.em.create_entity("api_gateway_root")
        self.tool_maker = SovereignToolMaker(self.em)

        # Attach necessary data components
        self.em.add_component(self.gateway_entity, SharedMemoryComponent())
        self.em.add_component(self.gateway_entity, ContentHarvesterComponent())
        self.em.add_component(self.gateway_entity, MediaCreationComponent())
        self.em.add_component(self.gateway_entity, SoftwareHardwareSpecComponent())
        self.em.add_component(self.gateway_entity, MicroEmotionComponent())
        self.em.add_component(self.gateway_entity, EmpatheticGroundingComponent())
        self.em.add_component(self.gateway_entity, WorldClassCreativeComponent())
        self.em.add_component(self.gateway_entity, WorldClassAiAppComponent())
        self.em.add_component(self.gateway_entity, WorldClassDevOpsComponent())
        self.em.add_component(self.gateway_entity, WorldClassPublishingComponent())
        self.em.add_component(self.gateway_entity, WorldClassCommerceComponent())
        self.em.add_component(self.gateway_entity, WorldClassTelemetryComponent())
        self.em.add_component(self.gateway_entity, WorldClassTrendsComponent())
        self.em.add_component(self.gateway_entity, WorldClassTriggersComponent())
        self.em.add_component(self.gateway_entity, WorldClassPitchesComponent())
        self.em.add_component(self.gateway_entity, CinemaStudioDirectorComponent())
        self.em.add_component(self.gateway_entity, MultiReferenceLockerComponent())
        self.em.add_component(self.gateway_entity, Spatial3DPrintComponent())
        self.em.add_component(self.gateway_entity, LongevityPersonaComponent())
        self.em.add_component(self.gateway_entity, SingleFileGptBridgeComponent())
        self.em.add_component(self.gateway_entity, MegaChain40AgentComponent())
        self.em.add_component(self.gateway_entity, FraymusOsDesktopComponent())
        self.em.add_component(self.gateway_entity, FrayVmThinkLoopComponent())
        self.em.add_component(self.gateway_entity, PixelAvatarMouthComponent())
        self.em.add_component(self.gateway_entity, OpegPuiseuxReceiptComponent())
        self.em.add_component(self.gateway_entity, FlyGnnConnectomeComponent())
        self.em.add_component(self.gateway_entity, EmojiSteganographyComponent())
        self.em.add_component(self.gateway_entity, NodularEntanglementComponent())
        self.em.add_component(self.gateway_entity, CoEvolutionaryGanComponent())
        self.em.add_component(self.gateway_entity, ActiveInferenceComponent())
        self.em.add_component(self.gateway_entity, CinemaContinuityDirectorComponent())
        self.em.add_component(self.gateway_entity, VectorTypographyCanvasComponent())
        self.em.add_component(self.gateway_entity, StemAudioEmpathicStudioComponent())
        self.em.add_component(self.gateway_entity, AgenticWorktreeWebRuntimeComponent())
        self.em.add_component(self.gateway_entity, NeuralMeshGaussianSpatialComponent())
        self.em.add_component(self.gateway_entity, ComfyEcsNodeGraphCanvasComponent())
        self.em.add_component(self.gateway_entity, SpaceDominanceMatrixComponent())

        # Instantiate systems
        self.intent_router = IntentRouterSystem()
        self.shared_mem = SharedMemorySystem()
        self.content_sys = UniversalContentSystem()
        self.creation_sys = UniversalCreationSystem()
        self.emotion_sys = MicroEmotionalDetectionSystem()
        self.empathy_sys = EmpatheticContinuitySystem()
        self.council_sys = CouncilDeliberationSystem()
        self.fraymus_improvements_sys = FraymusOsImprovementsSystem()
        self.hyperdrive_sys = SovereignHyperdriveSystem()
        self.creative_engine = CreativeToolsEngine()
        self.director_deck = CinemaStudioDirectorDeck()
        self.reference_locker = MultiReferenceIdentityLocker()
        self.spatial_3d_engine = SpatialTopology3DPrintEngine()
        self.longevity_engine = LongevityPersonaEngine()
        self.singlefile_gpt_bridge = SingleFileGptBridge()
        self.megachain_orchestrator = MegaChain40AgentOrchestrator()
        self.ai_app_engine = AiInAppEngine()
        self.agentic_engine = AgenticSoftwareEngine()
        self.dev_tools_engine = DevToolsEngine()
        self.publishing_engine = PublishingEngine()
        self.commerce_engine = CommerceEngine()
        self.telemetry_engine = TrackingTelemetryEngine()
        self.trends_engine = TrendsEngine()
        self.triggers_engine = TriggersAutomationEngine()
        self.pitches_engine = PitchesEngine()
        self.benchmark_council = WorldClassCouncilSystem(self.em)
        self.persona_sim_system = UserPersonaSimulationSystem(self.em)
        self.cultural_benchmark = CulturalAestheticBenchmark()
        self.virtual_stage = VirtualDomStage()
        self.brain_mind = create_mind()
        self.unified_engine = UnifiedFraymusMasterEngine()
        self.component_synthesizer = ComponentSynthesizer()
        self.quantum_bridge = OuroborosQuantumBridge(port=8766, transport="stdio")
        self.studio_executor = NodularStudioExecutor()
        self.discovery_system = DiscoveryCopilotSystem()
        self.model_tier_dispatcher = ModelTierDispatcher()

    def handle_request(self, endpoint: str, payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Dispatches incoming API payload to appropriate offline engine."""
        payload = payload or {}
        ep = endpoint.strip("/").lower()

        if ep in ["health", "status"]:
            return {
                "status": "ONLINE",
                "compute_cost": "$0.00 / sec",
                "mode": "Sovereign Offline / Project Nomad Local",
                "timestamp": time.time(),
                "endpoints": [
                    "/api/health",
                    "/api/route",
                    "/api/memory/store",
                    "/api/memory/search",
                    "/api/memory/blackboard",
                    "/api/content/ingest",
                    "/api/create/site",
                    "/api/create/software",
                    "/api/create/hardware",
                    "/api/create/media",
                    "/api/cope/grounding",
                    "/api/council/deliberate",
                    "/api/world_class/benchmark_audit",
                    "/api/personas/simulate",
                    "/api/personas/remeasure",
                    "/api/personas/fraymus_os_audit",
                    "/api/personas/audit",
                    "/api/personas/theme",
                    "/api/cinema/director",
                    "/api/studio/reference_locker",
                    "/api/studio/spatial_3d_print",
                    "/api/longevity/persona",
                    "/api/longevity/singlefile_gpt",
                    "/api/longevity/megachain",
                    "/api/fraymus_os/improvements",
                ],
            }

        elif ep == "route":
            prompt = payload.get("prompt", "")
            return self.intent_router.route_intent(prompt)

        elif ep == "memory/store":
            rec = self.shared_mem.store(
                em=self.em,
                entity=self.gateway_entity,
                category=payload.get("category", "episodic"),
                key=payload.get("key", "default_key"),
                content=payload.get("content", ""),
                metadata=payload.get("metadata"),
                author=payload.get("author", "api_client"),
                tags=payload.get("tags"),
            )
            return {"success": True, "record_id": rec.record_id, "sha256": rec.sha256}

        elif ep == "memory/search":
            results = self.shared_mem.search(
                em=self.em,
                entity=self.gateway_entity,
                query=payload.get("query", ""),
                category=payload.get("category"),
                top_k=payload.get("top_k", 5),
            )
            return {"success": True, "results": results, "count": len(results)}

        elif ep == "memory/blackboard":
            action = payload.get("action", "read")
            if action == "post":
                rec = self.shared_mem.post_blackboard(
                    em=self.em,
                    entity=self.gateway_entity,
                    topic=payload.get("topic", "general"),
                    proposal=payload.get("proposal", ""),
                    author=payload.get("author", "api_client"),
                )
                return {"success": True, "posted": True, "record_id": rec.record_id}
            else:
                bb = self.shared_mem.read_blackboard(
                    em=self.em,
                    entity=self.gateway_entity,
                    topic=payload.get("topic"),
                )
                return {"success": True, "blackboard": bb}

        elif ep == "content/ingest":
            art = self.content_sys.ingest_article(
                em=self.em,
                entity=self.gateway_entity,
                url_or_id=payload.get("url_or_id", "api://ingest"),
                title=payload.get("title", "Untitled Document"),
                content=payload.get("content", ""),
                source_type=payload.get("source_type", "web"),
                tags=payload.get("tags"),
                shared_mem_system=self.shared_mem,
            )
            return {"success": True, "title": art.title, "source_type": art.source_type, "summary": art.summary}

        elif ep == "create/site":
            scaffold = self.creation_sys.scaffold_site(
                em=self.em,
                entity=self.gateway_entity,
                site_name=payload.get("site_name", "Nomad Portal"),
                theme=payload.get("theme", "spatial-glass-kelvin"),
                pages=payload.get("pages"),
            )
            return {"success": True, "site": scaffold}

        elif ep == "create/software":
            sw = self.creation_sys.scaffold_software(
                em=self.em,
                entity=self.gateway_entity,
                project_name=payload.get("project_name", "nomad_app"),
                language=payload.get("language", "python"),
                endpoints=payload.get("endpoints"),
            )
            return {"success": True, "software": sw}

        elif ep == "create/hardware":
            hw = self.creation_sys.spec_hardware(
                em=self.em,
                entity=self.gateway_entity,
                device_name=payload.get("device_name", "Nomad Sensor Node"),
                target_mcu=payload.get("target_mcu", "ESP32-S3"),
                sensors=payload.get("sensors"),
                actuators=payload.get("actuators"),
            )
            return {"success": True, "hardware": hw}

        elif ep == "create/media":
            sb = self.creation_sys.create_media_storyboard(
                em=self.em,
                entity=self.gateway_entity,
                title=payload.get("title", "Nomad Field Log"),
                duration_sec=payload.get("duration_sec", 120),
                hosts=payload.get("hosts"),
            )
            return {"success": True, "storyboard": sb}

        elif ep == "cope/grounding":
            text = payload.get("text", "")
            self.emotion_sys.detect(self.em, self.gateway_entity, text)
            res = self.empathy_sys.generate_response(self.em, self.gateway_entity, text)
            return {"success": True, "grounding": res}

        elif ep == "council/deliberate":
            topic = payload.get("topic", "System Gap Analysis")
            council_entities = self.em.query(IdentityComponent.BITMASK | TraitVectorComponent.BITMASK)
            if not council_entities:
                council_entities = [self.gateway_entity]
                self.em.add_component(self.gateway_entity, IdentityComponent(name="Master Architect", slug="master-architect", archetype="Architect"))
                self.em.add_component(self.gateway_entity, PsychologicalComponent(genius="System Architecture", voice="precise", hook="Decapped die", secret="none", leak="none", contradiction="none"))
                self.em.add_component(self.gateway_entity, TraitVectorComponent())

            delib = self.council_sys.deliberate(self.em, council_entities, topic)
            return {"success": True, "deliberation": delib}

        elif ep == "world_class/creative":
            svg = self.creative_engine.generate_vector_svg(self.em, self.gateway_entity, payload.get("shape_type", "radar_chart"), title=payload.get("title", "Vector Asset"))
            tokens = self.creative_engine.generate_design_tokens(self.em, self.gateway_entity)
            return {"success": True, "svg": svg, "tokens": tokens}

        elif ep == "world_class/ai_app":
            diff = self.ai_app_engine.generate_inline_diff(self.em, self.gateway_entity, payload.get("file_path", "app.py"), payload.get("original", ""), payload.get("modified", ""))
            return {"success": True, "diff": diff}

        elif ep == "world_class/agentic":
            loop = self.agentic_engine.execute_agentic_loop(payload.get("task", "task"), payload.get("context_files", {}), max_iterations=payload.get("max_iterations", 4))
            return {"success": True, "agentic_loop": loop}

        elif ep == "world_class/dev_tools":
            docker = self.dev_tools_engine.generate_dockerfile(self.em, self.gateway_entity, language=payload.get("language", "python"))
            ci = self.dev_tools_engine.generate_github_actions_ci(self.em, self.gateway_entity, repo_name=payload.get("repo_name", "app"))
            return {"success": True, "dockerfile": docker, "ci_workflow": ci}

        elif ep == "world_class/publishing":
            post = self.publishing_engine.publish_post(self.em, self.gateway_entity, title=payload.get("title", "Post"), slug=payload.get("slug", "post"), markdown_body=payload.get("markdown", ""))
            return {"success": True, "post": post}

        elif ep == "world_class/commerce":
            inv = self.commerce_engine.generate_invoice(self.em, self.gateway_entity, invoice_number=payload.get("invoice_number", "INV-001"), customer_name=payload.get("customer", "Customer"), line_items=payload.get("line_items", [{"desc": "Item", "qty": 1, "price": 50.0}]))
            return {"success": True, "invoice": inv}

        elif ep == "world_class/telemetry":
            ev = self.telemetry_engine.track_event(self.em, self.gateway_entity, event_name=payload.get("event", "action"), distinct_id=payload.get("distinct_id", "anon"))
            return {"success": True, "event": ev}

        elif ep == "world_class/trends":
            rep = self.trends_engine.generate_trend_report(self.em, self.gateway_entity, payload.get("topics", ["ai", "edge"]))
            return {"success": True, "trend_report": rep}

        elif ep == "world_class/triggers":
            res = self.triggers_engine.evaluate_trigger_event(self.em, self.gateway_entity, trigger_id=payload.get("trigger_id", "trig_1"), event_payload=payload.get("payload", {}))
            return {"success": True, "trigger_evaluation": res}

        elif ep == "world_class/pitches":
            deck = self.pitches_engine.generate_pitch_deck(self.em, self.gateway_entity, startup_name=payload.get("startup_name", "Nomad"), one_liner=payload.get("one_liner", "Sovereign AI"), problem=payload.get("problem", "Lock-in"), solution=payload.get("solution", "Edge AI"))
            return {"success": True, "pitch_deck": deck}

        elif ep == "world_class/benchmark_audit":
            audit = self.benchmark_council.run_benchmark_audit()
            return {"success": True, "audit": audit}

        elif ep in ["personas/simulate", "api/personas/simulate"]:
            report = self.persona_sim_system.simulate_all_personas()
            return {"success": True, "cohort_report": report}

        elif ep in ["personas/remeasure", "api/personas/remeasure"]:
            report = self.persona_sim_system.simulate_remeasurement()
            return {"success": True, "remeasurement_report": report}

        elif ep in ["personas/fraymus_os_audit", "api/personas/fraymus_os_audit"]:
            report = self.persona_sim_system.simulate_fraymus_os_cohort_evaluation()
            return {"success": True, "fraymus_os_audit_report": report}

        elif ep in ["personas/audit", "api/personas/audit", "culture/audit"]:
            audit = self.cultural_benchmark.run_full_cultural_audit()
            return {"success": True, "cultural_audit": audit}

        elif ep in ["personas/theme", "api/personas/theme"]:
            theme_id = payload.get("theme_id", "obsidian_cyber_anime")
            fmt = payload.get("format", "css")
            if theme_id not in ADAPTIVE_DESIGN_THEMES:
                return {"error": f"Unknown theme_id: {theme_id}. Available: {list(ADAPTIVE_DESIGN_THEMES.keys())}"}
            theme_spec = ADAPTIVE_DESIGN_THEMES[theme_id]
            if fmt == "css":
                css = export_theme_css(theme_id)
                return {"success": True, "theme_id": theme_id, "theme_name": theme_spec["name"], "css": css}
            return {"success": True, "theme_id": theme_id, "theme": theme_spec}

        elif ep in ["cinema/director", "api/cinema/director"]:
            action = payload.get("action", "motion_prompt")
            if action == "motion_prompt":
                res = self.director_deck.compile_motion_prompt(
                    base_prompt=payload.get("prompt", "Cinematic street scene"),
                    engine=payload.get("engine", "seedance_2.0_fast"),
                    camera_vector=payload.get("camera_vector", "dolly_in"),
                    kelvin_temperature=payload.get("kelvin", 4200),
                    aspect_ratio=payload.get("aspect_ratio", "2.39:1"),
                    duration_sec=payload.get("duration_sec", 4.0),
                    lut_look=payload.get("lut_look", "east_end_noir")
                )
            elif action == "episodic_showcase":
                res = self.director_deck.create_episodic_showcase(
                    em=self.em,
                    entity=self.gateway_entity,
                    series_title=payload.get("series_title", "The Siblings of Bethnal Green"),
                    genre=payload.get("genre", "Crime, Drama, Thriller"),
                    logline=payload.get("logline", "In 1960s East End London, siblings build an empire on loyalty and fear."),
                    episodes=payload.get("episodes", [
                        {"title": "Pilot: Blood & Cobblestones", "duration": "4:20", "shots": 8}
                    ])
                )
            else:
                showcase = self.director_deck.create_episodic_showcase(
                    em=self.em,
                    entity=self.gateway_entity,
                    series_title=payload.get("series_title", "The Siblings of Bethnal Green"),
                    genre=payload.get("genre", "Crime, Drama, Thriller"),
                    logline=payload.get("logline", "In 1960s East End London, siblings build an empire on loyalty and fear."),
                    episodes=payload.get("episodes", [{"title": "Pilot: Blood & Cobblestones", "duration": "4:20", "shots": 8}])
                )
                motion = self.director_deck.compile_motion_prompt(base_prompt="Low angle push-in shot")
                html = self.director_deck.export_cinema_player_html(showcase, motion)
                res = {"series_title": showcase["series_title"], "html": html}
            return {"success": True, "cinema_director": res}

        elif ep in ["studio/reference_locker", "api/studio/reference_locker"]:
            action = payload.get("action", "allocate_slots")
            char_name = payload.get("character_name", "Arthur_Pendleton")
            if action == "allocate_slots":
                res = self.reference_locker.allocate_reference_slots(
                    em=self.em,
                    entity=self.gateway_entity,
                    character_name=char_name,
                    face_spec=payload.get("face_spec", {"facial_structure": "Strong jawline", "hair_style": "Wavy textured"}),
                    costume_spec=payload.get("costume_spec", {"coat": "Vintage double-breasted coat", "accessory": "Round wireframe glasses"}),
                    world_spec=payload.get("world_spec", {"setting": "Victorian Neo-London"}),
                    style_spec=payload.get("style_spec", {"style_name": "Retro Steampunk Anime"})
                )
            else:
                record = self.reference_locker.allocate_reference_slots(
                    em=self.em,
                    entity=self.gateway_entity,
                    character_name=char_name,
                    face_spec=payload.get("face_spec", {}),
                    costume_spec=payload.get("costume_spec", {})
                )
                res = self.reference_locker.compile_conditioned_prompt(
                    reference_record=record,
                    shot_action=payload.get("shot_action", "looking out into the rain")
                )
            return {"success": True, "reference_locker": res}

        elif ep in ["studio/spatial_3d_print", "api/studio/spatial_3d_print"]:
            action = payload.get("action", "inspect_topology")
            model_name = payload.get("model_name", "Ice Wolf 3D Model")
            faces = payload.get("faces", 4907326)
            vertices = payload.get("vertices", 2576064)
            poly_type = payload.get("topology_type", "Triangle")
            bbox = tuple(payload.get("bounding_box_mm", [142.5, 185.0, 120.2]))

            topo = self.spatial_3d_engine.inspect_mesh_topology(
                em=self.em,
                entity=self.gateway_entity,
                model_name=model_name,
                faces=faces,
                vertices=vertices,
                topology_type=poly_type,
                bounding_box_mm=bbox
            )
            if action == "inspect_topology":
                res = topo
            elif action == "validate_printability":
                res = self.spatial_3d_engine.validate_3d_printability(
                    em=self.em,
                    entity=self.gateway_entity,
                    topology_report=topo,
                    nozzle_size_mm=payload.get("nozzle_size_mm", 0.4),
                    material_type=payload.get("material", "PLA")
                )
            else:
                print_audit = self.spatial_3d_engine.validate_3d_printability(self.em, self.gateway_entity, topo)
                html = self.spatial_3d_engine.export_turntable_viewer_html(topo, print_audit)
                res = {"model_name": model_name, "html": html}
            return {"success": True, "spatial_3d": res}

        elif ep in ["longevity/persona", "api/longevity/persona"]:
            action = payload.get("action", "create_persona")
            name_arg = payload.get("name", "Chandra Fraymus")
            age_arg = payload.get("age", 24)
            archetype_arg = payload.get("archetype", "Sovereign Director")

            ent, comp = self.longevity_engine.create_longevity_persona(
                em=self.em,
                name=name_arg,
                age=age_arg,
                archetype=archetype_arg
            )

            if action == "create_persona":
                res = {
                    "persona_id": ent.id,
                    "name": comp.name,
                    "age": comp.age,
                    "archetype": comp.archetype,
                    "drosophila_neuropils": comp.neuropil_states,
                    "ternary_weights_shape": [len(comp.ternary_synaptic_weights), len(comp.ternary_synaptic_weights[0])],
                    "hdc_dims": 16384,
                    "hdc_chunks": len(comp.hdc_vector_words),
                    "bones_count": comp.bone_count,
                    "visemes": comp.viseme_blendshapes,
                    "rogue_gate_passed": comp.rogue_gate_passed
                }
            elif action == "step_hebbian":
                res = self.longevity_engine.step_hebbian_connectome(
                    em=self.em,
                    entity=ent,
                    activation_inputs=payload.get("activation_inputs", {"antennal_lobe": 0.8, "mushroom_body_calyx": 0.9})
                )
            elif action == "cognitive_cycle":
                percept = payload.get("percept", "Observe holographic 16K vector integrity")
                intended = payload.get("intended_action", {"type": "dialogue", "content": "DONE: Verified vector stability"})
                res = self.longevity_engine.execute_cognitive_isa_cycle(
                    em=self.em,
                    entity=ent,
                    percept=percept,
                    intended_action=intended
                )
            elif action == "generate_3d_rig":
                res = self.longevity_engine.generate_full_body_3d_rig(em=self.em, entity=ent)
            elif action == "export_avatar_html":
                rig = self.longevity_engine.generate_full_body_3d_rig(em=self.em, entity=ent)
                html = self.longevity_engine.export_threejs_avatar_html(rig, comp.affective_radar)
                res = {"character_name": comp.name, "html": html}
            else:  # audit_rogue
                res = self.longevity_engine.audit_rogue_rules(payload.get("intended_action", {}))
            return {"success": True, "longevity_persona": res}

        elif ep in ["longevity/singlefile_gpt", "api/longevity/singlefile_gpt"]:
            action = payload.get("action", "inspect_source")
            if action == "inspect_source":
                res = self.singlefile_gpt_bridge.inspect_source()
            elif action == "run_selftest":
                res = self.singlefile_gpt_bridge.run_java_selftest()
            else:  # simulate_ternary_qat
                res = self.singlefile_gpt_bridge.simulate_ternary_forward_pass(
                    token_count=payload.get("tokens", 128),
                    dim=payload.get("dim", 128),
                    layers=payload.get("layers", 4)
                )
            return {"success": True, "singlefile_gpt": res}

        elif ep in ["longevity/megachain", "api/longevity/megachain"]:
            action = payload.get("action", "house_manager")
            ent = self.em.create_entity("api_megachain_root")
            comp = MegaChain40AgentComponent()
            self.em.add_component(ent, comp)

            if action == "house_manager":
                res = self.megachain_orchestrator.run_house_manager(self.em, ent, payload.get("schedule", {}))
            elif action == "content_engine":
                res = self.megachain_orchestrator.run_content_engine(
                    self.em,
                    ent,
                    payload.get("transcript", "Million dollar house manager idea"),
                    payload.get("niche", "longevity engineering & autonomous agents")
                )
            else:  # revenue_agent
                res = self.megachain_orchestrator.run_revenue_agent(
                    self.em,
                    ent,
                    payload.get("niche", "Chiefs of Staff and Solopreneurs")
                )
            return {"success": True, "megachain": res}

        elif ep in ["fraymus/desktop", "api/fraymus/desktop"]:
            action = payload.get("action", "status")
            if action == "transpile_jsx":
                res = simulate_babel_jsx_transpile(payload.get("jsx_source", "<div className=\"card\">◈ Fraymus Component</div>"))
            elif action == "repl_exec":
                res = self.virtual_stage.execute_command(payload.get("command", "help"))
            elif action == "compile_crud":
                res = compile_mern_crud(payload.get("collection", "Products"), payload.get("fields", {"title": "string", "price": "number"}))
            elif action == "opeg_receipt":
                res = compute_opeg_receipt(payload.get("coupling_g", 0.7071), payload.get("gamma", 1.0))
            elif action == "export_portal":
                out_path = payload.get("output_path")
                html = generate_fraymus_os_portal_html(out_path)
                res = {"portal_bytes": len(html), "output_path": out_path}
            else:  # status
                res = {
                    "os": "Fraymus OS One",
                    "workspaces": 16,
                    "tokens": {"bg": "#070807", "acc": "#3dff9a", "panel": "#101210", "pink": "#ff4d8d", "blue": "#7ec8ff"},
                    "constant_phi75": 4721424167835376.0,
                    "opcodes_count": 53
                }
            return {"success": True, "fraymus_desktop": res}

        elif ep in ["fraymus/think", "api/fraymus/think"]:
            action = payload.get("action", "think_step")
            if action == "run_vm":
                code_src = payload.get("code", "PUSH_IMM 10\nPUSH_IMM 32\nADD\nPOP_PRINT\nHALT")
                vm = FrayVM(payload.get("max_steps", 20000)).load(code_src)
                res = vm.run()
            elif action == "reset_mind":
                self.brain_mind = create_mind()
                res = {"mind_reset": True, "mind": self.brain_mind}
            else:  # think_step
                goal = payload.get("goal", "(4 + 6) * 3")
                expected = payload.get("expected")
                res = think_step(self.brain_mind, goal, expected)
            return {"success": True, "fraymus_think": res}

        elif ep in ["fraymus/pixel_avatar", "api/fraymus/pixel_avatar"]:
            action = payload.get("action", "detect_mouth")
            if action == "detect_mouth":
                raw = bytearray(128 * 128 * 4)
                for y in range(28, 82):
                    for x in range(38, 90):
                        idx = (y * 128 + x) * 4
                        raw[idx], raw[idx+1], raw[idx+2], raw[idx+3] = 198, 139, 106, 255
                for x in range(54, 74):
                    idx = (70 * 128 + x) * 4
                    raw[idx], raw[idx+1], raw[idx+2] = 184, 92, 72
                    idx = (74 * 128 + x) * 4
                    raw[idx], raw[idx+1], raw[idx+2] = 22, 12, 12
                    idx = (73 * 128 + x) * 4
                    raw[idx], raw[idx+1], raw[idx+2] = 210, 200, 185
                res = measure_pixel_face_and_mouth(bytes(raw), 128, 128)
            elif action == "generate_visemes":
                m_rect = payload.get("mouth_rect", {"x": 52, "y": 70, "w": 24, "h": 11, "lip_y": 74})
                res = generate_speech_viseme_cells(m_rect)
            elif action == "synth_voice_wav":
                txt = payload.get("text", "Hello from Fraymus Sovereign ECS")
                sr = payload.get("sample_rate", 8000)
                bf = payload.get("base_freq", 432.0)
                wav_bytes, dur = synthesize_formant_wav(txt, sr, bf)
                res = {"duration_sec": dur, "sample_rate": sr, "wav_bytes_len": len(wav_bytes)}
            else:  # package_living_seal
                wav_bytes, _ = synthesize_formant_wav("Sovereign Living Seal", 8000, 432.0)
                visemes = generate_speech_viseme_cells({"x": 52, "y": 70, "w": 24, "h": 11, "lip_y": 74})
                res = package_living_seal(
                    sprite_data_uri="data:image/png;base64,iVBORw...",
                    visemes=visemes,
                    wav_bytes=wav_bytes,
                    program_leaves={"css": "body{}", "js": "console.log();", "html": "<h1>FSEL</h1>", "wasm": "0x00"}
                )
            return {"success": True, "pixel_avatar": res}

        elif ep in ["fraymus/improvements", "api/fraymus/improvements", "fraymus_os/improvements", "api/fraymus_os/improvements"]:
            action = payload.get("action", "full_cycle")
            sys_imp = self.fraymus_improvements_sys

            if action == "full_cycle":
                res = sys_imp.step_all(self.em, self.gateway_entity)
            elif action == "connectome_forward":
                stim = payload.get("stimuli") or payload.get("symbol", "mary")
                res = sys_imp.connectome.forward_step(stim)
            elif action == "neurogenesis":
                ent = payload.get("novelty_entropy", 0.85)
                res = sys_imp.connectome.spawn_cortical_macrocolumn(ent)
            elif action == "emoji_encode":
                mode = payload.get("codec_mode", "variation_selector")
                p_bytes = payload.get("text_payload", "Sovereign").encode("utf-8")
                if mode == "variation_selector":
                    glyph = payload.get("glyph", "🧩")
                    enc = sys_imp.emoji_codec.encode_glyph(glyph, p_bytes)
                    res = {"mode": mode, "glyph": glyph, "encoded_string": enc, "bytes_len": len(p_bytes)}
                elif mode == "dna_quad":
                    dna = sys_imp.emoji_codec.bytes_to_dna(p_bytes)
                    res = {"mode": mode, "dna_quad": dna, "bases_count": len(dna)}
                elif mode == "zero_width":
                    cover = payload.get("cover_sentence", "The quick brown fox jumps.")
                    zw = sys_imp.emoji_codec.encode_zero_width(cover, p_bytes)
                    res = {"mode": mode, "steganographic_sentence": zw}
                else:
                    sb = sys_imp.emoji_codec.scramble_faceblock(p_bytes)
                    res = {"mode": mode, "scrambled_bytes": list(sb)}
            elif action == "emoji_decode":
                mode = payload.get("codec_mode", "variation_selector")
                enc_data = payload.get("encoded_data", "")
                if mode == "variation_selector":
                    dec = sys_imp.emoji_codec.decode_glyph(enc_data)
                    res = {"mode": mode, "decoded_text": dec.decode("utf-8", errors="replace"), "raw_bytes": list(dec)}
                elif mode == "dna_quad":
                    dec = sys_imp.emoji_codec.dna_to_bytes(enc_data)
                    res = {"mode": mode, "decoded_text": dec.decode("utf-8", errors="replace"), "raw_bytes": list(dec)}
                elif mode == "zero_width":
                    dec = sys_imp.emoji_codec.decode_zero_width(enc_data)
                    res = {"mode": mode, "decoded_text": dec.decode("utf-8", errors="replace"), "raw_bytes": list(dec)}
                else:
                    res = {"mode": mode, "error": "FaceBlock requires symmetric byte stream"}
            elif action == "entanglement_step":
                steps = payload.get("entanglement_steps", 1)
                res = sys_imp.entanglement_bus.advance_clocks(steps)
            elif action == "rainbow_chord":
                res = {"rainbow_beat_chord_hz": sys_imp.entanglement_bus.generate_rainbow_beat_chord()}
            elif action == "booby_trap_probe":
                probe_f = payload.get("probe_freq", 440.0)
                res = sys_imp.entanglement_bus.trigger_booby_trap_instruction(probe_f)
            elif action == "gan_evaluate":
                code_c = payload.get("candidate_code", "def multiply(a, b): return a * b")
                task_c = payload.get("candidate_task", "multiplication")
                res = sys_imp.gan_engine.evaluate_solver_candidate(task_c, code_c)
            else:  # active_inference_step
                obs = payload.get("observed_state", 0.95)
                act = payload.get("action_taken", 1)
                res = sys_imp.active_inference.step_active_inference(obs, act)
            return {"success": True, "fraymus_improvements": res}

        elif ep in ["hyperdrive/dominance", "api/hyperdrive/dominance", "hyperdrive/matrix", "api/hyperdrive/matrix"]:
            audit = self.hyperdrive_sys.dominance_engine.audit_space_dominance()
            return {"success": True, "dominance_audit": audit}

        elif ep in ["hyperdrive/cinema", "api/hyperdrive/cinema"]:
            action = payload.get("action", "compile")
            if action == "edit":
                res = self.hyperdrive_sys.cinema_engine.apply_in_context_edit(
                    shot_id=payload.get("shot_id", "shot_001"),
                    edit_type=payload.get("edit_type", "relight"),
                    parameters=payload.get("parameters", {"kelvin": 3200})
                )
            elif action == "sync_audio":
                res = self.hyperdrive_sys.cinema_engine.synchronize_native_audio(
                    dialogue=payload.get("dialogue", []),
                    sfx=payload.get("sfx", [])
                )
            else:
                shots = payload.get("shots", [
                    {"duration_s": 4.0, "prompt": "Chandra walking through rain", "camera_vector": "dolly_in"},
                    {"duration_s": 3.0, "prompt": "Terminal glow reflecting in eyes", "camera_vector": "orbit_clockwise"}
                ])
                res = self.hyperdrive_sys.cinema_engine.compile_shot_sequence(
                    shots=shots,
                    character_ref=payload.get("character_ref", "cref_chandra_01"),
                    style_ref=payload.get("style_ref", "sref_east_end_noir_lut")
                )
            return {"success": True, "cinema_continuity": res}

        elif ep in ["hyperdrive/vector", "api/hyperdrive/vector"]:
            action = payload.get("action", "svg")
            if action == "badge":
                res = self.hyperdrive_sys.vector_engine.compile_typography_badge(
                    text=payload.get("text", "Sovereign Agent"),
                    style=payload.get("style", "pill")
                )
            else:
                res = self.hyperdrive_sys.vector_engine.generate_vector_svg(
                    title=payload.get("title", "FRAYMUS HYPERDRIVE"),
                    badge_text=payload.get("badge_text", "SOVEREIGN AGENT"),
                    primary_color=payload.get("primary_color", "#3dff9a")
                )
            return {"success": True, "vector_typography": res}

        elif ep in ["hyperdrive/audio", "api/hyperdrive/audio"]:
            action = payload.get("action", "stems")
            if action == "prosody":
                affects = payload.get("affects", {"joy": 0.5, "awe": 0.7, "calm": 0.8})
                res = self.hyperdrive_sys.audio_engine.compute_empathic_prosody(affects)
            elif action == "inpaint":
                res = self.hyperdrive_sys.audio_engine.inpaint_stem_slice(
                    track_name=payload.get("track_name", "vocals"),
                    start_ms=payload.get("start_ms", 1200.0),
                    end_ms=payload.get("end_ms", 2800.0)
                )
            else:
                res = self.hyperdrive_sys.audio_engine.synthesize_stems(
                    title=payload.get("title", "Sovereign Dream"),
                    bpm=payload.get("bpm", 124),
                    key=payload.get("key_scale", "C Minor")
                )
            return {"success": True, "stem_audio": res}

        elif ep in ["hyperdrive/worktree", "api/hyperdrive/worktree"]:
            action = payload.get("action", "create")
            if action == "preview":
                vfs = payload.get("virtual_fs", {"App.jsx": "export default function App() { return <div>Hyperdrive</div>; }"})
                res = self.hyperdrive_sys.worktree_engine.compile_live_preview(vfs)
            else:
                res = self.hyperdrive_sys.worktree_engine.create_worktree(
                    worktree_id=payload.get("worktree_id", "wt_001"),
                    agent_id=payload.get("agent_id", "agent_alpha"),
                    branch_name=payload.get("branch_name", "feat/hyperdrive")
                )
            return {"success": True, "agentic_worktree": res}

        elif ep in ["hyperdrive/3d", "api/hyperdrive/3d"]:
            action = payload.get("action", "mesh")
            if action == "splat":
                res = self.hyperdrive_sys.spatial_engine.build_gaussian_splat_cloud(
                    point_count=payload.get("point_count", 250000)
                )
            elif action == "blendshapes":
                res = self.hyperdrive_sys.spatial_engine.calibrate_arkit_blendshapes(
                    active_speech_viseme=payload.get("viseme", "talk_b"),
                    emotional_state=payload.get("emotion", "calm_focus")
                )
            else:
                res = self.hyperdrive_sys.spatial_engine.generate_quad_mesh_asset(
                    character_name=payload.get("character_name", "Chandra Fraymus"),
                    target_poly_count=payload.get("poly_count", 48200)
                )
            return {"success": True, "spatial_3d": res}

        elif ep in ["hyperdrive/comfy", "api/hyperdrive/comfy"]:
            nodes = payload.get("nodes", {
                "n1": {"system_name": "CinemaContinuity", "params": {"shots": 2}},
                "n2": {"system_name": "StemAudio", "params": {"bpm": 124}},
            })
            edges = payload.get("edges", [
                {"from_node": "n1", "to_node": "n2", "to_slot": "timeline_sync"}
            ])
            res = self.hyperdrive_sys.comfy_engine.execute_node_graph(nodes, edges)
            return {"success": True, "comfy_dag": res}

        elif ep in ["hyperdrive/execute", "api/hyperdrive/execute", "hyperdrive/cycle", "api/hyperdrive/cycle"]:
            self.hyperdrive_sys.update(self.em, 0.1)
            audit = self.hyperdrive_sys.dominance_engine.audit_space_dominance()
            return {"success": True, "cycle_status": "COMPLETED", "dominance_audit": audit}

        # Tool Maker & Business Recipes Endpoints
        elif ep in ["toolmaker/catalog", "api/toolmaker/catalog"]:
            tier = payload.get("tier")
            cat = self.tool_maker.catalog.list_by_tier(tier) if tier else self.tool_maker.catalog.to_dict()
            return {"success": True, "catalog": cat}

        elif ep in ["toolmaker/recipes", "api/toolmaker/recipes"]:
            recipes = self.tool_maker.list_recipes()
            return {"success": True, "recipes": recipes}

        elif ep in ["toolmaker/deploy", "api/toolmaker/deploy"]:
            recipe_id = payload.get("recipe_id", "turnkey_business_in_a_box")
            inputs = payload.get("inputs", {})
            res = self.tool_maker.deploy_recipe(recipe_id, inputs)
            return {"success": True, "deployment": res}

        elif ep in ["toolmaker/synthesize", "api/toolmaker/synthesize"]:
            prompt = payload.get("prompt", "Launch an instant fullstack business")
            target = payload.get("target_environment", "web")
            res = self.tool_maker.synthesize_from_prompt(prompt, target)
            return {"success": True, "synthesis": res}

        elif ep in ["toolmaker/compose", "api/toolmaker/compose"]:
            tool_id = payload.get("tool_id", "custom_tool")
            name = payload.get("name", "Custom Sovereign Tool")
            desc = payload.get("description", "A custom composed sovereign tool")
            comp_names = payload.get("component_names", ["IdentityComponent", "MicroEmotionComponent"])
            res = self.tool_maker.compose_custom_tool(name, desc, comp_names, tool_id=tool_id)
            return {"success": True, "tool": res}

        elif ep in ["toolmaker/export", "api/toolmaker/export"]:
            target_id = payload.get("tool_id") or payload.get("recipe_id") or "turnkey_business_in_a_box"
            fmt = payload.get("format", "python")
            res = self.tool_maker.export_standalone_lib(target_id)
            if res.get("success", False):
                code = res.get("standalone_html_bundle") if fmt == "html" else res.get("standalone_python_module")
                return {"success": True, "format": fmt, "target_id": target_id, "code": code, "export": res}
            return res

        # Unified Master Engine & Component Synthesizer Endpoints
        elif ep in ["unified/cycle", "api/unified/cycle"]:
            intent = payload.get("intent", "Sovereign cognitive cycle")
            persona = payload.get("persona", "Ines Halden")
            ctx = {
                "perceived_user_valence": payload.get("valence", 0.2),
                "novelty": payload.get("novelty", 0.5),
            }
            exec_dag = payload.get("execute_dag", True)
            res = self.unified_engine.process_intent(intent, ctx, persona, exec_dag)
            return {"success": True, "unified_cycle": res}

        elif ep in ["synthesizer/loop", "api/synthesizer/loop"]:
            action = payload.get("action", "run_synthesis_loop")
            cs = self.component_synthesizer
            if action == "identify":
                res = cs.identify(
                    payload.get("concept", "CustomConcept"),
                    payload.get("input_fields", {"val": "float"}),
                    payload.get("output_fields", {"out": "float"})
                )
            elif action == "atomize":
                res = cs.atomize(
                    payload.get("concept", "CustomAtom"),
                    payload.get("input_fields", {"val": "float"})
                )
            elif action == "compose":
                src = cs.atomize("SourceAtom", payload.get("input_fields", {"val": "float"}))
                tgt = cs.atomize("TargetAtom", payload.get("output_fields", {"out": "float"}))
                res = cs.compose("CompositeTool", src, tgt, payload.get("mapping_rules", {"val": "out"}))
            elif action == "forge":
                spec = {
                    "composite_name": payload.get("concept", "ForgedTool"),
                    "source": "SourceAtom",
                    "target": "TargetAtom",
                    "pipes": payload.get("mapping_rules", {"val": "out"})
                }
                res = cs.forge(spec)
            elif action == "mint":
                tool_def = payload.get("tool_def", {
                    "name": "sovereign_minted_tool",
                    "description": "Minted via synthesizer",
                    "inputSchema": {"type": "object", "properties": {"x": {"type": "number"}}},
                    "outputSchema": {"type": "object", "properties": {"y": {"type": "number"}}}
                })
                res = cs.mint(tool_def)
            else:  # run_synthesis_loop
                res = cs.run_synthesis_loop(
                    concept=payload.get("concept", "RadarToCameraRig"),
                    input_fields=payload.get("input_fields", {"valence": "float", "arousal": "float"}),
                    output_fields=payload.get("output_fields", {"spline_speed": "float", "crane_height": "float"}),
                    mapping_rules=payload.get("mapping_rules", {"valence": "spline_speed", "arousal": "crane_height"})
                )
            return {"success": True, "synthesizer_result": res}

        elif ep in ["quantum/consensus", "api/quantum/consensus"]:
            action = payload.get("action", "consensus")
            qb = self.quantum_bridge
            if action == "update_tensor":
                k = payload.get("tensor_key", "default_key")
                v = float(payload.get("tensor_value", 1.0))
                receipt = qb.update_state_tensor(k, v)
                res = {"tensor_key": k, "tensor_value": v, "tensor_hash": receipt}
            else:
                candidates = payload.get("candidates", [
                    {"text": "A", "confidence": 0.5, "uncertainty": 0.5},
                    {"text": "B", "confidence": 0.9, "uncertainty": 0.1}
                ])
                temp = float(payload.get("temperature", 1.0))
                res = qb.quantum_annealing_consensus(candidates, temp)
            return {"success": True, "quantum_result": res}

        elif ep in ["studio/execute_dag", "api/studio/execute_dag"]:
            action = payload.get("action", "run_dag")
            wf_id = payload.get("workflow_id", "workflow_sovereign_01")
            dag = NodularStudioExecutor()
            if action == "generate_deploy_curl":
                curl = dag.generate_deploy_curl(wf_id)
                res = {"workflow_id": wf_id, "deploy_curl": curl}
            else:
                nodes = payload.get("nodes", {
                    "prompt_1": {"node_type": "prompt", "params": {"template": "Render {input}"}},
                    "flux_1": {"node_type": "flux_image", "params": {"seed": 42}},
                })
                edges = payload.get("edges", [
                    {"from": "prompt_1", "to": "flux_1", "pipe": "output->prompt"}
                ])
                for nid, nspec in nodes.items():
                    dag.add_node(nid, nspec.get("node_type", "prompt"), nspec.get("params"))
                for edge in edges:
                    dag.add_edge(edge["from"], edge["to"], edge.get("pipe", "output->input"))
                res = dag.run()
            return {"success": True, "studio_dag": res}

        # Discovery Copilot & B2B Engine Endpoints
        elif ep in ["discovery/brief", "api/discovery/brief"]:
            action = payload.get("action", "synthesize_brief")
            raw = payload.get("raw_transcript", "")
            cname = payload.get("company_name", "Acme Corp")
            contact = payload.get("contact_name", "Operator")
            if action == "classify_intent":
                res = self.discovery_system.intent_classifier.classify(raw)
            elif action == "ground_quotes":
                res = self.discovery_system.pain_grounder.ground_pain_points(raw)
            else:
                res = self.discovery_system.run_full_discovery_pipeline(cname, contact, raw)
            return {"success": True, "discovery_brief": res}

        elif ep in ["playbook/teardown", "api/playbook/teardown"]:
            action = payload.get("action", "render_teardown")
            pb_id = payload.get("playbook_id", "oakland_front_desk")
            if action == "list_playbooks":
                res = self.discovery_system.playbook_engine.list_playbooks()
            elif action == "evaluate_score":
                findings = payload.get("findings", {})
                res = self.discovery_system.playbook_engine.score_playbook(pb_id, findings)
            else:
                findings = payload.get("findings", {})
                placeholders = payload.get("placeholders", {})
                res = self.discovery_system.playbook_engine.render_teardown_script(pb_id, findings, placeholders)
            return {"success": True, "playbook_teardown": res}

        elif ep in ["blueprint/generate", "api/blueprint/generate"]:
            data = payload.get("brief_or_opportunity", {})
            fmt = payload.get("output_format", "markdown")
            bp = self.discovery_system.blueprint_gen.generate(data)
            if fmt == "markdown":
                md = self.discovery_system.blueprint_gen.to_markdown(bp)
                return {"success": True, "blueprint": bp, "markdown": md}
            return {"success": True, "blueprint": bp}

        elif ep in ["proposal/draft", "api/proposal/draft"]:
            data = payload.get("brief_or_blueprint", {})
            tier = payload.get("pricing_tier", "standard_deployment")
            res = self.discovery_system.proposal_gen.generate(data, tier)
            return {"success": True, "proposal_draft": res}

        # Model Tier Dispatcher (Layer 5 LLM Spine) Endpoints
        elif ep in ["dispatch", "api/dispatch", "model/dispatch", "api/model/dispatch"]:
            prompt = payload.get("prompt", "")
            intent = payload.get("intent")
            force_tier = payload.get("force_tier")
            deadline_ms = float(payload.get("deadline_ms", 160.0))
            priority = payload.get("priority", "NORMAL")
            mock_resp = payload.get("mock_response")
            res = self.model_tier_dispatcher.dispatch(
                prompt=prompt,
                intent=intent,
                deadline_ms=deadline_ms,
                force_tier=force_tier,
                priority=priority,
                mock_response=mock_resp,
            )
            return {"success": True, "dispatch_result": res.to_dict()}

        elif ep in ["model/classify", "api/model/classify"]:
            prompt = payload.get("prompt", "")
            intent = payload.get("intent")
            force_tier = payload.get("force_tier")
            tier, reason = self.model_tier_dispatcher.classify_intent(prompt, intent=intent, force_tier=force_tier)
            est_tokens = self.model_tier_dispatcher.estimate_tokens(prompt)
            return {
                "success": True,
                "tier": tier.value,
                "reason": reason,
                "estimated_tokens": est_tokens,
            }

        elif ep in ["model/status", "api/model/status"]:
            disp = self.model_tier_dispatcher
            return {
                "success": True,
                "config": disp.config.to_dict(),
                "installed_models": disp.installed_models,
                "outcome_vector_enforced": True,
            }

        else:
            return {"error": f"Endpoint not recognized: {endpoint}"}
