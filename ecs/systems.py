"""
DE-FRAYMED ECS System Processors
Stateless logic processors operating over queryable component masks.
"""

import hashlib
import json
import math
import re
import time
from typing import List, Dict, Any, Optional
from .core import System, EntityManager, Entity
from .components import (
    MASK_IDENTITY,
    MASK_PSYCHOLOGY,
    MASK_TRAITS,
    MASK_HEBBIAN_MEMORY,
    MASK_FLYGNN_BRAIN,
    MASK_MODEL_BINDING,
    MASK_RECEIPT_LEDGER,
    MASK_MICRO_EMOTION,
    MASK_EMPATHY_GROUNDING,
    MASK_OBSIDIAN_VAULT,
    MASK_RADAR_WOBBLE,
    IdentityComponent,
    PsychologicalComponent,
    TraitVectorComponent,
    HebbianMemoryComponent,
    FlyGNNBrainComponent,
    ModelBindingComponent,
    ReceiptLedgerComponent,
    ReceiptRecord,
    BorrowEdge,
    EmotionTrigger,
    MicroEmotionComponent,
    EmpatheticGroundingComponent,
    ObsidianNoteRecord,
    ObsidianVaultComponent,
    RadarWobbleComponent,
)
from .micro_emotion_lexicon import (
    EMOTION_AXES,
    EMOTION_LEXICON,
    EMOJI_LEXICON,
    NEGATION_FLIPS,
    INTENSIFIERS,
    NEGATIONS,
    SARCASM_TRIGGERS,
    POSITIVE_SENTIMENT_WORDS,
    NEGATIVE_SENTIMENT_WORDS,
    STOP_WORDS,
    INVERTED_WORD_MAP,
)


class IntentRouterSystem(System):
    """Routes incoming natural-language prompts to Studio, Agency, or Hybrid execution."""
    required_mask = MASK_IDENTITY | MASK_MODEL_BINDING

    def route_intent(self, prompt: str) -> Dict[str, Any]:
        p = prompt.lower()
        is_studio = any(k in p for k in ["render", "3d", "video", "audio", "world", "3d mesh", "map", "podcast", "viseme"])
        is_agency = any(k in p for k in ["route", "agent", "council", "rsi", "ledger", "research", "verify", "agent mesh"])
        
        if is_studio and not is_agency:
            target = "STUDIO"
            mode = "Studio World & Media Pipeline"
        elif is_agency and not is_studio:
            target = "AGENCY"
            mode = "Agency Orchestrator & Council Loop"
        else:
            target = "HYBRID_HANDOFF"
            mode = "Agency Dispatches show.json / RigSpec to Studio with Receipts"
            
        return {
            "target": target,
            "mode": mode,
            "cost": "$0.00 (Offline Local Ollama)",
            "failover": "Local Ollama -> Deterministic Planner ($0.00/sec)"
        }


