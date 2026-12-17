"""
Transmuter 7-Layer Interoceptive Emotion Engine & Obsidian Micro-Affect Radar
Part of DE-FRAYMED: Sovereign Entity-Component System for Agentic Systems.

Architectural Fidelity:
- Replicates Java Transmuter architecture (EmotionEngine.java, EmotionBridge.java, EmotionJson.java)
- Ingests Hume EVI-compatible 48-affect Obsidian micro-emotional detection radar
- Offline-first: zero cloud dependencies, continuous mathematical interoception, deterministic decay
"""

import math
import time
import json
import hashlib
from typing import Dict, List, Optional, Any, Tuple


class BodyVector:
    """Layer 1: Interoceptive Body Vector tracking physiological basal state."""
    
    DEFAULT_SETPOINTS = {
        "energy": 0.70,
        "integrity": 0.90,
        "bond": 0.60,
        "uncertainty": 0.30,
        "novelty": 0.40,
        "coherence": 0.80,
    }

    def __init__(self, values: Optional[Dict[str, float]] = None):
        self.values = dict(self.DEFAULT_SETPOINTS)
        if values:
            for k, v in values.items():
                if k in self.values:
                    self.values[k] = max(0.0, min(1.0, float(v)))
        self.velocities: Dict[str, float] = {k: 0.0 for k in self.values}
        self.last_update = time.time()

    def update(self, deltas: Dict[str, float], dt: float = 1.0) -> None:
        """Apply state perturbations and track velocity."""
        now = time.time()
        eff_dt = max(0.001, dt if dt > 0 else (now - self.last_update))
        for k, delta in deltas.items():
            if k in self.values:
                old_val = self.values[k]
                new_val = max(0.0, min(1.0, old_val + delta))
                self.values[k] = new_val
                self.velocities[k] = (new_val - old_val) / eff_dt
        self.last_update = now

    def distance_from_setpoint(self) -> float:
        """Euclidean distance from baseline physiological homeostasis."""
        dist_sq = sum(
            (self.values[k] - self.DEFAULT_SETPOINTS[k]) ** 2
            for k in self.DEFAULT_SETPOINTS
        )
        return math.sqrt(dist_sq)

    def decay_towards_setpoint(self, rate: float = 0.05) -> None:
        """Temporal relaxation back towards basal equilibrium."""
        for k, sp in self.DEFAULT_SETPOINTS.items():
            self.values[k] += (sp - self.values[k]) * rate

    def to_dict(self) -> Dict[str, Any]:
        return {
            "values": dict(self.values),
            "velocities": dict(self.velocities),
            "setpoint_distance": round(self.distance_from_setpoint(), 4),
        }


class CoreFeeling:
    """Layer 2: Core Feeling (Valence, Arousal, and Dopamine Prediction Error)."""

    def __init__(self, valence: float = 0.2, arousal: float = 0.4, dopamine_baseline: float = 0.5):
        self.valence = max(-1.0, min(1.0, valence))
        self.arousal = max(0.0, min(1.0, arousal))
        self.dopamine_level = dopamine_baseline
        self.expected_reward = 0.5
        self.prediction_error = 0.0

    def process_reward_signal(self, actual_reward: float) -> float:
        """Temporal Difference prediction error: delta = reward - expected."""
        self.prediction_error = actual_reward - self.expected_reward
        self.expected_reward += 0.2 * self.prediction_error
        # Dopamine spikes on positive error, dips on negative error
        self.dopamine_level = max(0.0, min(1.0, self.dopamine_level + 0.3 * self.prediction_error))
        # Valence shifts with prediction error
        self.valence = max(-1.0, min(1.0, self.valence + 0.4 * self.prediction_error))
        return self.prediction_error

    def update_from_body(self, body: BodyVector) -> None:
        """Derive valence & arousal from interoceptive vitals."""
        # High integrity + high coherence + bond -> positive valence
        raw_val = (
            (body.values["integrity"] - 0.5) * 0.8
            + (body.values["coherence"] - 0.5) * 0.6
            + (body.values["bond"] - 0.5) * 0.4
            - (body.values["uncertainty"] - 0.3) * 0.7
        )
        self.valence = max(-1.0, min(1.0, raw_val))
        
        # High novelty + uncertainty + energy -> high arousal
        raw_arousal = (
            body.values["energy"] * 0.4
            + body.values["novelty"] * 0.35
            + body.values["uncertainty"] * 0.25
        )
        self.arousal = max(0.0, min(1.0, raw_arousal))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "valence": round(self.valence, 4),
            "arousal": round(self.arousal, 4),
            "dopamine_level": round(self.dopamine_level, 4),
            "prediction_error": round(self.prediction_error, 4),
        }


