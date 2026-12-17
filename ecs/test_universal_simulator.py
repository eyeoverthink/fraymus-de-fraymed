"""
Unit tests for FRAYMUS Universal Component Simulator & Digital Company Combinator
Tests the 100-component catalog, 5 Digital Companies, Entity Assembly,
PII & Unicode Stego Shields, SVA-ER/1 Receipts, OPEG/1 S4 Commits, and Trait Reduction.
"""

import unittest

from ecs.universal_simulator import (
    COMPONENT_CATALOG,
    COMPONENT_BY_ID,
    DIGITAL_COMPANIES,
    FraymusComponentSimulator,
)


class TestUniversalSimulator(unittest.TestCase):
    def setUp(self):
        self.sim = FraymusComponentSimulator()

    def test_catalog_100_components(self):
        self.assertEqual(len(COMPONENT_CATALOG), 100)
        # Verify IDs are C001 through C100
        for i in range(1, 101):
            cid = f"C{i:03d}"
            self.assertIn(cid, COMPONENT_BY_ID)
            comp = COMPONENT_BY_ID[cid]
            self.assertTrue(len(comp["traits"]) > 0)
            self.assertTrue(comp["cost"] > 0)
            self.assertTrue(comp["latencyMs"] > 0)

    def test_digital_companies_5(self):
        self.assertEqual(len(DIGITAL_COMPANIES), 5)
        for comp in DIGITAL_COMPANIES:
            self.assertTrue("companyId" in comp)
            self.assertTrue("name" in comp)
            self.assertTrue(len(comp["components"]) >= 9)
            self.assertTrue(len(comp["departments"]) == 3)

    def test_entity_assembly(self):
        entity = self.sim.assemble_entity("TestAssembledEntity", ["C001", "C004", "C011", "C021"])
        self.assertEqual(entity["componentCount"], 4)
        self.assertIn("truth", entity["traits"])
        self.assertIn("safety", entity["traits"])
        self.assertIn("privacy", entity["traits"])
        self.assertIn("efficiency", entity["traits"])
        self.assertTrue(entity["totalLatencyMs"] > 0)
        self.assertTrue(len(entity["hash"]) == 64)

    def test_simulation_safety_shield_pii_and_stego(self):
        # Entity with C011 (PiiRedactionMask has 'safety')
        entity = self.sim.assemble_entity("ShieldedEntity", ["C011"])
        dirty_payload = {
            "text": "User SSN is 000-12-3456 and secret card 1234567812345678. Stego: Hello\u200BWorld!"
        }
        res = self.sim.run_simulation(entity, dirty_payload)
        self.assertEqual(res["status"], "SUCCESS")
        self.assertTrue(res["piiCleaned"])
        self.assertTrue(res["stegoCleaned"])

    def test_simulation_truth_receipt_and_opeg(self):
        # Entity with C001 (Ed25519Identity has 'truth')
        entity = self.sim.assemble_entity("TruthEntity", ["C001"])
        res = self.sim.run_simulation(entity, {"text": "Verified statement"})
        self.assertEqual(res["status"], "SUCCESS")
        self.assertIsNotNone(res["receipt"])
        self.assertEqual(res["receipt"]["spec"], "SVA-ER/1")
        self.assertEqual(res["opegCommit"]["state"], "S4_COMMIT")
        self.assertTrue(res["opegCommit"]["groundedInTools"])

    def test_trait_reducer_minimal_set(self):
        # Reduce traits: mobile, safety, privacy, truth
        reduced = self.sim.reduce_to_minimal_set(["mobile", "safety", "privacy", "truth"])
        self.assertTrue(reduced["isFullySatisfied"])
        self.assertEqual(len(reduced["unmetTraits"]), 0)
        # Should reduce 100 components down to 3 or 4 components
        self.assertTrue(reduced["chosenCount"] <= 4)

    def test_simulate_all_companies(self):
        reports = self.sim.simulate_all_companies()
        self.assertEqual(len(reports), 5)
        for rep in reports:
            self.assertEqual(rep["simResult"]["status"], "SUCCESS")

    def test_combinator_tournament(self):
        tourney_results = self.sim.run_combinator_tournament()
        self.assertEqual(len(tourney_results), 4)
        for tr in tourney_results:
            self.assertTrue(tr["reduced"]["isFullySatisfied"])
            self.assertEqual(tr["simulation"]["status"], "SUCCESS")


if __name__ == "__main__":
    unittest.main()