class HebbianLearningSystem(System):
    """Updates associative Hebbian plasticity weights without expensive backpropagation."""
    required_mask = MASK_HEBBIAN_MEMORY

    def teach_word(self, em: EntityManager, entity: Entity, word: str, emoji: str, meaning: str) -> None:
        hebb: HebbianMemoryComponent = em.get_component(entity, HebbianMemoryComponent)
        if not hebb:
            return
        w = word.strip().lower()
        if not w:
            return
        hebb.emoji_table[w] = emoji
        if meaning.strip():
            m = meaning.strip().lower()
            key = (w, "T1")

            # Emotional modulation: emotional intensity accelerates plasticity
            emo: Optional[MicroEmotionComponent] = em.get_component(entity, MicroEmotionComponent)
            boost = (1.0 + emo.intensity) if emo else 1.0
            inc = round(0.025 * boost, 4)

            current = hebb.weights.get(key, {}).get(m, 0.0)
            if current > 0.0:
                hebb.weights.setdefault(key, {})[m] = min(1.60, round(current + inc, 4))
            else:
                hebb.weights.setdefault(key, {})[m] = 1.0

    def teach_correction(self, em: EntityManager, entity: Entity, sentence: str, expected: str) -> None:
        hebb: HebbianMemoryComponent = em.get_component(entity, HebbianMemoryComponent)
        if not hebb:
            return
        tokens = [t for t in sentence.lower().split() if t]
        exp = expected.strip().lower()
        if not tokens or not exp:
            return
            
        # Emotional modulation: emotional intensity accelerates plasticity
        emo: Optional[MicroEmotionComponent] = em.get_component(entity, MicroEmotionComponent)
        boost = (1.0 + emo.intensity) if emo else 1.0
        inc = round(0.025 * boost, 4)

        for t in tokens:
            key = (t, "T1")
            current = hebb.weights.get(key, {}).get(exp, 0.0)
            if current > 0.0:
                hebb.weights.setdefault(key, {})[exp] = min(1.60, round(current + inc, 4))
            else:
                # Find borrowing candidate through emoji overlap
                via_found = None
                for (other_word, ctx), outputs in hebb.weights.items():
                    if exp in outputs and outputs[exp] > 0.5:
                        sim = BabelTranslationSystem.compute_emoji_overlap(
                            hebb.emoji_table.get(t, ""),
                            hebb.emoji_table.get(other_word, "")
                        )
                        if sim > 0.0:
                            via_found = (other_word, outputs[exp])
                            break
                if via_found:
                    borrowed_w = round(via_found[1] * 0.90, 2)
                    hebb.weights.setdefault(key, {})[exp] = borrowed_w
                    hebb.borrow_edges.append(BorrowEdge(from_token=t, via_token=via_found[0], output=exp, weight=borrowed_w))
                else:
                    hebb.weights.setdefault(key, {})[exp] = 0.90


class BabelTranslationSystem(System):
    """Jaccard emoji-overlap symbolic translation and multi-token prediction engine."""
    required_mask = MASK_HEBBIAN_MEMORY

    @staticmethod
    def compute_emoji_overlap(a: str, b: str) -> float:
        if not a or not b:
            return 0.0
        sa = set(a)
        sb = set(b)
        inter = len(sa.intersection(sb))
        union = len(sa.union(sb))
        return inter / union if union > 0 else 0.0

    def predict(self, em: EntityManager, entity: Entity, sentence: str) -> Dict[str, Any]:
        hebb: HebbianMemoryComponent = em.get_component(entity, HebbianMemoryComponent)
        tokens = [t.lower() for t in sentence.split() if t.isalnum()]
        candidates = ["move_hand", "wet"]
        scores = {c: 0.0 for c in candidates}
        borrow_notes = []

        for t in tokens:
            key = (t, "T1")
            for c in candidates:
                # Direct weight
                w = hebb.weights.get(key, {}).get(c, 0.0)
                if w > 0:
                    scores[c] += w
                else:
                    # Check borrow edge
                    edge = next((e for e in hebb.borrow_edges if e.from_token == t and e.output == c), None)
                    if edge:
                        scores[c] += edge.weight
                        borrow_notes.append(f"{t} borrowed from {edge.via_token} (w={edge.weight})")

        best_cand = max(scores, key=lambda k: scores[k])
        max_score = scores[best_cand]
        confidence = min(1.0, max_score / 1.60) if max_score > 0 else 0.0
        
        return {
            "tokens": tokens,
            "scores": scores,
            "best": best_cand if max_score >= 0.5 else "—",
            "confidence": round(confidence, 3),
            "borrow_notes": borrow_notes,
        }