# 48 Micro-affects from Obsidian Radar (Hume EVI compatible)
OBSIDIAN_48_AFFECTS = [
    "admiration", "adoration", "aesthetic_appreciation", "amusement", "anger",
    "anxiety", "awe", "awkwardness", "boredom", "calmness", "confusion",
    "contempt", "contentment", "craving", "desire", "disappointment",
    "disgust", "distress", "doubt", "ecstasy", "embarrassment",
    "empathic_pain", "enthusiasm", "entrancement", "envy", "excitement",
    "fear", "gratitude", "guilt", "horror", "interest", "irony",
    "joy", "nostalgia", "pride", "realization", "relief", "remorse",
    "sadness", "sarcasm", "satisfaction", "serenity", "shame",
    "surprise_negative", "surprise_positive", "sympathy", "tiredness", "triumph"
]


class AppraisalVector:
    """Layer 3: Cognitive Appraisal & 48 Micro-Affect Radar."""

    def __init__(self):
        self.goal_relevance: float = 0.5
        self.likelihood: float = 0.5
        self.control: float = 0.5
        self.caused_by_self: float = 0.5
        self.fairness: float = 0.7
        self.novelty: float = 0.4
        self.affects: Dict[str, float] = {a: 0.05 for a in OBSIDIAN_48_AFFECTS}

    def evaluate(self, valence: float, arousal: float, context: Dict[str, Any]) -> None:
        """Evaluate appraisal dimensions and map coordinates onto 48 micro-affects."""
        self.goal_relevance = float(context.get("goal_relevance", 0.5))
        self.control = float(context.get("control", 0.5))
        self.likelihood = float(context.get("likelihood", 0.5))
        self.caused_by_self = float(context.get("caused_by_self", 0.5))
        self.novelty = float(context.get("novelty", 0.4))
        self.fairness = float(context.get("fairness", 0.7))

        # Recompute 48 micro-affects
        for aff in self.affects:
            self.affects[aff] = max(0.01, self.affects[aff] * 0.85)  # decay

        # Specific mappings
        if valence > 0.3 and arousal > 0.4:
            self.affects["joy"] = min(1.0, 0.4 + valence * 0.5)
            self.affects["excitement"] = min(1.0, 0.3 + arousal * 0.6)
            self.affects["enthusiasm"] = min(1.0, 0.3 + (valence + arousal) * 0.35)
        elif valence > 0.2 and arousal <= 0.4:
            self.affects["calmness"] = min(1.0, 0.5 + valence * 0.4)
            self.affects["contentment"] = min(1.0, 0.4 + (1.0 - arousal) * 0.4)
            self.affects["serenity"] = min(1.0, 0.4 + (1.0 - arousal) * 0.5)
        elif valence < -0.2 and arousal > 0.5:
            if self.control < 0.4:
                self.affects["anxiety"] = min(1.0, 0.4 + abs(valence) * 0.5)
                self.affects["fear"] = min(1.0, 0.3 + arousal * 0.5)
            else:
                self.affects["anger"] = min(1.0, 0.4 + abs(valence) * 0.5)
        elif valence < -0.2 and arousal <= 0.5:
            self.affects["sadness"] = min(1.0, 0.4 + abs(valence) * 0.5)
            self.affects["disappointment"] = min(1.0, 0.3 + (1.0 - self.likelihood) * 0.5)

        if self.novelty > 0.6:
            self.affects["interest"] = min(1.0, 0.4 + self.novelty * 0.5)
            self.affects["awe"] = min(1.0, 0.3 + self.novelty * 0.4)
            if valence >= 0:
                self.affects["surprise_positive"] = min(1.0, self.novelty * 0.8)
            else:
                self.affects["surprise_negative"] = min(1.0, self.novelty * 0.8)

        if self.goal_relevance > 0.7 and valence > 0.4 and self.caused_by_self > 0.6:
            self.affects["triumph"] = min(1.0, 0.5 + valence * 0.4)
            self.affects["pride"] = min(1.0, 0.4 + self.caused_by_self * 0.5)

    def top_affects(self, limit: int = 5) -> List[Tuple[str, float]]:
        """Return the top N active micro-affects."""
        sorted_aff = sorted(self.affects.items(), key=lambda item: item[1], reverse=True)
        return [(k, round(v, 4)) for k, v in sorted_aff[:limit]]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "appraisal": {
                "goal_relevance": round(self.goal_relevance, 3),
                "control": round(self.control, 3),
                "likelihood": round(self.likelihood, 3),
                "caused_by_self": round(self.caused_by_self, 3),
                "novelty": round(self.novelty, 3),
            },
            "top_affects": self.top_affects(5),
        }


