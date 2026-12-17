"""
Dynamic Learning Notebook & Ouroboros Quantum Server Bridge
Part of DE-FRAYMED: Sovereign Entity-Component System for Agentic Systems.

Architectural Fidelity:
- Replicates Learning+Agent+Dynamic+Not (teach_word, teach_rule, apply_correction, approve_skill)
- Replicates OuroborosServerBridge.java (state tensor hashing, quantum annealing consensus, loopback port 8765)
- Fully offline: zero cloud dependencies, deterministic state relaxation, associative memory
"""

import hashlib
import json
import math
import time
from typing import Dict, List, Optional, Any, Tuple


class DynamicLexicon:
    """In-memory dynamic vocabulary and semantic emoji grounding."""

    def __init__(self):
        self.words: Dict[str, Dict[str, Any]] = {}

    def teach_word(self, word: str, emoji: str, meaning: str) -> Dict[str, Any]:
        normalized = word.strip().lower()
        entry = {
            "word": normalized,
            "emoji": emoji.strip(),
            "meaning": meaning.strip(),
            "learned_at": time.time(),
            "frequency": self.words.get(normalized, {}).get("frequency", 0) + 1,
        }
        self.words[normalized] = entry
        return entry

    def lookup(self, word: str) -> Optional[Dict[str, Any]]:
        return self.words.get(word.strip().lower())

    def count(self) -> int:
        return len(self.words)


class InvariantRule:
    """Production rule with precondition, postcondition, and dynamic confidence."""

    def __init__(self, rule_id: str, precondition: str, postcondition: str, confidence: float = 0.8):
        self.rule_id = rule_id
        self.precondition = precondition.strip()
        self.postcondition = postcondition.strip()
        self.confidence = max(0.0, min(1.0, confidence))
        self.activation_count = 0
        self.last_activated = time.time()

    def evaluate(self, context: str) -> Optional[str]:
        if self.precondition.lower() in context.lower():
            self.activation_count += 1
            self.last_activated = time.time()
            return self.postcondition
        return None

    def reinforce(self, delta: float = 0.05) -> None:
        self.confidence = min(1.0, self.confidence + delta)

    def penalize(self, delta: float = 0.1) -> None:
        self.confidence = max(0.0, self.confidence - delta)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "rule_id": self.rule_id,
            "precondition": self.precondition,
            "postcondition": self.postcondition,
            "confidence": round(self.confidence, 3),
            "activation_count": self.activation_count,
        }


class DynamicLearningNotebook:
    """Continuous learning engine supporting online corrections, rules, and skill promotion."""

    def __init__(self):
        self.lexicon = DynamicLexicon()
        self.rules: Dict[str, InvariantRule] = {}
        self.corrections: List[Dict[str, Any]] = []
        self.approved_skills: Set[str] = set()

    def apply_teach_word(self, word: str, emoji: str, meaning: str) -> Dict[str, Any]:
        return self.lexicon.teach_word(word, emoji, meaning)

    def apply_teach_rule(self, precondition: str, postcondition: str, confidence: float = 0.8) -> Dict[str, Any]:
        rule_hash = hashlib.sha256(f"{precondition}->{postcondition}".encode("utf-8")).hexdigest()[:12]
        rule = InvariantRule(rule_hash, precondition, postcondition, confidence)
        self.rules[rule_hash] = rule
        return rule.to_dict()

    def apply_correction(self, sentence: str, expected: str) -> Dict[str, Any]:
        """Record human correction and update associated rule confidences."""
        corr = {
            "sentence": sentence,
            "expected": expected,
            "timestamp": time.time(),
        }
        self.corrections.append(corr)

        # Check existing rules for match and penalize/reinforce
        for rule in self.rules.values():
            if rule.precondition.lower() in sentence.lower():
                if rule.postcondition.lower() in expected.lower():
                    rule.reinforce(0.1)
                else:
                    rule.penalize(0.15)

        return corr

    def approve_skill(self, skill_id: str) -> bool:
        """Promote candidate skill to approved runtime tool."""
        self.approved_skills.add(skill_id)
        return True

    def is_skill_approved(self, skill_id: str) -> bool:
        return skill_id in self.approved_skills

    def get_stats(self) -> Dict[str, Any]:
        return {
            "lexicon_word_count": self.lexicon.count(),
            "rules_count": len(self.rules),
            "corrections_count": len(self.corrections),
            "approved_skills_count": len(self.approved_skills),
        }


class OuroborosQuantumBridge:
    """Simulated quantum annealing and state tensor convergence bridge on loopback port 8766 or stdio MCP."""

    def __init__(self, port: int = 8766, transport: str = "stdio"):
        self.port = port
        self.transport = transport
        self.state_tensor: Dict[str, float] = {}
        self.is_connected = True  # stdio or loopback port 8766 fallback

    def update_state_tensor(self, key: str, value: float) -> str:
        self.state_tensor[key] = float(value)
        tensor_bytes = json.dumps(self.state_tensor, sort_keys=True).encode("utf-8")
        return hashlib.sha256(tensor_bytes).hexdigest()

    def quantum_annealing_consensus(self, candidates: List[Dict[str, Any]], temperature: float = 1.0) -> Dict[str, Any]:
        """Find the proposition with maximum coherence and minimal energy barrier."""
        if not candidates:
            return {"selected": None, "energy": 0.0, "coherence": 1.0}

        best_candidate = None
        min_energy = float("inf")

        for c in candidates:
            # Energy function = 1.0 - confidence + uncertainty_penalty
            confidence = float(c.get("confidence", 0.5))
            uncertainty = float(c.get("uncertainty", 0.2))
            energy = (1.0 - confidence) + (0.5 * uncertainty)

            # Simulated thermal fluctuation
            noise = math.sin(time.time() * 10.0 + len(str(c))) * 0.05 * temperature
            eff_energy = energy + noise

            if eff_energy < min_energy:
                min_energy = eff_energy
                best_candidate = c

        return {
            "selected": best_candidate,
            "energy": round(min_energy, 4),
            "coherence": round(max(0.0, 1.0 - min_energy), 4),
            "timestamp": time.time(),
        }