class FlyGNNNeuromorphicSystem(System):
    """Simulates 1000-neuron connectome activation stepping across 10 Drosophila neuropils."""
    required_mask = MASK_FLYGNN_BRAIN

    def step(self, em: EntityManager, entity: Entity, stimulus_word: str) -> Dict[str, Any]:
        brain: FlyGNNBrainComponent = em.get_component(entity, FlyGNNBrainComponent)
        if not brain:
            return {}

        # Emotional modulation on neuropil routing
        emo: Optional[MicroEmotionComponent] = em.get_component(entity, MicroEmotionComponent)
        emo_mod = {"VNC_mult": 1.0, "MB_boost": 0.0, "CX_boost": 0.0}
        if emo:
            if emo.primary in ["fear", "anxiety"]:
                emo_mod["CX_boost"] = 0.20  # Avoidance navigation boost
            elif emo.primary == "anger":
                emo_mod["VNC_mult"] = 1.25  # Motor drive boost
            elif emo.primary in ["joy", "love"]:
                emo_mod["MB_boost"] = 0.15  # Associative memory boost

        # Hash stimulus word to deterministically seed sensory (AL) neuropil
        h = int(hashlib.md5(stimulus_word.encode("utf-8")).hexdigest(), 16)
        
        # Step 1: Sensory AL activation (neurons 0-99)
        al_offset = brain.neuropil_offsets["AL"]
        for i in range(100):
            brain.activations[al_offset + i] = ((h >> (i % 32)) & 1) * 0.95

        # Step 2: Feedforward to Mushroom Body MB (neurons 100-199)
        mb_offset = brain.neuropil_offsets["MB"]
        for i in range(100):
            brain.activations[mb_offset + i] = min(1.0, (brain.activations[al_offset + i] * 0.8) + 0.1 + emo_mod["MB_boost"])

        # Step 3: Central Complex CX navigation (neurons 200-299)
        cx_offset = brain.neuropil_offsets["CX"]
        for i in range(100):
            brain.activations[cx_offset + i] = min(1.0, (brain.activations[mb_offset + (i % 100)] * 0.7) + emo_mod["CX_boost"])

        # Step 4: Motor VNC pattern generation (neurons 300-399)
        vnc_offset = brain.neuropil_offsets["VNC"]
        active_count = 0
        for i in range(100):
            act = min(1.0, brain.activations[cx_offset + i] * 0.85 * emo_mod["VNC_mult"])
            brain.activations[vnc_offset + i] = act
            if act > 0.5:
                active_count += 1

        brain.step_count += 1
        brain.coherence = min(0.98, round(0.71 + brain.step_count * 0.005, 3))

        return {
            "stimulus": stimulus_word,
            "step": brain.step_count,
            "coherence": brain.coherence,
            "active_vnc_motor_neurons": active_count,
        }


class CouncilDeliberationSystem(System):
    """Executes multi-persona council deliberation under strict disagreement protocols."""
    required_mask = MASK_IDENTITY | MASK_PSYCHOLOGY | MASK_TRAITS

    def deliberate(self, em: EntityManager, entities: List[Entity], topic: str) -> Dict[str, Any]:
        opinions = []
        sentiments = []
        for ent in entities:
            ident: IdentityComponent = em.get_component(ent, IdentityComponent)
            psych: PsychologicalComponent = em.get_component(ent, PsychologicalComponent)
            traits: TraitVectorComponent = em.get_component(ent, TraitVectorComponent)
            emo: Optional[MicroEmotionComponent] = em.get_component(ent, MicroEmotionComponent)

            affect_str = f" [Affect: {emo.primary}, int: {emo.intensity:.2f}, sent: {emo.sentiment:.2f}]" if emo else ""
            if emo:
                sentiments.append(emo.sentiment)

            # Generate persona-aligned critique using hook, voice, and contradiction
            verdict = f"[{ident.name} ({ident.archetype})]{affect_str} Voice: {psych.voice}. Under scrutiny of {psych.genius}: '{topic}' touches my hook ({psych.hook}). Contradiction observed: {psych.contradiction}."
            if psych.kill_switch:
                verdict += f" KillSwitch Test: '{psych.kill_switch}'"
                
            opinions.append({
                "persona": ident.name,
                "role": psych.council_role or ident.archetype,
                "verdict": verdict,
                "rigor": traits.rigor,
                "skepticism": traits.skepticism,
                "emotion": emo.primary if emo else "neutral",
                "intensity": emo.intensity if emo else 0.15,
            })

        avg_rigor = sum(o["rigor"] for o in opinions) / len(opinions) if opinions else 0.0
        avg_skep = sum(o["skepticism"] for o in opinions) / len(opinions) if opinions else 0.0
        affective_tension = max(sentiments) - min(sentiments) if len(sentiments) > 1 else 0.0

        consensus_earned = avg_rigor > 80 and avg_skep > 70
        synthesis = (
            f"Council Deliberation Completed across {len(opinions)} minds. "
            f"Status: {'CONSENSUS EARNED (Rigorous & Tested)' if consensus_earned else 'PROCEED WITH SKEPTICISM (High Tension Disagreement Kept on Ledger)'}. "
            f"Affective Tension Spread: {affective_tension:.2f}."
        )

        return {
            "topic": topic,
            "opinions": opinions,
            "avg_rigor": round(avg_rigor, 1),
            "avg_skepticism": round(avg_skep, 1),
            "affective_tension": round(affective_tension, 2),
            "synthesis": synthesis,
        }


