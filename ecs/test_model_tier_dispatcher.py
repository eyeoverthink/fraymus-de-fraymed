"""
Unit tests for FRAYMUS Layer 5: Dynamic Model Tier Dispatcher
Tests Reflex (3B/8B) vs. Deliberate (120B/Grok) classification, IPC envelopes,
RFC 8785 JCS receipts, fallback chaining, and OutcomeVector compliance.
"""

import unittest
import json
import time
from ecs.model_tier_dispatcher import (
    ModelTierDispatcher,
    ModelTier,
    ModelDispatchEnvelope,
    ModelDispatchResult,
    ModelTierConfig,
    DispatchPriority,
)


class TestModelTierDispatcher(unittest.TestCase):

    def setUp(self):
        self.dispatcher = ModelTierDispatcher()

    def test_classify_reflex_by_short_prompt(self):
        prompt = "ping status"
        tier, intent, reason = self.dispatcher.classify_intent_and_tier(prompt)
        self.assertEqual(tier, ModelTier.REFLEX)
        self.assertIn("Reflex", reason)

    def test_classify_reflex_by_explicit_intent(self):
        prompt = "Validate JSON syntax of this configuration block"
        tier, intent, reason = self.dispatcher.classify_intent_and_tier(prompt, intent="json_validate")
        self.assertEqual(tier, ModelTier.REFLEX)
        self.assertEqual(intent, "json_validate")

    def test_classify_reflex_by_deadline_constraint(self):
        prompt = "Please draft a comprehensive proposal for our client"
        # Even with complex phrasing, deadline <= 200ms mandates Reflex tier
        tier, intent, reason = self.dispatcher.classify_intent_and_tier(prompt, deadline_ms=150.0)
        self.assertEqual(tier, ModelTier.REFLEX)
        self.assertIn("Deadline constraint", reason)

    def test_classify_deliberate_by_keywords(self):
        prompt = "Synthesize an architecture plan for multi-agent council deliberation and consensus."
        tier, intent, reason = self.dispatcher.classify_intent_and_tier(prompt)
        self.assertEqual(tier, ModelTier.DELIBERATE)
        self.assertIn("deliberate keywords", reason)

    def test_classify_deliberate_by_explicit_intent(self):
        prompt = "Build a dental clinic receptionist bot"
        tier, intent, reason = self.dispatcher.classify_intent_and_tier(prompt, intent="business_synthesis")
        self.assertEqual(tier, ModelTier.DELIBERATE)
        self.assertEqual(intent, "business_synthesis")

    def test_classify_deliberate_by_high_priority_long_prompt(self):
        prompt = "A " * 250  # ~250 tokens
        tier, intent, reason = self.dispatcher.classify_intent_and_tier(prompt, priority="HIGH")
        self.assertEqual(tier, ModelTier.DELIBERATE)

    def test_force_tier_override(self):
        prompt = "ping"
        tier, intent, reason = self.dispatcher.classify_intent_and_tier(prompt, force_tier="deliberate")
        self.assertEqual(tier, ModelTier.DELIBERATE)
        self.assertIn("Explicit tier override", reason)

        prompt_long = "council debate dream rsi architecture"
        tier2, intent2, reason2 = self.dispatcher.classify_intent_and_tier(prompt_long, force_tier="reflex")
        self.assertEqual(tier2, ModelTier.REFLEX)

    def test_typed_ipc_envelope_and_jcs_receipt(self):
        prompt = "Index the tool drawer and report active MCP capabilities"
        env = self.dispatcher.create_envelope(prompt, intent="drawer_index", priority="NORMAL")

        self.assertEqual(env.tier, ModelTier.REFLEX.value)
        self.assertEqual(env.selected_model, self.dispatcher.config.default_reflex_model)
        self.assertTrue(len(env.correlation_id) > 20)
        self.assertTrue(len(env.receipt_hash) == 64)

        # Determinism check: recomputing receipt yields identical SHA-256 hash
        recomputed = env.compute_jcs_receipt()
        self.assertEqual(env.receipt_hash, recomputed)

    def test_dispatch_reflex_with_mock(self):
        prompt = "status check"
        res = self.dispatcher.dispatch_reflex(
            prompt=prompt,
            mock_response="PONG: healthy, 0 errors, uptime 420s",
        )
        self.assertEqual(res.tier, ModelTier.REFLEX.value)
        self.assertEqual(res.status, "SUCCESS")
        self.assertEqual(res.content, "PONG: healthy, 0 errors, uptime 420s")
        self.assertEqual(res.offline_quotient, 1.0)
        self.assertTrue(res.outcome_vector_valid)
        self.assertEqual(len(res.receipt_hash), 64)

    def test_dispatch_deliberate_with_mock(self):
        prompt = "Run council debate between KAI and VEX on BigInt bitmasks"
        res = self.dispatcher.dispatch_deliberate(
            prompt=prompt,
            mock_response="COUNCIL VERDICT: BigInt bitsets verified with zero collisions up to 256 bits.",
        )
        self.assertEqual(res.tier, ModelTier.DELIBERATE.value)
        self.assertEqual(res.status, "SUCCESS")
        self.assertIn("BigInt bitsets verified", res.content)
        self.assertTrue(res.outcome_vector_valid)

    def test_deterministic_offline_fallback(self):
        # When Ollama is offline or port is unreachable, dispatcher falls back to deterministic synthesis
        prompt = "Format this receipt"
        res = self.dispatcher.dispatch(prompt, intent="format")

        self.assertEqual(res.status, "DETERMINISTIC_OFFLINE_SYNTHESIS")
        self.assertIn("[FRAYNIX-DISPATCH", res.content)
        self.assertIn("Anti-invention seal intact", res.content)
        self.assertTrue(res.outcome_vector_valid)
        self.assertGreaterEqual(res.offline_quotient, 0.95)

    def test_outcome_vector_evaluation(self):
        prompt = "quick heartbeat"
        res = self.dispatcher.dispatch(prompt, intent="heartbeat")
        self.assertTrue(res.outcome_vector_valid)
        self.assertLessEqual(res.latency_ms, 160.0)

    def test_custom_config_and_priorities(self):
        cfg = ModelTierConfig(
            default_reflex_model="custom-reflex:3b",
            default_deliberate_model="custom-deliberate:120b",
            offline_mode=True,
        )
        disp = ModelTierDispatcher(config=cfg)
        env = disp.create_envelope("test heartbeat", intent="heartbeat", priority=DispatchPriority.CRITICAL.value)
        self.assertEqual(env.selected_model, "custom-reflex:3b")
        self.assertEqual(env.priority, "CRITICAL")

        res = disp.dispatch("test heartbeat", intent="heartbeat")
        self.assertEqual(res.status, "DETERMINISTIC_OFFLINE_SYNTHESIS")
        self.assertEqual(res.model_used, "custom-reflex:3b")

    def test_envelope_serialization_to_dict(self):
        env = self.dispatcher.create_envelope("verify schema", intent="syntax_check")
        d = env.to_dict()
        self.assertIn("correlation_id", d)
        self.assertIn("receipt_hash", d)
        self.assertIn("fallback_chain", d)
        self.assertEqual(d["tier"], ModelTier.REFLEX.value)


if __name__ == "__main__":
    unittest.main()
