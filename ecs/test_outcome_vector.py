"""
Unit Tests for OutcomeVector Invariant Engine & Gate
Verifies threshold enforcement, JCS canonical hashing, and measured execution.
"""

import time
import unittest
from ecs.outcome_vector import (
    OutcomeVector,
    OutcomeVectorGate,
    measure_execution,
)


class TestOutcomeVector(unittest.TestCase):

    def test_valid_vector_passes_gate(self):
        vec = OutcomeVector(
            task_id="task_audit_01",
            offline_quotient=1.0,
            test_pass_rate=1.0,
            latency_ms=42.5,
            signature_verified=True,
            security_violations=0,
            metrics={"components_evaluated": 100},
        )
        passed, violations, receipt = OutcomeVectorGate.evaluate(vec)
        self.assertTrue(passed)
        self.assertEqual(len(violations), 0)
        self.assertEqual(receipt["status"], "GATE_PASSED")
        self.assertEqual(len(receipt["vector_sha256"]), 64)

    def test_gate_rejects_low_offline_quotient(self):
        vec = OutcomeVector(
            task_id="task_cloud_leak",
            offline_quotient=0.88,  # Below 0.95
            test_pass_rate=1.0,
            latency_ms=30.0,
            signature_verified=True,
            security_violations=0,
        )
        passed, violations, receipt = OutcomeVectorGate.evaluate(vec)
        self.assertFalse(passed)
        self.assertEqual(receipt["status"], "GATE_REJECTED")
        self.assertTrue(any("Offline quotient" in v for v in violations))

    def test_gate_rejects_failing_tests(self):
        vec = OutcomeVector(
            task_id="task_regression",
            offline_quotient=1.0,
            test_pass_rate=0.92,  # Below 1.0
            latency_ms=15.0,
            signature_verified=True,
            security_violations=0,
        )
        passed, violations, receipt = OutcomeVectorGate.evaluate(vec)
        self.assertFalse(passed)
        self.assertTrue(any("Test pass rate" in v for v in violations))

    def test_gate_rejects_latency_exceeded(self):
        vec = OutcomeVector(
            task_id="task_slow",
            offline_quotient=1.0,
            test_pass_rate=1.0,
            latency_ms=195.4,  # Exceeds 160ms
            signature_verified=True,
            security_violations=0,
        )
        passed, violations, receipt = OutcomeVectorGate.evaluate(vec)
        self.assertFalse(passed)
        self.assertTrue(any("Latency" in v for v in violations))

    def test_gate_rejects_unverified_signature(self):
        vec = OutcomeVector(
            task_id="task_unsigned",
            offline_quotient=1.0,
            test_pass_rate=1.0,
            latency_ms=25.0,
            signature_verified=False,  # Unverified
            security_violations=0,
        )
        passed, violations, receipt = OutcomeVectorGate.evaluate(vec)
        self.assertFalse(passed)
        self.assertTrue(any("signature" in v for v in violations))

    def test_gate_rejects_security_violations(self):
        vec = OutcomeVector(
            task_id="task_breach",
            offline_quotient=1.0,
            test_pass_rate=1.0,
            latency_ms=25.0,
            signature_verified=True,
            security_violations=1,  # Breach
        )
        passed, violations, receipt = OutcomeVectorGate.evaluate(vec)
        self.assertFalse(passed)
        self.assertTrue(any("security/sandbox" in v for v in violations))

    def test_rfc8785_canonical_json_and_sha256(self):
        vec1 = OutcomeVector(
            task_id="task_determinism",
            offline_quotient=1.0,
            test_pass_rate=1.0,
            latency_ms=10.0,
            signature_verified=True,
            security_violations=0,
            timestamp="2026-12-11T20:00:00Z",
        )
        vec2 = OutcomeVector(
            task_id="task_determinism",
            offline_quotient=1.0,
            test_pass_rate=1.0,
            latency_ms=10.0,
            signature_verified=True,
            security_violations=0,
            timestamp="2026-12-11T20:00:00Z",
        )
        self.assertEqual(vec1.canonical_json(), vec2.canonical_json())
        self.assertEqual(vec1.sha256(), vec2.sha256())

    def test_measure_execution_helper(self):
        def quick_add(a, b):
            time.sleep(0.005)
            return a + b

        res, vector = measure_execution("task_add", quick_add, 21, 21)
        self.assertEqual(res, 42)
        self.assertGreater(vector.latency_ms, 2.0)
        passed, violations, _ = OutcomeVectorGate.evaluate(vector)
        self.assertTrue(passed)


if __name__ == "__main__":
    unittest.main()