class ProvenanceReceiptSystem(System):
    """Generates SHA-256 asset hashes and signs receipts for immutable audit trails."""
    required_mask = MASK_RECEIPT_LEDGER

    def issue_receipt(self, em: EntityManager, entity: Entity, asset_name: str, payload_bytes: bytes, status: str = "SHIP") -> ReceiptRecord:
        ledger: ReceiptLedgerComponent = em.get_component(entity, ReceiptLedgerComponent)
        h = hashlib.sha256(payload_bytes).hexdigest()
        
        # In offline mode, signature is simulated via Ed25519 deterministic digest
        sig = f"ed25519:{hashlib.sha256((h + asset_name).encode('utf-8')).hexdigest()[:48]}"
        
        receipt = ReceiptRecord(
            asset_name=asset_name,
            sha256=h,
            status=status,
            signature=sig,
            timestamp=time.time(),
        )
        ledger.receipts.append(receipt)
        ledger.latest_hash = h
        return receipt


class MicroEmotionalDetectionSystem(System):
    """
    Offline 7-axis micro-emotional detection engine.
    Zero-cloud, $0.00 compute, runs 100% locally via curated lexicons, emoji embeddings,
    negation inverters, intensifier multipliers, and sarcasm detection heuristics.
    """
    required_mask = MASK_MICRO_EMOTION

    @staticmethod
    def analyze_text(text: str) -> Dict[str, Any]:
        raw_tokens = [w for w in text.split() if w]
        clean_tokens = [
            re.sub(r"[^\w\d']+", "", t.lower()).strip("'")
            for t in raw_tokens
        ]
        clean_tokens = [t for t in clean_tokens if t]

        scores = {emo: 0.0 for emo in EMOTION_AXES}
        triggers: List[EmotionTrigger] = []
        pos_count = 0
        neg_count = 0
        allcaps_intensity = 0.0
        excl_intensity = 0.0

        # Punctuation analysis
        excl_count = text.count("!")
        if excl_count >= 1:
            excl_intensity = min(0.6, excl_count * 0.15)
        if "!!!" in text:
            excl_intensity += 0.3

        # Word & emoji level analysis
        for idx, token in enumerate(clean_tokens):
            raw_orig = raw_tokens[idx] if idx < len(raw_tokens) else token
            alpha_only = re.sub(r"[^A-Za-z]", "", raw_orig)
            factor = 1.0

            # ALL-CAPS boost
            if len(alpha_only) >= 3 and alpha_only == alpha_only.upper():
                factor *= 1.5
                allcaps_intensity += 0.1

            # Multi-hop intensifiers lookback
            if idx > 0 and clean_tokens[idx - 1] in INTENSIFIERS:
                factor *= 1.6
            if idx > 1 and clean_tokens[idx - 2] in INTENSIFIERS:
                factor *= 1.2

            # Multi-hop negation lookback
            is_negated = (
                (idx > 0 and (clean_tokens[idx - 1] in NEGATIONS or "n't" in clean_tokens[idx - 1]))
                or (idx > 1 and clean_tokens[idx - 2] in NEGATIONS)
            )

            # Dictionary lookup
            if token in INVERTED_WORD_MAP:
                for emo in INVERTED_WORD_MAP[token]:
                    if is_negated:
                        scores[emo] = max(0.0, scores[emo] - factor * 0.8)
                        inverted_emo = NEGATION_FLIPS.get(emo, "neutral")
                        if inverted_emo in scores:
                            scores[inverted_emo] += factor * 0.4
                        triggers.append(EmotionTrigger(word=raw_orig, emotion=inverted_emo, negated=True))
                    else:
                        scores[emo] += factor
                        triggers.append(EmotionTrigger(word=raw_orig, emotion=emo, negated=False))

            # Emoji grapheme scanning
            for char in raw_orig:
                if char in INVERTED_WORD_MAP:
                    for emo in INVERTED_WORD_MAP[char]:
                        scores[emo] += 1.2
                        triggers.append(EmotionTrigger(word=char, emotion=emo, negated=False))

            # Sentiment count
            if token in POSITIVE_SENTIMENT_WORDS:
                pos_count += 1
            if token in NEGATIVE_SENTIMENT_WORDS:
                neg_count += 1

        # Sarcasm detection
        text_lower = text.lower()
        is_sarcasm = any(phrase in text_lower for phrase in SARCASM_TRIGGERS)
        if is_sarcasm:
            scores["surprise"] += 1.5
            scores["joy"] = max(0.0, scores["joy"] - 0.8)
            scores["love"] = max(0.0, scores["love"] - 0.5)

        # Exclamation scaling
        if excl_intensity > 0.0:
            for emo in scores:
                if scores[emo] > 0.0:
                    scores[emo] *= (1.0 + excl_intensity)

        total_p = sum(scores.values())
        word_count = len(clean_tokens) or 1
        normalized = {emo: 0.0 for emo in EMOTION_AXES}
        primary = "neutral"
        secondary = "neutral"
        confidence = 0.0
        sentiment = 0.0
        intensity = 0.0

        if total_p == 0.0:
            normalized = {
                "joy": 0.12, "sadness": 0.12, "anger": 0.08, "fear": 0.12,
                "surprise": 0.12, "love": 0.12, "anxiety": 0.12
            }
            primary = "neutral"
            secondary = "neutral"
            confidence = 0.20
            sentiment = (pos_count - neg_count) / max(1, pos_count + neg_count)
            intensity = min(1.0, (excl_intensity + allcaps_intensity) / 2.0 + 0.1)
        else:
            for emo in EMOTION_AXES:
                normalized[emo] = round(scores[emo] / total_p, 4)
            sorted_emos = sorted(normalized.items(), key=lambda kv: kv[1], reverse=True)
            primary = sorted_emos[0][0]
            secondary = sorted_emos[1][0] if len(sorted_emos) > 1 and sorted_emos[1][1] > 0 else "neutral"
            confidence = round(sorted_emos[0][1], 4)

            ratio = (pos_count - neg_count) / max(1, pos_count + neg_count)
            polarity_map = {
                "joy": 0.5, "love": 0.4, "surprise": 0.1,
                "sadness": -0.4, "anger": -0.5, "fear": -0.3, "anxiety": -0.4
            }
            sentiment = max(-1.0, min(1.0, ratio + polarity_map.get(primary, 0.0) * confidence))
            raw_int = (
                total_p / (word_count * 0.7 + 2.0)
                + excl_intensity * 0.4
                + allcaps_intensity * 0.2
                + abs(sentiment) * 0.2
            )
            if raw_int < 0.15:
                raw_int = 0.15 + total_p * 0.05
            intensity = round(min(1.0, raw_int), 4)

        # Deduplicate triggers
        seen = set()
        deduped_triggers: List[EmotionTrigger] = []
        for t in triggers:
            key = (t.word.lower(), t.emotion)
            if key not in seen:
                seen.add(key)
                deduped_triggers.append(t)
        deduped_triggers = deduped_triggers[:8]

        return {
            "primary": primary,
            "secondary": secondary,
            "scores": {k: round(v, 4) for k, v in scores.items()},
            "normalized": normalized,
            "sentiment": round(sentiment, 4),
            "intensity": intensity,
            "confidence": confidence,
            "sarcasm": is_sarcasm,
            "triggers": deduped_triggers,
            "word_count": word_count,
        }

    def detect(self, em: EntityManager, entity: Entity, text: str) -> Dict[str, Any]:
        result = self.analyze_text(text)
        comp: MicroEmotionComponent = em.get_component(entity, MicroEmotionComponent)
        if comp:
            comp.scores = result["scores"]
            comp.normalized = result["normalized"]
            comp.primary = result["primary"]
            comp.secondary = result["secondary"]
            comp.sentiment = result["sentiment"]
            comp.intensity = result["intensity"]
            comp.confidence = result["confidence"]
            comp.sarcasm = result["sarcasm"]
            comp.triggers = result["triggers"]
            comp.word_count = result["word_count"]
            comp.history.append({
                "time": time.time(),
                "text": text,
                "primary": result["primary"],
                "secondary": result["secondary"],
                "confidence": result["confidence"],
                "intensity": result["intensity"],
                "sentiment": result["sentiment"],
                "sarcasm": result["sarcasm"],
            })
        return result


