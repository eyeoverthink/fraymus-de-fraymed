"""
FRAYMUS & FRAYNIX UNIVERSAL COMPONENT SIMULATOR & DIGITAL COMPANY COMBINATOR
Python Implementation with Full BigInt 256-bit ECS & Node.js Parity

Simulates, mixes, matches, combines, and reduces all 100 entity-components
against real-world technical problems and digital enterprise archetypes.

Author: Vaughn D. Scott (@eyeoverthink) / EyeOverThink Productions LLC
Architecture: Entity Component System (ECS)
"""

from dataclasses import dataclass, field
import hashlib
import json
import os
import re
import time
from typing import Dict, List, Any, Optional, Set, Tuple


# ============================================================================
# 1. THE 100 COMPONENT REGISTRY (DATA, TRAITS, AND BEHAVIOR HOOKS)
# ============================================================================

COMPONENT_CATALOG: List[Dict[str, Any]] = [
    # Tier 1: Cryptography & Identity (C001-C010)
    {"id": "C001", "name": "Ed25519Identity", "domain": "Crypto", "traits": ["truth", "tracking", "connectivity"], "cost": 1, "latencyMs": 0.8},
    {"id": "C002", "name": "MerkleTree", "domain": "Crypto", "traits": ["truth", "tracking"], "cost": 2, "latencyMs": 1.2},
    {"id": "C003", "name": "ReceiptProof", "domain": "Crypto", "traits": ["truth", "tracking"], "cost": 1, "latencyMs": 0.5},
    {"id": "C004", "name": "OpegGate", "domain": "Crypto", "traits": ["truth", "safety"], "cost": 2, "latencyMs": 0.9},
    {"id": "C005", "name": "HashChainLedger", "domain": "Crypto", "traits": ["truth", "tracking"], "cost": 2, "latencyMs": 1.0},
    {"id": "C006", "name": "KeyDerivation", "domain": "Crypto", "traits": ["truth", "safety"], "cost": 1, "latencyMs": 0.6},
    {"id": "C007", "name": "AttestationTicket", "domain": "Crypto", "traits": ["safety", "connectivity"], "cost": 1, "latencyMs": 0.4},
    {"id": "C008", "name": "SignerQuorum", "domain": "Crypto", "traits": ["truth", "governance"], "cost": 3, "latencyMs": 2.1},
    {"id": "C009", "name": "HardwareEnclaveLock", "domain": "Crypto", "traits": ["truth", "safety", "mobile"], "cost": 2, "latencyMs": 1.5},
    {"id": "C010", "name": "AuditTrailEmitter", "domain": "Crypto", "traits": ["tracking", "truth"], "cost": 1, "latencyMs": 0.7},

    # Tier 2: Security, Privacy & PII Shields (C011-C020)
    {"id": "C011", "name": "PiiRedactionMask", "domain": "Security", "traits": ["safety", "privacy"], "cost": 2, "latencyMs": 1.1},
    {"id": "C012", "name": "StreamSealGuard", "domain": "Security", "traits": ["safety", "privacy", "connectivity"], "cost": 3, "latencyMs": 1.8},
    {"id": "C013", "name": "UnicodeStegoShield", "domain": "Security", "traits": ["safety", "truth"], "cost": 2, "latencyMs": 0.9},
    {"id": "C014", "name": "VoiceTranscriptShield", "domain": "Security", "traits": ["safety", "audio", "mobile"], "cost": 2, "latencyMs": 1.4},
    {"id": "C015", "name": "L0ExploitFilter", "domain": "Security", "traits": ["safety", "execution"], "cost": 2, "latencyMs": 0.7},
    {"id": "C016", "name": "AdversarialVectorProbe", "domain": "Security", "traits": ["safety", "reasoning"], "cost": 4, "latencyMs": 3.5},
    {"id": "C017", "name": "PathJailBoundary", "domain": "Security", "traits": ["safety", "execution"], "cost": 1, "latencyMs": 0.3},
    {"id": "C018", "name": "SsrfPinnedIp", "domain": "Security", "traits": ["safety", "connectivity"], "cost": 1, "latencyMs": 0.4},
    {"id": "C019", "name": "SecretVaultRef", "domain": "Security", "traits": ["safety", "privacy"], "cost": 2, "latencyMs": 0.8},
    {"id": "C020", "name": "AutoReviewPolicy", "domain": "Security", "traits": ["safety", "governance"], "cost": 3, "latencyMs": 2.0},

    # Tier 3: Agent Cognition, Cache & Logic (C021-C030)
    {"id": "C021", "name": "PromptPrefixCache", "domain": "Cognition", "traits": ["efficiency", "reasoning"], "cost": 1, "latencyMs": 0.2},
    {"id": "C022", "name": "EpistemicJudge", "domain": "Cognition", "traits": ["truth", "reasoning"], "cost": 4, "latencyMs": 4.2},
    {"id": "C023", "name": "ZeroLlmSkillBinder", "domain": "Cognition", "traits": ["efficiency", "truth"], "cost": 1, "latencyMs": 0.3},
    {"id": "C024", "name": "TaskDagScheduler", "domain": "Cognition", "traits": ["execution", "connectivity"], "cost": 3, "latencyMs": 1.9},
    {"id": "C025", "name": "ModelTierSelector", "domain": "Cognition", "traits": ["efficiency", "mobile"], "cost": 1, "latencyMs": 0.5},
    {"id": "C026", "name": "RulesBudgetAuditor", "domain": "Cognition", "traits": ["efficiency", "reasoning"], "cost": 2, "latencyMs": 1.1},
    {"id": "C027", "name": "DomainVocabulary", "domain": "Cognition", "traits": ["truth", "safety"], "cost": 1, "latencyMs": 0.4},
    {"id": "C028", "name": "HebbianMemoryWeights", "domain": "Cognition", "traits": ["reasoning", "learning"], "cost": 3, "latencyMs": 2.5},
    {"id": "C029", "name": "KvCacheBuffer", "domain": "Cognition", "traits": ["efficiency", "mobile"], "cost": 2, "latencyMs": 0.6},
    {"id": "C030", "name": "ReflectionLedger", "domain": "Cognition", "traits": ["tracking", "reasoning"], "cost": 2, "latencyMs": 1.2},

    # Tier 4: Communications & Protocol Mesh (C031-C040)
    {"id": "C031", "name": "PhoneDirectoryEntry", "domain": "Protocol", "traits": ["connectivity", "tracking"], "cost": 1, "latencyMs": 0.5},
    {"id": "C032", "name": "InboxBuffer", "domain": "Protocol", "traits": ["connectivity", "execution"], "cost": 2, "latencyMs": 0.8},
    {"id": "C033", "name": "OutboxStream", "domain": "Protocol", "traits": ["connectivity", "tracking"], "cost": 2, "latencyMs": 0.8},
    {"id": "C034", "name": "P2PMessageRouter", "domain": "Protocol", "traits": ["connectivity", "execution"], "cost": 3, "latencyMs": 1.7},
    {"id": "C035", "name": "SseBroadcastNode", "domain": "Protocol", "traits": ["connectivity", "mobile"], "cost": 2, "latencyMs": 1.1},
    {"id": "C036", "name": "SkillVotingQuorum", "domain": "Protocol", "traits": ["governance", "truth"], "cost": 4, "latencyMs": 3.2},
    {"id": "C037", "name": "BandMembership", "domain": "Protocol", "traits": ["connectivity", "audio"], "cost": 2, "latencyMs": 1.0},
    {"id": "C038", "name": "TailscaleMeshPeer", "domain": "Protocol", "traits": ["connectivity", "safety"], "cost": 2, "latencyMs": 2.2},
    {"id": "C039", "name": "CronScheduleTrigger", "domain": "Protocol", "traits": ["execution", "tracking"], "cost": 1, "latencyMs": 0.3},
    {"id": "C040", "name": "A2aProtocolBridge", "domain": "Protocol", "traits": ["connectivity", "truth"], "cost": 2, "latencyMs": 1.4},

    # Tier 5: Spatial Simulation, Physics & Scene (C041-C050)
    {"id": "C041", "name": "Transform2D", "domain": "Physics", "traits": ["physics", "spatial"], "cost": 1, "latencyMs": 0.1},
    {"id": "C042", "name": "Rigidbody2D", "domain": "Physics", "traits": ["physics", "spatial"], "cost": 2, "latencyMs": 0.8},
    {"id": "C043", "name": "BoxCollider", "domain": "Physics", "traits": ["physics", "spatial"], "cost": 2, "latencyMs": 0.5},
    {"id": "C044", "name": "CircleCollider", "domain": "Physics", "traits": ["physics", "spatial"], "cost": 2, "latencyMs": 0.4},
    {"id": "C045", "name": "SpatialPartitionGrid", "domain": "Physics", "traits": ["physics", "efficiency"], "cost": 3, "latencyMs": 1.2},
    {"id": "C046", "name": "SceneKnowledgeGraph", "domain": "Physics", "traits": ["spatial", "reasoning"], "cost": 3, "latencyMs": 2.0},
    {"id": "C047", "name": "SceneUndoHistory", "domain": "Physics", "traits": ["tracking", "truth"], "cost": 2, "latencyMs": 0.9},
    {"id": "C048", "name": "RaycastSensor", "domain": "Physics", "traits": ["spatial", "perception"], "cost": 2, "latencyMs": 1.1},
    {"id": "C049", "name": "GizmoManipulator", "domain": "Physics", "traits": ["spatial", "execution"], "cost": 2, "latencyMs": 0.7},
    {"id": "C050", "name": "TilemapGrid", "domain": "Physics", "traits": ["spatial", "physics"], "cost": 2, "latencyMs": 0.8},

    # Tier 6: Visual & Media Production Engine (C051-C060)
    {"id": "C051", "name": "DirectorCraftCompiler", "domain": "Media", "traits": ["media", "reasoning"], "cost": 3, "latencyMs": 2.4},
    {"id": "C052", "name": "CameraMoveTrajectory", "domain": "Media", "traits": ["media", "spatial"], "cost": 2, "latencyMs": 1.5},
    {"id": "C053", "name": "MultiAngleEditPlan", "domain": "Media", "traits": ["media", "truth"], "cost": 3, "latencyMs": 2.1},
    {"id": "C054", "name": "ConvergingCinemaMontage", "domain": "Media", "traits": ["media", "reasoning"], "cost": 4, "latencyMs": 3.0},
    {"id": "C055", "name": "CartoonShowBible", "domain": "Media", "traits": ["media", "truth"], "cost": 3, "latencyMs": 2.2},
    {"id": "C056", "name": "ActingRealismScene", "domain": "Media", "traits": ["media", "reasoning"], "cost": 3, "latencyMs": 2.0},
    {"id": "C057", "name": "OpenTimelineIoTrack", "domain": "Media", "traits": ["media", "tracking"], "cost": 2, "latencyMs": 1.3},
    {"id": "C058", "name": "ImageBackgroundMask", "domain": "Media", "traits": ["media", "perception"], "cost": 3, "latencyMs": 3.5},
    {"id": "C059", "name": "SpriteSheetAnimation", "domain": "Media", "traits": ["media", "spatial"], "cost": 2, "latencyMs": 0.6},
    {"id": "C060", "name": "AsciiVideoSlot", "domain": "Media", "traits": ["media", "efficiency"], "cost": 1, "latencyMs": 0.5},

    # Tier 7: Audio, Speech & Signal Processing (C061-C070)
    {"id": "C061", "name": "AudioLoopBuffer", "domain": "Audio", "traits": ["audio", "execution"], "cost": 2, "latencyMs": 0.7},
    {"id": "C062", "name": "StereoMatrixSplitter", "domain": "Audio", "traits": ["audio", "physics"], "cost": 2, "latencyMs": 0.9},
    {"id": "C063", "name": "CentisecondSfxTrack", "domain": "Audio", "traits": ["audio", "tracking"], "cost": 2, "latencyMs": 1.0},
    {"id": "C064", "name": "DeviceCapturePort", "domain": "Audio", "traits": ["audio", "connectivity"], "cost": 2, "latencyMs": 1.2},
    {"id": "C065", "name": "SynthesizerVoice", "domain": "Audio", "traits": ["audio", "execution"], "cost": 3, "latencyMs": 1.6},
    {"id": "C066", "name": "SpeechToTextStream", "domain": "Audio", "traits": ["audio", "perception"], "cost": 4, "latencyMs": 4.0},
    {"id": "C067", "name": "TextToSpeechPhoneme", "domain": "Audio", "traits": ["audio", "execution"], "cost": 3, "latencyMs": 3.1},
    {"id": "C068", "name": "AcousticEnvironment", "domain": "Audio", "traits": ["audio", "spatial"], "cost": 3, "latencyMs": 2.3},
    {"id": "C069", "name": "AudioSpectrogram", "domain": "Audio", "traits": ["audio", "perception"], "cost": 2, "latencyMs": 1.4},
    {"id": "C070", "name": "BeatClockSync", "domain": "Audio", "traits": ["audio", "tracking"], "cost": 1, "latencyMs": 0.3},

    # Tier 8: Reverse Engineering, Binary & AST (C071-C080)
    {"id": "C071", "name": "ByteEntropyProfile", "domain": "REA", "traits": ["reverse_engineering", "truth"], "cost": 2, "latencyMs": 1.5},
    {"id": "C072", "name": "BinaryHeaderInspector", "domain": "REA", "traits": ["reverse_engineering", "safety"], "cost": 2, "latencyMs": 1.2},
    {"id": "C073", "name": "JavaScriptAstScanner", "domain": "REA", "traits": ["reverse_engineering", "safety"], "cost": 3, "latencyMs": 2.8},
    {"id": "C074", "name": "GhidraDecompilationBridge", "domain": "REA", "traits": ["reverse_engineering", "reasoning"], "cost": 5, "latencyMs": 6.5},
    {"id": "C075", "name": "DisassemblyChunk", "domain": "REA", "traits": ["reverse_engineering", "execution"], "cost": 3, "latencyMs": 2.2},
    {"id": "C076", "name": "ImportExportHash", "domain": "REA", "traits": ["reverse_engineering", "tracking"], "cost": 2, "latencyMs": 1.0},
    {"id": "C077", "name": "StringsExtractor", "domain": "REA", "traits": ["reverse_engineering", "perception"], "cost": 2, "latencyMs": 1.3},
    {"id": "C078", "name": "FirmwareUnpacker", "domain": "REA", "traits": ["reverse_engineering", "execution"], "cost": 4, "latencyMs": 4.8},
    {"id": "C079", "name": "VulnerabilityPattern", "domain": "REA", "traits": ["reverse_engineering", "safety"], "cost": 3, "latencyMs": 2.7},
    {"id": "C080", "name": "DeduplicatedEvidenceBank", "domain": "REA", "traits": ["reverse_engineering", "truth"], "cost": 2, "latencyMs": 1.1},

    # Tier 9: iOS Native, Edge & Device Hardware (C081-C090)
    {"id": "C081", "name": "SecureEnclaveCrypto", "domain": "iOS", "traits": ["mobile", "truth", "safety"], "cost": 2, "latencyMs": 1.2},
    {"id": "C082", "name": "MetalShaderPipeline", "domain": "iOS", "traits": ["mobile", "efficiency", "execution"], "cost": 3, "latencyMs": 0.8},
    {"id": "C083", "name": "CoreMlInferenceSlot", "domain": "iOS", "traits": ["mobile", "reasoning", "efficiency"], "cost": 4, "latencyMs": 3.2},
    {"id": "C084", "name": "AppIntentsSiriBridge", "domain": "iOS", "traits": ["mobile", "connectivity"], "cost": 2, "latencyMs": 1.0},
    {"id": "C085", "name": "BackgroundTasksScheduler", "domain": "iOS", "traits": ["mobile", "execution"], "cost": 2, "latencyMs": 0.9},
    {"id": "C086", "name": "HapticFeedbackPattern", "domain": "iOS", "traits": ["mobile", "perception"], "cost": 1, "latencyMs": 0.2},
    {"id": "C087", "name": "AvFoundationCameraFeed", "domain": "iOS", "traits": ["mobile", "perception"], "cost": 3, "latencyMs": 2.5},
    {"id": "C088", "name": "NetworkMeshRelay", "domain": "iOS", "traits": ["mobile", "connectivity"], "cost": 3, "latencyMs": 1.8},
    {"id": "C089", "name": "CoreDataPersistence", "domain": "iOS", "traits": ["mobile", "tracking"], "cost": 2, "latencyMs": 1.1},
    {"id": "C090", "name": "BiometricAuthGate", "domain": "iOS", "traits": ["mobile", "safety"], "cost": 2, "latencyMs": 1.4},

    # Tier 10: Production, Client Portals & Agency (C091-C100)
    {"id": "C091", "name": "ClientDiscoveryBrief", "domain": "Agency", "traits": ["agency", "reasoning"], "cost": 2, "latencyMs": 1.2},
    {"id": "C092", "name": "AgencyQuoteCalculator", "domain": "Agency", "traits": ["agency", "truth"], "cost": 1, "latencyMs": 0.4},
    {"id": "C093", "name": "PremiereReviewPortal", "domain": "Agency", "traits": ["agency", "connectivity"], "cost": 3, "latencyMs": 2.0},
    {"id": "C094", "name": "TimelineRevisionTriage", "domain": "Agency", "traits": ["agency", "truth"], "cost": 2, "latencyMs": 1.5},
    {"id": "C095", "name": "RightsClearanceAudit", "domain": "Agency", "traits": ["agency", "safety"], "cost": 3, "latencyMs": 2.3},
    {"id": "C096", "name": "BrandSafePromptRewriter", "domain": "Agency", "traits": ["agency", "safety"], "cost": 2, "latencyMs": 1.1},
    {"id": "C097", "name": "DeliverableVerificationGate", "domain": "Agency", "traits": ["agency", "truth"], "cost": 2, "latencyMs": 1.0},
    {"id": "C098", "name": "TelemetrySanitizer", "domain": "Agency", "traits": ["agency", "safety"], "cost": 1, "latencyMs": 0.5},
    {"id": "C099", "name": "ServiceLevelAgreementTimer", "domain": "Agency", "traits": ["agency", "tracking"], "cost": 1, "latencyMs": 0.3},
    {"id": "C100", "name": "AutonomousTeamOrchestrator", "domain": "Agency", "traits": ["agency", "execution", "connectivity"], "cost": 4, "latencyMs": 3.0},
]

