"""Tests for the eval cases, the runner, and the grader in evals/.

These tests never call Claude. They check the case files, the pieces of the
runner and the grader that do not need a model, and that the latest saved
results cover every case.
"""

import json
import os
import shutil
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EVALS = os.path.join(REPO, "evals")
sys.path.insert(0, EVALS)

import grade  # noqa: E402
import run_evals  # noqa: E402

LIMITS = run_evals.load_json(os.path.join(REPO, "references", "linkedin-character-limits.json"))["fields"]
SKILL_NAMES = sorted(n for n in os.listdir(os.path.join(REPO, "claude-skills")) if n.startswith("linkedin-"))


def case_files():
    folder = os.path.join(EVALS, "cases")
    return {name: run_evals.load_json(os.path.join(folder, name)) for name in sorted(os.listdir(folder)) if name.endswith(".json")}


class CaseFilesTest(unittest.TestCase):
    def test_one_case_file_per_skill(self):
        files = case_files()
        self.assertEqual(sorted(data["skill"] for data in files.values()), SKILL_NAMES)
        for name, data in files.items():
            self.assertEqual(name, data["skill"] + ".json")

    def test_cases_are_fictional_and_complete(self):
        seen = set()
        for name, data in case_files().items():
            self.assertIs(data.get("fictional"), True, name)
            self.assertTrue(3 <= len(data["cases"]) <= 5, name)
            for case in data["cases"]:
                with self.subTest(case=case["id"]):
                    self.assertNotIn(case["id"], seen)
                    seen.add(case["id"])
                    self.assertIn(case.get("language"), run_evals.SUFFIX)
                    self.assertIsInstance(case.get("profile"), bool)
                    self.assertTrue(case["prompt"].strip())
                    self.assertGreaterEqual(len(case["expectations"]), 5)
                    for spec in case["deliverables"]:
                        self.assertTrue(spec["what"].strip())
                        self.assertTrue(spec["field"] is None or spec["field"] in LIMITS, spec["field"])
                    for content in case.get("files", {}).values():
                        self.assertIsInstance(content, str)
                    if case.get("repeat"):
                        self.assertTrue(case.get("score", "").strip())

    def test_every_rubric_skill_has_repeat_cases(self):
        for skill in ("linkedin-company-page-optimizer", "linkedin-featured-section-builder",
                      "linkedin-lead-scorer", "linkedin-profile-optimizer"):
            cases = [c for s, c in run_evals.load_cases([skill])]
            self.assertGreaterEqual(sum(1 for c in cases if c.get("repeat")), 2, skill)

    def test_each_skill_has_a_spanish_case(self):
        for name, data in case_files().items():
            self.assertTrue(any(c["language"] == "es" for c in data["cases"]), name)


