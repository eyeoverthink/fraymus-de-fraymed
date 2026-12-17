"""
DE-FRAYMED Component Catalog & Architectural Matrix
Comprehensive mapping of all 51 ECS components across 10 functional tiers.
Each component is dependency-free, operates standalone, and connects via the ECS SynapseBus.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional, Type
from .core import Component
from .components import *


@dataclass
class ComponentMetadata:
    bitmask: int
    component_class: Type[Component]
    name: str
    tier: str
    category: str
    description: str
    inputs: List[str]
    outputs: List[str]
    standalone_usage: str
    interoperability_hooks: List[str]
    market_equivalents: List[str]


class ComponentCatalog:
    """
    Introspectable, dependency-free registry mapping every component in DE-FRAYMED.
    Enables meta-tooling: gives agents and developers the tools to make tools.
    """

    TIERS = [
        "1_COGNITIVE_SUBSTRATE",
        "2_EMOTION_AND_EMPATHY",
        "3_SHARED_MEMORY_AND_HARVEST",
        "4_WORLD_CLASS_ENTERPRISE",
        "5_DEMOGRAPHIC_CULTURE",
        "6_CINEMA_AND_SPATIAL",
        "7_LONGEVITY_AND_MEGACHAIN",
        "8_FRAYMUS_OS_DESKTOP",
        "9_ADVANCED_SOVEREIGN",
        "10_STUDIO_HYPERDRIVE",
        "11_DISCOVERY_AND_PLAYBOOK",
    ]

    def __init__(self):
        self._registry: Dict[int, ComponentMetadata] = {}
        self._by_name: Dict[str, ComponentMetadata] = {}
        self._populate_catalog()

    def _register(self, meta: ComponentMetadata):
        self._registry[meta.bitmask] = meta
        self._by_name[meta.name] = meta
        self._by_name[meta.component_class.__name__] = meta

    def _populate_catalog(self):
        # ─── TIER 1: COGNITIVE SUBSTRATE ───
        self._register(ComponentMetadata(
            bitmask=MASK_IDENTITY,
            component_class=IdentityComponent,
            name="IdentityComponent",
            tier="1_COGNITIVE_SUBSTRATE",
            category="Identity & DID",
            description="Agent identity, name, slug, archetype, and decentralized identifier (DID).",
            inputs=["name", "slug", "archetype"],
            outputs=["did", "created_at"],
            standalone_usage="c = IdentityComponent(name='Chandra', slug='chandra', archetype='Sovereign Director')",
            interoperability_hooks=["MASK_PSYCHOLOGY", "MASK_RECEIPT_LEDGER", "MASK_USER_PERSONA"],
            market_equivalents=["W3C DID", "Soulbound Token", "OpenID Connect"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_PSYCHOLOGY,
            component_class=PsychologicalComponent,
            name="PsychologicalComponent",
            tier="1_COGNITIVE_SUBSTRATE",
            category="Psychology & Voice",
            description="Agent genius, voice cadence, hook, secret, leak, contradiction, and kill switch.",
            inputs=["genius", "voice", "hook", "secret", "leak", "contradiction"],
            outputs=["council_role"],
            standalone_usage="c = PsychologicalComponent(genius='Systems Architecture', voice='Concise, precise', hook='Zero Cloud Fees', secret='Decapped silicon die', leak='Organic drift', contradiction='Rigid logic with poetic cadence')",
            interoperability_hooks=["MASK_IDENTITY", "MASK_TRAITS", "MASK_MICRO_EMOTION"],
            market_equivalents=["Character.ai Persona", "ElevenLabs Voice Profile"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_TRAITS,
            component_class=TraitVectorComponent,
            name="TraitVectorComponent",
            tier="1_COGNITIVE_SUBSTRATE",
            category="Personality Vectors",
            description="6-axis personality trait scores: rigor, empathy, chaos, taste, speed, skepticism.",
            inputs=["rigor", "empathy", "chaos", "taste", "speed", "skepticism"],
            outputs=["trait_vector_dict"],
            standalone_usage="c = TraitVectorComponent(rigor=90, empathy=85, chaos=20, taste=95, speed=80, skepticism=75)",
            interoperability_hooks=["MASK_PSYCHOLOGY", "MASK_MICRO_EMOTION", "MASK_RADAR_WOBBLE"],
            market_equivalents=["Big Five OCEAN", "MBTI", "Cognitive Vector Engine"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_HEBBIAN_MEMORY,
            component_class=HebbianMemoryComponent,
            name="HebbianMemoryComponent",
            tier="1_COGNITIVE_SUBSTRATE",
            category="Associative Memory",
            description="Ternary associative synaptic weights: neurons that fire together wire together.",
            inputs=["weights", "emoji_table", "borrow_edges"],
            outputs=["activated_associative_tokens"],
            standalone_usage="c = HebbianMemoryComponent(weights={('agent', 'sovereign'): {'defraymed': 1.0}})",
            interoperability_hooks=["MASK_FLYGNN_BRAIN", "MASK_FLYGNN_CONNECTOME", "MASK_SHARED_MEMORY"],
            market_equivalents=["Hopfield Network", "Spiking Neural Net", "Hebbian Plasticity"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_FLYGNN_BRAIN,
            component_class=FlyGNNBrainComponent,
            name="FlyGNNBrainComponent",
            tier="1_COGNITIVE_SUBSTRATE",
            category="Neuromorphic Brain",
            description="1,000-neuron connectome partitioned across 10 functional neuropils (AL, MB, CX, VNC, etc.).",
            inputs=["activations", "neuropil_offsets"],
            outputs=["step_count", "coherence"],
            standalone_usage="c = FlyGNNBrainComponent(activations=[0.1]*1000, coherence=0.88)",
            interoperability_hooks=["MASK_HEBBIAN_MEMORY", "MASK_FLYGNN_CONNECTOME", "MASK_FRAYVM_THINK_LOOP"],
            market_equivalents=["Drosophila Connectome", "Brian2", "Spikey SNN"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_MODEL_BINDING,
            component_class=ModelBindingComponent,
            name="ModelBindingComponent",
            tier="1_COGNITIVE_SUBSTRATE",
            category="Local LLM Inference",
            description="Offline model binding for Ollama personas (Hermes3, Llama3, Mistral, Gemma).",
            inputs=["model_id", "temperature", "top_p", "num_ctx", "system_prompt"],
            outputs=["model_dispatch_ready"],
            standalone_usage="c = ModelBindingComponent(model_id='hermes3:latest', temperature=0.7, num_ctx=8192)",
            interoperability_hooks=["MASK_SINGLEFILE_GPT", "MASK_MEGACHAIN_40AGENT", "MASK_TOOL_GRANT"],
            market_equivalents=["Ollama API", "vLLM", "llama.cpp"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_TOOL_GRANT,
            component_class=ToolGrantComponent,
            name="ToolGrantComponent",
            tier="1_COGNITIVE_SUBSTRATE",
            category="Security & Sandboxing",
            description="Allowed tool whitelists and banned AST tokens protecting local runtime execution.",
            inputs=["allowed_tools", "banned_ast_tokens"],
            outputs=["is_tool_permitted"],
            standalone_usage="c = ToolGrantComponent(allowed_tools={'chat', 'compile_crud'})",
            interoperability_hooks=["MASK_MODEL_BINDING", "MASK_COEVOLUTIONARY_GAN"],
            market_equivalents=["eBPF Sandboxing", "gVisor", "Docker Cap-Drop"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_RECEIPT_LEDGER,
            component_class=ReceiptLedgerComponent,
            name="ReceiptLedgerComponent",
            tier="1_COGNITIVE_SUBSTRATE",
            category="Cryptographic Provenance",
            description="Append-only SHA-256 Merkle fossil receipts with Ed25519 cryptographic signatures.",
            inputs=["receipts"],
            outputs=["latest_hash", "audit_chain"],
            standalone_usage="c = ReceiptLedgerComponent()",
            interoperability_hooks=["MASK_IDENTITY", "MASK_OPEG_PUISEUX_RECEIPT", "MASK_SHARED_MEMORY"],
            market_equivalents=["Certificate Transparency", "Git Tree", "Merkle DAG"]
        ))

        # ─── TIER 2: EMOTION AND EMPATHY ───
        self._register(ComponentMetadata(
            bitmask=MASK_MICRO_EMOTION,
            component_class=MicroEmotionComponent,
            name="MicroEmotionComponent",
            tier="2_EMOTION_AND_EMPATHY",
            category="Affective Detection",
            description="Obsidian micro-emotional state tracking across 7 emotional vectors with valence/arousal/dominance (VAD).",
            inputs=["joy", "trust", "fear", "surprise", "sadness", "disgust", "anger"],
            outputs=["valence", "arousal", "dominance", "dominant_emotion"],
            standalone_usage="c = MicroEmotionComponent(joy=0.8, trust=0.9, fear=0.1)",
            interoperability_hooks=["MASK_EMPATHY_GROUNDING", "MASK_STEM_AUDIO_EMPATHIC", "MASK_PIXEL_AVATAR_MOUTH"],
            market_equivalents=["Hume EVI", "Affectiva", "Plutchik Wheel"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_EMPATHY_GROUNDING,
            component_class=EmpatheticGroundingComponent,
            name="EmpatheticGroundingComponent",
            tier="2_EMOTION_AND_EMPATHY",
            category="Somatic Grounding",
            description="Somatic anchoring phrases and tactile recovery protocols to prevent agent affective drift.",
            inputs=["anchor_phrase", "tactile_protocol"],
            outputs=["grounding_state"],
            standalone_usage="c = EmpatheticGroundingComponent(anchor_phrase='Feel the cold glass over the decapped die.')",
            interoperability_hooks=["MASK_MICRO_EMOTION", "MASK_LONGEVITY_PERSONA"],
            market_equivalents=["Mindfulness Anchors", "DBT Grounding", "Somatic Calibrator"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_OBSIDIAN_VAULT,
            component_class=ObsidianVaultComponent,
            name="ObsidianVaultComponent",
            tier="2_EMOTION_AND_EMPATHY",
            category="Vault Knowledge",
            description="Local Markdown vault storage with frontmatter, bidirectional wikilinks, and emotional tag taxonomy.",
            inputs=["notes_index", "wikilinks_graph"],
            outputs=["semantic_graph_view"],
            standalone_usage="c = ObsidianVaultComponent()",
            interoperability_hooks=["MASK_SHARED_MEMORY", "MASK_CONTENT_HARVESTER"],
            market_equivalents=["Obsidian.md", "Logseq", "Roam Research"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_RADAR_WOBBLE,
            component_class=RadarWobbleComponent,
            name="RadarWobbleComponent",
            tier="2_EMOTION_AND_EMPATHY",
            category="Organic Drift",
            description="Organic non-linear jitter and circadian wobble preventing synthetic robotic stiffness.",
            inputs=["frequency", "amplitude", "phase"],
            outputs=["current_wobble_delta"],
            standalone_usage="c = RadarWobbleComponent(frequency=0.14, amplitude=0.08)",
            interoperability_hooks=["MASK_MICRO_EMOTION", "MASK_STEM_AUDIO_EMPATHIC"],
            market_equivalents=["Perlin Noise Generator", "Circadian Oscillator"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_PHYSICS_BODY,
            component_class=PhysicsBodyComponent,
            name="PhysicsBodyComponent",
            tier="2_EMOTION_AND_EMPATHY",
            category="Spatial Body",
            description="Spatial coordinates, velocity, mass, orientation, and bounding volume.",
            inputs=["position", "velocity", "rotation", "mass"],
            outputs=["bounding_box", "kinetic_energy"],
            standalone_usage="c = PhysicsBodyComponent(x=0.0, y=1.0, z=0.0, mass=65.0)",
            interoperability_hooks=["MASK_NEURAL_MESH_SPATIAL", "MASK_SPATIAL_3D_PRINT"],
            market_equivalents=["Rapier.js", "PhysX", "Bullet Physics"]
        ))

        # ─── TIER 3: SHARED MEMORY AND HARVEST ───
        self._register(ComponentMetadata(
            bitmask=MASK_SHARED_MEMORY,
            component_class=SharedMemoryComponent,
            name="SharedMemoryComponent",
            tier="3_SHARED_MEMORY_AND_HARVEST",
            category="Universal Memory",
            description="Universal semantic graph memory with episodic recall and cross-agent event distribution.",
            inputs=["memory_records", "semantic_relations"],
            outputs=["indexed_graph", "recall_results"],
            standalone_usage="c = SharedMemoryComponent()",
            interoperability_hooks=["MASK_CONTENT_HARVESTER", "MASK_MEGACHAIN_40AGENT"],
            market_equivalents=["Mem0", "ChromaDB", "Neo4j Knowledge Graph"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_CONTENT_HARVESTER,
            component_class=ContentHarvesterComponent,
            name="ContentHarvesterComponent",
            tier="3_SHARED_MEMORY_AND_HARVEST",
            category="Information Extraction",
            description="Offline crawler, RSS parser, PDF/Markdown extractor, and multi-source content harvester.",
            inputs=["target_urls", "rss_sources", "harvest_depth"],
            outputs=["harvested_articles", "entities_extracted"],
            standalone_usage="c = ContentHarvesterComponent()",
            interoperability_hooks=["MASK_SHARED_MEMORY", "MASK_WORLD_CLASS_TRENDS"],
            market_equivalents=["Firecrawl", "Scrapy", "Jina Reader API"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_MEDIA_CREATION,
            component_class=MediaCreationComponent,
            name="MediaCreationComponent",
            tier="3_SHARED_MEMORY_AND_HARVEST",
            category="Asset Synthesis",
            description="Prompt synthesis engine for images, audio, video, and documents.",
            inputs=["prompts_queue", "target_formats"],
            outputs=["generated_media_manifest"],
            standalone_usage="c = MediaCreationComponent()",
            interoperability_hooks=["MASK_CINEMA_STUDIO", "MASK_VECTOR_TYPOGRAPHY"],
            market_equivalents=["Canva Magic Studio", "Adobe Firefly"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_HARDWARE_SPEC,
            component_class=SoftwareHardwareSpecComponent,
            name="SoftwareHardwareSpecComponent",
            tier="3_SHARED_MEMORY_AND_HARVEST",
            category="System Telemetry",
            description="Local hardware footprint (RAM, VRAM, CPU cores, GPU vendor, storage).",
            inputs=["ram_mb", "vram_mb", "gpu_name"],
            outputs=["concurrency_budget", "tier_allocation"],
            standalone_usage="c = SoftwareHardwareSpecComponent(ram_mb=32768, vram_mb=12288, gpu_name='RTX 4070')",
            interoperability_hooks=["MASK_WORLD_CLASS_DEV_OPS", "MASK_SPACE_DOMINANCE"],
            market_equivalents=["hwinfo", "sysinfo", "WebGPU adapter inspect"]
        ))

        # ─── TIER 4: WORLD CLASS ENTERPRISE ───
        self._register(ComponentMetadata(
            bitmask=MASK_WORLD_CLASS_CREATIVE,
            component_class=WorldClassCreativeComponent,
            name="WorldClassCreativeComponent",
            tier="4_WORLD_CLASS_ENTERPRISE",
            category="Brand & Creative",
            description="High-converting ad copy, viral social hooks, color palettes, and brand guidelines.",
            inputs=["brand_values", "target_audience", "creative_briefs"],
            outputs=["creative_campaigns", "palette_definitions"],
            standalone_usage="c = WorldClassCreativeComponent()",
            interoperability_hooks=["MASK_WORLD_CLASS_PITCHES", "MASK_VECTOR_TYPOGRAPHY"],
            market_equivalents=["Jasper AI", "Copy.ai", "AdCreative.ai"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_WORLD_CLASS_AI_APP,
            component_class=WorldClassAiAppComponent,
            name="WorldClassAiAppComponent",
            tier="4_WORLD_CLASS_ENTERPRISE",
            category="AI App Runtime",
            description="Agentic tool loop orchestrator with multi-turn conversation and step execution.",
            inputs=["active_sessions", "agent_workflows"],
            outputs=["execution_transcripts", "step_receipts"],
            standalone_usage="c = WorldClassAiAppComponent()",
            interoperability_hooks=["MASK_AGENTIC_WORKTREE", "MASK_TOOL_GRANT"],
            market_equivalents=["LangGraph", "CrewAI", "AutoGen"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_WORLD_CLASS_DEV_OPS,
            component_class=WorldClassDevOpsComponent,
            name="WorldClassDevOpsComponent",
            tier="4_WORLD_CLASS_ENTERPRISE",
            category="DevOps & Deployment",
            description="Zero-downtime deployment bundles, health monitors, self-healing rollbacks, and CI checks.",
            inputs=["dockerfiles", "ci_jobs", "rollback_policies"],
            outputs=["deployment_status", "health_score"],
            standalone_usage="c = WorldClassDevOpsComponent()",
            interoperability_hooks=["MASK_AGENTIC_WORKTREE", "MASK_RECEIPT_LEDGER"],
            market_equivalents=["GitHub Actions", "Vercel CLI", "Coolify"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_WORLD_CLASS_PUBLISHING,
            component_class=WorldClassPublishingComponent,
            name="WorldClassPublishingComponent",
            tier="4_WORLD_CLASS_ENTERPRISE",
            category="Content Distribution",
            description="Multi-channel content publisher: Substack newsletters, Twitter threads, RSS, and Markdown blogs.",
            inputs=["draft_articles", "channel_destinations"],
            outputs=["published_receipts", "syndication_manifest"],
            standalone_usage="c = WorldClassPublishingComponent()",
            interoperability_hooks=["MASK_CONTENT_HARVESTER", "MASK_WORLD_CLASS_CREATIVE"],
            market_equivalents=["Buffer", "Hootsuite", "Ghost CMS"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_WORLD_CLASS_COMMERCE,
            component_class=WorldClassCommerceComponent,
            name="WorldClassCommerceComponent",
            tier="4_WORLD_CLASS_ENTERPRISE",
            category="E-Commerce & Billing",
            description="Product catalogs, cryptographically signed invoices, license tokens, and pricing matrices.",
            inputs=["product_skus", "pricing_plans"],
            outputs=["signed_invoices", "license_keys"],
            standalone_usage="c = WorldClassCommerceComponent()",
            interoperability_hooks=["MASK_RECEIPT_LEDGER", "MASK_WORLD_CLASS_PITCHES"],
            market_equivalents=["Stripe Billing", "Shopify API", "Lemon Squeezy"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_WORLD_CLASS_TELEMETRY,
            component_class=WorldClassTelemetryComponent,
            name="WorldClassTelemetryComponent",
            tier="4_WORLD_CLASS_ENTERPRISE",
            category="Private Analytics",
            description="100% private, zero-cloud event stream, conversion funnels, retention cohorts, and error tracing.",
            inputs=["event_stream", "funnel_stages"],
            outputs=["funnel_conversion_rates", "latency_p99"],
            standalone_usage="c = WorldClassTelemetryComponent()",
            interoperability_hooks=["MASK_SPACE_DOMINANCE", "MASK_RECEIPT_LEDGER"],
            market_equivalents=["PostHog Self-Hosted", "Mixpanel", "Sentry"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_WORLD_CLASS_TRENDS,
            component_class=WorldClassTrendsComponent,
            name="WorldClassTrendsComponent",
            tier="4_WORLD_CLASS_ENTERPRISE",
            category="Trend Intelligence",
            description="Keyword velocity, emergence anomaly detection, momentum scoring, and market radar.",
            inputs=["signals_stream", "keywords_tracked"],
            outputs=["trend_reports", "momentum_scores"],
            standalone_usage="c = WorldClassTrendsComponent()",
            interoperability_hooks=["MASK_CONTENT_HARVESTER", "MASK_WORLD_CLASS_PITCHES"],
            market_equivalents=["Google Trends API", "Exploding Topics", "Hacker News Radar"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_WORLD_CLASS_TRIGGERS,
            component_class=WorldClassTriggersComponent,
            name="WorldClassTriggersComponent",
            tier="4_WORLD_CLASS_ENTERPRISE",
            category="Automation Cascades",
            description="Event-driven trigger engine (cron schedules, webhooks, metric thresholds, action cascades).",
            inputs=["trigger_definitions", "action_handlers"],
            outputs=["execution_audit_log"],
            standalone_usage="c = WorldClassTriggersComponent()",
            interoperability_hooks=["MASK_WORLD_CLASS_AI_APP", "MASK_WORLD_CLASS_COMMERCE"],
            market_equivalents=["Zapier", "Make.com", "n8n"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_WORLD_CLASS_PITCHES,
            component_class=WorldClassPitchesComponent,
            name="WorldClassPitchesComponent",
            tier="4_WORLD_CLASS_ENTERPRISE",
            category="Pitch Decks & TAM",
            description="10-slide venture pitch deck generator, executive 1-pagers, elevator pitches, and TAM math.",
            inputs=["company_problem", "solution_vision", "market_metrics"],
            outputs=["pitch_deck_slides", "executive_summary_html"],
            standalone_usage="c = WorldClassPitchesComponent()",
            interoperability_hooks=["MASK_WORLD_CLASS_COMMERCE", "MASK_VECTOR_TYPOGRAPHY"],
            market_equivalents=["Tome AI", "Pitch.com", "Beautiful.ai"]
        ))

        # ─── TIER 5: DEMOGRAPHIC CULTURE ───
        self._register(ComponentMetadata(
            bitmask=MASK_USER_PERSONA,
            component_class=UserPersonaComponent,
            name="UserPersonaComponent",
            tier="5_DEMOGRAPHIC_CULTURE",
            category="User Testing Cohort",
            description="10 demographic test personas (ages 17-47) across Gen Z, Millennials, and Gen X for user testing.",
            inputs=["persona_id", "name", "age", "generation", "role", "primary_goal"],
            outputs=["satisfaction_score", "feedback_notes", "created_artifacts"],
            standalone_usage="c = UserPersonaComponent(persona_id='p_17', name='Leo', age=17, generation='Gen Z', role='Anime Creator', primary_goal='post')",
            interoperability_hooks=["MASK_AESTHETIC_CULTURE", "MASK_WORLD_CLASS_CREATIVE"],
            market_equivalents=["UserTesting.com", "Maze Analytics", "Synthetic User Personas"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_AESTHETIC_CULTURE,
            component_class=AestheticCultureComponent,
            name="AestheticCultureComponent",
            tier="5_DEMOGRAPHIC_CULTURE",
            category="Aesthetic Grading",
            description="Aesthetic benchmarking, typography pairings, color harmonies, and curve evaluation metrics.",
            inputs=["active_theme", "color_palette"],
            outputs=["curve_rating", "curve_audit"],
            standalone_usage="c = AestheticCultureComponent(active_theme='Obsidian Cyber-Anime')",
            interoperability_hooks=["MASK_VECTOR_TYPOGRAPHY", "MASK_CINEMA_STUDIO"],
            market_equivalents=["Figma Design Tokens", "Coolors.co", "Typewolf"]
        ))

        # ─── TIER 6: CINEMA AND SPATIAL ───
        self._register(ComponentMetadata(
            bitmask=MASK_CINEMA_STUDIO,
            component_class=CinemaStudioDirectorComponent,
            name="CinemaStudioDirectorComponent",
            tier="6_CINEMA_AND_SPATIAL",
            category="Cinematic Camera",
            description="DaVinci-grade cinematic director dock, camera motion vectors, Kelvin looks, and Seedance/Wan compilers.",
            inputs=["director_mode", "camera_vectors", "film_looks"],
            outputs=["motion_prompts", "episodic_showcase"],
            standalone_usage="c = CinemaStudioDirectorComponent()",
            interoperability_hooks=["MASK_CINEMA_CONTINUITY", "MASK_MULTI_REFERENCE_LOCK"],
            market_equivalents=["DaVinci Resolve Fusion", "Premiere Pro", "Kling Director"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_MULTI_REFERENCE_LOCK,
            component_class=MultiReferenceLockerComponent,
            name="MultiReferenceLockerComponent",
            tier="6_CINEMA_AND_SPATIAL",
            category="Consistency Locker",
            description="14-slot visual reference matrix for character face/hair/costume consistency and style embeddings.",
            inputs=["character_locks", "world_locks", "style_embeddings"],
            outputs=["locked_reference_matrix"],
            standalone_usage="c = MultiReferenceLockerComponent()",
            interoperability_hooks=["MASK_CINEMA_CONTINUITY", "MASK_NEURAL_MESH_SPATIAL"],
            market_equivalents=["Midjourney cref/sref", "OpenArt Reference Lock", "PuLID"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_SPATIAL_3D_PRINT,
            component_class=Spatial3DPrintComponent,
            name="Spatial3DPrintComponent",
            tier="6_CINEMA_AND_SPATIAL",
            category="3D Fabrication",
            description="Mesh topology inspection, PBR shading preview spheres, 3D print check validation, and turntables.",
            inputs=["inspected_meshes", "shading_passes"],
            outputs=["printability_audits", "gcode_export"],
            standalone_usage="c = Spatial3DPrintComponent()",
            interoperability_hooks=["MASK_NEURAL_MESH_SPATIAL", "MASK_PHYSICS_BODY"],
            market_equivalents=["Tripo3D", "Bambu Studio Slicer", "PrusaSlicer"]
        ))

        # ─── TIER 7: LONGEVITY AND MEGACHAIN ───
        self._register(ComponentMetadata(
            bitmask=MASK_LONGEVITY_PERSONA,
            component_class=LongevityPersonaComponent,
            name="LongevityPersonaComponent",
            tier="7_LONGEVITY_AND_MEGACHAIN",
            category="Continuous Persona",
            description="Continuous lifetime cognitive & physical identity: FlyGNN connectome, 16K HDC vector, 163-bone rig, Morgan rogue gate.",
            inputs=["name", "archetype", "neuropil_states", "affective_radar"],
            outputs=["hdc_vector_words", "rogue_gate_passed"],
            standalone_usage="c = LongevityPersonaComponent(name='Chandra Fraymus', age=24)",
            interoperability_hooks=["MASK_NEURAL_MESH_SPATIAL", "MASK_MEGACHAIN_40AGENT"],
            market_equivalents=["MetaHuman DNA", "Digital Twin", "Neuromorphic Persona"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_SINGLEFILE_GPT,
            component_class=SingleFileGptBridgeComponent,
            name="SingleFileGptBridgeComponent",
            tier="7_LONGEVITY_AND_MEGACHAIN",
            category="Zero-Dep LLM",
            description="Pure Java/Python zero-dependency decoder-only transformer with SplitMix64 PRNG and ternary QAT {-1, 0, +1}.",
            inputs=["dim", "heads", "layers", "ctx", "precision"],
            outputs=["resident_bytes", "tokens_per_sec"],
            standalone_usage="c = SingleFileGptBridgeComponent(precision='ternary', dim=128)",
            interoperability_hooks=["MASK_MODEL_BINDING", "MASK_FRAYVM_THINK_LOOP"],
            market_equivalents=["llama2.c", "nanoGPT", "BitNet b1.58"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_MEGACHAIN_40AGENT,
            component_class=MegaChain40AgentComponent,
            name="MegaChain40AgentComponent",
            tier="7_LONGEVITY_AND_MEGACHAIN",
            category="40-Agent Orchestrator",
            description="Orchestrator for the 40-Agent System and MegaChain (Chief of Staff, Content Engine, Revenue Agent, Rogue Auditor).",
            inputs=["active_agent_roles", "draft_approval_inbox"],
            outputs=["revenue_ledger", "done_outcomes"],
            standalone_usage="c = MegaChain40AgentComponent()",
            interoperability_hooks=["MASK_WORLD_CLASS_COMMERCE", "MASK_WORLD_CLASS_PUBLISHING"],
            market_equivalents=["BabyAGI", "ChatDev", "Devin Team"]
        ))

        # ─── TIER 8: FRAYMUS OS DESKTOP ───
        self._register(ComponentMetadata(
            bitmask=MASK_FRAYMUS_OS_DESKTOP,
            component_class=FraymusOsDesktopComponent,
            name="FraymusOsDesktopComponent",
            tier="8_FRAYMUS_OS_DESKTOP",
            category="In-Browser OS",
            description="Fraymus OS One in-browser web studio: 16 tabbed workspaces, Pair Editor (HTML+JS/JSX), CRUD compiler, REPL.",
            inputs=["active_workspace", "pair_editor", "crud_schemas"],
            outputs=["workspace_states", "status_bar"],
            standalone_usage="c = FraymusOsDesktopComponent(active_workspace='code')",
            interoperability_hooks=["MASK_AGENTIC_WORKTREE", "MASK_FRAYVM_THINK_LOOP"],
            market_equivalents=["CodeSandbox", "StackBlitz", "VS Code for Web"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_FRAYVM_THINK_LOOP,
            component_class=FrayVmThinkLoopComponent,
            name="FrayVmThinkLoopComponent",
            tier="8_FRAYMUS_OS_DESKTOP",
            category="Self-Rewriting VM",
            description="FrayVM 53-opcode virtual machine and self-rewriting think loop with Gödel-Lyapunov monotonic intelligence ratchet.",
            inputs=["active_program", "placement_rule"],
            outputs=["i_stack", "f_stack", "intelligence_score"],
            standalone_usage="c = FrayVmThinkLoopComponent()",
            interoperability_hooks=["MASK_COEVOLUTIONARY_GAN", "MASK_ACTIVE_INFERENCE"],
            market_equivalents=["WebAssembly VM", "Forth Engine", "Self-Modifying Lisp"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_PIXEL_AVATAR_MOUTH,
            component_class=PixelAvatarMouthComponent,
            name="PixelAvatarMouthComponent",
            tier="8_FRAYMUS_OS_DESKTOP",
            category="Talking Avatar",
            description="8-bit pixel character with discriminative pixel classifier for warm-white teeth and centered lip slit for speech visemes.",
            inputs=["face_bbox", "audio_sample_rate"],
            outputs=["viseme_cells", "speech_timeline"],
            standalone_usage="c = PixelAvatarMouthComponent()",
            interoperability_hooks=["MASK_STEM_AUDIO_EMPATHIC", "MASK_MICRO_EMOTION"],
            market_equivalents=["Live2D", "D-ID Talking Avatar", "SadTalker"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_OPEG_PUISEUX_RECEIPT,
            component_class=OpegPuiseuxReceiptComponent,
            name="OpegPuiseuxReceiptComponent",
            tier="8_FRAYMUS_OS_DESKTOP",
            category="Hamiltonian Math",
            description="OPEG V1.0 PT-Symmetric Hamiltonian & Puiseux branch calculator producing verified receipts R_san.",
            inputs=["coupling_g", "loss_gain_gamma"],
            outputs=["puiseux_branches", "sanitized_receipt"],
            standalone_usage="c = OpegPuiseuxReceiptComponent(coupling_g=0.7071, loss_gain_gamma=1.0)",
            interoperability_hooks=["MASK_RECEIPT_LEDGER", "MASK_NODULAR_ENTANGLEMENT"],
            market_equivalents=["Wolfram Mathematica", "Quantum Circuit Simulator"]
        ))

        # ─── TIER 9: ADVANCED SOVEREIGN ───
        self._register(ComponentMetadata(
            bitmask=MASK_FLYGNN_CONNECTOME,
            component_class=FlyGnnConnectomeComponent,
            name="FlyGnnConnectomeComponent",
            tier="9_ADVANCED_SOVEREIGN",
            category="Connectome & Neurogenesis",
            description="1,000-neuron Drosophila connectome with dynamic cortical neurogenesis tile spawning on high novelty entropy.",
            inputs=["total_neurons", "neurotransmitter_levels"],
            outputs=["active_tiles_count", "novelty_entropy"],
            standalone_usage="c = FlyGnnConnectomeComponent()",
            interoperability_hooks=["MASK_FLYGNN_BRAIN", "MASK_ACTIVE_INFERENCE"],
            market_equivalents=["FlyWire Connectome", "NeuroML", "Spinnaker"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_EMOJI_STEGANOGRAPHY,
            component_class=EmojiSteganographyComponent,
            name="EmojiSteganographyComponent",
            tier="9_ADVANCED_SOVEREIGN",
            category="Steganography & DNA",
            description="Unicode variation selector encoding, 2-bit ACGT DNA quads, zero-width binary steganography, and Merkle-41 hash trees.",
            inputs=["carrier_emoji", "dna_quad_sequence"],
            outputs=["zero_width_steg_length", "merkle_41_root"],
            standalone_usage="c = EmojiSteganographyComponent(carrier_emoji='🧩')",
            interoperability_hooks=["MASK_NODULAR_ENTANGLEMENT", "MASK_RECEIPT_LEDGER"],
            market_equivalents=["OpenPuff", "Steghide", "DNA Storage Codec"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_NODULAR_ENTANGLEMENT,
            component_class=NodularEntanglementComponent,
            name="NodularEntanglementComponent",
            tier="9_ADVANCED_SOVEREIGN",
            category="Entanglement Bus",
            description="Counter-rotating phi/pi flicker clocks, hidden pi-index key agreement (448.49 Hz), and booby-trap anti-tamper honeypot.",
            inputs=["secret_pi_index", "coincidence_window_deg"],
            outputs=["carrier_freq_hz", "booby_trap_triggered"],
            standalone_usage="c = NodularEntanglementComponent(secret_pi_index=847)",
            interoperability_hooks=["MASK_EMOJI_STEGANOGRAPHY", "MASK_OPEG_PUISEUX_RECEIPT"],
            market_equivalents=["Quantum Key Distribution (QKD)", "Zero-Knowledge Proof", "Canary Defense"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_COEVOLUTIONARY_GAN,
            component_class=CoEvolutionaryGanComponent,
            name="CoEvolutionaryGanComponent",
            tier="9_ADVANCED_SOVEREIGN",
            category="Metamorphic Falsifier",
            description="Solver-Falsifier GAN testing 5 metamorphic invariants (energy conservation, associativity, idempotence, reversibility, boundary safety).",
            inputs=["solver_ast_hash", "falsifier_invariants"],
            outputs=["falsifier_pass_rate_pct", "equilibrium_achieved"],
            standalone_usage="c = CoEvolutionaryGanComponent()",
            interoperability_hooks=["MASK_ACTIVE_INFERENCE", "MASK_FRAYVM_THINK_LOOP"],
            market_equivalents=["QuickCheck", "Hypothesis", "AFL Fuzzer"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_ACTIVE_INFERENCE,
            component_class=ActiveInferenceComponent,
            name="ActiveInferenceComponent",
            tier="9_ADVANCED_SOVEREIGN",
            category="Causal World Model",
            description="Active inference causal world model minimizing Variational Free Energy F_t with surprise collapse.",
            inputs=["state_dimension", "action_space_size", "prior_beliefs"],
            outputs=["variational_free_energy", "epistemic_curiosity_score"],
            standalone_usage="c = ActiveInferenceComponent()",
            interoperability_hooks=["MASK_COEVOLUTIONARY_GAN", "MASK_FLYGNN_CONNECTOME"],
            market_equivalents=["Friston Free Energy", "MuZero World Model", "DreamerV3"]
        ))

        # ─── TIER 10: STUDIO HYPERDRIVE ───
        self._register(ComponentMetadata(
            bitmask=MASK_CINEMA_CONTINUITY,
            component_class=CinemaContinuityDirectorComponent,
            name="CinemaContinuityDirectorComponent",
            tier="10_STUDIO_HYPERDRIVE",
            category="Cinema Continuity",
            description="Runway Gen-4 / Aleph + Kling 4.0 + Google Flow parity: 6-DoF camera vectors, in-context relighting/inpainting, 48kHz synced audio.",
            inputs=["timeline_shots", "camera_vectors", "reference_locks"],
            outputs=["temporal_flicker_score", "continuity_status"],
            standalone_usage="c = CinemaContinuityDirectorComponent()",
            interoperability_hooks=["MASK_CINEMA_STUDIO", "MASK_STEM_AUDIO_EMPATHIC"],
            market_equivalents=["Runway Gen-4", "Kling 4.0", "Google Flow / Veo 3"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_VECTOR_TYPOGRAPHY,
            component_class=VectorTypographyCanvasComponent,
            name="VectorTypographyCanvasComponent",
            tier="10_STUDIO_HYPERDRIVE",
            category="Vector Typography SVG",
            description="FLUX.3 Kontext + Ideogram 4.5 + Recraft v3 parity: resolution-independent SVG, zero glyph hallucinations, Apache 2.0 provenance.",
            inputs=["svg_layers", "typography_elements", "color_palette"],
            outputs=["svg_document", "glyph_fidelity_score", "sha256_provenance"],
            standalone_usage="c = VectorTypographyCanvasComponent()",
            interoperability_hooks=["MASK_WORLD_CLASS_CREATIVE", "MASK_AESTHETIC_CULTURE"],
            market_equivalents=["Ideogram 4.5", "Recraft v3", "Adobe Illustrator Vector API"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_STEM_AUDIO_EMPATHIC,
            component_class=StemAudioEmpathicStudioComponent,
            name="StemAudioEmpathicStudioComponent",
            tier="10_STUDIO_HYPERDRIVE",
            category="Stem Audio & Hume EVI",
            description="ElevenLabs v3 + Suno Studio DAW + Hume EVI: 5-track stem arrangement, 48-affect vocal prosody modulation, sub-85ms TTFA.",
            inputs=["bpm", "key_scale", "tracks", "empathic_affect_vector"],
            outputs=["time_to_first_audio_ms", "prosody_pitch_semitones"],
            standalone_usage="c = StemAudioEmpathicStudioComponent(bpm=128, key_scale='F Minor')",
            interoperability_hooks=["MASK_MICRO_EMOTION", "MASK_CINEMA_CONTINUITY"],
            market_equivalents=["Suno v6", "ElevenLabs v3", "Hume EVI 2", "Cartesia Sonic"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_AGENTIC_WORKTREE,
            component_class=AgenticWorktreeWebRuntimeComponent,
            name="AgenticWorktreeWebRuntimeComponent",
            tier="10_STUDIO_HYPERDRIVE",
            category="Agentic IDE & WebContainer",
            description="Cursor Composer + Windsurf Cascade + Bolt.new WebContainer: isolated Git worktrees, in-tab WASM virtual filesystem, <15ms hot reload.",
            inputs=["worktrees", "virtual_fs", "package_dependencies"],
            outputs=["webcontainer_status", "dom_preview_html"],
            standalone_usage="c = AgenticWorktreeWebRuntimeComponent()",
            interoperability_hooks=["MASK_FRAYMUS_OS_DESKTOP", "MASK_WORLD_CLASS_DEV_OPS"],
            market_equivalents=["Cursor Composer", "Bolt.new", "Windsurf Desktop", "WebContainers"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_NEURAL_MESH_SPATIAL,
            component_class=NeuralMeshGaussianSpatialComponent,
            name="NeuralMeshGaussianSpatialComponent",
            tier="10_STUDIO_HYPERDRIVE",
            category="3D Neural Mesh & Splats",
            description="Meshy-4 + Tencent Hunyuan3D + Gaussian Splats: 100% quad mesh, 5 PBR texture maps, 250k splats at 120 FPS, 52 ARKit blendshapes.",
            inputs=["mesh_topology", "pbr_maps", "gaussian_splat"],
            outputs=["facial_blendshapes_52", "webgpu_scene"],
            standalone_usage="c = NeuralMeshGaussianSpatialComponent()",
            interoperability_hooks=["MASK_SPATIAL_3D_PRINT", "MASK_PIXEL_AVATAR_MOUTH"],
            market_equivalents=["Meshy-4", "Tencent Hunyuan3D 2.0", "Luma Gaussian Splatting", "Spline 3D"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_COMFY_NODE_GRAPH,
            component_class=ComfyEcsNodeGraphCanvasComponent,
            name="ComfyEcsNodeGraphCanvasComponent",
            tier="10_STUDIO_HYPERDRIVE",
            category="Modular DAG Canvas",
            description="ComfyUI modular DAG + DaVinci Fusion: every system is an executable node, typed pins, topological execution, dirty-node caching.",
            inputs=["nodes", "edges"],
            outputs=["topological_order", "is_valid_dag", "cached_tensors"],
            standalone_usage="c = ComfyEcsNodeGraphCanvasComponent()",
            interoperability_hooks=["MASK_CINEMA_CONTINUITY", "MASK_VECTOR_TYPOGRAPHY"],
            market_equivalents=["ComfyUI", "DaVinci Resolve Fusion", "OpenAI Canvas", "Figma Canvas"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_SPACE_DOMINANCE,
            component_class=SpaceDominanceMatrixComponent,
            name="SpaceDominanceMatrixComponent",
            tier="10_STUDIO_HYPERDRIVE",
            category="Space Dominance",
            description="Cross-ecosystem audit across 6 spaces: 9.85/10 average score, 100% offline quotient, $0/month cloud fee ($270-$480+/mo saved).",
            inputs=["market_spaces"],
            outputs=["average_dominance_score", "sovereign_offline_quotient", "cloud_fee_reduction_pct"],
            standalone_usage="c = SpaceDominanceMatrixComponent()",
            interoperability_hooks=["MASK_WORLD_CLASS_TELEMETRY", "MASK_WORLD_CLASS_COMMERCE"],
            market_equivalents=["Gartner Magic Quadrant", "Hacker News Leaderboard", "ProductHunt #1"]
        ))

        # ─── TIER 11: DISCOVERY AND PLAYBOOK ───
        self._register(ComponentMetadata(
            bitmask=MASK_DISCOVERY_INTENT,
            component_class=ClientIntentComponent,
            name="ClientIntentComponent",
            tier="11_DISCOVERY_AND_PLAYBOOK",
            category="Client Intent Classification",
            description="Intake classification across A (App ideas), B (Agentic services/training), C (Agentic build) with grounded justification.",
            inputs=["corpus", "input_streams"],
            outputs=["intents", "notes", "defaulted"],
            standalone_usage="c = ClientIntentComponent(intents=['A', 'C'], notes='Wants autonomous booking.')",
            interoperability_hooks=["MASK_PAIN_GROUNDING", "MASK_DISCOVERY_BRIEF"],
            market_equivalents=["Gong.io", "Chorus.ai", "HubSpot Sales AI", "Apollo.io"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_PAIN_GROUNDING,
            component_class=PainGroundingComponent,
            name="PainGroundingComponent",
            tier="11_DISCOVERY_AND_PLAYBOOK",
            category="Verbatim Pain Grounding",
            description="Strict token-recall pain and goal verification anchoring quotes directly into source inputs without model hallucination.",
            inputs=["candidate_quotes", "raw_inputs"],
            outputs=["grounded_quotes", "missed_quotes"],
            standalone_usage="c = PainGroundingComponent(pains=[{'quote': 'Calls ring out', 'source': 'Yelp'}])",
            interoperability_hooks=["MASK_DISCOVERY_INTENT", "MASK_DISCOVERY_BRIEF"],
            market_equivalents=["RAG Quote Verifier", "Legal Citation Engine", "FactCheck.org Engine"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_DISCOVERY_BRIEF,
            component_class=DiscoveryBriefComponent,
            name="DiscoveryBriefComponent",
            tier="11_DISCOVERY_AND_PLAYBOOK",
            category="Discovery Brief Synthesizer",
            description="Complete executive client brief with business summary, intent breakdown, grounded pains, opportunities, objections, questions, and offer.",
            inputs=["client_name", "inputs", "company", "website"],
            outputs=["brief_json", "markdown_report", "receipt"],
            standalone_usage="c = DiscoveryBriefComponent(brief={'clientName': 'Dr. Smith', 'intents': ['C']})",
            interoperability_hooks=["MASK_AGENT_BLUEPRINT", "MASK_PROPOSAL_SOW"],
            market_equivalents=["McKinsey Briefing Deck", "Salesforce Opportunity Brief", "Notion Client Hub"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_VERTICAL_PLAYBOOK,
            component_class=VerticalPlaybookComponent,
            name="VerticalPlaybookComponent",
            tier="11_DISCOVERY_AND_PLAYBOOK",
            category="Vertical Playbook & Teardown",
            description="Reusable vertical recipe (Oakland Front Desk Sprint, B2B Dispatch): leak checks, deterministic scoring, teardown script, and checklists.",
            inputs=["leak_checks", "rubric", "findings", "template"],
            outputs=["score", "tier", "breakdown", "rendered_teardown"],
            standalone_usage="c = VerticalPlaybookComponent()",
            interoperability_hooks=["MASK_DISCOVERY_BRIEF", "MASK_PROPOSAL_SOW"],
            market_equivalents=["Loom Teardown Engine", "SalesLoft Cadence", "Outreach.io Playbook"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_AGENT_BLUEPRINT,
            component_class=AgentBlueprintComponent,
            name="AgentBlueprintComponent",
            tier="11_DISCOVERY_AND_PLAYBOOK",
            category="Agent Blueprint Specification",
            description="Transforms brief opportunities into deployable sovereign agent blueprints (Markdown, YAML, JSON) with triggers, tools, and human approval gates.",
            inputs=["opportunity", "brief"],
            outputs=["blueprint_yaml", "blueprint_markdown", "blueprint_json"],
            standalone_usage="c = AgentBlueprintComponent()",
            interoperability_hooks=["MASK_DISCOVERY_BRIEF", "MASK_WORLD_CLASS_DEV_OPS"],
            market_equivalents=["OpenAI Assistants API Spec", "CrewAI Flow Spec", "LangChain Graph Spec"]
        ))

        self._register(ComponentMetadata(
            bitmask=MASK_PROPOSAL_SOW,
            component_class=ProposalDraftComponent,
            name="ProposalDraftComponent",
            tier="11_DISCOVERY_AND_PLAYBOOK",
            category="Proposal & Statement of Work",
            description="Grounded client proposal and SOW incorporating verbatim goals, 3 delivery phases, timeline, assumptions, and $[set price] placeholders.",
            inputs=["brief", "prepared_by", "client_name"],
            outputs=["proposal_doc", "markdown_proposal"],
            standalone_usage="c = ProposalDraftComponent()",
            interoperability_hooks=["MASK_DISCOVERY_BRIEF", "MASK_WORLD_CLASS_COMMERCE"],
            market_equivalents=["PandaDoc", "Proposify", "Qwilr", "DocuSign Gen"]
        ))

    def get_by_bitmask(self, bitmask: int) -> Optional[ComponentMetadata]:
        return self._registry.get(bitmask)

    def get_by_name(self, name: str) -> Optional[ComponentMetadata]:
        return self._by_name.get(name)

    def get_all(self) -> List[ComponentMetadata]:
        return list(self._registry.values())

    def get_all_components(self) -> List[str]:
        return [m.name for m in self._registry.values()]

    def get_by_tier(self, tier: str) -> List[ComponentMetadata]:
        return [m for m in self._registry.values() if m.tier == tier]

    def list_by_tier(self, tier: str) -> List[ComponentMetadata]:
        return self.get_by_tier(tier)

    def list_all(self) -> List[ComponentMetadata]:
        return self.get_all()

    def count(self) -> int:
        return len(self._registry)

    @property
    def total_components(self) -> int:
        return len(self._registry)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_components": len(self._registry),
            "tiers": self.TIERS,
            "components": [
                {
                    "bitmask": m.bitmask,
                    "bitmask_hex": hex(m.bitmask),
                    "name": m.name,
                    "tier": m.tier,
                    "category": m.category,
                    "description": m.description,
                    "inputs": m.inputs,
                    "outputs": m.outputs,
                    "standalone_usage": m.standalone_usage,
                    "interoperability_hooks": m.interoperability_hooks,
                    "market_equivalents": m.market_equivalents,
                }
                for m in self._registry.values()
            ]
        }
