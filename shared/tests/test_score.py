import copy
import io
import json
import os
import shutil
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from helpers import DATA, FIXTURES, load_json

import score
import schema_lite

TOY = os.path.join(FIXTURES, "score", "toy-rubric.json")


def evaluation(fit=40, timing=30, access=20, clarity=2, subject="Fictional Person", disqualifiers=None):
    data = {
        "subject": subject,
        "rubric": "toy",
        "criteria": {
            "fit": {"level": fit, "evidence": "fit evidence"},
            "timing": {"level": timing, "evidence": "timing evidence"},
            "access": {"level": access, "evidence": "access evidence"},
            "clarity": {"level": clarity, "evidence": "clarity evidence"},
        },
    }
    if disqualifiers is not None:
        data["disqualifiers"] = disqualifiers
    return data


class ScoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, name, data):
        path = os.path.join(self.tmp, name)
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(data, handle)
        return path

    def run_score(self, data, weights=None):
        return score.run(TOY, self.write("eval.json", data), self.write("weights.json", weights) if weights else None)

    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = score.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_toy_rubric_matches_schema(self):
        schema = load_json(DATA, "rubric.schema.json")
        self.assertEqual(schema_lite.validate(load_json(TOY), schema), [])

    def test_total_and_max(self):
        result = self.run_score(evaluation())
        self.assertEqual(result["total"], 100)
        self.assertEqual(result["max_total"], 100)
        self.assertEqual(result["percent"], 100.0)
        self.assertEqual(result["tier"], "A")
        self.assertEqual(result["top_fixes"], [])

    def test_weighted_criterion(self):
        result = self.run_score(evaluation(clarity=1))
        clarity = next(c for c in result["criteria"] if c["id"] == "clarity")
        self.assertEqual((clarity["points"], clarity["max_points"]), (5, 10))
        self.assertEqual(result["total"], 95)

    def test_tiers_at_boundaries(self):
        # 40 + 30 + 10 + 0 = 80 -> exactly 80% -> A
        self.assertEqual(self.run_score(evaluation(access=10, clarity=0))["tier"], "A")
        # 40 + 15 + 0 + 0 = 55 -> B
        self.assertEqual(self.run_score(evaluation(timing=15, access=0, clarity=0))["tier"], "B")
        # 20 + 15 + 10 + 0 = 45 -> C
        self.assertEqual(self.run_score(evaluation(fit=20, timing=15, access=10, clarity=0))["tier"], "C")

    def test_hard_disqualifier(self):
        result = self.run_score(evaluation(disqualifiers=[{"id": "competitor", "evidence": "Works at a rival (fictional)."}]))
        self.assertEqual(result["total"], 100)
        self.assertTrue(result["disqualified"])
        self.assertEqual(result["tier"], "C")
        self.assertEqual(result["tier_reason"], "disqualifier: competitor")

    def test_disqualifier_needs_evidence_and_known_id(self):
        with self.assertRaises(score.InputError):
            self.run_score(evaluation(disqualifiers=[{"id": "competitor", "evidence": " "}]))
        with self.assertRaises(score.InputError):
            self.run_score(evaluation(disqualifiers=[{"id": "unknown", "evidence": "x"}]))

    def test_gate_caps_tier(self):
        # 0 + 30 + 20 + 10 = 60 -> B by score, but fit 0 forces C
        result = self.run_score(evaluation(fit=0))
        self.assertEqual(result["percent"], 60.0)
        self.assertEqual(result["tier"], "C")
        self.assertTrue(result["tier_reason"].startswith("gate:"))

    def test_top_three_fixes_order(self):
        # gaps: fit 20, timing 15, access 10, clarity 10 -> fit, timing, then access beats clarity by fix_priority
        result = self.run_score(evaluation(fit=20, timing=15, access=10, clarity=0))
        self.assertEqual([f["id"] for f in result["top_fixes"]], ["fit", "timing", "access"])
        self.assertEqual(result["top_fixes"][0]["gain"], 20)
        self.assertEqual(result["top_fixes"][0]["next_level"]["level"], 40)

    def test_tie_break_by_fix_priority(self):
        # gaps: fit 20, timing 15, access 20, clarity 0 -> access before fit (priority), then timing
        result = self.run_score(evaluation(fit=20, timing=15, access=0, clarity=2))
        self.assertEqual([f["id"] for f in result["top_fixes"]], ["access", "fit", "timing"])

    def test_rejects_missing_evidence(self):
        data = evaluation()
        data["criteria"]["timing"]["evidence"] = ""
        with self.assertRaises(score.InputError) as ctx:
            self.run_score(data)
        self.assertIn("timing: no evidence", str(ctx.exception))
        del data["criteria"]["timing"]["evidence"]
        with self.assertRaises(score.InputError):
            self.run_score(data)

    def test_rejects_missing_or_unknown_criteria_and_levels(self):
        data = evaluation()
        del data["criteria"]["access"]
        with self.assertRaises(score.InputError):
            self.run_score(data)
        data = evaluation()
        data["criteria"]["extra"] = {"level": 1, "evidence": "x"}
        with self.assertRaises(score.InputError):
            self.run_score(data)
        with self.assertRaises(score.InputError):
            self.run_score(evaluation(fit=25))
        with self.assertRaises(score.InputError):
            self.run_score(evaluation(clarity=True))
        data = evaluation()
        data["rubric"] = "other"
        with self.assertRaises(score.InputError):
            self.run_score(data)

    def test_batch_sorted_with_disqualified_last(self):
        batch = [
            evaluation(fit=20, timing=15, access=10, clarity=0, subject="Low (fictional)"),
            evaluation(subject="Top but disqualified (fictional)", disqualifiers=[{"id": "competitor", "evidence": "rival"}]),
            evaluation(timing=15, subject="Middle (fictional)"),
            evaluation(timing=15, subject="Middle twin (fictional)"),
        ]
        result = self.run_score(batch)
        subjects = [r["subject"] for r in result["results"]]
        self.assertEqual(subjects, ["Middle (fictional)", "Middle twin (fictional)", "Low (fictional)", "Top but disqualified (fictional)"])
        self.assertEqual([r["rank"] for r in result["results"]], [1, 2, 3, 4])
        self.assertEqual(result["summary"], {"A": 2, "B": 0, "C": 2})

    def test_batch_sorts_by_tier_before_total(self):
        gated = evaluation(fit=0, timing=30, access=20, clarity=2, subject="Gated to C (fictional)")
        lower = evaluation(fit=20, timing=15, access=10, clarity=1, subject="Plain B (fictional)")
        result = self.run_score([gated, lower])
        self.assertEqual([(r["subject"], r["tier"], r["total"]) for r in result["results"]],
                         [("Plain B (fictional)", "B", 50), ("Gated to C (fictional)", "C", 60)])

    def test_batch_reports_every_bad_evaluation(self):
        bad = evaluation(subject="Bad one")
        bad["criteria"]["fit"]["evidence"] = ""
        with self.assertRaises(score.InputError) as ctx:
            self.run_score([evaluation(), bad, "not an object"])
        message = str(ctx.exception)
        self.assertIn("evaluation 2 (Bad one)", message)
        self.assertIn("evaluation 3", message)

    def test_weights_file_is_applied_and_recorded(self):
        result = self.run_score(evaluation(timing=15), weights={"description": "Timing matters more", "weights": {"timing": 2}})
        self.assertEqual(result["max_total"], 130)
        self.assertEqual(result["total"], 100)
        self.assertEqual(result["weights"]["overrides"], {"timing": 2})
        self.assertTrue(result["weights"]["source"].endswith("weights.json"))
        with self.assertRaises(score.InputError):
            self.run_score(evaluation(), weights={"weights": {"nope": 2}})
        with self.assertRaises(score.InputError):
            self.run_score(evaluation(), weights={"weights": {"timing": -1}})

    def test_same_input_same_output(self):
        data = evaluation(fit=20, timing=15, access=0, clarity=1)
        first = self.run_score(copy.deepcopy(data))
        second = self.run_score(copy.deepcopy(data))
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))

    def test_invalid_rubrics(self):
        base = load_json(TOY)
        broken = []
        r = copy.deepcopy(base); r["criteria"][0]["max_points"] = 50; broken.append(r)
        r = copy.deepcopy(base); r["criteria"][0]["levels"][1]["points"] = 0; broken.append(r)
        r = copy.deepcopy(base); r["criteria"][1]["levels"][1]["descriptor"] = "No signal."; broken.append(r)
        r = copy.deepcopy(base); r["tiers"] = [{"name": "A", "min_percent": 50}]; broken.append(r)
        r = copy.deepcopy(base); r["gates"][0]["tier"] = "Z"; broken.append(r)
        r = copy.deepcopy(base); r["fix_priority"] = ["nope"]; broken.append(r)
        r = copy.deepcopy(base); r["criteria"][3]["max_points"] = 2; broken.append(r)
        r = copy.deepcopy(base); r["criteria"][0]["levels"][0]["example"] = ""; broken.append(r)
        schema = load_json(DATA, "rubric.schema.json")
        for rubric in broken:
            with self.subTest(rubric=rubric["criteria"][0]["levels"][1]):
                with self.assertRaises(score.InputError):
                    score.check_rubric(rubric, schema)

    def test_cli_text_json_and_exit_codes(self):
        path = self.write("eval.json", evaluation(fit=20))
        code, out, _ = self.cli("--rubric", TOY, "--input", path)
        self.assertEqual(code, 0)
        self.assertIn("Top fixes:", out)
        code, out, _ = self.cli("--rubric", TOY, "--input", path, "--json")
        self.assertEqual(json.loads(out)["total"], 80)
        batch = self.write("batch.json", [evaluation(), evaluation(fit=0)])
        code, out, _ = self.cli("--rubric", TOY, "--input", batch)
        self.assertEqual(code, 0)
        self.assertIn("| Rank |", out)
        bad = self.write("bad.json", {"criteria": {}})
        self.assertEqual(self.cli("--rubric", TOY, "--input", bad)[0], 2)
        broken = os.path.join(self.tmp, "broken.json")
        with open(broken, "w") as handle:
            handle.write("{nope")
        self.assertEqual(self.cli("--rubric", TOY, "--input", broken)[0], 2)
        self.assertEqual(self.cli("--rubric", os.path.join(self.tmp, "missing.json"), "--input", path)[0], 2)


if __name__ == "__main__":
    unittest.main()