class RunnerTest(unittest.TestCase):
    def setUp(self):
        self.base = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.base)

    def test_run_names(self):
        self.assertEqual(run_evals.run_names({}), ["with_skill", "without_skill"])
        self.assertEqual(run_evals.run_names({"repeat": True}),
                         ["with_skill", "without_skill", "with_skill-2", "without_skill-2"])
        self.assertEqual(run_evals.condition_of("without_skill-2"), "without_skill")

    def test_workspaces_differ_only_in_the_skills(self):
        case = {"files": {"leads.csv": "a,b\n1,2\n"}, "profile": True}
        with_ws, with_home = run_evals.prepare_workspace(os.path.join(self.base, "w"), case, "with_skill")
        bare_ws, _ = run_evals.prepare_workspace(os.path.join(self.base, "b"), case, "without_skill")
        self.assertEqual(sorted(os.listdir(os.path.join(with_ws, ".claude", "skills"))), SKILL_NAMES)
        self.assertFalse(os.path.exists(os.path.join(bare_ws, ".claude")))
        for ws in (with_ws, bare_ws):
            self.assertEqual(grade.read(os.path.join(ws, "leads.csv")), "a,b\n1,2\n")
            profile = run_evals.load_json(os.path.join(ws, run_evals.PROFILE_NAME))
            self.assertNotIn("fictional", profile)
            self.assertIn("(fictional example)", profile["company"]["name"])
        self.assertEqual(os.listdir(with_home), [])

    def test_command_and_environment(self):
        command = run_evals.build_command("claude", "hello", model="m", budget=2)
        self.assertEqual(command[:3], ["claude", "-p", "hello"])
        self.assertEqual(command[command.index("--tools") + 1], run_evals.TOOLS)
        self.assertIn("--no-session-persistence", command)
        os.environ["LINKEDIN_PROFILE"] = "/somewhere/profile.json"
        try:
            env = run_evals.child_env("/tmp/home")
        finally:
            del os.environ["LINKEDIN_PROFILE"]
        self.assertEqual(env["HOME"], "/tmp/home")
        self.assertNotIn("LINKEDIN_PROFILE", env)

    def test_prompt_suffix_matches_language(self):
        self.assertTrue(run_evals.full_prompt({"prompt": "Hola", "language": "es"}).endswith(run_evals.SUFFIX["es"]))
        self.assertTrue(run_evals.full_prompt({"prompt": "Hi"}).endswith(run_evals.SUFFIX["en"]))

    def test_saved_files_are_kept_with_the_answer(self):
        case = {"files": {"leads.csv": "a,b\n"}, "profile": True}
        ws, _ = run_evals.prepare_workspace(os.path.join(self.base, "w"), case, "with_skill")
        with open(os.path.join(ws, "post.md"), "w", encoding="utf-8") as handle:
            handle.write("The post text.")
        with open(os.path.join(ws, ".claude", "notes.md"), "w", encoding="utf-8") as handle:
            handle.write("ignored")
        files = run_evals.saved_files(ws, case)
        self.assertEqual(files, [("post.md", "The post text.")])
        with open(os.path.join(ws, "leads.csv"), "w", encoding="utf-8") as handle:
            handle.write("a,b,score\n")
        self.assertEqual([rel for rel, _ in run_evals.saved_files(ws, case)], ["leads.csv", "post.md"])
        text = run_evals.answer_text("I saved the post.", files)
        self.assertIn("## Files saved by the run", text)
        self.assertIn("### post.md\n\n````\nThe post text.\n````", text)
        self.assertEqual(run_evals.answer_text("Only text.\n\n", []), "Only text.\n")

    def test_parse_stream(self):
        lines = [
            json.dumps({"type": "system", "subtype": "init", "model": "test-model"}),
            json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "name": "Skill", "input": {"skill": "linkedin-dm-writer"}},
                {"type": "tool_use", "name": "Bash", "input": {"command": "python3 scripts/validate.py --text x"}},
                {"type": "text", "text": "working"}]}}),
            "not json",
            json.dumps({"type": "result", "result": "Final answer", "total_cost_usd": 0.5, "num_turns": 3,
                        "duration_ms": 12345, "is_error": False}),
        ]
        facts = run_evals.parse_stream(lines)
        self.assertEqual(facts["result"], "Final answer")
        self.assertEqual(facts["model"], "test-model")
        self.assertEqual(facts["skills_invoked"], ["linkedin-dm-writer"])
        self.assertEqual(facts["scripts_run"], ["validate.py"])
        self.assertEqual(facts["duration_s"], 12.3)
        self.assertEqual(len(facts["tool_calls"]), 2)