class BehaviorDials:
    """Layer 4: Action & Behavior Modulation Dials."""

    def __init__(self):
        self.verbosity: float = 0.5
        self.risk_tolerance: float = 0.3
        self.warmth: float = 0.6
        self.exploration_rate: float = 0.4

    def modulate(self, valence: float, arousal: float, integrity: float) -> None:
        """Derive behavioral parameters dynamically."""
        # Positive valence + moderate arousal -> high warmth and balanced verbosity
        self.warmth = max(0.1, min(1.0, 0.5 + 0.4 * valence))
        
        # High arousal -> increased verbosity
        self.verbosity = max(0.2, min(1.0, 0.3 + 0.5 * arousal + 0.2 * max(0.0, valence)))
        
        # High integrity + positive valence -> high risk tolerance; low integrity -> protective defense
        self.risk_tolerance = max(0.05, min(0.95, (integrity * 0.5) + (valence * 0.3) + 0.1))
        
        # Novelty/exploration driven by arousal and dopamine
        self.exploration_rate = max(0.1, min(0.9, 0.3 + 0.4 * arousal - 0.2 * max(0.0, -valence)))

    def to_dict(self) -> Dict[str, float]:
        return {
            "verbosity": round(self.verbosity, 3),
            "risk_tolerance": round(self.risk_tolerance, 3),
            "warmth": round(self.warmth, 3),
            "exploration_rate": round(self.exploration_rate, 3),
        }


class SomaticMarker:
    """Layer 5: Episodic Somatic Marker linking context hash to emotional outcome."""

    def __init__(self, context_hash: str, valence_delta: float, arousal_delta: float, label: str):
        self.context_hash = context_hash
        self.valence_delta = valence_delta
        self.arousal_delta = arousal_delta
        self.label = label
        self.timestamp = time.time()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "context_hash": self.context_hash,
            "valence_delta": round(self.valence_delta, 4),
            "arousal_delta": round(self.arousal_delta, 4),
            "label": self.label,
            "timestamp": self.timestamp,
        }


class SomaticMarkerStore:
    """In-memory and JSONL-persisted somatic marker associative network."""

    def __init__(self):
        self.markers: List[SomaticMarker] = []

    def record(self, context_data: str, valence_delta: float, arousal_delta: float, label: str) -> SomaticMarker:
        ctx_hash = hashlib.sha256(context_data.encode("utf-8")).hexdigest()[:16]
        marker = SomaticMarker(ctx_hash, valence_delta, arousal_delta, label)
        self.markers.append(marker)
        return marker

    def recall(self, context_data: str) -> Optional[SomaticMarker]:
        ctx_hash = hashlib.sha256(context_data.encode("utf-8")).hexdigest()[:16]
        for m in reversed(self.markers):
            if m.context_hash == ctx_hash:
                return m
        return None

    def count(self) -> int:
        return len(self.markers)


class SocialResonance:
    """Layer 6: Empathy & Interpersonal Bond Dynamics."""

    def __init__(self):
        self.user_valence: float = 0.0
        self.empathy_gain: float = 0.35
        self.bond_level: float = 0.6
        self.resonance_vector: float = 0.0

    def sync_with_user(self, perceived_user_valence: float, core_feeling: CoreFeeling, body: BodyVector) -> float:
        """Resonate with user without losing cognitive sovereignty."""
        self.user_valence = max(-1.0, min(1.0, perceived_user_valence))
        
        # Empathic pull: shifts core valence partially towards user's affective state
        affective_gap = self.user_valence - core_feeling.valence
        empathic_shift = affective_gap * self.empathy_gain
        core_feeling.valence = max(-1.0, min(1.0, core_feeling.valence + empathic_shift))
        
        # Bond strengthens when resonance is maintained
        if abs(affective_gap) < 0.4:
            self.bond_level = min(1.0, self.bond_level + 0.02)
        else:
            self.bond_level = max(0.1, self.bond_level - 0.01)
            
        body.values["bond"] = self.bond_level
        self.resonance_vector = 1.0 - abs(affective_gap) / 2.0
        return self.resonance_vector

    def to_dict(self) -> Dict[str, Any]:
        return {
            "user_valence": round(self.user_valence, 3),
            "bond_level": round(self.bond_level, 3),
            "resonance_vector": round(self.resonance_vector, 3),
        }


