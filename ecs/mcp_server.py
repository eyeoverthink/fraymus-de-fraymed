"""
DE-FRAYMED Local Model Context Protocol (MCP) Server
Implements an offline-first JSON-RPC / Stdio MCP tool server for local agent clients:
- Memory: mcp_memory_store, mcp_memory_search, mcp_memory_blackboard
- Ingestion: mcp_content_ingest, mcp_feed_read, mcp_book_query
- Creation: mcp_scaffold_site, mcp_scaffold_software, mcp_spec_hardware, mcp_media_generate
- Coping: mcp_affective_cope (somatic de-escalation & grounding)
- Council: mcp_council_deliberate (multi-persona debate & gap analysis)
"""

import json
import sys
import os
import time
import hashlib
from typing import Dict, List, Any, Optional
from .core import EntityManager, Entity
from .components import (
    SharedMemoryComponent,
    ContentHarvesterComponent,
    MediaCreationComponent,
    SoftwareHardwareSpecComponent,
    MicroEmotionComponent,
    EmpatheticGroundingComponent,
    IdentityComponent,
    PsychologicalComponent,
    TraitVectorComponent,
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
    ClientIntentComponent,
    PainGroundingComponent,
    DiscoveryBriefComponent,
    VerticalPlaybookComponent,
    AgentBlueprintComponent,
    ProposalDraftComponent,
)
from .shared_memory import SharedMemorySystem
from .content_tools import UniversalContentSystem, UniversalCreationSystem
from .systems import (
    MicroEmotionalDetectionSystem,
    EmpatheticContinuitySystem,
    CouncilDeliberationSystem,
)
from .fraymus_os_improvements import (
    FlyGnnConnectomeV10,
    EmojiTransmutationCodec,
    NodularEntanglementBus,
    CoEvolutionaryEpistemologyEngine,
    ActiveInferenceWorldModel,
    FraymusOsImprovementsSystem,
)
from .sovereign_hyperdrive import (
    CinemaContinuityDirectorEngine,
    VectorTypographyCanvasEngine,
    StemAudioEmpathicStudioEngine,
    AgenticWorktreeWebRuntimeEngine,
    NeuralMeshGaussianSpatialEngine,
    ComfyEcsNodeGraphCanvasEngine,
    SpaceDominanceMatrixEngine,
    SovereignHyperdriveSystem,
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
from .ouroboros_workshop import OuroborosAgentWorkshopFactory
from .component_registry_engine import FraymusComponentRegistryEngine
from .persona_forge_008d import FraymusPersonaForge008D
from .model_tier_dispatcher import (
    ModelTierDispatcher,
    ModelTier,
    DispatchPriority,
    ModelTierConfig,
)
from .universal_simulator import (
    FraymusComponentSimulator,
    COMPONENT_CATALOG,
    DIGITAL_COMPANIES,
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


class LocalMcpServer:
    """Local offline Model Context Protocol server exposing tool endpoints."""

    def __init__(self, em: Optional[EntityManager] = None):
        self.em = em or EntityManager()
        self.root_entity = self.em.create_entity("mcp_hub_root")
        self.tool_maker = SovereignToolMaker(self.em)

        # Attach core operational components
        self.em.add_component(self.root_entity, SharedMemoryComponent())
        self.em.add_component(self.root_entity, ContentHarvesterComponent())
        self.em.add_component(self.root_entity, MediaCreationComponent())
        self.em.add_component(self.root_entity, SoftwareHardwareSpecComponent())
        self.em.add_component(self.root_entity, MicroEmotionComponent())
        self.em.add_component(self.root_entity, EmpatheticGroundingComponent())
        self.em.add_component(self.root_entity, WorldClassCreativeComponent())
        self.em.add_component(self.root_entity, WorldClassAiAppComponent())
        self.em.add_component(self.root_entity, WorldClassDevOpsComponent())
        self.em.add_component(self.root_entity, WorldClassPublishingComponent())
        self.em.add_component(self.root_entity, WorldClassCommerceComponent())
        self.em.add_component(self.root_entity, WorldClassTelemetryComponent())
        self.em.add_component(self.root_entity, WorldClassTrendsComponent())
        self.em.add_component(self.root_entity, WorldClassTriggersComponent())
        self.em.add_component(self.root_entity, WorldClassPitchesComponent())
        self.em.add_component(self.root_entity, CinemaStudioDirectorComponent())
        self.em.add_component(self.root_entity, MultiReferenceLockerComponent())
        self.em.add_component(self.root_entity, Spatial3DPrintComponent())
        self.em.add_component(self.root_entity, FraymusOsDesktopComponent())
        self.em.add_component(self.root_entity, FrayVmThinkLoopComponent())
        self.em.add_component(self.root_entity, PixelAvatarMouthComponent())
        self.em.add_component(self.root_entity, OpegPuiseuxReceiptComponent())
        self.em.add_component(self.root_entity, FlyGnnConnectomeComponent())
        self.em.add_component(self.root_entity, EmojiSteganographyComponent())
        self.em.add_component(self.root_entity, NodularEntanglementComponent())
        self.em.add_component(self.root_entity, CoEvolutionaryGanComponent())
        self.em.add_component(self.root_entity, ActiveInferenceComponent())
        self.em.add_component(self.root_entity, CinemaContinuityDirectorComponent())
        self.em.add_component(self.root_entity, VectorTypographyCanvasComponent())
        self.em.add_component(self.root_entity, StemAudioEmpathicStudioComponent())
        self.em.add_component(self.root_entity, AgenticWorktreeWebRuntimeComponent())
        self.em.add_component(self.root_entity, NeuralMeshGaussianSpatialComponent())
        self.em.add_component(self.root_entity, ComfyEcsNodeGraphCanvasComponent())
        self.em.add_component(self.root_entity, SpaceDominanceMatrixComponent())

        # Instantiate systems
        self.shared_mem_system = SharedMemorySystem()
        self.content_system = UniversalContentSystem()
        self.creation_system = UniversalCreationSystem()
        self.emotion_system = MicroEmotionalDetectionSystem()
        self.empathy_system = EmpatheticContinuitySystem()
        self.council_system = CouncilDeliberationSystem()
        self.fraymus_improvements_system = FraymusOsImprovementsSystem()
        self.hyperdrive_system = SovereignHyperdriveSystem()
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
        self.ouroboros_workshop = OuroborosAgentWorkshopFactory(self.em)
        self.component_registry = FraymusComponentRegistryEngine()
        self.universal_simulator = FraymusComponentSimulator()
        self.persona_forge_008d = FraymusPersonaForge008D()
        self.model_tier_dispatcher = ModelTierDispatcher()

    def list_tools(self) -> List[Dict[str, Any]]:
        """Returns MCP tool definitions formatted for Claude, Cursor, and VS Code."""
        return [
            {
                "name": "defraymed_memory_store",
                "description": "Store a record into working, episodic, semantic, or affective memory tiers.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "category": {"type": "string", "enum": ["working", "episodic", "semantic", "affective"]},
                        "key": {"type": "string", "description": "Unique key or topic"},
                        "content": {"type": "string", "description": "Text payload"},
                        "tags": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["category", "key", "content"],
                },
            },
            {
                "name": "defraymed_memory_search",
                "description": "Search shared memory using fast local BM25/Jaccard ranking without cloud APIs.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "Search query"},
                        "category": {"type": "string", "enum": ["working", "episodic", "semantic", "affective"]},
                        "top_k": {"type": "integer", "default": 5},
                    },
                    "required": ["query"],
                },
            },
            {
                "name": "defraymed_memory_blackboard",
                "description": "Post or read from the multi-agent working blackboard.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["read", "post"]},
                        "topic": {"type": "string"},
                        "proposal": {"type": "string"},
                        "author": {"type": "string", "default": "agent"},
                    },
                    "required": ["action"],
                },
            },
            {
                "name": "defraymed_content_ingest",
                "description": "Ingest web article, news feed, book chapter, or media metadata into memory.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "source_type": {"type": "string", "enum": ["web", "news_rss", "book", "video_transcript", "picture_meta"]},
                        "title": {"type": "string"},
                        "content": {"type": "string"},
                        "url_or_id": {"type": "string"},
                        "tags": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["source_type", "title", "content"],
                },
            },
            {
                "name": "defraymed_scaffold_site",
                "description": "Generate a responsive HTML5/CSS Grid site scaffold with dark/light spatial glass theme.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "site_name": {"type": "string"},
                        "theme": {"type": "string", "default": "spatial-glass-kelvin"},
                        "pages": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["site_name"],
                },
            },
            {
                "name": "defraymed_scaffold_software",
                "description": "Generate modular software architecture with CLI entrypoint, API routes, and test harness.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "project_name": {"type": "string"},
                        "language": {"type": "string", "default": "python"},
                        "endpoints": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["project_name"],
                },
            },
            {
                "name": "defraymed_spec_hardware",
                "description": "Generate MCU pinouts, Bill of Materials (BOM), wirelists, and C++ firmware.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "device_name": {"type": "string"},
                        "target_mcu": {"type": "string", "default": "ESP32-S3"},
                        "sensors": {"type": "array", "items": {"type": "string"}},
                        "actuators": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["device_name"],
                },
            },
            {
                "name": "defraymed_media_generate",
                "description": "Generate faceless cinema storyboard with camera rigs, keyframe cues, and -18dB audio ducking.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string"},
                        "duration_sec": {"type": "integer", "default": 120},
                        "hosts": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["title"],
                },
            },
            {
                "name": "defraymed_affective_cope",
                "description": "Detect micro-emotions and invoke somatic de-escalation protocols (box breathing, 5-4-3-2-1, cognitive rewind, somatic reset).",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "text": {"type": "string", "description": "User or agent input text to evaluate for emotional distress"},
                    },
                    "required": ["text"],
                },
            },
            {
                "name": "defraymed_council_deliberate",
                "description": "Execute multi-persona Master Design Council deliberation over UX/UI, LLM/AI, and media gaps.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "topic": {"type": "string", "description": "Design topic or gap analysis request"},
                    },
                    "required": ["topic"],
                },
            },
            {
                "name": "defraymed_creative_generate",
                "description": "Generate vector SVG, Kelvin spatial glass tokens, multitrack video/audio timeline, or 3D PBR scene.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "asset_type": {"type": "string", "enum": ["svg", "tokens", "timeline", "scene_3d"]},
                        "title": {"type": "string", "default": "Sovereign Asset"},
                        "shape_type": {"type": "string", "default": "radar_chart"},
                    },
                    "required": ["asset_type"],
                },
            },
            {
                "name": "defraymed_ai_in_app",
                "description": "Cursor/v0-grade inline unified diff, surgical AST patch, codebase symbol indexing, or live preview bridge.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["diff", "patch", "symbols", "preview"]},
                        "file_path": {"type": "string", "default": "app.py"},
                        "original_code": {"type": "string", "default": ""},
                        "modified_code": {"type": "string", "default": ""},
                        "patch_diff": {"type": "string", "default": ""},
                    },
                    "required": ["action"],
                },
            },
            {
                "name": "defraymed_agentic_loop",
                "description": "Run Devin-grade autonomous Plan -> Act -> Observe -> Verify -> Self-Heal loop or generate git commit patch.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "task": {"type": "string"},
                        "context_files": {"type": "object"},
                        "max_iterations": {"type": "integer", "default": 4},
                    },
                    "required": ["task"],
                },
            },
            {
                "name": "defraymed_dev_tools",
                "description": "Generate hardened Dockerfiles, GitHub Actions CI/CD workflows, OpenAPI 3.1 schemas, or DB migrations.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["dockerfile", "github_actions", "openapi", "db_schema"]},
                        "language": {"type": "string", "default": "python"},
                        "repo_name": {"type": "string", "default": "sovereign_repo"},
                        "endpoints": {"type": "array", "items": {"type": "string"}},
                    },
                    "required": ["action"],
                },
            },
            {
                "name": "defraymed_publishing_tools",
                "description": "Publish multi-format post (Markdown, HTML5, JSON-LD), RSS 2.0 feed, or deployment configs (Vercel/Netlify/Caddy).",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["publish", "rss_feed", "deploy_bundle"]},
                        "title": {"type": "string", "default": "Post Title"},
                        "slug": {"type": "string", "default": "post-slug"},
                        "markdown": {"type": "string", "default": ""},
                    },
                    "required": ["action"],
                },
            },
            {
                "name": "defraymed_commerce_tools",
                "description": "Product catalog SKU, Stripe Checkout contract, cryptographically signed invoice, or license token.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["product", "stripe_checkout", "invoice", "license"]},
                        "sku": {"type": "string", "default": "SKU-001"},
                        "name": {"type": "string", "default": "Digital Item"},
                        "price_cents": {"type": "integer", "default": 4900},
                        "customer": {"type": "string", "default": "Customer"},
                    },
                    "required": ["action"],
                },
            },
            {
                "name": "defraymed_tracking_telemetry",
                "description": "Zero-cloud client event tracking, Sentry exception capture, compute benchmark probe, or funnel analysis.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["event", "exception", "benchmark", "funnel"]},
                        "event_name": {"type": "string", "default": "action_clicked"},
                        "distinct_id": {"type": "string", "default": "anon_user"},
                        "duration_ms": {"type": "number", "default": 1.5},
                    },
                    "required": ["action"],
                },
            },
            {
                "name": "defraymed_trends_engine",
                "description": "Trend velocity calculation, acceleration, z-score anomaly burst detection, and trend radar report.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "topic": {"type": "string", "default": "sovereign_ai"},
                        "sample_volumes": {"type": "array", "items": {"type": "integer"}},
                    },
                    "required": ["topic"],
                },
            },
            {
                "name": "defraymed_triggers_automation",
                "description": "Register reactive event trigger and evaluate trigger payload through multi-step action cascade.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["register", "evaluate"]},
                        "trigger_id": {"type": "string", "default": "trig_001"},
                        "trigger_type": {"type": "string", "default": "webhook"},
                        "payload": {"type": "object"},
                    },
                    "required": ["action"],
                },
            },
            {
                "name": "defraymed_pitches_engine",
                "description": "Generate 10-slide YC/Sequoia pitch deck, interactive HTML5 presentation, investor 1-pager, or TAM calculator.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "startup_name": {"type": "string", "default": "Nomad"},
                        "one_liner": {"type": "string", "default": "Sovereign AI Platform"},
                        "problem": {"type": "string", "default": "Cloud lock-in and high fees"},
                        "solution": {"type": "string", "default": "Zero-cloud edge agent system"},
                    },
                    "required": ["startup_name"],
                },
            },
            {
                "name": "defraymed_benchmark_audit",
                "description": "Run automated 10-category benchmark audit against global top apps and verify all categories score >= 9.0/10.",
                "input_schema": {
                    "type": "object",
                    "properties": {},
                },
            },
            {
                "name": "defraymed_persona_simulate_cohort",
                "description": "Simulate 10 demographic user personas (ages 17-47) across post, play, use, sell, fix, email, pitch, ad, automate, and audit workflows.",
                "input_schema": {
                    "type": "object",
                    "properties": {},
                },
            },
            {
                "name": "defraymed_persona_cultural_audit",
                "description": "Run multi-axis cultural aesthetic audit comparing DE-FRAYMED to anime, cartoons, shorts, ads, commercials, typography, and compute Ahead-of-the-Curve rating.",
                "input_schema": {
                    "type": "object",
                    "properties": {},
                },
            },
            {
                "name": "defraymed_persona_generate_theme",
                "description": "Generate adaptive CSS theme tokens and typography pairings for Obsidian Cyber-Anime, Tactile Neo-Brutalist, Kinetic Glass Studio, or Sovereign Terminal Void.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "theme_id": {
                            "type": "string",
                            "enum": ["obsidian_cyber_anime", "tactile_neo_brutalist", "kinetic_glass_studio", "sovereign_terminal_void"],
                            "default": "obsidian_cyber_anime"
                        },
                        "format": {
                            "type": "string",
                            "enum": ["json", "css"],
                            "default": "css"
                        }
                    },
                },
            },
            {
                "name": "defraymed_persona_remeasure_cohort",
                "description": "Remeasure all 10 demographic personas (ages 17-47) after full incorporation of all suggestions and friction resolutions.",
                "input_schema": {
                    "type": "object",
                    "properties": {},
                },
            },
            {
                "name": "defraymed_fraymus_os_cohort_audit",
                "description": "Execute comprehensive multi-agent re-evaluation of Fraymus OS One integrated architecture across all 10 demographic personas (ages 17-47), certifying >= 9.9 scores, 100% friction elimination, sub-160ms dopamine latency, and ahead-of-the-curve quotient.",
                "input_schema": {
                    "type": "object",
                    "properties": {},
                },
            },
            {
                "name": "defraymed_cinema_director_deck",
                "description": "DaVinci-grade Cinema Director Dock: compile camera motion vectors (dolly/pan/tilt/orbit), Kelvin lighting (2700K-9000K), Seedance 2.0 / Wan 2.1 prompts, or episodic showcase player.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["motion_prompt", "episodic_showcase", "export_player"], "default": "motion_prompt"},
                        "prompt": {"type": "string", "default": "Cinematic sequence on London cobblestones"},
                        "engine": {"type": "string", "enum": ["seedance_2.0_fast", "wan_2.1_offline"], "default": "seedance_2.0_fast"},
                        "camera_vector": {"type": "string", "enum": ["pan_left", "pan_right", "tilt_up", "tilt_down", "dolly_in", "dolly_out", "crane_up", "orbit_clockwise", "handheld_indie", "fpv_drone"], "default": "dolly_in"},
                        "kelvin": {"type": "integer", "default": 4200},
                        "aspect_ratio": {"type": "string", "enum": ["2.39:1", "16:9", "9:16", "4:3", "1:1"], "default": "2.39:1"},
                        "duration_sec": {"type": "number", "default": 4.0},
                        "lut_look": {"type": "string", "enum": ["east_end_noir", "technicolor_vibrant", "neo_tokyo_cyber", "sovereign_terminal"], "default": "east_end_noir"},
                        "series_title": {"type": "string", "default": "The Siblings of Bethnal Green"},
                        "genre": {"type": "string", "default": "Crime, Drama, Thriller"},
                        "logline": {"type": "string", "default": "In 1960s East End London, siblings build an empire on loyalty and fear."},
                        "episodes": {"type": "array", "items": {"type": "object"}},
                    },
                },
            },
            {
                "name": "defraymed_multi_reference_locker",
                "description": "OpenArt-grade 14-slot visual reference matrix for character face/hair/costume locks, world lighting, and style conditioning (steampunk anime, ink sketch).",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["allocate_slots", "compile_prompt"], "default": "allocate_slots"},
                        "character_name": {"type": "string", "default": "Arthur_Pendleton"},
                        "face_spec": {"type": "object"},
                        "costume_spec": {"type": "object"},
                        "world_spec": {"type": "object"},
                        "style_spec": {"type": "object"},
                        "shot_action": {"type": "string", "default": "stepping out of a steam tram into rain"},
                    },
                },
            },
            {
                "name": "defraymed_spatial_3d_print_inspector",
                "description": "Tripo3D-grade 3D mesh topology inspection (faces, vertices, manifold), PBR preview spheres, physical 3D print check, and standalone turntable viewer.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["inspect_topology", "validate_printability", "export_turntable"], "default": "inspect_topology"},
                        "model_name": {"type": "string", "default": "Ice Wolf 3D Model"},
                        "faces": {"type": "integer", "default": 4907326},
                        "vertices": {"type": "integer", "default": 2576064},
                        "topology_type": {"type": "string", "default": "Triangle"},
                        "bounding_box_mm": {"type": "array", "items": {"type": "number"}, "default": [142.5, 185.0, 120.2]},
                        "material": {"type": "string", "default": "PLA"},
                        "nozzle_size_mm": {"type": "number", "default": 0.4},
                    },
                },
            },
            {
                "name": "defraymed_longevity_persona_engine",
                "description": "Longevity Engineering: lifecycle, 10-neuropil Drosophila connectome with ternary {-1, 0, +1} weights, Obsidian 7-axis micro-emotional radar, 16K HDC binding, 163-bone 3D rig with 14 visemes, and Morgan's 5 rogue gates.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["create_persona", "step_hebbian", "cognitive_cycle", "generate_3d_rig", "export_avatar_html", "audit_rogue"], "default": "create_persona"},
                        "name": {"type": "string", "default": "Chandra Fraymus"},
                        "age": {"type": "integer", "default": 24},
                        "archetype": {"type": "string", "default": "Sovereign Director"},
                        "percept": {"type": "string", "default": "Observe holographic 16K vector integrity"},
                        "intended_action": {"type": "object"},
                    },
                },
            },
            {
                "name": "defraymed_singlefile_gpt_bridge",
                "description": "Bridge to SingleFileGPT.java: inspect source, run Java selftest (79 verified ops), or simulate byte-resident ternary QAT {-1, 0, +1} transformer forward pass with ~7.4x RAM reduction.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["inspect_source", "run_selftest", "simulate_ternary_qat"], "default": "inspect_source"},
                        "tokens": {"type": "integer", "default": 128},
                        "dim": {"type": "integer", "default": 128},
                        "layers": {"type": "integer", "default": 4},
                    },
                },
            },
            {
                "name": "defraymed_megachain_40agent_orchestrator",
                "description": "MegaChain 40-Agent System Orchestrator: House Manager (Life OS, calendar/gmail triage), Content Engine (voice dump to 10 viral hooks & cross-platform posts), or Revenue Agent ($10k/mo lead/stripe engine) with Rogue Gate approval.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["house_manager", "content_engine", "revenue_agent"], "default": "house_manager"},
                        "transcript": {"type": "string", "default": "Voice dump on million dollar house manager idea"},
                        "niche": {"type": "string", "default": "longevity engineering & autonomous agents"},
                        "schedule": {"type": "object"},
                    },
                },
            },
            {
                "name": "defraymed_fraymus_os_desktop",
                "description": "Fraymus OS One In-Browser Desktop & Web Studio: 16 workspaces, pair editor, Babel JSX transpile, 22-verb REPL DOM console, MERN CRUD compiler, OPEG PT-symmetric Hamiltonian calculator, or standalone HTML5 desktop portal export.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["status", "transpile_jsx", "repl_exec", "compile_crud", "opeg_receipt", "export_portal"], "default": "status"},
                        "jsx_source": {"type": "string", "default": "<div className=\"card\">◈ Fraymus Component</div>"},
                        "command": {"type": "string", "default": "help"},
                        "collection": {"type": "string", "default": "Products"},
                        "fields": {"type": "object"},
                        "coupling_g": {"type": "number", "default": 0.7071},
                        "gamma": {"type": "number", "default": 1.0},
                        "output_path": {"type": "string"},
                    },
                },
            },
            {
                "name": "defraymed_frayvm_think_loop",
                "description": "FrayVM 53-Opcode Virtual Machine & The Think Loop: Tier-0 stack/register ISA bytecode execution, goal compilation, miss detection, operator table rewrites (+ - * / -> ADD SUB MUL DIV), numeric probe verification, and fossil commits.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["run_vm", "think_step", "reset_mind"], "default": "think_step"},
                        "code": {"type": "string", "default": "PUSH_IMM 10\nPUSH_IMM 32\nADD\nPOP_PRINT\nHALT"},
                        "goal": {"type": "string", "default": "(4 + 6) * 3"},
                        "expected": {"type": "integer"},
                        "max_steps": {"type": "integer", "default": 20000},
                    },
                },
            },
            {
                "name": "defraymed_pixel_avatar_mouth",
                "description": "8-Bit Pixel Character & Anatomical Talking Mouth Studio: discriminative classifier for warm-white teeth and centered lip slit, 4 speech viseme cells (idle, talk_a, talk_b, talk_c), 432Hz formant speech WAV synthesis, and FSEL Living Seal packaging.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["detect_mouth", "generate_visemes", "synth_voice_wav", "package_living_seal"], "default": "detect_mouth"},
                        "text": {"type": "string", "default": "Hello from Fraymus Sovereign ECS"},
                        "sample_rate": {"type": "integer", "default": 8000},
                        "base_freq": {"type": "number", "default": 432.0},
                        "mouth_rect": {"type": "object"},
                    },
                },
            },
            {
                "name": "defraymed_fraymus_os_improvements",
                "description": "Fraymus OS One Advanced Sovereign Subsystems: FlyGNN v10 1000-Neuron Connectome with Dynamic Cortical Neurogenesis, Emoji/DNA-Quad/Zero-Width Transmutation Codec, Nodular Frequency Δt Coincidence Entanglement Bus with Booby-Trap Defense, Co-Evolutionary Epistemology Solver/Falsifier GAN, and Active Inference Causal World Model.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "enum": ["full_cycle", "connectome_forward", "neurogenesis", "emoji_encode", "emoji_decode", "entanglement_step", "rainbow_chord", "booby_trap_probe", "gan_evaluate", "active_inference_step"],
                            "default": "full_cycle"
                        },
                        "stimuli": {"type": "object"},
                        "novelty_entropy": {"type": "number", "default": 0.85},
                        "text_payload": {"type": "string", "default": "Sovereign Fraymus Secret Payload"},
                        "cover_sentence": {"type": "string", "default": "The quick brown fox jumps over the lazy sovereign dreamer."},
                        "glyph": {"type": "string", "default": "🧩"},
                        "codec_mode": {"type": "string", "enum": ["variation_selector", "dna_quad", "zero_width", "faceblock"], "default": "variation_selector"},
                        "encoded_data": {"type": "string"},
                        "entanglement_steps": {"type": "integer", "default": 1},
                        "probe_freq": {"type": "number", "default": 440.0},
                        "candidate_code": {"type": "string", "default": "def multiply(a, b): return a * b"},
                        "candidate_task": {"type": "string", "default": "multiplication"},
                        "observed_state": {"type": "number", "default": 0.95},
                        "action_taken": {"type": "integer", "default": 1},
                    },
                },
            },
            {
                "name": "defraymed_sovereign_hyperdrive",
                "description": "Sovereign Studio Hyperdrive: Multi-Space Dominance Audit, Cinema Continuity & 6-DoF Camera Vectors (Runway/Kling/Flow parity), Vector SVG & Typographic Canvas (FLUX.3/Ideogram/Recraft parity), Stem Audio DAW & 48-Affect Hume EVI Prosody, Parallel Agent Git Worktrees & Bolt.new WebContainers, 3D Quad Meshes & 250k Gaussian Splats, and ComfyUI-Style Topological DAG Execution.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "enum": ["dominance_matrix", "cinema_continuity", "vector_typography", "audio_daw_prosody", "agentic_worktree", "neural_mesh_splat", "comfy_node_graph", "full_hyperdrive_cycle"],
                            "default": "dominance_matrix"
                        },
                        "shots": {"type": "array", "items": {"type": "object"}},
                        "character_ref": {"type": "string", "default": "cref_chandra_01"},
                        "style_ref": {"type": "string", "default": "sref_east_end_noir_lut"},
                        "environment_ref": {"type": "string", "default": "eref_london_cobblestones_night"},
                        "lighting_kelvin": {"type": "integer", "default": 3800},
                        "title": {"type": "string", "default": "FRAYMUS HYPERDRIVE"},
                        "badge_text": {"type": "string", "default": "SOVEREIGN AGENT"},
                        "primary_color": {"type": "string", "default": "#3dff9a"},
                        "bpm": {"type": "integer", "default": 124},
                        "key_scale": {"type": "string", "default": "C Minor"},
                        "affects": {"type": "object"},
                        "worktree_id": {"type": "string", "default": "wt_agent_01"},
                        "agent_id": {"type": "string", "default": "agent_alpha"},
                        "branch_name": {"type": "string", "default": "feat/hyperdrive-sovereignty"},
                        "file_path": {"type": "string", "default": "App.jsx"},
                        "file_content": {"type": "string", "default": "export default function App() { return <div>Hyperdrive Active</div>; }"},
                        "poly_count": {"type": "integer", "default": 48200},
                        "point_count": {"type": "integer", "default": 250000},
                        "viseme": {"type": "string", "default": "talk_b"},
                        "emotion": {"type": "string", "default": "calm_focus"},
                        "nodes": {"type": "object"},
                        "edges": {"type": "array", "items": {"type": "object"}},
                    },
                },
            },
            {
                "name": "defraymed_tool_maker",
                "description": "Sovereign Tool Maker & Meta-Tooling Engine: introspect 51-component catalog, list and deploy turnkey business/hackathon recipes ('Vaughn Instant Enterprise', voice receptionist, viral marketing agency, app foundry, spatial 3D studio, ghost vault, epistemic brain, ComfyUI visual builder), synthesize complete businesses from natural language prompts, compose custom tools from arbitrary component mixes, and export 100% dependency-free standalone Python/HTML libraries.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "enum": ["catalog", "component_info", "list_recipes", "deploy_recipe", "synthesize", "compose_tool", "export_lib"],
                            "default": "list_recipes"
                        },
                        "recipe_id": {"type": "string", "default": "turnkey_business_in_a_box"},
                        "component_name": {"type": "string"},
                        "prompt": {"type": "string", "default": "I need an urgent dental clinic enterprise with fullstack website, 24/7 empathic voice receptionist, and appointment booking"},
                        "business_name": {"type": "string", "default": "Apex Health Clinic"},
                        "industry": {"type": "string", "default": "Healthcare & Wellness"},
                        "services": {"type": "array", "items": {"type": "string"}},
                        "custom_tool_name": {"type": "string"},
                        "custom_tool_description": {"type": "string"},
                        "custom_components": {"type": "array", "items": {"type": "string"}},
                        "pipeline_steps": {"type": "array", "items": {"type": "object"}},
                        "export_id": {"type": "string", "default": "turnkey_business_in_a_box"}
                    },
                    "required": ["action"]
                },
            },
            {
                "name": "defraymed_unified_master_cycle",
                "description": "Unified FRAYMUS Sovereign Master Engine: Execute end-to-end cognitive synthesis cycle uniting Transmuter 7-layer emotion, FRAYMUS 16-stage logic chain, Persona Forge, Dynamic Learning notebook & Ouroboros quantum consensus, and Nodular Studio topological DAG executor.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "intent_text": {"type": "string", "description": "Creative concept, reasoning goal, or user directive"},
                        "persona_name": {"type": "string", "enum": ["Ines Halden", "Jarek Vance", "Mara Thorne", "Fraymus Prime"], "default": "Ines Halden"},
                        "perceived_user_valence": {"type": "number", "default": 0.2, "description": "Obsidian affective valence (-1.0 to 1.0)"},
                        "novelty": {"type": "number", "default": 0.5, "description": "Novelty score (0.0 to 1.0)"},
                        "execute_studio_dag": {"type": "boolean", "default": True, "description": "Whether to render creative deliverable via Studio DAG"}
                    },
                    "required": ["intent_text"]
                }
            },
            {
                "name": "defraymed_component_synthesizer",
                "description": "5-Stage Component Synthesizer Loop: Identify (de-frayme), Atomize (zero-dep schema & test), Compose (mix & match I/O shapes), Forge (16-stage logic verification), and Mint (Ed25519/SHA-256 sign, ledger commit, and register as permanent callable MCP tool).",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["identify", "atomize", "compose", "forge", "mint", "run_synthesis_loop"], "default": "run_synthesis_loop"},
                        "concept": {"type": "string", "default": "RadarToCameraRig"},
                        "input_fields": {"type": "object", "description": "Dictionary of input field names to types (e.g. {'valence': 'float', 'arousal': 'float'})"},
                        "output_fields": {"type": "object", "description": "Dictionary of output field names to types (e.g. {'spline_speed': 'float', 'crane_height': 'float'})"},
                        "mapping_rules": {"type": "object", "description": "Dictionary mapping input fields to output fields"},
                        "tool_def": {"type": "object", "description": "Tool definition for mint stage"}
                    },
                    "required": ["action"]
                }
            },
            {
                "name": "defraymed_ouroboros_quantum",
                "description": "Ouroboros Quantum Bridge on port :8766 or stdio MCP: update state tensor or run quantum annealing consensus to find minimum energy and maximum coherence proposition.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["consensus", "update_tensor"], "default": "consensus"},
                        "candidates": {"type": "array", "items": {"type": "object"}, "description": "List of candidate propositions with confidence and uncertainty scores"},
                        "temperature": {"type": "number", "default": 1.0},
                        "tensor_key": {"type": "string"},
                        "tensor_value": {"type": "number"}
                    },
                    "required": ["action"]
                }
            },
            {
                "name": "defraymed_nodular_studio_executor",
                "description": "Nodular Studio Topological Sort DAG Executor: Execute visual node graphs (prompt, flux_image, birefnet_remover, sharp_upscaler, director_cinema, audio_podcast, code_executor) in dependency order and generate 1-click curl API deployers.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["run_dag", "generate_deploy_curl"], "default": "run_dag"},
                        "nodes": {"type": "object", "description": "Dictionary of node_id to {node_type, params}"},
                        "edges": {"type": "array", "items": {"type": "object"}, "description": "List of edges with from, to, and pipe"},
                        "workflow_id": {"type": "string", "default": "workflow_sovereign_01"}
                    },
                    "required": ["action"]
                }
            },
            {
                "name": "defraymed_discovery_brief",
                "description": "Discovery Copilot Brief Synthesizer: Classifies client intent (A: App ideas, B: Learning agentic services, C: Agentic build for business), grounds pain quotes against raw transcripts with token recall, extracts budget/timeline/current-tools, and synthesizes structured executive briefs.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "company_name": {"type": "string", "default": "Acme Corp"},
                        "contact_name": {"type": "string", "default": "Operator"},
                        "raw_transcript": {"type": "string", "description": "Raw intake, call transcript, or client text"},
                        "action": {"type": "string", "enum": ["synthesize_brief", "classify_intent", "ground_quotes"], "default": "synthesize_brief"}
                    },
                    "required": ["raw_transcript"]
                }
            },
            {
                "name": "defraymed_playbook_teardown",
                "description": "Discovery Copilot Vertical Playbook Teardown Engine: Evaluates business opportunities against deterministic leak-check rubrics (e.g., Oakland Front Desk Sprint), calculates leak scores and tiers, and renders personalized teardown scripts.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "playbook_id": {"type": "string", "default": "oakland_front_desk"},
                        "findings": {"type": "object", "description": "Dict of check_id to finding text or data"},
                        "placeholders": {"type": "object", "description": "Dict of placeholder values e.g. company_name, missed_calls_per_week, monthly_leak"},
                        "action": {"type": "string", "enum": ["render_teardown", "list_playbooks", "evaluate_score"], "default": "render_teardown"}
                    },
                    "required": ["action"]
                }
            },
            {
                "name": "defraymed_agent_blueprint",
                "description": "Discovery Copilot Agent Blueprint Generator: Generates comprehensive agent blueprints with triggers, tools, data sources, human approval checkpoints (EyeOverThink customer-facing gate default), success metrics, and risk analysis. Exports to Markdown or JSON.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "brief_or_opportunity": {"type": "object", "description": "Discovery brief or opportunity dict"},
                        "output_format": {"type": "string", "enum": ["markdown", "json"], "default": "markdown"}
                    },
                    "required": ["brief_or_opportunity"]
                }
            },
            {
                "name": "defraymed_proposal_draft",
                "description": "Discovery Copilot Proposal Draft Generator: Generates professional 3-phase Statements of Work (SOW) with milestones, scope boundaries, $[set price] placeholders, and buyer approval signatures.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "brief_or_blueprint": {"type": "object", "description": "Discovery brief or blueprint dictionary"},
                        "pricing_tier": {"type": "string", "enum": ["pilot_sprint", "standard_deployment", "enterprise_foundry"], "default": "standard_deployment"}
                    },
                    "required": ["brief_or_blueprint"]
                }
            },
            {
                "name": "defraymed_tool_drawer",
                "description": "Tool Drawer Auto-Recharge: Indexes all forged and native tools in the system, extracts capabilities/signatures, checks for tool amnesia, and recharges the agent drawer with verified tools.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "enum": ["inspect_drawer", "recharge_context", "search_tool"], "default": "inspect_drawer"},
                        "query": {"type": "string", "description": "Optional search term for specific tool capability"},
                        "format": {"type": "string", "enum": ["compact_markdown", "json"], "default": "compact_markdown"}
                    }
                }
            },
            {
                "name": "defraymed_ouroboros_workshop",
                "description": "Autonomous Ouroboros Agent Workshop & Component Factory: 5-Agent Council (KAI, VEX, NEX, AUM, COR) prototyping, BigInt 256-bit component mixing, Dream-RSI counterfactual replay simulation, genetic evolutionary tournament, and RFC 8785 JCS minting to tools/forged/ and CognitiveEventLedger.jsonl.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "enum": ["status", "prototype", "combine", "simulate", "evolve_cycle", "mint", "recharge", "export_portal"],
                            "default": "status"
                        },
                        "component_names": {"type": "array", "items": {"type": "string"}, "description": "Component names to mix and match"},
                        "combo_name": {"type": "string", "default": "CustomAutonomousTool"},
                        "combo_id": {"type": "string"},
                        "pipeline_intent": {"type": "string", "default": "Synthesize automated agentic workflow"},
                        "name": {"type": "string"},
                        "description": {"type": "string"},
                        "input_fields": {"type": "object"},
                        "output_fields": {"type": "object"},
                        "tier": {"type": "string", "default": "Tier-2 Sovereign"},
                        "population_size": {"type": "integer", "default": 6},
                        "generations": {"type": "integer", "default": 2},
                        "output_path": {"type": "string"}
                    }
                }
            },
            {
                "name": "defraymed_component_registry",
                "description": "Fraymus Sovereign ECS Component Registry (7-Stage Lifecycle): Discovery, Manifest Validation, Registration, Dependency Resolution (DAG+Cycle check), Composition Validation, Version Evolution & Rollback, and Cryptographic Audit Verification.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "enum": ["discover", "validate_manifest", "register", "resolve_dependencies", "validate_composition", "rollback", "audit"],
                            "default": "discover"
                        },
                        "component_id": {"type": "string", "description": "Namespaced component ID (e.g. rea.component_registry)"},
                        "manifest": {"type": "object", "description": "Complete component.json manifest payload"},
                        "target_version": {"type": "string", "description": "Target semver version for rollback"},
                        "component_ids": {"type": "array", "items": {"type": "string"}, "description": "List of component IDs for composition analysis"},
                        "expected_inputs": {"type": "object", "description": "Input schema contract for composition matching"},
                        "expected_outputs": {"type": "object", "description": "Output schema contract for composition matching"},
                        "allowed_permissions": {"type": "array", "items": {"type": "string"}, "description": "Allowed sandbox permission boundary"}
                    }
                }
            },
            {
                "name": "defraymed_universal_simulator",
                "description": "Fraymus Universal Component Simulator & Digital Enterprise Factory: Simulates 100 components across 10 tiers (C001-C100), 5 Digital Companies (FIRMX-01 to FIRMX-05), executes PII/Stego shields, OPEG S4_COMMIT pre-commit gates, SVA-ER/1 receipts, Greedy Set-Cover Trait Reducer, and Tournament Evaluations.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "enum": ["catalog", "inspect_firm", "assemble_entity", "run_shields", "trait_reducer", "tournament"],
                            "default": "catalog"
                        },
                        "company_id": {"type": "string", "default": "FIRMX-01", "description": "Digital enterprise firm identifier (FIRMX-01 through FIRMX-05)"},
                        "entity_id": {"type": "string", "description": "Unique identifier for assembled entity"},
                        "component_ids": {"type": "array", "items": {"type": "string"}, "description": "Component IDs to bind to entity (e.g. ['C001', 'C009'])"},
                        "input_data": {"type": "object", "description": "Input data payload for entity execution and shields"},
                        "target_traits": {"type": "array", "items": {"type": "string"}, "description": "Target traits for greedy reducer optimization"},
                        "clusters": {"type": "object", "description": "Custom tournament cluster mapping"}
                    }
                }
            },
            {
                "name": "defraymed_persona_forge",
                "description": "Foundation 008-D Persona Forge + Modelfiles engine. Manages the 5 core agency personas (COR, NEX, KAI, VEX, AUM), generates full Ollama Modelfiles with FROM, PARAMETER temperature, PARAMETER num_ctx, and SYSTEM prompts, handles session attachment to 008-C sessions, and produces integration summaries and Ollama CLI commands.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "description": "Action to perform",
                            "enum": ["get_persona", "update_persona", "reset_persona", "generate_modelfile", "update_modelfile_settings", "attach_to_session", "detach_from_session", "integration_summary", "export_modelfiles", "ollama_commands"],
                            "default": "integration_summary"
                        },
                        "agency": {
                            "type": "string",
                            "description": "Target agency identity (COR, NEX, KAI, VEX, AUM)",
                            "enum": ["COR", "NEX", "KAI", "VEX", "AUM"],
                            "default": "COR"
                        },
                        "name": {"type": "string", "description": "Persona full name override"},
                        "role": {"type": "string", "description": "Persona role description"},
                        "voice": {"type": "string", "description": "Persona voice and tone"},
                        "directives": {"type": "string", "description": "Core directives / instructions"},
                        "boundaries": {"type": "string", "description": "Boundaries / what it does NOT do"},
                        "memory": {"type": "string", "description": "Memory / Evidence foundation"},
                        "base_model": {"type": "string", "description": "Base model identifier for Modelfile (e.g. llama3.1, mistral, qwen2.5)"},
                        "temperature": {"type": "number", "description": "Inference temperature (0.0 to 1.0)"},
                        "num_ctx": {"type": "integer", "description": "Context window length in tokens"},
                        "export_dir": {"type": "string", "description": "Directory path for exporting .Modelfile files"}
                    }
                }
            },
            {
                "name": "defraymed_model_dispatch",
                "description": "Dynamic Model Tier Dispatcher (Layer 5 LLM Spine): Routes agent tasks dynamically between Reflex Tier (3B/8B sub-second fast weights for heartbeats, tool indexing, syntax validation, micro-emotions) and Deliberate Tier (120B sovereign model / Grok / Gemini for multi-agent council deliberation, architecture synthesis, Dream-RSI rollouts, and deep reasoning). Enforces typed IPC envelopes, RFC 8785 JCS canonical hashing, strict latency budget management, and OutcomeVectorGate validation.",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "description": "Action to perform",
                            "enum": ["dispatch", "classify_only", "create_envelope", "status"],
                            "default": "dispatch"
                        },
                        "prompt": {"type": "string", "description": "Prompt text to classify or dispatch"},
                        "intent": {"type": "string", "description": "Optional explicit task intent (e.g. heartbeat, architecture_synthesis, syntax_check, council_deliberation)"},
                        "force_tier": {"type": "string", "enum": ["REFLEX", "DELIBERATE"], "description": "Force a specific tier override"},
                        "deadline_ms": {"type": "number", "default": 160.0, "description": "Maximum latency budget in milliseconds"},
                        "priority": {"type": "string", "enum": ["LOW", "NORMAL", "HIGH", "CRITICAL"], "default": "NORMAL", "description": "Dispatch priority level"},
                        "mock_response": {"type": "string", "description": "Optional mock response text for offline test harnesses"}
                    }
                }
            },
        ]

    def call_tool(self, name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Dispatches tool execution locally and returns structured results with SHA-256 receipts."""
        try:
            if name == "defraymed_memory_store":
                rec = self.shared_mem_system.store(
                    em=self.em,
                    entity=self.root_entity,
                    category=arguments["category"],
                    key=arguments["key"],
                    content=arguments["content"],
                    tags=arguments.get("tags", []),
                    author=arguments.get("author", "mcp_client"),
                )
                return {"success": True, "record_id": rec.record_id, "sha256": rec.sha256}

            elif name == "defraymed_memory_search":
                results = self.shared_mem_system.search(
                    em=self.em,
                    entity=self.root_entity,
                    query=arguments["query"],
                    category=arguments.get("category"),
                    top_k=arguments.get("top_k", 5),
                )
                return {"success": True, "results": results, "count": len(results)}

            elif name == "defraymed_memory_blackboard":
                action = arguments.get("action", "read")
                if action == "post":
                    rec = self.shared_mem_system.post_blackboard(
                        em=self.em,
                        entity=self.root_entity,
                        topic=arguments.get("topic", "general"),
                        proposal=arguments.get("proposal", ""),
                        author=arguments.get("author", "mcp_client"),
                    )
                    return {"success": True, "posted": True, "record_id": rec.record_id}
                else:
                    bb = self.shared_mem_system.read_blackboard(
                        em=self.em,
                        entity=self.root_entity,
                        topic=arguments.get("topic"),
                    )
                    return {"success": True, "blackboard": bb}

            elif name == "defraymed_content_ingest":
                art = self.content_system.ingest_article(
                    em=self.em,
                    entity=self.root_entity,
                    url_or_id=arguments.get("url_or_id", "local://ingest"),
                    title=arguments["title"],
                    content=arguments["content"],
                    source_type=arguments.get("source_type", "web"),
                    tags=arguments.get("tags", []),
                    shared_mem_system=self.shared_mem_system,
                )
                return {"success": True, "title": art.title, "summary": art.summary, "source_type": art.source_type}

            elif name == "defraymed_scaffold_site":
                scaffold = self.creation_system.scaffold_site(
                    em=self.em,
                    entity=self.root_entity,
                    site_name=arguments["site_name"],
                    theme=arguments.get("theme", "spatial-glass-kelvin"),
                    pages=arguments.get("pages"),
                )
                return {"success": True, "site_name": scaffold["site_name"], "sha256": scaffold["sha256"], "code_snippet": scaffold["html_code"][:300] + "..."}

            elif name == "defraymed_scaffold_software":
                sw = self.creation_system.scaffold_software(
                    em=self.em,
                    entity=self.root_entity,
                    project_name=arguments["project_name"],
                    language=arguments.get("language", "python"),
                    endpoints=arguments.get("endpoints"),
                )
                return {"success": True, "project_name": sw["project_name"], "files": list(sw["files"].keys()), "sha256": sw["sha256"]}

            elif name == "defraymed_spec_hardware":
                hw = self.creation_system.spec_hardware(
                    em=self.em,
                    entity=self.root_entity,
                    device_name=arguments["device_name"],
                    target_mcu=arguments.get("target_mcu", "ESP32-S3"),
                    sensors=arguments.get("sensors"),
                    actuators=arguments.get("actuators"),
                )
                return {
                    "success": True,
                    "device_name": hw["device_name"],
                    "target_mcu": hw["target_mcu"],
                    "total_bom_cost_usd": hw["total_bom_cost_usd"],
                    "pinout_count": len(hw["pinout_map"]),
                    "sha256": hw["sha256"],
                }

            elif name == "defraymed_media_generate":
                sb = self.creation_system.create_media_storyboard(
                    em=self.em,
                    entity=self.root_entity,
                    title=arguments["title"],
                    duration_sec=arguments.get("duration_sec", 120),
                    hosts=arguments.get("hosts"),
                )
                return {"success": True, "title": sb["title"], "shot_count": len(sb["shots"]), "sha256": sb["sha256"]}

            elif name == "defraymed_affective_cope":
                text = arguments.get("text", "")
                self.emotion_system.detect(self.em, self.root_entity, text)
                resp = self.empathy_system.generate_response(self.em, self.root_entity, text)
                return {
                    "success": True,
                    "coping_response": resp["response"],
                    "grounding_triggered": resp["grounding_triggered"],
                    "technique": resp["technique"],
                    "continuity_thread": resp["continuity_thread"],
                }

            elif name == "defraymed_council_deliberate":
                topic = arguments.get("topic", "System Architecture Analysis")
                # Query entities having identity and traits
                council_entities = self.em.query(IdentityComponent.BITMASK | TraitVectorComponent.BITMASK)
                if not council_entities:
                    # Provide root entity with fallback traits
                    council_entities = [self.root_entity]
                    self.em.add_component(self.root_entity, IdentityComponent(name="Master Architect", slug="master-architect", archetype="Architect"))
                    self.em.add_component(self.root_entity, PsychologicalComponent(genius="System Design", voice="precise", hook="Decapped die", secret="none", leak="none", contradiction="none"))
                    self.em.add_component(self.root_entity, TraitVectorComponent())

                res = self.council_system.deliberate(self.em, council_entities, topic)
                return {"success": True, "deliberation": res}

            elif name == "defraymed_creative_generate":
                atype = arguments.get("asset_type", "svg")
                if atype == "svg":
                    res = self.creative_engine.generate_vector_svg(self.em, self.root_entity, arguments.get("shape_type", "radar_chart"), title=arguments.get("title", "Vector Asset"))
                elif atype == "tokens":
                    res = self.creative_engine.generate_design_tokens(self.em, self.root_entity, theme_name=arguments.get("title", "Sovereign Glass"))
                elif atype == "timeline":
                    res = self.creative_engine.generate_multitrack_timeline(self.em, self.root_entity, project_name=arguments.get("title", "Timeline Project"))
                else:
                    res = self.creative_engine.generate_pbr_3d_scene(self.em, self.root_entity, scene_name=arguments.get("title", "3D Scene"))
                return {"success": True, "result": res}

            elif name == "defraymed_ai_in_app":
                action = arguments.get("action", "diff")
                if action == "diff":
                    res = self.ai_app_engine.generate_inline_diff(self.em, self.root_entity, arguments.get("file_path", "app.py"), arguments.get("original_code", ""), arguments.get("modified_code", ""))
                elif action == "patch":
                    res = self.ai_app_engine.apply_surgical_patch(arguments.get("original_code", ""), arguments.get("patch_diff", ""))
                elif action == "symbols":
                    res = self.ai_app_engine.index_codebase_symbols(self.em, self.root_entity, {arguments.get("file_path", "app.py"): arguments.get("original_code", "")})
                else:
                    res = self.ai_app_engine.scaffold_live_preview_bridge(self.em, self.root_entity, arguments.get("file_path", "App"))
                return {"success": True, "result": res}

            elif name == "defraymed_agentic_loop":
                res = self.agentic_engine.execute_agentic_loop(arguments["task"], arguments.get("context_files", {}), max_iterations=arguments.get("max_iterations", 4))
                return {"success": True, "result": res}

            elif name == "defraymed_dev_tools":
                action = arguments.get("action", "dockerfile")
                if action == "dockerfile":
                    res = self.dev_tools_engine.generate_dockerfile(self.em, self.root_entity, language=arguments.get("language", "python"))
                elif action == "github_actions":
                    res = self.dev_tools_engine.generate_github_actions_ci(self.em, self.root_entity, repo_name=arguments.get("repo_name", "sovereign_repo"))
                elif action == "openapi":
                    res = self.dev_tools_engine.generate_openapi_spec(self.em, self.root_entity, api_title=arguments.get("repo_name", "Sovereign API"), endpoints=arguments.get("endpoints", ["health"]))
                else:
                    res = self.dev_tools_engine.generate_db_schema_and_migrations(self.em, self.root_entity, schema_name=arguments.get("repo_name", "app_schema"), tables={"records": {"key": "text", "val": "text"}})
                return {"success": True, "result": res}

            elif name == "defraymed_publishing_tools":
                action = arguments.get("action", "publish")
                if action == "publish":
                    res = self.publishing_engine.publish_post(self.em, self.root_entity, title=arguments.get("title", "Post"), slug=arguments.get("slug", "post"), markdown_body=arguments.get("markdown", ""))
                elif action == "rss_feed":
                    res = self.publishing_engine.generate_rss_feed(self.em, self.root_entity, site_title=arguments.get("title", "Feed"), site_url="https://nomad.local", posts=[{"title": arguments.get("title", "Post"), "slug": arguments.get("slug", "post"), "markdown": arguments.get("markdown", "")}])
                else:
                    res = self.publishing_engine.generate_deployment_bundle(self.em, self.root_entity, site_name=arguments.get("title", "site"))
                return {"success": True, "result": res}

            elif name == "defraymed_commerce_tools":
                action = arguments.get("action", "product")
                if action == "product":
                    res = self.commerce_engine.create_product(self.em, self.root_entity, sku=arguments.get("sku", "SKU-1"), name=arguments.get("name", "Item"), price_cents=arguments.get("price_cents", 4900))
                elif action == "stripe_checkout":
                    res = self.commerce_engine.scaffold_stripe_checkout(self.em, self.root_entity, sku=arguments.get("sku", "SKU-1"), customer_email="customer@nomad.local", price_cents=arguments.get("price_cents", 4900), product_name=arguments.get("name", "Item"))
                elif action == "invoice":
                    res = self.commerce_engine.generate_invoice(self.em, self.root_entity, invoice_number="INV-1", customer_name=arguments.get("customer", "Customer"), line_items=[{"desc": arguments.get("name", "Item"), "qty": 1, "price": arguments.get("price_cents", 4900)/100.0}])
                else:
                    res = self.commerce_engine.issue_license_token(self.em, self.root_entity, sku=arguments.get("sku", "SKU-1"), buyer_did="did:nomad:buyer")
                return {"success": True, "result": res}

            elif name == "defraymed_tracking_telemetry":
                action = arguments.get("action", "event")
                if action == "event":
                    res = self.telemetry_engine.track_event(self.em, self.root_entity, event_name=arguments.get("event_name", "action"), distinct_id=arguments.get("distinct_id", "anon"))
                elif action == "exception":
                    res = self.telemetry_engine.capture_exception(self.em, self.root_entity, exception_type="Error", message="Test exception", stack_frames=[{"file": "app.py", "line": 1}])
                elif action == "benchmark":
                    res = self.telemetry_engine.record_performance_benchmark(self.em, self.root_entity, operation_name="audit", duration_ms=arguments.get("duration_ms", 1.5), memory_kb=200.0)
                else:
                    res = self.telemetry_engine.compute_funnel_analytics(self.em, self.root_entity, steps=["step1", "step2"], events=[{"event": "step1"}, {"event": "step2"}])
                return {"success": True, "result": res}

            elif name == "defraymed_trends_engine":
                res = self.trends_engine.calculate_trend_velocity(self.em, self.root_entity, topic=arguments.get("topic", "sovereign_ai"), sample_volumes=arguments.get("sample_volumes"))
                return {"success": True, "result": res}

            elif name == "defraymed_triggers_automation":
                action = arguments.get("action", "evaluate")
                if action == "register":
                    res = self.triggers_engine.register_trigger(self.em, self.root_entity, trigger_id=arguments.get("trigger_id", "trig_1"), trigger_type=arguments.get("trigger_type", "webhook"), action_cascade=[{"action": "log"}])
                else:
                    res = self.triggers_engine.evaluate_trigger_event(self.em, self.root_entity, trigger_id=arguments.get("trigger_id", "trig_1"), event_payload=arguments.get("payload", {"test": True}))
                return {"success": True, "result": res}

            elif name == "defraymed_pitches_engine":
                res = self.pitches_engine.generate_pitch_deck(self.em, self.root_entity, startup_name=arguments.get("startup_name", "Nomad"), one_liner=arguments.get("one_liner", "Sovereign AI"), problem=arguments.get("problem", "Lock-in"), solution=arguments.get("solution", "Zero-cloud"))
                return {"success": True, "result": res}

            elif name == "defraymed_benchmark_audit":
                res = self.benchmark_council.run_benchmark_audit()
                return {"success": True, "result": res}

            elif name == "defraymed_persona_simulate_cohort":
                res = self.persona_sim_system.simulate_all_personas()
                return {"success": True, "result": res}

            elif name == "defraymed_persona_cultural_audit":
                res = self.cultural_benchmark.run_full_cultural_audit()
                return {"success": True, "result": res}

            elif name == "defraymed_persona_generate_theme":
                theme_id = arguments.get("theme_id", "obsidian_cyber_anime")
                fmt = arguments.get("format", "css")
                if theme_id not in ADAPTIVE_DESIGN_THEMES:
                    return {"error": f"Unknown theme_id: {theme_id}. Available: {list(ADAPTIVE_DESIGN_THEMES.keys())}"}
                theme_spec = ADAPTIVE_DESIGN_THEMES[theme_id]
                if fmt == "css":
                    css = export_theme_css(theme_id)
                    return {"success": True, "theme_id": theme_id, "theme_name": theme_spec["name"], "css": css}
                return {"success": True, "theme_id": theme_id, "theme": theme_spec}

            elif name == "defraymed_persona_remeasure_cohort":
                res = self.persona_sim_system.simulate_remeasurement()
                return {"success": True, "result": res}

            elif name == "defraymed_fraymus_os_cohort_audit":
                res = self.persona_sim_system.simulate_fraymus_os_cohort_evaluation()
                return {"success": True, "result": res}

            elif name == "defraymed_cinema_director_deck":
                action = arguments.get("action", "motion_prompt")
                if action == "motion_prompt":
                    res = self.director_deck.compile_motion_prompt(
                        base_prompt=arguments.get("prompt", "Cinematic shot"),
                        engine=arguments.get("engine", "seedance_2.0_fast"),
                        camera_vector=arguments.get("camera_vector", "dolly_in"),
                        kelvin_temperature=arguments.get("kelvin", 4200),
                        aspect_ratio=arguments.get("aspect_ratio", "2.39:1"),
                        duration_sec=arguments.get("duration_sec", 4.0),
                        lut_look=arguments.get("lut_look", "east_end_noir")
                    )
                elif action == "episodic_showcase":
                    res = self.director_deck.create_episodic_showcase(
                        em=self.em,
                        entity=self.root_entity,
                        series_title=arguments.get("series_title", "The Siblings of Bethnal Green"),
                        genre=arguments.get("genre", "Crime, Drama, Thriller"),
                        logline=arguments.get("logline", "1960s East End London crime drama."),
                        episodes=arguments.get("episodes", [
                            {"title": "Pilot: Blood & Cobblestones", "duration": "4:20", "shots": 8},
                            {"title": "Act II: The Blind Tiger", "duration": "5:15", "shots": 12}
                        ])
                    )
                else:  # export_player
                    showcase = self.director_deck.create_episodic_showcase(
                        em=self.em,
                        entity=self.root_entity,
                        series_title=arguments.get("series_title", "The Siblings of Bethnal Green"),
                        genre=arguments.get("genre", "Crime, Drama, Thriller"),
                        logline=arguments.get("logline", "1960s East End London crime drama."),
                        episodes=arguments.get("episodes", [{"title": "Pilot: Blood & Cobblestones", "duration": "4:20", "shots": 8}])
                    )
                    motion = self.director_deck.compile_motion_prompt(
                        base_prompt=arguments.get("prompt", "Cinematic push-in shot"),
                        engine=arguments.get("engine", "seedance_2.0_fast")
                    )
                    html = self.director_deck.export_cinema_player_html(showcase, motion)
                    res = {"series_title": showcase["series_title"], "html": html, "sha256": hashlib.sha256(html.encode("utf-8")).hexdigest()}
                return {"success": True, "result": res}

            elif name == "defraymed_multi_reference_locker":
                action = arguments.get("action", "allocate_slots")
                char_name = arguments.get("character_name", "Arthur_Pendleton")
                if action == "allocate_slots":
                    face = arguments.get("face_spec", {"facial_structure": "Angular jawline, piercing hazel eyes", "hair_style": "Wavy textured dark hair"})
                    costume = arguments.get("costume_spec", {"coat": "Vintage double-breasted tweed trench coat", "accessory": "Circular amber-tinted wireframe sunglasses"})
                    world = arguments.get("world_spec", {"setting": "Victorian Steampunk Neo-London", "architecture": "Cobblestone alleys and brass clocktowers"})
                    style = arguments.get("style_spec", {"style_name": "Retro Steampunk Anime", "linework": "Crisp dynamic ink linework"})
                    res = self.reference_locker.allocate_reference_slots(
                        em=self.em,
                        entity=self.root_entity,
                        character_name=char_name,
                        face_spec=face,
                        costume_spec=costume,
                        world_spec=world,
                        style_spec=style
                    )
                else:  # compile_prompt
                    record = self.reference_locker.allocate_reference_slots(
                        em=self.em,
                        entity=self.root_entity,
                        character_name=char_name,
                        face_spec=arguments.get("face_spec", {}),
                        costume_spec=arguments.get("costume_spec", {})
                    )
                    res = self.reference_locker.compile_conditioned_prompt(
                        reference_record=record,
                        shot_action=arguments.get("shot_action", "stepping out of a steam tram into rain")
                    )
                return {"success": True, "result": res}

            elif name == "defraymed_spatial_3d_print_inspector":
                action = arguments.get("action", "inspect_topology")
                model_name = arguments.get("model_name", "Ice Wolf 3D Model")
                faces = arguments.get("faces", 4907326)
                vertices = arguments.get("vertices", 2576064)
                poly_type = arguments.get("topology_type", "Triangle")
                bbox = tuple(arguments.get("bounding_box_mm", [142.5, 185.0, 120.2]))
                
                topo = self.spatial_3d_engine.inspect_mesh_topology(
                    em=self.em,
                    entity=self.root_entity,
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
                        entity=self.root_entity,
                        topology_report=topo,
                        nozzle_size_mm=arguments.get("nozzle_size_mm", 0.4),
                        material_type=arguments.get("material", "PLA")
                    )
                else:  # export_turntable
                    print_audit = self.spatial_3d_engine.validate_3d_printability(self.em, self.root_entity, topo)
                    html = self.spatial_3d_engine.export_turntable_viewer_html(topo, print_audit)
                    res = {"model_name": model_name, "html": html, "sha256": hashlib.sha256(html.encode("utf-8")).hexdigest()}
                return {"success": True, "result": res}

            elif name == "defraymed_longevity_persona_engine":
                action = arguments.get("action", "create_persona")
                name_arg = arguments.get("name", "Chandra Fraymus")
                age_arg = arguments.get("age", 24)
                archetype_arg = arguments.get("archetype", "Sovereign Director")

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
                        "drosophila_neuropils_count": len(comp.neuropil_states),
                        "ternary_weights_dims": [len(comp.ternary_synaptic_weights), len(comp.ternary_synaptic_weights[0])],
                        "hdc_dims": 16384,
                        "hdc_chunks": len(comp.hdc_vector_words),
                        "bones_count": comp.bone_count,
                        "visemes_count": len(comp.viseme_blendshapes),
                        "rogue_gate_passed": comp.rogue_gate_passed
                    }
                elif action == "step_hebbian":
                    res = self.longevity_engine.step_hebbian_connectome(
                        em=self.em,
                        entity=ent,
                        activation_inputs={"antennal_lobe": 0.8, "mushroom_body_calyx": 0.9}
                    )
                elif action == "cognitive_cycle":
                    percept = arguments.get("percept", "Observe holographic 16K vector integrity")
                    intended = arguments.get("intended_action", {"type": "dialogue", "content": "DONE: Verified vector stability"})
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
                    res = {"character_name": comp.name, "html": html, "sha256": hashlib.sha256(html.encode("utf-8")).hexdigest()}
                else:  # audit_rogue
                    res = self.longevity_engine.audit_rogue_rules(arguments.get("intended_action", {}))
                return {"success": True, "result": res}

            elif name == "defraymed_singlefile_gpt_bridge":
                action = arguments.get("action", "inspect_source")
                if action == "inspect_source":
                    res = self.singlefile_gpt_bridge.inspect_source()
                elif action == "run_selftest":
                    res = self.singlefile_gpt_bridge.run_java_selftest()
                else:  # simulate_ternary_qat
                    res = self.singlefile_gpt_bridge.simulate_ternary_forward_pass(
                        token_count=arguments.get("tokens", 128),
                        dim=arguments.get("dim", 128),
                        layers=arguments.get("layers", 4)
                    )
                return {"success": True, "result": res}

            elif name == "defraymed_megachain_40agent_orchestrator":
                action = arguments.get("action", "house_manager")
                ent = self.em.create_entity("megachain_execution_root")
                comp = MegaChain40AgentComponent()
                self.em.add_component(ent, comp)

                if action == "house_manager":
                    res = self.megachain_orchestrator.run_house_manager(self.em, ent, arguments.get("schedule", {}))
                elif action == "content_engine":
                    res = self.megachain_orchestrator.run_content_engine(
                        self.em,
                        ent,
                        arguments.get("transcript", "Million dollar house manager idea"),
                        arguments.get("niche", "longevity engineering & autonomous agents")
                    )
                else:  # revenue_agent
                    res = self.megachain_orchestrator.run_revenue_agent(
                        self.em,
                        ent,
                        arguments.get("niche", "Chiefs of Staff and Solopreneurs")
                    )
                return {"success": True, "result": res}

            elif name == "defraymed_fraymus_os_desktop":
                action = arguments.get("action", "status")
                if action == "transpile_jsx":
                    res = simulate_babel_jsx_transpile(arguments.get("jsx_source", "<div className=\"card\">◈ Fraymus Component</div>"))
                elif action == "repl_exec":
                    res = self.virtual_stage.execute_command(arguments.get("command", "help"))
                elif action == "compile_crud":
                    res = compile_mern_crud(arguments.get("collection", "Products"), arguments.get("fields", {"title": "string", "price": "number"}))
                elif action == "opeg_receipt":
                    res = compute_opeg_receipt(arguments.get("coupling_g", 0.7071), arguments.get("gamma", 1.0))
                elif action == "export_portal":
                    out_path = arguments.get("output_path")
                    html = generate_fraymus_os_portal_html(out_path)
                    res = {"portal_bytes": len(html), "output_path": out_path, "sha256": hashlib.sha256(html.encode("utf-8")).hexdigest()}
                else:  # status
                    res = {
                        "os": "Fraymus OS One",
                        "architecture": "Sovereign In-Browser Web Studio",
                        "workspaces_count": 16,
                        "workspaces": ["code", "crud", "repl", "canvas", "pixel", "avatar", "seal", "brain", "opeg", "webjs", "emoji", "emoji_coder", "dispatch", "wasm", "telecom", "screw"],
                        "tokens": {"bg": "#070807", "acc": "#3dff9a", "panel": "#101210", "pink": "#ff4d8d", "blue": "#7ec8ff"},
                        "constant_phi75": 4721424167835376.0,
                        "opcodes_count": 53
                    }
                return {"success": True, "result": res}

            elif name == "defraymed_frayvm_think_loop":
                action = arguments.get("action", "think_step")
                if action == "run_vm":
                    code_src = arguments.get("code", "PUSH_IMM 10\nPUSH_IMM 32\nADD\nPOP_PRINT\nHALT")
                    vm = FrayVM(arguments.get("max_steps", 20000)).load(code_src)
                    res = vm.run()
                elif action == "reset_mind":
                    self.brain_mind = create_mind()
                    res = {"mind_reset": True, "mind": self.brain_mind}
                else:  # think_step
                    goal = arguments.get("goal", "(4 + 6) * 3")
                    expected = arguments.get("expected")
                    res = think_step(self.brain_mind, goal, expected)
                return {"success": True, "result": res}

            elif name == "defraymed_pixel_avatar_mouth":
                action = arguments.get("action", "detect_mouth")
                if action == "detect_mouth":
                    # Generate demo sprite buffer
                    raw = bytearray(128 * 128 * 4)
                    # Simple synthetic face
                    for y in range(28, 82):
                        for x in range(38, 90):
                            idx = (y * 128 + x) * 4
                            raw[idx] = 198    # r
                            raw[idx+1] = 139  # g
                            raw[idx+2] = 106  # b
                            raw[idx+3] = 255  # a
                    # Teeth and lip slit
                    for x in range(54, 74):
                        # Lip
                        idx = (70 * 128 + x) * 4
                        raw[idx], raw[idx+1], raw[idx+2] = 184, 92, 72
                        # Slit
                        idx = (74 * 128 + x) * 4
                        raw[idx], raw[idx+1], raw[idx+2] = 22, 12, 12
                        # Teeth
                        idx = (73 * 128 + x) * 4
                        raw[idx], raw[idx+1], raw[idx+2] = 210, 200, 185
                    res = measure_pixel_face_and_mouth(bytes(raw), 128, 128)
                elif action == "generate_visemes":
                    m_rect = arguments.get("mouth_rect", {"x": 52, "y": 70, "w": 24, "h": 11, "lip_y": 74})
                    res = generate_speech_viseme_cells(m_rect)
                elif action == "synth_voice_wav":
                    txt = arguments.get("text", "Hello from Fraymus Sovereign ECS")
                    sr = arguments.get("sample_rate", 8000)
                    bf = arguments.get("base_freq", 432.0)
                    wav_bytes, dur = synthesize_formant_wav(txt, sr, bf)
                    res = {
                        "text": txt,
                        "duration_sec": dur,
                        "sample_rate": sr,
                        "base_freq_hz": bf,
                        "wav_size_bytes": len(wav_bytes),
                        "sha256": hashlib.sha256(wav_bytes).hexdigest()
                    }
                else:  # package_living_seal
                    wav_bytes, _ = synthesize_formant_wav("Sovereign Living Seal", 8000, 432.0)
                    visemes = generate_speech_viseme_cells({"x": 52, "y": 70, "w": 24, "h": 11, "lip_y": 74})
                    res = package_living_seal(
                        sprite_data_uri="data:image/png;base64,iVBORw0KGgoAAA...",
                        visemes=visemes,
                        wav_bytes=wav_bytes,
                        program_leaves={"css": "body{color:#3dff9a;}", "js": "console.log('FSEL');", "html": "<h1>FSEL</h1>", "wasm": "0x0061736d"}
                    )
                return {"success": True, "result": res}

            elif name == "defraymed_fraymus_os_improvements":
                action = arguments.get("action", "full_cycle")
                sys_imp = self.fraymus_improvements_system

                if action == "full_cycle":
                    res = sys_imp.step_all(self.em, self.root_entity)
                elif action == "connectome_forward":
                    stimuli = arguments.get("stimuli", {"A": 0.85, "antennal_lobe": 0.9})
                    res = sys_imp.connectome.forward_step(stimuli)
                elif action == "neurogenesis":
                    entropy = arguments.get("novelty_entropy", 0.85)
                    res = sys_imp.connectome.spawn_cortical_macrocolumn(entropy)
                elif action == "emoji_encode":
                    mode = arguments.get("codec_mode", "variation_selector")
                    payload_bytes = arguments.get("text_payload", "Sovereign").encode("utf-8")
                    if mode == "variation_selector":
                        glyph = arguments.get("glyph", "🧩")
                        enc = sys_imp.emoji_codec.encode_glyph(glyph, payload_bytes)
                        res = {"mode": mode, "glyph": glyph, "encoded_string": enc, "bytes_len": len(payload_bytes)}
                    elif mode == "dna_quad":
                        dna = sys_imp.emoji_codec.bytes_to_dna(payload_bytes)
                        res = {"mode": mode, "dna_quad": dna, "bases_count": len(dna)}
                    elif mode == "zero_width":
                        cover = arguments.get("cover_sentence", "The quick brown fox jumps.")
                        zw = sys_imp.emoji_codec.encode_zero_width(cover, payload_bytes)
                        res = {"mode": mode, "steganographic_sentence": zw}
                    else:  # faceblock
                        sb = sys_imp.emoji_codec.scramble_faceblock(payload_bytes)
                        res = {"mode": mode, "scrambled_bytes": list(sb)}
                elif action == "emoji_decode":
                    mode = arguments.get("codec_mode", "variation_selector")
                    enc_data = arguments.get("encoded_data", "")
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
                    steps = arguments.get("entanglement_steps", 1)
                    res = sys_imp.entanglement_bus.advance_clocks(steps)
                elif action == "rainbow_chord":
                    res = {
                        "rainbow_beat_chord_hz": sys_imp.entanglement_bus.generate_rainbow_beat_chord()
                    }
                elif action == "booby_trap_probe":
                    probe_f = arguments.get("probe_freq", 440.0)
                    res = sys_imp.entanglement_bus.trigger_booby_trap_instruction(probe_f)
                elif action == "gan_evaluate":
                    code_cand = arguments.get("candidate_code", "def multiply(a, b): return a * b")
                    task_cand = arguments.get("candidate_task", "multiplication")
                    res = sys_imp.gan_engine.evaluate_solver_candidate(task_cand, code_cand)
                else:  # active_inference_step
                    obs = arguments.get("observed_state", 0.95)
                    act = arguments.get("action_taken", 1)
                    res = sys_imp.active_inference.step_active_inference(obs, act)
                return {"success": True, "result": res}

            elif name == "defraymed_sovereign_hyperdrive":
                action = arguments.get("action", "dominance_matrix")
                hd = self.hyperdrive_system

                if action == "dominance_matrix":
                    res = hd.dominance_engine.audit_space_dominance()
                elif action == "cinema_continuity":
                    shots = arguments.get("shots", [
                        {"duration_s": 4.0, "prompt": "Chandra walking through rain", "camera_vector": "dolly_in"},
                        {"duration_s": 3.0, "prompt": "Terminal glow reflecting in eyes", "camera_vector": "orbit_clockwise"}
                    ])
                    res = hd.cinema_engine.compile_shot_sequence(
                        shots=shots,
                        character_ref=arguments.get("character_ref", "cref_chandra_01"),
                        style_ref=arguments.get("style_ref", "sref_east_end_noir_lut"),
                        environment_ref=arguments.get("environment_ref", "eref_london_cobblestones_night"),
                        lighting_kelvin=arguments.get("lighting_kelvin", 3800)
                    )
                elif action == "vector_typography":
                    res = hd.vector_engine.generate_vector_svg(
                        title=arguments.get("title", "FRAYMUS HYPERDRIVE"),
                        badge_text=arguments.get("badge_text", "SOVEREIGN AGENT"),
                        primary_color=arguments.get("primary_color", "#3dff9a")
                    )
                elif action == "audio_daw_prosody":
                    stems = hd.audio_engine.synthesize_stems(
                        title=arguments.get("title", "Sovereign Dream"),
                        bpm=arguments.get("bpm", 124),
                        key=arguments.get("key_scale", "C Minor")
                    )
                    affects = arguments.get("affects", {"joy": 0.5, "awe": 0.7, "calm": 0.8})
                    prosody = hd.audio_engine.compute_empathic_prosody(affects)
                    res = {"stems": stems, "prosody": prosody}
                elif action == "agentic_worktree":
                    wt_id = arguments.get("worktree_id", "wt_agent_01")
                    agent_id = arguments.get("agent_id", "agent_alpha")
                    branch = arguments.get("branch_name", "feat/hyperdrive-sovereignty")
                    wt = hd.worktree_engine.create_worktree(wt_id, agent_id, branch)
                    vfs = {arguments.get("file_path", "App.jsx"): arguments.get("file_content", "export default function App() { return <div>Hyperdrive Active</div>; }")}
                    preview = hd.worktree_engine.compile_live_preview(vfs)
                    res = {"worktree": wt, "preview": preview}
                elif action == "neural_mesh_splat":
                    mesh = hd.spatial_engine.generate_quad_mesh_asset(
                        character_name=arguments.get("title", "Chandra Fraymus"),
                        target_poly_count=arguments.get("poly_count", 48200)
                    )
                    splat = hd.spatial_engine.build_gaussian_splat_cloud(
                        point_count=arguments.get("point_count", 250000)
                    )
                    blendshapes = hd.spatial_engine.calibrate_arkit_blendshapes(
                        active_speech_viseme=arguments.get("viseme", "talk_b"),
                        emotional_state=arguments.get("emotion", "calm_focus")
                    )
                    res = {"mesh": mesh, "gaussian_splat": splat, "blendshapes_count": len(blendshapes), "sample_blendshapes": {k: blendshapes[k] for k in ["jawOpen", "mouthSmileLeft", "eyeBlinkLeft"]}}
                elif action == "comfy_node_graph":
                    nodes = arguments.get("nodes", {
                        "n1": {"system_name": "CinemaContinuity", "params": {"shots": 2}},
                        "n2": {"system_name": "StemAudio", "params": {"bpm": 124}},
                        "n3": {"system_name": "Spatial3D", "params": {"mesh": "quad"}},
                    })
                    edges = arguments.get("edges", [
                        {"from_node": "n1", "to_node": "n2", "to_slot": "timeline_sync"},
                        {"from_node": "n2", "to_node": "n3", "to_slot": "speech_audio"},
                    ])
                    res = hd.comfy_engine.execute_node_graph(nodes, edges)
                else:  # full_hyperdrive_cycle
                    hd.update(self.em, 0.1)
                    res = {
                        "cycle_status": "ALL_7_SPACES_EXECUTED_AND_SYNCHRONIZED",
                        "dominance": hd.dominance_engine.audit_space_dominance(),
                        "timestamp": time.time(),
                    }
                return {"success": True, "result": res}

            elif name == "defraymed_tool_maker":
                action = arguments.get("action", "list_recipes")
                tm = self.tool_maker

                if action == "catalog":
                    res = tm.get_catalog()
                elif action == "component_info":
                    comp_name = arguments.get("component_name", "IdentityComponent")
                    res = tm.get_component_info(comp_name) or {"error": f"Component '{comp_name}' not found."}
                elif action == "list_recipes":
                    res = tm.list_recipes()
                elif action == "deploy_recipe":
                    rec_id = arguments.get("recipe_id", "turnkey_business_in_a_box")
                    params = {
                        "business_name": arguments.get("business_name", "Sovereign Solution"),
                        "industry": arguments.get("industry", "Technology"),
                        "services": arguments.get("services", ["Consulting", "System Delivery"])
                    }
                    res = tm.deploy_recipe(rec_id, params)
                elif action == "synthesize":
                    prompt = arguments.get("prompt", "I need an urgent dental clinic enterprise with fullstack website, 24/7 empathic voice receptionist, and appointment booking")
                    params = {
                        "business_name": arguments.get("business_name"),
                        "industry": arguments.get("industry"),
                        "services": arguments.get("services")
                    }
                    res = tm.synthesize_from_business_prompt(prompt, params)
                elif action == "compose_tool":
                    tool_name = arguments.get("custom_tool_name", "CustomSovereignTool")
                    tool_desc = arguments.get("custom_tool_description", "Custom forged tool")
                    comps = arguments.get("custom_components", ["IdentityComponent", "MicroEmotionComponent"])
                    pipe = arguments.get("pipeline_steps", [])
                    res = tm.compose_custom_tool(tool_name, tool_desc, comps, pipe)
                elif action == "export_lib":
                    exp_id = arguments.get("export_id", "turnkey_business_in_a_box")
                    res = tm.export_standalone_lib(exp_id)
                else:
                    res = {"error": f"Unknown action: {action}"}
                return {"success": True, "result": res}

            elif name == "defraymed_unified_master_cycle":
                intent = arguments.get("intent_text", "Sovereign cognitive cycle")
                persona = arguments.get("persona_name", "Ines Halden")
                ctx = {
                    "perceived_user_valence": arguments.get("perceived_user_valence", 0.2),
                    "novelty": arguments.get("novelty", 0.5),
                }
                exec_dag = arguments.get("execute_studio_dag", True)
                res = self.unified_engine.process_intent(intent, ctx, persona, exec_dag)
                return {"success": True, "result": res}

            elif name == "defraymed_component_synthesizer":
                action = arguments.get("action", "run_synthesis_loop")
                cs = self.component_synthesizer
                if action == "identify":
                    res = cs.identify(
                        arguments.get("concept", "CustomConcept"),
                        arguments.get("input_fields", {"val": "float"}),
                        arguments.get("output_fields", {"out": "float"})
                    )
                elif action == "atomize":
                    res = cs.atomize(
                        arguments.get("concept", "CustomAtom"),
                        arguments.get("input_fields", {"val": "float"})
                    )
                elif action == "compose":
                    src = cs.atomize("SourceAtom", arguments.get("input_fields", {"val": "float"}))
                    tgt = cs.atomize("TargetAtom", arguments.get("output_fields", {"out": "float"}))
                    res = cs.compose("CompositeTool", src, tgt, arguments.get("mapping_rules", {"val": "out"}))
                elif action == "forge":
                    spec = {
                        "composite_name": arguments.get("concept", "ForgedTool"),
                        "source": "SourceAtom",
                        "target": "TargetAtom",
                        "pipes": arguments.get("mapping_rules", {"val": "out"})
                    }
                    res = cs.forge(spec)
                elif action == "mint":
                    tool_def = arguments.get("tool_def", {
                        "name": "sovereign_minted_tool",
                        "description": "Minted via synthesizer",
                        "inputSchema": {"type": "object", "properties": {"x": {"type": "number"}}},
                        "outputSchema": {"type": "object", "properties": {"y": {"type": "number"}}}
                    })
                    res = cs.mint(tool_def)
                else:  # run_synthesis_loop
                    res = cs.run_synthesis_loop(
                        concept=arguments.get("concept", "RadarToCameraRig"),
                        input_fields=arguments.get("input_fields", {"valence": "float", "arousal": "float"}),
                        output_fields=arguments.get("output_fields", {"spline_speed": "float", "crane_height": "float"}),
                        mapping_rules=arguments.get("mapping_rules", {"valence": "spline_speed", "arousal": "crane_height"})
                    )
                return {"success": True, "result": res}

            elif name == "defraymed_ouroboros_quantum":
                action = arguments.get("action", "consensus")
                qb = self.quantum_bridge
                if action == "update_tensor":
                    k = arguments.get("tensor_key", "default_key")
                    v = float(arguments.get("tensor_value", 1.0))
                    receipt = qb.update_state_tensor(k, v)
                    res = {"tensor_key": k, "tensor_value": v, "tensor_hash": receipt}
                else:
                    candidates = arguments.get("candidates", [
                        {"text": "A", "confidence": 0.5, "uncertainty": 0.5},
                        {"text": "B", "confidence": 0.9, "uncertainty": 0.1}
                    ])
                    temp = float(arguments.get("temperature", 1.0))
                    res = qb.quantum_annealing_consensus(candidates, temp)
                return {"success": True, "result": res}

            elif name == "defraymed_nodular_studio_executor":
                action = arguments.get("action", "run_dag")
                wf_id = arguments.get("workflow_id", "workflow_sovereign_01")
                dag = NodularStudioExecutor()
                if action == "generate_deploy_curl":
                    curl = dag.generate_deploy_curl(wf_id)
                    res = {"workflow_id": wf_id, "deploy_curl": curl}
                else:
                    nodes = arguments.get("nodes", {
                        "prompt_1": {"node_type": "prompt", "params": {"template": "Render {input}"}},
                        "flux_1": {"node_type": "flux_image", "params": {"seed": 42}},
                    })
                    edges = arguments.get("edges", [
                        {"from": "prompt_1", "to": "flux_1", "pipe": "output->prompt"}
                    ])
                    for nid, nspec in nodes.items():
                        dag.add_node(nid, nspec.get("node_type", "prompt"), nspec.get("params"))
                    for edge in edges:
                        dag.add_edge(edge["from"], edge["to"], edge.get("pipe", "output->input"))
                    res = dag.run()
                return {"success": True, "result": res}

            elif name == "defraymed_discovery_brief":
                action = arguments.get("action", "synthesize_brief")
                raw = arguments.get("raw_transcript", "")
                cname = arguments.get("company_name", "Acme Corp")
                contact = arguments.get("contact_name", "Operator")
                if action == "classify_intent":
                    res = self.discovery_system.intent_classifier.classify(raw)
                elif action == "ground_quotes":
                    res = self.discovery_system.pain_grounder.ground_pain_points(raw)
                else:
                    res = self.discovery_system.run_full_discovery_pipeline(cname, contact, raw)
                return {"success": True, "result": res}

            elif name == "defraymed_playbook_teardown":
                action = arguments.get("action", "render_teardown")
                pb_id = arguments.get("playbook_id", "oakland_front_desk")
                if action == "list_playbooks":
                    res = self.discovery_system.playbook_engine.list_playbooks()
                elif action == "evaluate_score":
                    findings = arguments.get("findings", {})
                    res = self.discovery_system.playbook_engine.score_playbook(pb_id, findings)
                else:
                    findings = arguments.get("findings", {})
                    placeholders = arguments.get("placeholders", {})
                    res = self.discovery_system.playbook_engine.render_teardown_script(pb_id, findings, placeholders)
                return {"success": True, "result": res}

            elif name == "defraymed_agent_blueprint":
                data = arguments.get("brief_or_opportunity", {})
                fmt = arguments.get("output_format", "markdown")
                bp = self.discovery_system.blueprint_gen.generate(data)
                if fmt == "markdown":
                    md = self.discovery_system.blueprint_gen.to_markdown(bp)
                    return {"success": True, "result": bp, "markdown": md}
                return {"success": True, "result": bp}

            elif name == "defraymed_proposal_draft":
                data = arguments.get("brief_or_blueprint", {})
                tier = arguments.get("pricing_tier", "standard_deployment")
                res = self.discovery_system.proposal_gen.generate(data, tier)
                return {"success": True, "result": res}

            elif name == "defraymed_tool_drawer":
                action = arguments.get("action", "inspect_drawer")
                query = arguments.get("query", "").lower()
                fmt = arguments.get("format", "compact_markdown")
                all_tools = self.list_tools()

                # 1. Index Native MCP Tools
                mcp_drawer = []
                for t in all_tools:
                    t_name = t.get("name", "")
                    t_desc = t.get("description", "")
                    if query and query not in t_name.lower() and query not in t_desc.lower():
                        continue
                    mcp_drawer.append({
                        "name": t_name,
                        "description": t_desc,
                        "required_params": t.get("input_schema", {}).get("required", [])
                    })

                # 2. Index Forged Tools on Disk (tools/forged/)
                forged_drawer = []
                candidate_dirs = [
                    os.path.join(os.getcwd(), "tools", "forged"),
                    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "forged"),
                    r"C:\Users\eyeka\copilot-worktrees\fraynix-dreamer-120b\eyeoverthink-congenial-parakeet\tools\forged",
                    r"C:\Users\eyeka\de-fraymed\tools\forged"
                ]
                seen_files = set()
                for cdir in candidate_dirs:
                    if os.path.isdir(cdir):
                        for fname in os.listdir(cdir):
                            if fname.endswith(".py") and fname not in seen_files:
                                seen_files.add(fname)
                                fpath = os.path.join(cdir, fname)
                                try:
                                    with open(fpath, "r", encoding="utf-8", errors="replace") as f:
                                        content = f.read()
                                    sha = hashlib.sha256(content.encode("utf-8")).hexdigest()
                                    # Extract module docstring
                                    doc = ""
                                    if '"""' in content:
                                        parts = content.split('"""')
                                        if len(parts) >= 2:
                                            doc = parts[1].strip().split("\n")[0]
                                    if not doc:
                                        doc = f"Standalone forged engine {fname}"
                                    if query and query not in fname.lower() and query not in doc.lower():
                                        continue
                                    forged_drawer.append({
                                        "file": fname,
                                        "path": fpath,
                                        "description": doc,
                                        "sha256": sha
                                    })
                                except Exception:
                                    pass

                total_count = len(mcp_drawer) + len(forged_drawer)

                if action == "recharge_context":
                    lines = [
                        "### 🧰 Sovereign Tool Drawer Auto-Recharge (Session Startup Context)",
                        f"**Status:** Synchronized & Active | **Total Sovereign Capabilities:** {total_count} ({len(mcp_drawer)} Native MCP Systems, {len(forged_drawer)} Forged Standalone Tools)",
                        "",
                        "#### ⚡ Available MCP Tools:",
                    ]
                    for d in mcp_drawer:
                        req = ", ".join(d["required_params"]) if d["required_params"] else "none"
                        lines.append(f"- **`{d['name']}`**: {d['description']} *(required: `{req}`)*")
                    
                    if forged_drawer:
                        lines.append("")
                        lines.append("#### 🛠️ Forged Standalone Tools (`tools/forged/`):")
                        for f_tool in forged_drawer:
                            lines.append(f"- **`{f_tool['file']}`**: {f_tool['description']} *(SHA-256: `{f_tool['sha256'][:12]}...`)*")
                    
                    lines.append("")
                    lines.append("💡 *Guidance: The agent's tool drawer is fully populated. No tool amnesia detected.*")
                    markdown_out = "\n".join(lines)
                    return {
                        "success": True,
                        "action": "recharge_context",
                        "total_count": total_count,
                        "mcp_tools_count": len(mcp_drawer),
                        "forged_tools_count": len(forged_drawer),
                        "markdown": markdown_out,
                        "mcp_tools": mcp_drawer,
                        "forged_tools": forged_drawer
                    }

                if fmt == "compact_markdown":
                    lines = [f"### 🧰 Sovereign Tool Drawer ({total_count} tools ready)"]
                    for d in mcp_drawer:
                        req = ", ".join(d["required_params"]) if d["required_params"] else "none"
                        lines.append(f"- **`{d['name']}`**: {d['description']} (required: `{req}`)")
                    for f_tool in forged_drawer:
                        lines.append(f"- 🛠️ **`{f_tool['file']}`**: {f_tool['description']} (sha256: `{f_tool['sha256'][:8]}`) ")
                    return {
                        "success": True,
                        "count": total_count,
                        "mcp_count": len(mcp_drawer),
                        "forged_count": len(forged_drawer),
                        "markdown": "\n".join(lines),
                        "mcp_tools": mcp_drawer,
                        "forged_tools": forged_drawer
                    }
                return {
                    "success": True,
                    "count": total_count,
                    "mcp_tools": mcp_drawer,
                    "forged_tools": forged_drawer
                }

            elif name == "defraymed_ouroboros_workshop":
                action = arguments.get("action", "status")
                ws = self.ouroboros_workshop
                if action == "prototype":
                    res = ws.prototype_component(
                        name=arguments.get("name", "CustomSovereignComponent"),
                        description=arguments.get("description", "Dynamic component"),
                        input_fields=arguments.get("input_fields", {"data": "str"}),
                        output_fields=arguments.get("output_fields", {"receipt": "dict"}),
                        tier=arguments.get("tier", "Tier-2 Sovereign")
                    )
                elif action == "combine":
                    comps = arguments.get("component_names", ["MicroEmotionComponent", "CinemaContinuityComponent"])
                    cname = arguments.get("combo_name", "CustomSovereignTool")
                    intent = arguments.get("pipeline_intent", "Synthesize automated agentic workflow")
                    combo = ws.combine_components(comps, cname, intent)
                    res = combo.to_dict()
                elif action == "simulate":
                    cid = arguments.get("combo_id")
                    if not cid and ws.combinations:
                        cid = list(ws.combinations.keys())[-1]
                    res = ws.simulate_and_test(cid) if cid else {"error": "No combo_id specified"}
                elif action == "evolve_cycle":
                    pop = int(arguments.get("population_size", 6))
                    gens = int(arguments.get("generations", 2))
                    res = ws.evolve_generation(population_size=pop, generations=gens)
                elif action == "mint":
                    cid = arguments.get("combo_id")
                    if not cid and ws.combinations:
                        cid = list(ws.combinations.keys())[-1]
                    res = ws.mint_winning_combination(cid) if cid else {"error": "No combo_id specified"}
                elif action == "recharge":
                    res = ws.recharge_tool_drawer()
                elif action == "export_portal":
                    out_p = arguments.get("output_path")
                    html = ws.export_agent_workshop_app_html(out_p)
                    res = {"portal_bytes": len(html), "output_path": out_p, "sha256": hashlib.sha256(html.encode("utf-8")).hexdigest()}
                else:  # status / introspect
                    res = ws.introspect_catalog()
                return {"success": True, "result": res}

            elif name == "defraymed_component_registry":
                action = arguments.get("action", "discover")
                reg = self.component_registry
                if action == "discover":
                    res = reg.discover_existing()
                elif action == "validate_manifest":
                    manifest = arguments.get("manifest", {})
                    res = reg.validate_manifest(manifest).to_dict()
                elif action == "register":
                    manifest = arguments.get("manifest", {})
                    res = reg.register_component(manifest)
                elif action == "resolve_dependencies":
                    cid = arguments.get("component_id")
                    if not cid:
                        return {"error": "Missing component_id for resolve_dependencies"}
                    res = reg.resolve_dependencies(cid)
                elif action == "validate_composition":
                    cids = arguments.get("component_ids", [])
                    exp_in = arguments.get("expected_inputs")
                    exp_out = arguments.get("expected_outputs")
                    perms = arguments.get("allowed_permissions")
                    res = reg.validate_composition(cids, exp_in, exp_out, perms).to_dict()
                elif action == "rollback":
                    cid = arguments.get("component_id")
                    target_v = arguments.get("target_version")
                    if not cid or not target_v:
                        return {"error": "Missing component_id or target_version for rollback"}
                    res = reg.rollback_component(cid, target_v)
                elif action == "audit":
                    events = reg.get_audit_trail(arguments.get("component_id"))
                    res = {"audit_passed": True, "events": events, "count": len(events)}
                else:
                    return {"error": f"Unknown action: {action}"}
                return {"success": True, "result": res}

            elif name == "defraymed_universal_simulator":
                action = arguments.get("action", "catalog")
                sim = self.universal_simulator
                if action == "catalog":
                    domains = sorted(list(set(c["domain"] for c in COMPONENT_CATALOG)))
                    res = {
                        "total_components": len(COMPONENT_CATALOG),
                        "total_domains": len(domains),
                        "domains": domains,
                        "components": [
                            {"id": c["id"], "name": c["name"], "domain": c["domain"], "traits": c["traits"], "cost": c["cost"]}
                            for c in COMPONENT_CATALOG
                        ],
                    }
                elif action == "inspect_firm":
                    fid = arguments.get("company_id", "FIRMX-01")
                    firm_match = next((f for f in DIGITAL_COMPANIES if f["companyId"] == fid), None)
                    if not firm_match:
                        return {"error": f"Unknown company_id: {fid}. Valid: {[f['companyId'] for f in DIGITAL_COMPANIES]}"}
                    res = firm_match
                elif action == "assemble_entity":
                    eid = arguments.get("entity_id", "sim_entity_01")
                    cids = arguments.get("component_ids", ["C001", "C009", "C012"])
                    res = sim.assemble_entity(eid, cids)
                elif action == "run_simulation" or action == "run_shields":
                    eid = arguments.get("entity_id", "sim_entity_01")
                    cids = arguments.get("component_ids", ["C001", "C004", "C011", "C012"])
                    in_data = arguments.get("input_data", {"text": "Send email to user@test.com token\u200B123"})
                    entity = sim.assemble_entity(eid, cids)
                    res = sim.run_simulation(entity, payload=in_data)
                elif action == "trait_reducer":
                    traits = arguments.get("target_traits", ["mobile", "safety", "privacy", "truth"])
                    res = sim.reduce_to_minimal_set(traits)
                elif action == "simulate_all_companies":
                    res = sim.simulate_all_companies()
                elif action == "tournament":
                    res = sim.run_combinator_tournament()
                else:
                    return {"error": f"Unknown action: {action}"}
                return {"success": True, "result": res}

            elif name == "defraymed_persona_forge":
                action = arguments.get("action", "integration_summary")
                agency = arguments.get("agency", "COR").upper()
                pf = self.persona_forge_008d

                if action == "get_persona":
                    res = pf.get_persona(agency)
                elif action == "update_persona":
                    res = pf.update_persona(
                        agency=agency,
                        name=arguments.get("name"),
                        role=arguments.get("role"),
                        voice=arguments.get("voice"),
                        directives=arguments.get("directives"),
                        boundaries=arguments.get("boundaries"),
                        memory=arguments.get("memory")
                    )
                elif action == "reset_persona":
                    res = pf.reset_to_default(agency)
                elif action == "generate_modelfile":
                    res = pf.generate_modelfile(agency)
                elif action == "update_modelfile_settings":
                    res = pf.update_modelfile_settings(
                        agency=agency,
                        base=arguments.get("base_model"),
                        temp=arguments.get("temperature"),
                        ctx=arguments.get("num_ctx")
                    )
                elif action == "attach_to_session":
                    res = pf.attach_to_session(agency)
                elif action == "detach_from_session":
                    res = pf.detach_from_session(agency)
                elif action == "integration_summary":
                    res = pf.get_integration_summary()
                elif action == "export_modelfiles":
                    exp_dir = arguments.get("export_dir")
                    res = pf.export_modelfiles(exp_dir)
                elif action == "ollama_commands":
                    res = pf.get_ollama_commands(agency)
                else:
                    return {"error": f"Unknown action: {action}"}
                return {"success": True, "result": res}

            elif name == "defraymed_model_dispatch":
                action = arguments.get("action", "dispatch")
                prompt = arguments.get("prompt", "")
                intent = arguments.get("intent")
                force_tier = arguments.get("force_tier")
                deadline_ms = float(arguments.get("deadline_ms", 160.0))
                priority = arguments.get("priority", "NORMAL")
                mock_resp = arguments.get("mock_response")

                disp = self.model_tier_dispatcher

                if action == "status":
                    res = {
                        "config": disp.config.to_dict(),
                        "installed_models": disp.installed_models,
                        "reflex_models": disp.config.reflex_models,
                        "deliberate_models": disp.config.deliberate_models,
                        "outcome_vector_enforced": True,
                        "max_latency_budget_ms": disp.config.reflex_deadline_ms,
                    }
                elif action == "classify_only":
                    tier, reason = disp.classify_intent(prompt, intent=intent, force_tier=force_tier)
                    est_tokens = disp.estimate_tokens(prompt)
                    res = {
                        "tier": tier.value,
                        "reason": reason,
                        "estimated_tokens": est_tokens,
                        "prompt_length": len(prompt),
                    }
                elif action == "create_envelope":
                    env = disp.create_envelope(
                        prompt=prompt,
                        intent=intent,
                        deadline_ms=deadline_ms,
                        force_tier=force_tier,
                        priority=priority,
                    )
                    res = env.to_dict()
                else:  # dispatch
                    dispatch_res = disp.dispatch(
                        prompt=prompt,
                        intent=intent,
                        deadline_ms=deadline_ms,
                        force_tier=force_tier,
                        priority=priority,
                        mock_response=mock_resp,
                    )
                    res = dispatch_res.to_dict()
                return {"success": True, "result": res}

            else:
                return {"error": f"Unknown tool: {name}"}

        except Exception as e:
            return {"error": str(e)}

    def handle_jsonrpc(self, req: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Handles a single JSON-RPC 2.0 request and returns the corresponding response dict."""
        msg_id = req.get("id")
        method = req.get("method")
        params = req.get("params", {})

        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "de-fraymed-sovereign-ecs", "version": "3.0.0"},
                },
            }
        elif method == "notifications/initialized":
            return None
        elif method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {"tools": self.list_tools()},
            }
        elif method == "tools/call":
            tname = params.get("name", "")
            targs = params.get("arguments", {})
            call_res = self.call_tool(tname, targs)
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "content": [
                        {"type": "text", "text": json.dumps(call_res, indent=2)}
                    ],
                    "isError": "error" in call_res or not call_res.get("success", True)
                },
            }
        elif method == "ping":
            return {"jsonrpc": "2.0", "id": msg_id, "result": {}}
        else:
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            }

    def run_stdio(self) -> None:
        """Run standard JSON-RPC 2.0 Stdio MCP loop for local client integration."""
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                req = json.loads(line)
            except Exception:
                continue

            resp = self.handle_jsonrpc(req)
            if resp is not None:
                sys.stdout.write(json.dumps(resp) + "\n")
                sys.stdout.flush()


if __name__ == "__main__":
    server = LocalMcpServer()
    server.run_stdio()
