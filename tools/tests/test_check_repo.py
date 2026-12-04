import json
import os
import shutil
import sys
import tempfile
import unittest

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, TOOLS)

import check_repo  # noqa: E402

REPO = os.path.dirname(TOOLS)

SKILL = """---
name: demo-skill
description: A demo skill used by the tests.
---

# Demo

Use `[PROOF NEEDED]` for missing proof. See the [limits](../../references/linkedin-character-limits.md).
"""

LIMITS_MD = """# Limits

Last verified: December 4, 2026

## Confirmed limits

| ID | LinkedIn field | Current maximum | Recommendation | Source |
|---|---|---:|---|---|
| `post` | Feed post | 3,000 characters | Short. | [Help](https://www.linkedin.com/help/) |

## Working limits

| ID | LinkedIn field | Working limit to verify | What matters |
|---|---|---:|---|
| `featured_title` | Featured title | Not documented | Clear. |
"""

LIMITS_JSON = {
    "last_verified": "2026-12-04",
    "fields": {
        "post": {"max": 3000, "status": "confirmed", "source": "https://www.linkedin.com/help/"},
        "featured_title": {"max": None, "status": "to_verify", "source": None},
    },
}

MARKERS_MD = """# Markers

## Canonical markers

| Marker | Meaning | Blocks delivery | Example |
|---|---|:---:|---|
| `[PROOF NEEDED]` | No source. | Yes | x |
| `[ANONYMIZED]` | Hidden. | No | y |
"""

MARKERS_JSON = {
    "markers": [
        {"marker": "[PROOF NEEDED]", "blocking": True, "meaning": "No source."},
        {"marker": "[ANONYMIZED]", "blocking": False, "meaning": "Hidden."},
    ]
}


class CheckRepoTest(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.write("claude-skills/demo-skill/SKILL.md", SKILL)
        self.write("references/linkedin-character-limits.md", LIMITS_MD)
        self.write("references/linkedin-character-limits.json", json.dumps(LIMITS_JSON))
        self.write("references/placeholder-markers.md", MARKERS_MD)
        self.write("references/placeholder-markers.json", json.dumps(MARKERS_JSON))
        self.write("README.md", "# Repo\n\nSee [the skill](claude-skills/demo-skill/SKILL.md) and [site](https://example.com).\n")

    def tearDown(self):
        shutil.rmtree(self.root)

    def write(self, rel, text):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def problems(self):
        return [message for _rel, _line, message in check_repo.run_checks(self.root)]

    def assertProblem(self, fragment):
        problems = self.problems()
        self.assertTrue(any(fragment in p for p in problems), "%r not in %r" % (fragment, problems))

    def test_clean_fixture_passes(self):
        self.assertEqual(self.problems(), [])

    def test_real_repository_passes(self):
        self.assertEqual(check_repo.run_checks(REPO), [])

    def test_broken_link(self):
        self.write("README.md", "See [missing](docs/missing.md).\n")
        self.assertProblem("broken local link: docs/missing.md")

    def test_links_in_code_are_ignored(self):
        self.write("README.md", "Example: `[x](nowhere.md)`\n\n```\n[y](nowhere.md)\n```\n")
        self.assertEqual(self.problems(), [])

    def test_dashes(self):
        self.write("README.md", "One" + chr(0x2014) + "two and three" + chr(0x2013) + "four.\n")
        self.assertProblem("em dash")
        self.assertProblem("en dash")

    def test_unfinished_marker(self):
        token = "TO" + "DO"
        self.write("README.md", "%s: finish this.\n" % token)
        self.assertProblem("unfinished-work marker")

    def test_unfinished_marker_allowed_in_code_and_plan(self):
        token = "TO" + "DO"
        self.write("README.md", "Search for `%s` before merging.\n" % token)
        self.write("plan/notes.md", "No %s allowed.\n" % token)
        self.assertEqual(self.problems(), [])

    def test_recorded_eval_outputs_are_skipped(self):
        token = "TO" + "DO"
        self.write("evals/results/2026-01-01/demo/case-1/with_skill.md",
                   "Raw answer" + chr(0x2014) + "kept as written. %s [x](missing.md)\n" % token)
        self.assertEqual(self.problems(), [])

    def test_eval_summary_is_checked(self):
        self.write("evals/results/2026-01-01/summary.md", "One" + chr(0x2014) + "two.\n")
        self.assertProblem("em dash")

    def test_frontmatter_missing_description(self):
        self.write("claude-skills/demo-skill/SKILL.md", "---\nname: demo-skill\n---\n\nBody.\n")
        self.assertProblem("non-empty description")

    def test_frontmatter_name_mismatch(self):
        self.write("claude-skills/demo-skill/SKILL.md", SKILL.replace("name: demo-skill", "name: other"))
        self.assertProblem("does not match folder")

    def test_skill_body_too_long(self):
        self.write("claude-skills/demo-skill/SKILL.md", SKILL + "line\n" * 500)
        self.assertProblem("keep it under 500")

    def test_limit_mismatch(self):
        data = json.loads(json.dumps(LIMITS_JSON))
        data["fields"]["post"]["max"] = 2999
        self.write("references/linkedin-character-limits.json", json.dumps(data))
        self.assertProblem("post: max is 2999")

    def test_limit_status_mismatch(self):
        data = json.loads(json.dumps(LIMITS_JSON))
        data["fields"]["featured_title"]["status"] = "confirmed"
        self.write("references/linkedin-character-limits.json", json.dumps(data))
        self.assertProblem("featured_title: status")

    def test_limit_missing_from_json(self):
        data = json.loads(json.dumps(LIMITS_JSON))
        del data["fields"]["post"]
        self.write("references/linkedin-character-limits.json", json.dumps(data))
        self.assertProblem("field post is missing")

    def test_limit_missing_from_markdown(self):
        data = json.loads(json.dumps(LIMITS_JSON))
        data["fields"]["comment"] = {"max": 1000, "status": "to_verify", "source": None}
        self.write("references/linkedin-character-limits.json", json.dumps(data))
        self.assertProblem("field comment is not described")

    def test_limit_date_mismatch(self):
        data = json.loads(json.dumps(LIMITS_JSON))
        data["last_verified"] = "2026-01-01"
        self.write("references/linkedin-character-limits.json", json.dumps(data))
        self.assertProblem("last_verified")

    def test_markers_mismatch(self):
        data = json.loads(json.dumps(MARKERS_JSON))
        data["markers"][1]["blocking"] = True
        self.write("references/placeholder-markers.json", json.dumps(data))
        self.assertProblem("markers differ")

    def test_unknown_marker_in_skill(self):
        self.write("claude-skills/demo-skill/SKILL.md", SKILL + "\nUse [CONFIRM] for claims.\n")
        self.assertProblem("[CONFIRM] is not a canonical marker")


if __name__ == "__main__":
    unittest.main()
