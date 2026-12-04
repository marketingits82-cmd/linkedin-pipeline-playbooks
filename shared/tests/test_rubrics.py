"""Repeatability tests for the rubrics in shared/data/rubrics/.

Every rubric must match rubric.schema.json, every fixture must score as
expected, and the same evaluation must always give the same result,
including the order of the top fixes.
"""

import copy
import json
import os
import subprocess
import sys
import unittest

from helpers import DATA, FIXTURES, SCRIPTS, load_json

import schema_lite  # noqa: E402
import score  # noqa: E402

RUBRICS = os.path.join(DATA, "rubrics")
SCHEMA = load_json(DATA, "rubric.schema.json")
SCRIPT = os.path.join(SCRIPTS, "score.py")

# Fixture folder for each rubric id.
FIXTURE_FOLDERS = {
    "company-page": "company-page",
    "lead": "lead",
    "featured-asset": "featured",
    "personal-profile": "personal-profile",
}
EXPECTED_KEYS = {"total", "max_total", "percent", "tier", "tier_reason", "top_fixes"}


def rubric_ids():
    return sorted(name[:-5] for name in os.listdir(RUBRICS) if name.endswith(".json"))


def rubric_path(rubric_id):
    return os.path.join(RUBRICS, rubric_id + ".json")


def fixtures(rubric_id):
    """(name, path, data) for every fixture file of a rubric (weights files excluded)."""
    folder = os.path.join(FIXTURES, FIXTURE_FOLDERS[rubric_id])
    out = []
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".json"):
            continue
        path = os.path.join(folder, name)
        data = load_json(path)
        if "evaluation" in data:
            out.append((name, path, data))
    return out


def score_fixture(rubric_id, path, data, evaluation=None):
    rubric = score.check_rubric(load_json(rubric_path(rubric_id)), SCHEMA)
    weights_path = os.path.join(os.path.dirname(path), data["weights"]) if data.get("weights") else None
    weights = score.load_weights(weights_path, rubric)
    return score.score_one(rubric, evaluation if evaluation is not None else data["evaluation"], weights)


def summary(result):
    return {
        "total": result["total"],
        "max_total": result["max_total"],
        "percent": result["percent"],
        "tier": result["tier"],
        "tier_reason": result["tier_reason"],
        "top_fixes": [fix["id"] for fix in result["top_fixes"]],
    }


class RubricFilesTest(unittest.TestCase):
    def test_expected_rubrics_exist(self):
        self.assertEqual(rubric_ids(), sorted(FIXTURE_FOLDERS))

    def test_schema_and_semantic_checks(self):
        for rubric_id in rubric_ids():
            with self.subTest(rubric=rubric_id):
                rubric = load_json(rubric_path(rubric_id))
                self.assertEqual(schema_lite.validate(rubric, SCHEMA), [])
                score.check_rubric(rubric, SCHEMA)
                self.assertEqual(rubric["id"], rubric_id)

    def test_source_skill_exists(self):
        repo = os.path.dirname(os.path.dirname(DATA))
        for rubric_id in rubric_ids():
            skill = load_json(rubric_path(rubric_id))["source_skill"]
            with self.subTest(rubric=rubric_id):
                self.assertTrue(os.path.isfile(os.path.join(repo, "claude-skills", skill, "SKILL.md")), skill)

    def test_every_descriptor_has_an_example(self):
        for rubric_id in rubric_ids():
            rubric = load_json(rubric_path(rubric_id))
            for criterion in rubric["criteria"]:
                for level in criterion["levels"]:
                    with self.subTest(rubric=rubric_id, criterion=criterion["id"], level=level["points"]):
                        self.assertTrue(level["descriptor"].strip())
                        self.assertTrue(level["example"].strip())
                        self.assertNotEqual(level["descriptor"].strip(), level["example"].strip())
            for item in rubric.get("hard_disqualifiers", []):
                with self.subTest(rubric=rubric_id, disqualifier=item["id"]):
                    self.assertTrue(item.get("example", "").strip())

    def test_no_two_levels_share_a_descriptor(self):
        for rubric_id in rubric_ids():
            for criterion in load_json(rubric_path(rubric_id))["criteria"]:
                with self.subTest(rubric=rubric_id, criterion=criterion["id"]):
                    descriptors = [" ".join(level["descriptor"].lower().split()) for level in criterion["levels"]]
                    examples = [" ".join(level["example"].lower().split()) for level in criterion["levels"]]
                    self.assertEqual(len(descriptors), len(set(descriptors)))
                    self.assertEqual(len(examples), len(set(examples)))

    def test_every_tier_is_reachable_by_some_fixture_or_rule(self):
        for rubric_id in rubric_ids():
            rubric = load_json(rubric_path(rubric_id))
            reached = {data["expected"]["tier"] for _, _, data in fixtures(rubric_id)}
            with self.subTest(rubric=rubric_id):
                self.assertEqual(reached, {tier["name"] for tier in rubric["tiers"]})