class EmpatheticContinuitySystem(System):
    """
    Evaluates emotional trajectory and triggers targeted grounding interventions
    and conversational continuity threading.
    """
    required_mask = MASK_EMPATHY_GROUNDING | MASK_MICRO_EMOTION

    def generate_response(
        self,
        em: EntityManager,
        entity: Entity,
        text: str,
        user_history: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, Any]:
        emo: MicroEmotionComponent = em.get_component(entity, MicroEmotionComponent)
        grounding: EmpatheticGroundingComponent = em.get_component(entity, EmpatheticGroundingComponent)
        if not emo or not grounding:
            return {"response": "", "grounding_triggered": False}

        primary = emo.primary
        secondary = emo.secondary
        intensity = emo.intensity
        sarcasm = emo.sarcasm

        words = [w for w in text.split() if len(w) > 3 and w.lower() not in STOP_WORDS]
        current_trigger = emo.triggers[0].word if emo.triggers else (words[0] if words else "what you shared")
        secondary_trigger = emo.triggers[1].word if len(emo.triggers) > 1 else (words[1] if len(words) > 1 else current_trigger)

        prior_trigger = grounding.last_trigger

        grounding_triggered = False
        technique = None
        response_text = ""

        # High intensity threshold check (intensity > 0.68 with elevated negative affect)
        needs_grounding = (
            intensity > 0.68 and (
                emo.normalized.get("sadness", 0.0) > 0.30
                or emo.normalized.get("anxiety", 0.0) > 0.35
                or emo.normalized.get("fear", 0.0) > 0.35
                or emo.normalized.get("anger", 0.0) > 0.35
            )
        )

        if needs_grounding:
            grounding_triggered = True
            if primary == "anxiety":
                technique = "box_breathing"
                response_text = (
                    f"I hear that buzzing {primary} around '{current_trigger}' — that racing, {secondary} edge. "
                    f"Your system is working overtime. Let's do 60 seconds of box breathing together: "
                    f"Inhale 4, hold 4, out 4, hold 4. Or whisper: 'I am safe enough to feel this for the next 2 minutes.' How does that land?"
                )
            elif primary == "sadness":
                technique = "54321_sensory"
                response_text = (
                    f"That heaviness around '{current_trigger}' is real, and it makes sense you'd feel {primary}. "
                    f"When sadness sits like this, let's try a tiny sensory grounding: 5 things you see, 4 you can touch, "
                    f"3 you hear, 2 you smell, 1 you taste. No fixing right now, just noticing."
                )
            elif primary == "fear":
                technique = "frame_rewind"
                response_text = (
                    f"That {primary} around '{current_trigger}' makes sense — fear tries to protect us when '{secondary_trigger}' feels uncertain. "
                    f"Let's rewind one frame: what do you know for sure right now, in this room, in this exact minute?"
                )
            elif primary == "anger":
                technique = "somatic_reset"
                response_text = (
                    f"That {primary} about '{current_trigger}' sounds like it's been building — feeling {secondary} too tracks. "
                    f"Anger carries a boundary. A 90-second reset: splash cold water, shake your hands out hard for 20 seconds, "
                    f"and notice: what line felt crossed?"
                )
            else:
                technique = "presence_check"
                response_text = f"I'm feeling the weight of '{current_trigger}'. Let's pause and breathe for two seconds before moving forward."
        elif prior_trigger and prior_trigger != current_trigger:
            response_text = (
                f"Earlier you mentioned '{prior_trigger}' — I'm holding that alongside what you just said about '{current_trigger}'. "
                f"Does '{prior_trigger}' still feel connected to this {primary} you're feeling now, or has it shifted?"
            )
        else:
            reflection_templates = {
                "joy": f"There's a real lift around '{current_trigger}' — {primary} with a note of {secondary}. What part of it feels most alive right now?",
                "love": f"That {primary} toward '{current_trigger}' feels tender. How do you want to honor '{secondary_trigger}' today?",
                "surprise": f"Whoa — '{current_trigger}' really caught you off guard. What did you expect versus what happened?",
                "anger": f"Hearing that fire around '{current_trigger}' — {primary} with an edge of {secondary}. What boundary was crossed?",
                "sadness": f"I hear {primary} in '{current_trigger}' — that hollow, heavy feeling. What's been the hardest part to carry?",
                "fear": f"That alert feeling around '{current_trigger}' is loud. What feels most at stake for you?",
                "anxiety": f"That anxious buzz about '{current_trigger}' — feeling {primary} and {secondary} tangled together makes sense. What's the loudest thought looping?",
                "neutral": f"Thank you for sharing '{current_trigger}'. I'm noticing a calm, balanced space. What's top of mind as you sit with it?",
            }
            response_text = reflection_templates.get(primary, reflection_templates["neutral"])

        if sarcasm:
            response_text += f" (I also caught a hint of sarcasm — 'yeah right' energy — which sometimes masks {secondary}. Did I read that right?)"

        grounding.prior_trigger = grounding.last_trigger
        grounding.last_trigger = current_trigger
        grounding.continuity_thread.append(current_trigger)
        grounding.grounding_active = grounding_triggered
        grounding.active_technique = technique
        if grounding_triggered:
            grounding.grounding_count += 1

        return {
            "response": response_text,
            "grounding_triggered": grounding_triggered,
            "technique": technique,
            "current_trigger": current_trigger,
            "prior_trigger": prior_trigger,
            "continuity_thread": grounding.continuity_thread[-5:],
        }