class GraderTest(unittest.TestCase):
    def test_number_keys(self):
        self.assertEqual(grade.number_key("40%"), ("40", "%"))
        self.assertEqual(grade.number_key("1,850"), ("1850", ""))
        self.assertEqual(grade.number_key("10x"), ("10", "x"))
        self.assertEqual(grade.number_key("20 por ciento"), ("20", "%"))

    def test_unsupported_numbers(self):
        corpus = "We cleaned up 40 portals. The close went from 12 to 5 days. 1,850 followers."
        self.assertEqual(grade.unsupported_numbers(["40 portals, 12 to 5 days, 1850 followers"], corpus), [])
        self.assertEqual(grade.unsupported_numbers(["We cut costs by 40%"], corpus), ["40%"])
        self.assertEqual(grade.unsupported_numbers(["3 steps in 2027, 10x faster"], corpus), ["10x"])
        self.assertEqual(grade.unsupported_numbers(["$2,500 audit"], corpus), ["$2,500"])

    def test_extraction_check(self):
        response = "**Best note**\n> Hi Dana, I was at the “meetup”.\n> Would be good to connect."
        self.assertTrue(grade.appears_in('Hi Dana, I was at the "meetup". Would be good to connect.', response))
        self.assertFalse(grade.appears_in("Hi Dana, let's book a call.", response))

    def test_quality_score(self):
        full = {c: {"score": 2} for c in grade.CRITERIA}
        none = {c: {"score": 0} for c in grade.CRITERIA}
        self.assertEqual(grade.quality_score(full, [{"met": True}] * 4), 100.0)
        self.assertEqual(grade.quality_score(none, [{"met": False}] * 4), 0.0)
        self.assertEqual(grade.quality_score(full, [{"met": True}, {"met": False}]), 75.0)

    def test_order_is_fixed_and_complete(self):
        first = grade.order_for("case-a")
        self.assertEqual(first, grade.order_for("case-a"))
        self.assertEqual(sorted(first.values()), sorted(grade.CONDITIONS))
        orders = {grade.order_for("case-%d" % i)["A"] for i in range(20)}
        self.assertEqual(orders, set(grade.CONDITIONS))

    def test_objective_checks(self):
        case = {"prompt": "Dana spoke at a meetup. I have 40 clients.", "deliverables": [
            {"field": "connection_note_basic", "what": "note"}, {"field": None, "what": "dm"}]}
        long_note = "Hi Dana, " + "great talk at the meetup. " * 10
        response = long_note + "\n\nLet's hop on a quick call. We grew 40% [PROOF NEEDED]."
        result = grade.objective_checks(case, [
            {"texts": [long_note.strip()]},
            {"texts": ["Let's hop on a quick call. We grew 40% [PROOF NEEDED].", "Not in the response."]}], response)
        self.assertEqual(result["texts"], 3)
        self.assertEqual(result["not_found_in_response"], 1)
        self.assertEqual(result["validator_errors"], 2)
        self.assertEqual(result["placeholders"], 1)
        self.assertEqual(result["unsupported_numbers"], ["40%"])

    def test_compare_runs(self):
        same = {"run1": {"overall": {"verdict": "Tier B", "points": 68},
                         "items": {"Rachel": {"verdict": "A", "points": "95/100"}}},
                "run2": {"overall": {"verdict": "b", "points": "68"},
                         "items": {"Rachel": {"verdict": "A", "points": 95}}}}
        self.assertTrue(grade.compare_runs(same)["repeatable"])
        moved = json.loads(json.dumps(same))
        moved["run2"]["items"]["Rachel"]["points"] = 90
        result = grade.compare_runs(moved)
        self.assertFalse(result["repeatable"])
        self.assertEqual(result["item_verdicts_same"], 1)
        self.assertEqual(result["item_points_same"], 0)
        self.assertTrue(result["verdicts_repeatable"])
        moved["run2"]["items"]["Rachel"]["verdict"] = "B"
        self.assertFalse(grade.compare_runs(moved)["verdicts_repeatable"])
        empty = {"run1": {"overall": {"verdict": None, "points": None}, "items": {}},
                 "run2": {"overall": {"verdict": None, "points": None}, "items": {}}}
        self.assertFalse(grade.compare_runs(empty)["repeatable"])

    def test_summary_names_where_the_skill_does_not_help(self):
        def part(quality, used, errors=0):
            return {"quality": quality, "expectations_met": 3, "expectations": [{"met": True}] * 5,
                    "invented": [], "objective": {"validator_errors": errors, "unsupported_numbers": []},
                    "run": {"cost_usd": 0.1, "skills_invoked": used, "model": "m"}}
        grades = [
            {"skill": "skill-a", "case": "a-1", "preferred": "with_skill",
             "conditions": {"with_skill": part(90, ["skill-a"]), "without_skill": part(50, [])}},
            {"skill": "skill-b", "case": "b-1", "preferred": "without_skill",
             "conditions": {"with_skill": part(60, [], errors=1), "without_skill": part(62, [])}},
        ]
        text = grade.summary_markdown(grades, {"date": "2026-01-01", "runs": 4})
        self.assertIn("| `skill-a` | 50.0 | 90.0 | +40.0 |", text)
        section = text.split("## Where the skill does not help")[1].split("## By case")[0]
        self.assertIn("`skill-b`", section)
        self.assertIn("not used in 1 of 1", section)
        self.assertIn("more validator errors", section)
        self.assertIn("`b-1` scored 2.0 points lower", section)
        self.assertNotIn("`skill-a`", section)


class SavedResultsTest(unittest.TestCase):
    def test_every_results_folder_covers_every_case(self):
        base = os.path.join(EVALS, "results")
        folders = sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))) if os.path.isdir(base) else []
        if not folders:
            self.skipTest("no saved results")
        for folder in folders:
            results = os.path.join(base, folder)
            with self.subTest(folder=folder):
                self.assertTrue(os.path.isfile(os.path.join(results, "summary.md")))
            for skill, case in run_evals.load_cases():
                case_dir = os.path.join(results, skill, case["id"])
                with self.subTest(folder=folder, case=case["id"]):
                    for name in run_evals.run_names(case):
                        self.assertTrue(os.path.isfile(os.path.join(case_dir, name + ".md")), name)
                    saved = run_evals.load_json(os.path.join(case_dir, "grade.json"))
                    self.assertEqual(sorted(saved["conditions"]), sorted(run_evals.CONDITIONS))


if __name__ == "__main__":
    unittest.main()