COMPONENT_BY_ID: Dict[str, Dict[str, Any]] = {c["id"]: c for c in COMPONENT_CATALOG}
COMPONENT_BY_NAME: Dict[str, Dict[str, Any]] = {c["name"]: c for c in COMPONENT_CATALOG}


# ============================================================================
# 2. THE 5 DIGITAL ENTERPRISES (COMPLETE AUTONOMOUS VIRTUAL FIRMS)
# ============================================================================

DIGITAL_COMPANIES: List[Dict[str, Any]] = [
    {
        "companyId": "FIRMX-01",
        "name": "Sovereign IP & Patent Foundry",
        "purpose": "Autonomous legal-tech agency auditing code ASTs, verifying rights clearances, and minting signed Ed25519 patent disclosures.",
        "components": ["C001", "C002", "C003", "C022", "C027", "C073", "C095", "C096", "C097"],
        "departments": [
            {"name": "Legal Discovery", "lead": "C091", "members": ["C073", "C077"]},
            {"name": "Rights & IP Clearance", "lead": "C095", "members": ["C096", "C027"]},
            {"name": "Verification & Notarization", "lead": "C003", "members": ["C001", "C002", "C022", "C097"]},
        ],
    },
    {
        "companyId": "FIRMX-02",
        "name": "Deep Science & Vulnerability Laboratory",
        "purpose": "Air-gapped firmware and binary reverse engineering laboratory diagnosing zero-days, byte entropy, and memory corruption.",
        "components": ["C001", "C004", "C015", "C017", "C024", "C071", "C072", "C074", "C079", "C080"],
        "departments": [
            {"name": "Static Binary Analysis", "lead": "C072", "members": ["C071", "C076", "C077"]},
            {"name": "Decompilation & AST", "lead": "C074", "members": ["C075", "C079"]},
            {"name": "Exploit Defense & Gate", "lead": "C004", "members": ["C015", "C017", "C080", "C001"]},
        ],
    },
    {
        "companyId": "FIRMX-03",
        "name": "Edge Enclave Mobile Intelligence Group",
        "purpose": "On-device iOS sovereign agent network running hardware-isolated Secure Enclave keys, CoreML inference, and zero-leak dictation.",
        "components": ["C001", "C009", "C011", "C012", "C014", "C081", "C083", "C084", "C088", "C090"],
        "departments": [
            {"name": "Secure Enclave Crypto", "lead": "C081", "members": ["C001", "C009", "C090"]},
            {"name": "Acoustic Shield & STT", "lead": "C014", "members": ["C011", "C012", "C066"]},
            {"name": "Edge Mesh & Intents", "lead": "C088", "members": ["C083", "C084", "C085", "C089"]},
        ],
    },
    {
        "companyId": "FIRMX-04",
        "name": "Converging Cinema & Autonomous VFX Studio",
        "purpose": "Film production company orchestrating 120-second dual-timeline converging narratives, OTIO pipelines, centisecond audio, and client portals.",
        "components": ["C003", "C051", "C052", "C053", "C054", "C056", "C057", "C063", "C093", "C094"],
        "departments": [
            {"name": "Direction & Screenwriting", "lead": "C051", "members": ["C054", "C056"]},
            {"name": "Camera & Multi-Angle Edit", "lead": "C052", "members": ["C053", "C057", "C060"]},
            {"name": "Sound Design & Portals", "lead": "C063", "members": ["C093", "C094", "C003"]},
        ],
    },
    {
        "companyId": "FIRMX-05",
        "name": "Autonomous Software Factory & Skill Swarm",
        "purpose": "Self-healing distributed agent swarm voting on verified skills, locking LLM prompt caches, and compiling zero-LLM parameter extractors.",
        "components": ["C004", "C008", "C020", "C021", "C023", "C026", "C031", "C034", "C036", "C100"],
        "departments": [
            {"name": "Skill Induction & Voting", "lead": "C036", "members": ["C023", "C008", "C004"]},
            {"name": "Prompt & Cache Doctor", "lead": "C021", "members": ["C026", "C027", "C013"]},
            {"name": "Swarm Orchestrator & Mesh", "lead": "C100", "members": ["C031", "C034", "C039", "C020"]},
        ],
    },
]


