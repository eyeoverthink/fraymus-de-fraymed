"""
Unit tests for FRAYMUS Component Registry Engine (rea.component_registry)
Validates all 7 Stages: Discovery, Manifest Validation, Registration,
Dependency Resolution, Composition Validation, Evolution/Rollback, and Audit Trail.
"""

import json
import os
import shutil
import tempfile
import unittest

from ecs.component_registry_engine import (
    FraymusComponentRegistryEngine,
    ValidationReport,
    CompositionReport,
)


class TestComponentRegistryEngine(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp(prefix="test_rea_reg_")
        self.engine = FraymusComponentRegistryEngine(root_dir=self.test_dir)

    def tearDown(self):
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def _sample_manifest(self, cid="test.component_a", ver="1.0.0") -> dict:
        return {
            "schema_version": "1.0.0",
            "entity_type": "component",
            "component_id": cid,
            "name": "TestComponentA",
            "version": ver,
            "creator": "Vaughn D. Scott",
            "owner": "EyeOverThink Productions LLC",
            "architecture": "Entity Component System",
            "created_at": "2026-12-10T12:00:00Z",
            "status": "IMPLEMENTED",
            "entrypoint": "test_a.py",
            "interfaces": {
                "input": {"type": "object", "properties": {"query": {"type": "string"}}},
                "output": {"type": "object", "properties": {"result": {"type": "string"}}},
            },
            "dependencies": [],
            "permissions": ["fs:read"],
            "composition": {
                "compatible_components": ["test.component_b"],
                "parent_components": [],
            },
            "verification": {
                "certified": True,
                "tests_passed": 5,
                "tests_failed": 0,
                "evidence": {"receipt_id": "fx_rcpt_001", "spec": "SVA-ER/1"},
            },
            "evolution": {
                "generation": 1,
                "previous_version": None,
                "improvements": ["Initial release"],
            },
            "repository": "eyeoverthink/de-fraymed",
        }

    def test_discover_existing_empty(self):
        disc = self.engine.discover_existing()
        self.assertEqual(disc["registry_total"], 0)
        self.assertEqual(len(disc["registry_components"]), 0)

    def test_validate_manifest_success(self):
        manifest = self._sample_manifest()
        report = self.engine.validate_manifest(manifest)
        self.assertTrue(report.valid)
        self.assertEqual(len(report.errors), 0)
        self.assertTrue(len(report.manifest_hash) > 0)

    def test_validate_manifest_rejections(self):
        # 1. Missing required field
        m1 = self._sample_manifest()
        del m1["creator"]
        rep1 = self.engine.validate_manifest(m1)
        self.assertFalse(rep1.valid)
        self.assertTrue(any("creator" in e for e in rep1.errors))

        # 2. Invalid semver
        m2 = self._sample_manifest()
        m2["version"] = "v1-invalid"
        rep2 = self.engine.validate_manifest(m2)
        self.assertFalse(rep2.valid)
        self.assertTrue(any("semver" in e for e in rep2.errors))

        # 3. Invariant: Certified=true with tests_passed=0
        m3 = self._sample_manifest()
        m3["verification"]["tests_passed"] = 0
        rep3 = self.engine.validate_manifest(m3)
        self.assertFalse(rep3.valid)
        self.assertTrue(any("certified=true but tests_passed=0" in e for e in rep3.errors))

        # 4. Invariant: Claimed tests with no evidence
        m4 = self._sample_manifest()
        m4["verification"]["evidence"] = None
        rep4 = self.engine.validate_manifest(m4)
        self.assertFalse(rep4.valid)
        self.assertTrue(any("tests_passed > 0 but verification.evidence is empty" in e for e in rep4.errors))

    def test_register_component(self):
        manifest = self._sample_manifest()
        res = self.engine.register_component(
            manifest=manifest,
            source_code="# Component A source code",
            test_code="# Component A test code",
            evidence_data={"verified": True, "sha256": "abc123"},
        )
        self.assertTrue(res["success"])
        self.assertEqual(res["status"], "REGISTERED")

        # Verify discovery reflects registration
        disc = self.engine.discover_existing()
        self.assertEqual(disc["registry_total"], 1)
        self.assertIn("test.component_a", disc["registry_components"])

    def test_resolve_dependencies_and_cycles(self):
        # Register comp A depending on comp B
        mA = self._sample_manifest("comp.a")
        mA["dependencies"] = [{"component_id": "comp.b", "version": "1.0.0"}]
        self.engine.register_component(mA)

        # Before comp B is registered, resolving comp A must report BLOCKED
        resA_before = self.engine.resolve_dependencies("comp.a")
        self.assertFalse(resA_before["resolved"])
        self.assertEqual(resA_before["status"], "BLOCKED")
        self.assertIn("comp.b", resA_before["missing_dependencies"])

        # Now register comp B
        mB = self._sample_manifest("comp.b")
        self.engine.register_component(mB)

        resA_after = self.engine.resolve_dependencies("comp.a")
        self.assertTrue(resA_after["resolved"])
        self.assertEqual(resA_after["status"], "RESOLVED")
        self.assertEqual(resA_after["execution_order"], ["comp.b", "comp.a"])

    def test_validate_composition(self):
        mA = self._sample_manifest("comp.alpha")
        mA["interfaces"]["output"] = {"type": "object", "properties": {"data_stream": {"type": "string"}}}
        self.engine.register_component(mA)

        mB = self._sample_manifest("comp.beta")
        mB["interfaces"]["input"] = {"type": "object", "required": ["data_stream"]}
        mB["permissions"] = ["fs:read", "net:connect"]
        self.engine.register_component(mB)

        # Match with authorized permissions
        rep = self.engine.validate_composition("comp.alpha", "comp.beta", authorized_permissions=["fs:read", "net:connect"])
        self.assertTrue(rep.valid)
        self.assertTrue(rep.interface_match)
        self.assertTrue(rep.permissions_contained)

        # Mismatch when authorized permissions don't allow net:connect
        rep_unauth = self.engine.validate_composition("comp.alpha", "comp.beta", authorized_permissions=["fs:read"])
        self.assertFalse(rep_unauth.valid)
        self.assertFalse(rep_unauth.permissions_contained)

    def test_evolution_and_rollback(self):
        manifest = self._sample_manifest("comp.evolver", "1.0.0")
        self.engine.register_component(manifest)

        # Evolve to 1.1.0
        evolve_res = self.engine.evolve_component(
            component_id="comp.evolver",
            new_version="1.1.0",
            improvements=["10x faster execution", "BigInt mask safety"],
            updated_manifest=manifest,
        )
        self.assertTrue(evolve_res["success"])

        reg = self.engine.read_registry()
        self.assertEqual(reg["active_releases"]["comp.evolver"], "1.1.0")

        # Rollback to 1.0.0
        rb_res = self.engine.rollback_component("comp.evolver", "1.0.0")
        self.assertTrue(rb_res["success"])
        self.assertEqual(rb_res["active_version"], "1.0.0")

        reg_after = self.engine.read_registry()
        self.assertEqual(reg_after["active_releases"]["comp.evolver"], "1.0.0")

    def test_audit_trail_preservation(self):
        manifest = self._sample_manifest("comp.audit_check")
        self.engine.register_component(manifest)

        audit_trail = self.engine.get_audit_trail("comp.audit_check")
        self.assertTrue(len(audit_trail) >= 1)
        self.assertEqual(audit_trail[0]["event_type"], "REGISTER_COMPONENT")
        self.assertEqual(audit_trail[0]["component_id"], "comp.audit_check")
        self.assertTrue("event_hash" in audit_trail[0])


if __name__ == "__main__":
    unittest.main()