class FixtureTest(unittest.TestCase):
    def test_fixture_counts(self):
        minimum = {"company-page": 3, "lead": 5, "featured-asset": 3, "personal-profile": 3}
        for rubric_id, count in minimum.items():
            with self.subTest(rubric=rubric_id):
                self.assertGreaterEqual(len(fixtures(rubric_id)), count)

    def test_fixtures_are_fictional_and_complete(self):
        for rubric_id in rubric_ids():
            for name, _, data in fixtures(rubric_id):
                with self.subTest(fixture=name, rubric=rubric_id):
                    self.assertIs(data.get("fictional"), True)
                    self.assertIn("fictional", data["evaluation"]["subject"])
                    self.assertEqual(data["evaluation"].get("rubric"), rubric_id)
                    self.assertEqual(set(data["expected"]), EXPECTED_KEYS)
                    self.assertTrue(data["description"].strip())

    def test_fixtures_score_as_expected(self):
        for rubric_id in rubric_ids():
            for name, path, data in fixtures(rubric_id):
                with self.subTest(fixture=name, rubric=rubric_id):
                    self.assertEqual(summary(score_fixture(rubric_id, path, data)), data["expected"])

    def test_lead_fixtures_cover_every_outcome(self):
        tiers = sorted(data["expected"]["tier"] for _, _, data in fixtures("lead"))
        reasons = [data["expected"]["tier_reason"] for _, _, data in fixtures("lead")]
        self.assertTrue({"A", "B", "C", "Disqualified"} <= set(tiers))
        self.assertTrue(any(r.startswith("disqualifier:") for r in reasons))

    def test_featured_fixtures_cover_keep_improve_remove(self):
        tiers = {data["expected"]["tier"] for _, _, data in fixtures("featured-asset")}
        self.assertEqual(tiers, {"Keep", "Improve", "Remove"})

    def test_featured_engagement_does_not_offset_relevance(self):
        for name, path, data in fixtures("featured-asset"):
            if data["evaluation"]["criteria"]["icp_relevance"]["level"] == 0:
                with self.subTest(fixture=name):
                    self.assertEqual(score_fixture("featured-asset", path, data)["tier"], "Remove")


class RepeatabilityTest(unittest.TestCase):
    def test_same_evaluation_same_result(self):
        for rubric_id in rubric_ids():
            for name, path, data in fixtures(rubric_id):
                with self.subTest(fixture=name, rubric=rubric_id):
                    first = score_fixture(rubric_id, path, data)
                    second = score_fixture(rubric_id, path, data)
                    self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))
                    self.assertEqual([f["id"] for f in first["top_fixes"]], [f["id"] for f in second["top_fixes"]])

    def test_key_order_does_not_change_the_result(self):
        for rubric_id in rubric_ids():
            for name, path, data in fixtures(rubric_id):
                with self.subTest(fixture=name, rubric=rubric_id):
                    shuffled = copy.deepcopy(data["evaluation"])
                    shuffled["criteria"] = dict(reversed(list(shuffled["criteria"].items())))
                    self.assertEqual(score_fixture(rubric_id, path, data),
                                     score_fixture(rubric_id, path, data, evaluation=shuffled))

    def test_cli_twice_gives_identical_output(self):
        for rubric_id in rubric_ids():
            for name, path, data in fixtures(rubric_id):
                if data.get("weights"):
                    continue
                with self.subTest(fixture=name, rubric=rubric_id):
                    outputs = []
                    for _ in range(2):
                        proc = subprocess.run(
                            [sys.executable, SCRIPT, "--rubric", rubric_path(rubric_id), "--input", "-", "--json"],
                            input=json.dumps(data["evaluation"]), capture_output=True, text=True)
                        self.assertEqual(proc.returncode, 0, proc.stderr)
                        outputs.append(proc.stdout)
                    self.assertEqual(outputs[0], outputs[1])
                    self.assertEqual(summary(json.loads(outputs[0])), data["expected"])

    def test_batch_order_is_stable(self):
        for rubric_id in rubric_ids():
            evaluations = [data["evaluation"] for _, _, data in fixtures(rubric_id) if not data.get("weights")]
            rubric = score.check_rubric(load_json(rubric_path(rubric_id)), SCHEMA)
            weights = score.load_weights(None, rubric)
            with self.subTest(rubric=rubric_id):
                first = score.score_batch(rubric, copy.deepcopy(evaluations), weights)
                second = score.score_batch(rubric, copy.deepcopy(evaluations), weights)
                self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))
                self.assertEqual(first["count"], len(evaluations))
                best_first = list(reversed(score.tier_rank(rubric)))
                keys = [(r["disqualified"], best_first.index(r["tier"]), -r["total"]) for r in first["results"]]
                self.assertEqual(keys, sorted(keys))


if __name__ == "__main__":
    unittest.main()
