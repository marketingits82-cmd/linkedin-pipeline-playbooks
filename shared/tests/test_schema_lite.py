import unittest

from helpers import DATA, load_json

import schema_lite
from schema_lite import SchemaError, validate


class SchemaLiteTest(unittest.TestCase):
    def test_types(self):
        self.assertEqual(validate(3, {"type": "integer"}), [])
        self.assertTrue(validate(True, {"type": "integer"}))
        self.assertTrue(validate(3.5, {"type": "integer"}))
        self.assertEqual(validate(3.5, {"type": "number"}), [])
        self.assertEqual(validate(None, {"type": ["string", "null"]}), [])
        self.assertTrue(validate("x", {"type": "object"}))

    def test_object_rules(self):
        schema = {
            "type": "object",
            "required": ["a"],
            "additionalProperties": False,
            "properties": {"a": {"type": "string", "minLength": 2}},
        }
        self.assertEqual(validate({"a": "ok"}, schema), [])
        messages = [m for _p, m in validate({"b": 1}, schema)]
        self.assertIn("missing required property 'a'", messages)
        self.assertIn("unknown property", messages)
        self.assertEqual(validate({"a": "x"}, schema)[0][0], "$.a")

    def test_arrays(self):
        schema = {"type": "array", "minItems": 1, "maxItems": 2, "uniqueItems": True, "items": {"enum": ["a", "b"]}}
        self.assertEqual(validate(["a", "b"], schema), [])
        self.assertTrue(validate([], schema))
        self.assertTrue(validate(["a", "a"], schema))
        self.assertEqual(validate(["c"], schema)[0][0], "$[0]")

    def test_strings_numbers_and_dates(self):
        self.assertTrue(validate("ftp://x", {"type": "string", "pattern": "^https?://"}))
        self.assertEqual(validate("2026-02-28", {"type": "string", "format": "date"}), [])
        self.assertTrue(validate("2026-02-30", {"type": "string", "format": "date"}))
        self.assertTrue(validate("28/02/2026", {"type": "string", "format": "date"}))
        self.assertTrue(validate(11, {"type": "integer", "maximum": 10}))
        self.assertTrue(validate(-1, {"type": "integer", "minimum": 0}))

    def test_ref_any_of_one_of(self):
        schema = {
            "$defs": {"pos": {"type": "integer", "minimum": 1}},
            "type": "object",
            "properties": {"n": {"$ref": "#/$defs/pos"}},
            "anyOf": [{"required": ["n"]}, {"required": ["m"]}],
        }
        self.assertEqual(validate({"n": 2}, schema), [])
        self.assertTrue(validate({"n": 0}, schema))
        self.assertTrue(validate({}, schema))
        one = {"oneOf": [{"required": ["a"]}, {"required": ["b"]}]}
        self.assertEqual(validate({"a": 1}, one), [])
        self.assertTrue(validate({"a": 1, "b": 2}, one))

    def test_unsupported_keyword_raises(self):
        with self.assertRaises(SchemaError):
            validate({}, {"patternProperties": {}})
        with self.assertRaises(SchemaError):
            validate("x", {"format": "email"})
        with self.assertRaises(SchemaError):
            validate(1, {"$ref": "other.json#/x"})


class ProfileSchemaTest(unittest.TestCase):
    def setUp(self):
        self.schema = load_json(DATA, "profile.schema.json")
        self.example = load_json(DATA, "profile.example.json")

    def test_example_is_valid(self):
        self.assertEqual(validate(self.example, self.schema), [])

    def test_minimal_profile_is_valid(self):
        self.assertEqual(validate({"schema_version": 1}, self.schema), [])

    def test_lookup_order_is_documented(self):
        order = " ".join(self.schema["x-lookup-order"])
        self.assertLess(order.index("LINKEDIN_PROFILE"), order.index("./linkedin-profile.json"))
        self.assertLess(order.index("./linkedin-profile.json"), order.index("~/.claude/linkedin-profile.json"))

    def test_bad_proof_is_rejected(self):
        profile = {"schema_version": 1, "proof": [{"claim": "x", "type": "award", "source": "y", "permission": "public"}]}
        self.assertTrue(validate(profile, self.schema))

    def test_example_is_clearly_fictional(self):
        self.assertIs(self.example["fictional"], True)
        self.assertIn("fictional", self.example["company"]["name"].lower())
        urls = [self.example["company"]["website"], self.example["cta"]["url"]]
        for url in urls:
            self.assertRegex(url, r"^https://[a-z0-9.-]+\.example\.com(/|$)")
        for item in self.example["proof"]:
            self.assertTrue("fictional" in item["claim"].lower() or "fictional" in item["source"].lower())
        for sample in self.example["voice"]["examples"]:
            self.assertIn("fictional", sample["context"].lower())

    def test_command_line(self):
        import io
        import os
        from contextlib import redirect_stdout

        with redirect_stdout(io.StringIO()):
            code = schema_lite.main([os.path.join(DATA, "profile.schema.json"), os.path.join(DATA, "profile.example.json")])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