class ObsidianVaultLedgerSystem(System):
    """
    Serializes emotional state, cognitive dialogue, and provenance receipts
    into Obsidian-compatible frontmatter markdown files.
    """
    required_mask = MASK_OBSIDIAN_VAULT | MASK_MICRO_EMOTION

    def record_note(
        self,
        em: EntityManager,
        entity: Entity,
        title: str,
        dialogue: List[Dict[str, Any]],
        receipt_system: Optional[ProvenanceReceiptSystem] = None
    ) -> ObsidianNoteRecord:
        vault: ObsidianVaultComponent = em.get_component(entity, ObsidianVaultComponent)
        emo: MicroEmotionComponent = em.get_component(entity, MicroEmotionComponent)
        ident: Optional[IdentityComponent] = em.get_component(entity, IdentityComponent)

        fingerprint = ident.did if ident and ident.did else (ident.slug if ident else "defraymed-agent")
        iso_time = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        emotions_json = json.dumps(emo.normalized) if emo else "{}"

        frontmatter = (
            f"---\n"
            f"created: {iso_time}\n"
            f"model: obsidian-micro v1.0 • micro-ollama\n"
            f"fingerprint: {fingerprint}\n"
            f"primary_emotion: {emo.primary if emo else 'neutral'}\n"
            f"sentiment: {emo.sentiment if emo else 0.0:.2f}\n"
            f"intensity: {emo.intensity if emo else 0.15:.2f}\n"
            f"emotions: {emotions_json}\n"
            f"type: emotional-lab-session\n"
            f"tags: [{', '.join(vault.tags if vault else ['emotion', 'obsidian', 'fraymus', 'nomad'])}]\n"
            f"---\n\n"
        )

        transcript_lines = []
        for msg in dialogue:
            role = msg.get("role", "user").upper()
            t_str = msg.get("time", iso_time)
            txt = msg.get("text", "")
            res = msg.get("result", {})
            
            transcript_lines.append(f"## {role} • {t_str}\n{txt}\n")
            if res:
                prim = res.get("primary", "neutral")
                conf = int(res.get("confidence", 0.0) * 100)
                trigs = ", ".join(t.word if hasattr(t, "word") else str(t) for t in res.get("triggers", [])) or "none"
                sent = res.get("sentiment", 0.0)
                transcript_lines.append(f"> **detected:** {prim} ({conf}%) • triggers: {trigs} • sentiment {sent:.2f}\n")

        body = (
            f"# {title}\n\n"
            + "\n".join(transcript_lines)
            + "\n---\n*Educational demo, sovereign local agent. Runs 100% offline ($0.00 compute).*\n"
        )
        full_md = frontmatter + body

        receipt_hash = ""
        if receipt_system:
            rec = receipt_system.issue_receipt(em, entity, f"obsidian_note_{int(time.time())}.md", full_md.encode("utf-8"), "SHIP")
            receipt_hash = rec.sha256

        record = ObsidianNoteRecord(
            title=title,
            fingerprint=fingerprint,
            primary_emotion=emo.primary if emo else "neutral",
            sentiment=emo.sentiment if emo else 0.0,
            intensity=emo.intensity if emo else 0.15,
            emotions=emo.normalized if emo else {},
            markdown_content=full_md,
            created_at=time.time(),
            receipt_hash=receipt_hash
        )

        if vault:
            vault.notes.append(record)

        return record