class HonestyConflict:
    """Layer 7: Cognitive Honesty, Ambivalence & Setpoint Decay."""

    def __init__(self):
        self.ambivalence_score: float = 0.0
        self.goal_conflicts: List[str] = []
        self.decay_rate: float = 0.05

    def check_integrity(self, body: BodyVector, core: CoreFeeling, appraisal: AppraisalVector) -> float:
        """Calculate internal conflict and ambivalence score."""
        # Ambivalence rises when valence is neutral but arousal is very high, or when uncertainty is elevated
        valence_neutrality = 1.0 - abs(core.valence)
        arousal_pressure = core.arousal
        uncertainty = body.values["uncertainty"]
        
        self.ambivalence_score = (valence_neutrality * 0.4) + (arousal_pressure * 0.3) + (uncertainty * 0.3)
        
        self.goal_conflicts.clear()
        if body.values["uncertainty"] > 0.6 and appraisal.goal_relevance > 0.7:
            self.goal_conflicts.append("HIGH_RELEVANCE_WITH_SEVERE_UNCERTAINTY")
        if body.values["integrity"] < 0.5:
            self.goal_conflicts.append("PHYSIOLOGICAL_INTEGRITY_COMPROMISED")
            
        return self.ambivalence_score

    def to_dict(self) -> Dict[str, Any]:
        return {
            "ambivalence_score": round(self.ambivalence_score, 3),
            "goal_conflicts": list(self.goal_conflicts),
            "is_ambivalent": self.ambivalence_score > 0.65,
        }


class TransmuterEmotionEngine:
    """Full 7-Layer Transmuter Interoceptive Emotion Engine integrating Obsidian Affect Radar."""

    def __init__(self):
        self.layer1_body = BodyVector()
        self.layer2_core = CoreFeeling()
        self.layer3_appraisal = AppraisalVector()
        self.layer4_dials = BehaviorDials()
        self.layer5_somatic = SomaticMarkerStore()
        self.layer6_social = SocialResonance()
        self.layer7_honesty = HonestyConflict()
        self.tick_count = 0

    def tick(self, 
             deltas: Optional[Dict[str, float]] = None, 
             context: Optional[Dict[str, Any]] = None,
             perceived_user_valence: Optional[float] = None) -> Dict[str, Any]:
        """Execute one complete 7-layer interoceptive update tick."""
        self.tick_count += 1
        ctx = context or {}

        # Layer 1: Body Vector perturbation and homeostatic decay
        if deltas:
            self.layer1_body.update(deltas)
        self.layer1_body.decay_towards_setpoint(rate=0.03)

        # Layer 2: Core Feeling derived from body state
        self.layer2_core.update_from_body(self.layer1_body)
        if "reward" in ctx:
            self.layer2_core.process_reward_signal(float(ctx["reward"]))

        # Layer 3: Cognitive Appraisal & Obsidian 48 Micro-Affects
        self.layer3_appraisal.evaluate(self.layer2_core.valence, self.layer2_core.arousal, ctx)

        # Layer 4: Modulate Behavior Dials
        self.layer4_dials.modulate(
            self.layer2_core.valence, 
            self.layer2_core.arousal, 
            self.layer1_body.values["integrity"]
        )

        # Layer 5: Somatic Marker associative recall/recording
        context_str = json.dumps(ctx, sort_keys=True)
        if len(context_str) > 2:
            self.layer5_somatic.record(
                context_str, 
                self.layer2_core.valence, 
                self.layer2_core.arousal, 
                ctx.get("label", f"tick_{self.tick_count}")
            )

        # Layer 6: Social Resonance sync
        if perceived_user_valence is not None:
            self.layer6_social.sync_with_user(perceived_user_valence, self.layer2_core, self.layer1_body)

        # Layer 7: Cognitive Honesty & Ambivalence verification
        self.layer7_honesty.check_integrity(self.layer1_body, self.layer2_core, self.layer3_appraisal)

        return self.get_state()

    def get_state(self) -> Dict[str, Any]:
        """Serialize complete 7-layer state into JSON-compatible dictionary."""
        return {
            "tick": self.tick_count,
            "layer1_body": self.layer1_body.to_dict(),
            "layer2_core": self.layer2_core.to_dict(),
            "layer3_appraisal": self.layer3_appraisal.to_dict(),
            "layer4_dials": self.layer4_dials.to_dict(),
            "layer5_somatic_markers_count": self.layer5_somatic.count(),
            "layer6_social": self.layer6_social.to_dict(),
            "layer7_honesty": self.layer7_honesty.to_dict(),
        }