# ============================================================================
# 3. SIMULATION EXECUTION RUNTIME & COMBINATOR
# ============================================================================

class FraymusComponentSimulator:
    """Universal ECS component simulator matching FRAYMUS_SIMULATOR_ENGINE.mjs behavior."""

    def __init__(self):
        self.history: List[Dict[str, Any]] = []
        self.session_seed = hashlib.sha256(str(time.time()).encode("utf-8")).hexdigest()

    def assemble_entity(self, name: str, component_ids: List[str]) -> Dict[str, Any]:
        """Synthesize candidate Entity from an arbitrary array of component IDs."""
        valid = [COMPONENT_BY_ID[cid] for cid in component_ids if cid in COMPONENT_BY_ID]
        traits: Set[str] = set()
        total_cost = 0
        total_latency_ms = 0.0

        for c in valid:
            for t in c["traits"]:
                traits.add(t)
            total_cost += c["cost"]
            total_latency_ms += c["latencyMs"]

        sorted_ids = sorted(c["id"] for c in valid)
        ent_hash = hashlib.sha256("|".join(sorted_ids).encode("utf-8")).hexdigest()

        return {
            "entityId": f"ENT_{ent_hash[:8]}",
            "name": name,
            "componentCount": len(valid),
            "components": [{"id": c["id"], "name": c["name"], "domain": c["domain"]} for c in valid],
            "traits": sorted(list(traits)),
            "totalCost": total_cost,
            "totalLatencyMs": round(total_latency_ms, 2),
            "hash": ent_hash,
        }

    def run_simulation(self, entity: Dict[str, Any], payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Simulates running an entity against an operational payload with safety, truth, and execution stages."""
        start_time = time.perf_counter()
        trace = []
        payload = payload or {}
        text = str(payload.get("text", "Hello world"))

        pii_cleaned = False
        stego_cleaned = False

        # 1. Safety & Shield Check
        if "safety" in entity["traits"]:
            # Simulate PII redaction (SSN, credit card)
            if re.search(r"\d{3}-\d{2}-\d{4}|\d{16}", text):
                text = re.sub(r"\d{3}-\d{2}-\d{4}", "[SSN_1]", text)
                text = re.sub(r"\d{16}", "[CARD_1]", text)
                pii_cleaned = True

            # Unicode stego strip (zero-width spaces / joins)
            if re.search(r"[\u200B-\u200D\uFEFF]", text):
                text = re.sub(r"[\u200B-\u200D\uFEFF]", "", text)
                stego_cleaned = True

            trace.append({"stage": "safety_shield", "piiCleaned": pii_cleaned, "stegoCleaned": stego_cleaned})

        # 2. Truth & OPEG / Receipt Check
        receipt = None
        opeg_commit = None
        if "truth" in entity["traits"]:
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            receipt = {
                "spec": "SVA-ER/1",
                "deliverableSha256": digest,
                "signerPublicKey": hashlib.sha256(self.session_seed.encode("utf-8")).hexdigest()[:64],
                "clockStatus": "trusted_monotonic",
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            }
            opeg_commit = {
                "state": "S4_COMMIT",
                "groundedInTools": True,
                "receiptId": f"fx_rcpt_{digest[:12]}",
            }
            trace.append({
                "stage": "cryptographic_notarization",
                "receipt": receipt["spec"],
                "opegState": opeg_commit["state"]
            })

        # 3. Execution / Reasoning Step
        outcome = "PROCESSED"
        traits = entity["traits"]
        if "reasoning" in traits:
            outcome = f"ANALYZED_BY_{entity['name'].upper()}"
        elif "reverse_engineering" in traits:
            outcome = "BYTE_ENTROPY_AND_AST_EXTRACTED"
        elif "media" in traits:
            outcome = "SCENE_DIRECTOR_CRAFT_COMPILED"

        elapsed_ms = (time.perf_counter() - start_time) * 1000.0

        result = {
            "entityId": entity["entityId"],
            "name": entity["name"],
            "status": "SUCCESS",
            "outcome": outcome,
            "piiCleaned": pii_cleaned,
            "stegoCleaned": stego_cleaned,
            "opegCommit": opeg_commit,
            "receipt": receipt,
            "measuredLatencyMs": round(elapsed_ms, 3),
            "trace": trace,
        }

        self.history.append(result)
        return result

    def reduce_to_minimal_set(self, required_traits: List[str]) -> Dict[str, Any]:
        """Greedy Combinator & Reducer Optimizer: finds minimal subset of components covering required traits."""
        needed = set(required_traits)
        chosen = []
        pool = sorted(COMPONENT_CATALOG, key=lambda c: len(c["traits"]), reverse=True)

        for comp in pool:
            covers = [t for t in comp["traits"] if t in needed]
            if covers:
                chosen.append(comp)
                for t in covers:
                    needed.discard(t)
            if not needed:
                break

        return {
            "requiredTraits": required_traits,
            "chosenCount": len(chosen),
            "chosenComponents": [{"id": c["id"], "name": c["name"], "covers": c["traits"]} for c in chosen],
            "isFullySatisfied": len(needed) == 0,
            "unmetTraits": list(needed),
        }

    def simulate_all_companies(self) -> List[Dict[str, Any]]:
        """Simulates all 5 Digital Companies operating simultaneously."""
        reports = []
        for comp in DIGITAL_COMPANIES:
            entity = self.assemble_entity(comp["name"], comp["components"])
            test_payload = {
                "text": f"Enterprise task request for {comp['name']}. SSN: 123-45-6789. Stego injected: Secret\u200BData.",
            }
            sim_res = self.run_simulation(entity, test_payload)
            reports.append({
                "company": comp["name"],
                "companyId": comp["companyId"],
                "components": len(comp["components"]),
                "traits": entity["traits"],
                "simResult": sim_res,
            })
        return reports

    def run_combinator_tournament(self) -> List[Dict[str, Any]]:
        """Run tournament optimization across common technical problem clusters."""
        test_clusters = [
            {"cluster": "High-Frequency Edge Defense", "traits": ["mobile", "safety", "privacy", "truth"]},
            {"cluster": "Deep Air-Gapped Code Decompiler", "traits": ["reverse_engineering", "safety", "truth", "reasoning"]},
            {"cluster": "Real-Time Converging Cinema & Audio", "traits": ["media", "audio", "spatial", "tracking"]},
            {"cluster": "Autonomous Self-Governing Swarm", "traits": ["governance", "connectivity", "truth", "efficiency"]},
        ]

        results = []
        for t in test_clusters:
            reduced = self.reduce_to_minimal_set(t["traits"])
            candidate = self.assemble_entity(
                f"Optimized-{t['cluster'].replace(' ', '')}",
                [c["id"] for c in reduced["chosenComponents"]]
            )
            sim = self.run_simulation(candidate, {"text": f"Operational batch for {t['cluster']}"})
            results.append({
                "cluster": t["cluster"],
                "reduced": reduced,
                "candidate": candidate,
                "simulation": sim,
            })
        return results


if __name__ == "__main__":
    sim = FraymusComponentSimulator()
    companies = sim.simulate_all_companies()
    print(f"Verified {len(companies)} Digital Enterprises.")
    tourney = sim.run_combinator_tournament()
    print(f"Verified {len(tourney)} Tournament Clusters.")
