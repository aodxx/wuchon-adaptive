"""Contract tests for the Wuchon Adaptive per-run manifest."""
import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "run-manifest.schema.json"
EXAMPLE_PATH = ROOT / "examples" / "run-manifest.example.json"


class RunManifestSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        cls.example = json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema, format_checker=FormatChecker())

    def test_synthetic_example_is_valid(self):
        self.assertEqual(self.example["record_kind"], "SYNTHETIC_EXAMPLE")
        self.assertEqual(list(self.validator.iter_errors(self.example)), [])

    def test_rejects_secret_field_in_source(self):
        candidate = copy.deepcopy(self.example)
        candidate["source"]["token"] = "must-never-be-recorded"
        self.assertTrue(list(self.validator.iter_errors(candidate)))

    def test_rejects_negative_source_timestamp(self):
        candidate = copy.deepcopy(self.example)
        candidate["analysis"]["events"][0]["start_ms"] = -1
        self.assertTrue(list(self.validator.iter_errors(candidate)))

    def test_rejects_missing_learning_review_question(self):
        candidate = copy.deepcopy(self.example)
        del candidate["post_production_review"]["reviewed_questions"]["missed_events"]
        self.assertTrue(list(self.validator.iter_errors(candidate)))

    def test_rejects_invalid_timestamp_format(self):
        candidate = copy.deepcopy(self.example)
        candidate["created_at"] = "not-a-date"
        self.assertTrue(list(self.validator.iter_errors(candidate)))

    def test_example_has_no_secret_fields_or_secret_urls(self):
        forbidden_names = {"credential", "credentials", "password", "passwd", "secret", "token", "api_key", "access_token"}
        def walk(value):
            if isinstance(value, dict):
                for key, child in value.items():
                    self.assertNotIn(key.lower(), forbidden_names)
                    walk(child)
            elif isinstance(value, list):
                for child in value:
                    walk(child)
            elif isinstance(value, str):
                self.assertNotRegex(value, r"(?i)bearer\s+[A-Za-z0-9._-]+")
                self.assertNotRegex(value, r"(?i)[?&](token|key|password|secret)=")
        walk(self.example)

    def test_synthetic_event_and_selection_ranges_are_ordered(self):
        for event in self.example["analysis"]["events"]:
            self.assertGreater(event["end_ms"], event["start_ms"])
        for interval in self.example["selection"]["intervals"]:
            self.assertGreater(interval["end_ms"], interval["start_ms"])


if __name__ == "__main__":
    unittest.main()
