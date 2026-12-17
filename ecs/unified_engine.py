"""
Unified FRAYMUS Sovereign Master Engine Orchestrator
Part of DE-FRAYMED: Sovereign Entity-Component System for Agentic Systems.

Synthesizes the 5 Core Engine Pillars:
1. Emotion Engine: Transmuter 7-Layer Interoception + Obsidian Micro-Affect Radar
2. Logic Chain: FRAYMUS 16-Stage Double-Pass Distillation & Invariant Engine
3. Agent Engine: Persona Forge (Architect, Catalyst, Operator, Sovereign) + Hermes Verbal Kit
4. Learning Engine: Dynamic Lexicon, Invariant Rules & Ouroboros Quantum Bridge
5. Creative Studio: Nodular Studio Topological Sort DAG Executor + 1-Click Deployer
"""

import hashlib
import json
import time
from typing import Dict, List, Optional, Any

from ecs.transmuter_emotion import TransmuterEmotionEngine
from ecs.fraymus_logic_chain import FraymusLogicChain
from ecs.persona_forge_hermes import PersonaForge
from ecs.dynamic_learning_quantum import DynamicLearningNotebook, OuroborosQuantumBridge
from ecs.nodular_studio_executor import NodularStudioExecutor
from ecs.core import EntityManager
from ecs.components import SharedMemoryComponent
from ecs.shared_memory import SharedMemorySystem


class UnifiedFraymusMasterEngine:
    """Master orchestrator integrating emotion, logic, persona, learning, and studio into one cohesive application."""

    def __init__(self):
        self.emotion_engine = TransmuterEmotionEngine()
        self.logic_chain = FraymusLogicChain()
        self.persona_forge = PersonaForge()
        self.learning_notebook = DynamicLearningNotebook()
        self.quantum_bridge = OuroborosQuantumBridge()
        
        # 4-Tier Shared Memory Lattice
        self.entity_manager = EntityManager()
        self.memory_entity = self.entity_manager.create_entity()
        self.memory_comp = SharedMemoryComponent()
        self.entity_manager.add_component(self.memory_entity, self.memory_comp)
        self.memory_system = SharedMemorySystem()
        
        self.studio_executor = NodularStudioExecutor()
        self.cycle_count = 0

    def process_intent(
        self,
        intent_text: str,
        affect_context: Optional[Dict[str, Any]] = None,
        persona_name: Optional[str] = None,
        execute_studio_dag: bool = True,
    ) -> Dict[str, Any]:
        """Execute end-to-end cognitive synthesis cycle across all 5 engines."""
        self.cycle_count += 1
        start_time = time.time()
        ctx = affect_context or {}

        # 1. EMOTION ENGINE: Interoceptive update & 48 micro-affects
        user_val = float(ctx.get("perceived_user_valence", 0.1))
        emotion_state = self.emotion_engine.tick(
            deltas=ctx.get("body_deltas"),
            context=ctx,
            perceived_user_valence=user_val,
        )
        dials = emotion_state["layer4_dials"]

        # 2. PERSONA FORGE: Select persona & modulate voice with behavioral dials
        if persona_name:
            self.persona_forge.set_active_persona(persona_name)
        active_persona = self.persona_forge.get_active_persona()
        modulated_voice = self.persona_forge.modulate_voice(intent_text, dials)

        # 3. FRAYMUS LOGIC CHAIN: 16-stage double-pass distillation
        logic_distillation = self.logic_chain.distill(intent_text)

        # 4. DYNAMIC LEARNING & QUANTUM CONSENSUS:
        # Check invariants and find lowest-energy quantum consensus on verified logic
        verified_props = logic_distillation.get("verified_propositions", [])
        consensus_result = self.quantum_bridge.quantum_annealing_consensus(verified_props)

        # Ingest new keywords into dynamic lexicon
        words = intent_text.split()
        for w in words[:3]:
            if len(w) > 4:
                self.learning_notebook.apply_teach_word(w, "⚡", f"Concept extracted from cycle {self.cycle_count}")

        # 5. CREATIVE STUDIO DAG EXECUTION:
        studio_result = None
        if execute_studio_dag:
            dag = NodularStudioExecutor()
            dag.add_node("prompt_1", "prompt", {"template": f"Avatar for: {intent_text}"})
            dag.add_node("flux_1", "flux_image", {"seed": 100 + self.cycle_count})
            dag.add_edge("prompt_1", "flux_1", "output->prompt")
            dag.add_node("remover_1", "birefnet_remover")
            dag.add_edge("flux_1", "remover_1", "output->image")
            dag.add_node("upscaler_1", "sharp_upscaler", {"scale": 4})
            dag.add_edge("remover_1", "upscaler_1", "output->image")
            studio_result = dag.run()

        # 6. MEMORY & CRYPTOGRAPHIC PROVENANCE:
        event_payload = {
            "cycle": self.cycle_count,
            "intent": intent_text,
            "persona": active_persona["name"],
            "top_affect": emotion_state["layer3_appraisal"]["top_affects"][0] if emotion_state["layer3_appraisal"]["top_affects"] else ("neutral", 0.0),
            "logic_receipt": logic_distillation["receipt"],
            "studio_receipt": studio_result["receipt"] if studio_result else None,
            "timestamp": time.time(),
        }
        event_receipt = hashlib.sha256(json.dumps(event_payload, sort_keys=True).encode("utf-8")).hexdigest()
        
        # Save to working blackboard in shared memory lattice
        self.memory_system.store(
            self.entity_manager,
            self.memory_entity,
            category="working",
            key=f"cycle_{self.cycle_count}",
            content=json.dumps(event_payload),
            metadata=event_payload,
            author=active_persona["name"],
            tags=["cycle", active_persona["archetype"]],
        )

        duration_ms = round((time.time() - start_time) * 1000.0, 2)

        return {
            "status": "CONVERGED",
            "cycle": self.cycle_count,
            "event_receipt": event_receipt,
            "duration_ms": duration_ms,
            "persona": {
                "name": active_persona["name"],
                "archetype": active_persona["archetype"],
                "modulated_response": modulated_voice,
            },
            "emotion_telemetry": {
                "valence": emotion_state["layer2_core"]["valence"],
                "arousal": emotion_state["layer2_core"]["arousal"],
                "top_affects": emotion_state["layer3_appraisal"]["top_affects"],
                "dials": dials,
            },
            "logic_distillation": {
                "receipt": logic_distillation["receipt"],
                "verified_count": logic_distillation["verified_propositions_count"],
                "implementation_steps": logic_distillation["implementation_steps"][:3],
            },
            "quantum_consensus": {
                "energy": consensus_result["energy"],
                "coherence": consensus_result["coherence"],
            },
            "learning_stats": self.learning_notebook.get_stats(),
            "studio_deliverable": studio_result["results"] if studio_result else None,
        }

    def get_full_telemetry(self) -> Dict[str, Any]:
        """Aggregate telemetry across all 5 engines."""
        return {
            "total_cycles": self.cycle_count,
            "emotion": self.emotion_engine.get_state(),
            "persona": self.persona_forge.get_active_persona()["name"],
            "learning": self.learning_notebook.get_stats(),
            "blackboard_entries": len(self.memory_comp.working_blackboard),
            "quantum_port": self.quantum_bridge.port,
        }
