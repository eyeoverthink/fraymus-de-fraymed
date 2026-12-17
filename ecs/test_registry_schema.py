"""
Unit test suite for ecs/registry.schema.json in de-fraymed.
Validates the 3-layer JSON Schema definition against Draft 2020-12,
tests positive controls (registry and v2 example),
and tests negative controls (malformed signatures, keys, and missing properties).
"""

import json
import unittest
from pathlib import Path

try:
    import jsonschema
    from jsonschema import Draft202012Validator
    JSONSCHEMA_AVAILABLE = True
except ImportError:
    JSONSCHEMA_AVAILABLE = False


class TestRegistrySchema(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo_root = Path(__file__).resolve().parent.parent
        cls.schema_path = cls.repo_root / "ecs" / "registry.schema.json"
        cls.example_path = cls.repo_root / "ecs" / "registry.v2.example.json"

        with open(cls.schema_path, "r", encoding="utf-8") as f:
            cls.schema = json.load(f)

    def test_jsonschema_dependency(self):
        self.assertTrue(JSONSCHEMA_AVAILABLE, "jsonschema module must be installed")

    def test_schema_valid_draft202012(self):
        """Positive Control: Verify schema itself is valid Draft 2020-12."""
        Draft202012Validator.check_schema(self.schema)

    def test_v2_example_validates(self):
        """Positive Control: Full 3-layer v2 example passes schema validation."""
        validator = Draft202012Validator(self.schema)
        with open(self.example_path, "r", encoding="utf-8") as f:
            example_data = json.load(f)
        errors = list(validator.iter_errors(example_data))
        self.assertEqual(errors, [], f"v2 example failed validation: {errors}")

    def test_negative_controls(self):
        """Negative Controls: Invalid inputs must be deterministically rejected."""
        validator = Draft202012Validator(self.schema)
        with open(self.example_path, "r", encoding="utf-8") as f:
            base_data = json.load(f)

        # 1. Invalid public key length (63 hex chars instead of 64)
        bad_pubkey = json.loads(json.dumps(base_data))
        bad_pubkey["verification"]["public_key"] = "a" * 63
        self.assertTrue(any(validator.iter_errors(bad_pubkey)))

        # 2. Invalid signature length (127 hex chars instead of 128)
        bad_sig = json.loads(json.dumps(base_data))
        bad_sig["verification"]["signature"] = "f" * 127
        self.assertTrue(any(validator.iter_errors(bad_sig)))

        # 3. Missing data_structure in ECS component
        bad_comp = json.loads(json.dumps(base_data))
        del bad_comp["components"]["IdentityComponent"]["data_structure"]
        self.assertTrue(any(validator.iter_errors(bad_comp)))

        # 4. Missing input_schema in MCP tool
        bad_tool = json.loads(json.dumps(base_data))
        del bad_tool["tools"]["defraymed_discovery_brief"]["input_schema"]
        self.assertTrue(any(validator.iter_errors(bad_tool)))

        # 5. Invalid tier
        bad_tier = json.loads(json.dumps(base_data))
        bad_tier["components"]["IdentityComponent"]["tier"] = "INVALID_TIER"
        self.assertTrue(any(validator.iter_errors(bad_tier)))


if __name__ == "__main__":
    unittest.main()