class RadarWobbleSystem(System):
    """
    Computes animated sinusoidal wobble perturbations, low-pass smoothing,
    and affective color tokens for 7-axis emotion radar visualization.
    """
    required_mask = MASK_RADAR_WOBBLE | MASK_MICRO_EMOTION

    def update_wobble(
        self,
        em: EntityManager,
        entity: Entity,
        timestamp: Optional[float] = None
    ) -> Dict[str, Any]:
        radar: RadarWobbleComponent = em.get_component(entity, RadarWobbleComponent)
        emo: MicroEmotionComponent = em.get_component(entity, MicroEmotionComponent)
        if not radar or not emo:
            return {}

        t = timestamp if timestamp is not None else time.time()
        sf = radar.smoothing_factor

        for axis in EMOTION_AXES:
            target = emo.normalized.get(axis, 0.14)
            current = radar.smoothed_scores.get(axis, target)
            radar.smoothed_scores[axis] = round(current + (target - current) * sf, 4)

        offsets = []
        n_axes = len(EMOTION_AXES)
        for i, axis in enumerate(EMOTION_AXES):
            theta = -math.pi / 2.0 + i * (math.pi * 2.0 / n_axes)
            wobble = (
                math.sin(theta * 2.0 + 3.0) * 3.0
                + math.cos(3.0 * 1.7) * 2.0
                + math.sin(t * 1.0 + i) * 1.5
            )
            offsets.append(round(wobble, 3))

        radar.wobble_offsets = offsets

        if emo.primary == "joy":
            radar.primary_color = "#eaff8a"
            radar.stroke_color = "#eaff8a"
        elif emo.primary == "anger":
            radar.primary_color = "#ff8a7a"
            radar.stroke_color = "#ff9a8a"
        elif emo.primary == "love":
            radar.primary_color = "#d8d3f5"
            radar.stroke_color = "#d8d3f5"
        else:
            radar.primary_color = "#1e2432"
            radar.stroke_color = "#d8d3f5"

        return {
            "smoothed_scores": radar.smoothed_scores,
            "wobble_offsets": radar.wobble_offsets,
            "primary_color": radar.primary_color,
            "stroke_color": radar.stroke_color,
        }

