"""Tests for shared/scripts/profile.py."""

import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from helpers import DATA, REPO, SCRIPTS, load_json

SCRIPT = os.path.join(SCRIPTS, "profile.py")

# Load by path: "profile" is also a standard library module.
_spec = importlib.util.spec_from_file_location("linkedin_profile_tool", SCRIPT)
profile_tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(profile_tool)
EXAMPLE = os.path.join(DATA, "profile.example.json")


class TempDirTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.cwd = os.path.join(self.tmp, "work")
        self.home = os.path.join(self.tmp, "home")
        os.makedirs(self.cwd)
        os.makedirs(os.path.join(self.home, ".claude"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, path, content):
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(content if isinstance(content, str) else json.dumps(content))
        return path

    def run_cli(self, *args, env_profile=None):
        env = {"PATH": os.environ.get("PATH", ""), "HOME": self.home}
        if env_profile is not None:
            env["LINKEDIN_PROFILE"] = env_profile
        proc = subprocess.run([sys.executable, SCRIPT] + list(args), cwd=self.cwd, env=env,
                              capture_output=True, text=True)
        return proc.returncode, proc.stdout, proc.stderr

    def run_json(self, *args, **kwargs):
        code, out, err = self.run_cli(*(list(args) + ["--json"]), **kwargs)
        return code, json.loads(out) if out.strip() else None, err


class ModuleCheck(unittest.TestCase):
    def test_imports_the_shared_script(self):
        self.assertEqual(os.path.dirname(os.path.abspath(profile_tool.__file__)), SCRIPTS)


class LocateTest(TempDirTest):
    def test_no_profile(self):
        code, data, _ = self.run_json("locate")
        self.assertEqual(code, 1)
        self.assertFalse(data["found"])
        self.assertEqual(len(data["searched"]), 2)

    def test_lookup_order(self):
        home_file = self.write(os.path.join(self.home, ".claude", "linkedin-profile.json"), {"schema_version": 1})
        code, data, _ = self.run_json("locate")
        self.assertEqual((code, data["path"]), (0, home_file))
        local_file = self.write(os.path.join(self.cwd, "linkedin-profile.json"), {"schema_version": 1})
        code, data, _ = self.run_json("locate")
        self.assertEqual((code, data["path"], data["source"]), (0, local_file, "current directory"))
        env_file = self.write(os.path.join(self.tmp, "custom.json"), {"schema_version": 1})
        code, data, _ = self.run_json("locate", env_profile=env_file)
        self.assertEqual(data["path"], env_file)
        self.assertIn("LINKEDIN_PROFILE", data["source"])

    def test_env_pointing_nowhere_is_not_ignored(self):
        self.write(os.path.join(self.cwd, "linkedin-profile.json"), {"schema_version": 1})
        code, data, _ = self.run_json("locate", env_profile=os.path.join(self.tmp, "missing.json"))
        self.assertEqual(code, 1)
        self.assertFalse(data["found"])

    def test_lookup_matches_the_schema_documentation(self):
        order = load_json(DATA, "profile.schema.json")["x-lookup-order"]
        self.assertIn("LINKEDIN_PROFILE", order[0])
        self.assertIn("./linkedin-profile.json", order[1])
        self.assertIn("~/.claude/linkedin-profile.json", order[2])


class CheckTest(TempDirTest):
    def test_valid_profile(self):
        code, data, _ = self.run_json("check", "--profile", EXAMPLE)
        self.assertEqual(code, 0)
        self.assertTrue(data["valid"])
        self.assertEqual(data["missing"], [])
        self.assertTrue(any("fictional" in w for w in data["warnings"]))

    def test_missing_fields(self):
        path = self.write(os.path.join(self.cwd, "linkedin-profile.json"), {
            "schema_version": 1,
            "company": {"name": "Acme Widgets (fictional)", "offer": ""},
            "icp": {"roles": ["Controller"], "triggers": []},
        })
        code, data, _ = self.run_json("check")
        self.assertEqual(code, 0)
        self.assertEqual(data["path"], path)
        self.assertTrue(data["valid"])
        self.assertIn("company.offer", data["missing"])
        self.assertIn("icp.triggers", data["missing"])
        self.assertIn("proof", data["missing"])
        self.assertNotIn("company.name", data["missing"])
        self.assertNotIn("icp.roles", data["missing"])
        self.assertNotIn("schema_version", data["missing"])

    def test_schema_errors(self):
        self.write(os.path.join(self.cwd, "linkedin-profile.json"), {
            "schema_version": 1,
            "proof": [{"claim": "Doubled revenue", "type": "rumor", "source": "x", "permission": "public"}],
            "nickname": "x",
        })
        code, data, _ = self.run_json("check")
        self.assertEqual(code, 1)
        self.assertFalse(data["valid"])
        paths = [e["path"] for e in data["errors"]]
        self.assertTrue(any("proof" in p for p in paths), paths)
        self.assertTrue(any("nickname" in e["message"] or "nickname" in e["path"] for e in data["errors"]))

    def test_broken_json(self):
        self.write(os.path.join(self.cwd, "linkedin-profile.json"), '{"schema_version": 1,,}')
        code, out, err = self.run_cli("check")
        self.assertEqual(code, 2)
        self.assertIn("not valid JSON", err)

    def test_no_profile(self):
        code, out, err = self.run_cli("check")
        self.assertEqual(code, 1)
        self.assertIn("no profile found", err)
        self.assertIn("profile.py init", err)

    def test_proof_warnings(self):
        self.write(os.path.join(self.cwd, "linkedin-profile.json"), {
            "schema_version": 1,
            "proof": [{"claim": "Client list", "type": "client", "source": "CRM", "permission": "private"}],
        })
        code, data, _ = self.run_json("check")
        self.assertEqual(code, 0)
        self.assertTrue(any("verified_on" in w for w in data["warnings"]))
        self.assertTrue(any("private" in w for w in data["warnings"]))


class GetTest(TempDirTest):
    def test_get_parts(self):
        code, data, err = self.run_json("get", "icp", "--profile", EXAMPLE)
        self.assertEqual(code, 0)
        self.assertEqual(data, load_json(EXAMPLE)["icp"])
        self.assertIn("fictional", err)
        code, data, _ = self.run_json("get", "voice.examples", "--profile", EXAMPLE)
        self.assertEqual(len(data), 2)
        code, data, _ = self.run_json("get", "proof.0.claim", "--profile", EXAMPLE)
        self.assertIn("12 to 5", data)

    def test_text_output_of_a_string_is_plain(self):
        code, out, _ = self.run_cli("get", "company.name", "--profile", EXAMPLE)
        self.assertEqual((code, out.strip()), (0, "Lumen Ledger (fictional example)"))

    def test_missing_path(self):
        self.write(os.path.join(self.cwd, "linkedin-profile.json"), {"schema_version": 1, "icp": {"roles": []}})
        self.assertEqual(self.run_cli("get", "icp.roles")[0], 1)
        self.assertEqual(self.run_cli("get", "voice")[0], 1)

    def test_no_profile_and_broken_json(self):
        self.assertEqual(self.run_cli("get", "icp")[0], 1)
        self.write(os.path.join(self.cwd, "linkedin-profile.json"), "not json")
        self.assertEqual(self.run_cli("get", "icp")[0], 2)


class MissingTest(TempDirTest):
    def test_complete_profile(self):
        code, data, _ = self.run_json("missing", "--for", "linkedin-lead-scorer", "--profile", EXAMPLE)
        self.assertEqual(code, 0)
        self.assertEqual(data["missing_required"], [])

    def test_partial_profile(self):
        self.write(os.path.join(self.cwd, "linkedin-profile.json"), {
            "schema_version": 1, "icp": {"roles": ["Controller"], "company_sizes": ["51-200"]},
        })
        code, data, _ = self.run_json("missing", "--for", "linkedin-lead-scorer")
        self.assertEqual(code, 1)
        self.assertEqual(data["missing_required"], ["icp.company_types", "icp.disqualifiers"])
        self.assertIn("icp.triggers", data["missing_recommended"])

    def test_no_profile_lists_everything(self):
        code, data, _ = self.run_json("missing", "--for", "linkedin-dm-writer")
        self.assertEqual(code, 1)
        self.assertFalse(data["profile_found"])
        self.assertEqual(data["missing_required"], ["icp.roles", "company.main_outcome"])

    def test_skill_with_no_required_fields(self):
        code, data, _ = self.run_json("missing", "--for", "linkedin-connection-request-writer")
        self.assertEqual(code, 0)
        self.assertTrue(data["missing_recommended"])

    def test_unknown_skill(self):
        code, out, err = self.run_cli("missing", "--for", "linkedin-unknown")
        self.assertEqual(code, 2)
        self.assertIn("unknown skill", err)


class RequirementsFileTest(unittest.TestCase):
    def setUp(self):
        self.requirements = load_json(DATA, "profile-requirements.json")["skills"]
        self.paths = set(profile_tool.field_paths(load_json(DATA, "profile.schema.json")))

    def test_every_skill_is_listed(self):
        skills = sorted(d for d in os.listdir(os.path.join(REPO, "claude-skills"))
                        if os.path.isfile(os.path.join(REPO, "claude-skills", d, "SKILL.md")))
        self.assertEqual(sorted(self.requirements), skills)

    def test_every_path_exists_in_the_schema(self):
        for skill, needs in self.requirements.items():
            for path in needs["required"] + needs.get("recommended", []):
                self.assertIn(path, self.paths, "%s: %s" % (skill, path))

    def test_no_duplicates(self):
        for skill, needs in self.requirements.items():
            listed = needs["required"] + needs.get("recommended", [])
            self.assertEqual(len(listed), len(set(listed)), skill)


class InitTest(TempDirTest):
    def test_creates_an_empty_valid_profile(self):
        target = os.path.join(self.tmp, "new", "linkedin-profile.json")
        code, data, _ = self.run_json("init", "--path", target)
        self.assertEqual(code, 0)
        self.assertTrue(data["created"])
        created = load_json(target)
        self.assertEqual(created["schema_version"], 1)
        self.assertNotIn("fictional", created)
        text = json.dumps(created)
        self.assertNotIn("Lumen", text)
        self.assertNotIn("example.com", text)
        self.assertNotIn("Controller", text)
        code, data, _ = self.run_json("check", "--profile", target)
        self.assertEqual(code, 0)
        self.assertTrue(data["valid"])
        self.assertIn("icp.roles", data["missing"])
        self.assertIn("proof", data["missing"])

    def test_default_path_is_current_directory(self):
        code, _, _ = self.run_cli("init")
        self.assertEqual(code, 0)
        self.assertTrue(os.path.isfile(os.path.join(self.cwd, "linkedin-profile.json")))

    def test_never_overwrites(self):
        target = self.write(os.path.join(self.cwd, "linkedin-profile.json"), '{"keep": "me"}')
        code, out, err = self.run_cli("init")
        self.assertEqual(code, 1)
        self.assertIn("never overwrites", err)
        with open(target, encoding="utf-8") as handle:
            self.assertEqual(handle.read(), '{"keep": "me"}')


class PruneTest(unittest.TestCase):
    def test_prune(self):
        self.assertEqual(
            profile_tool.prune({"a": "", "b": [], "c": {"d": " "}, "e": [{"f": ""}, "x"], "g": 0, "h": False}),
            {"e": ["x"], "g": 0, "h": False},
        )


class InProcessTest(unittest.TestCase):
    def test_main_locate_with_explicit_profile(self):
        out = io.StringIO()
        with redirect_stdout(out), redirect_stderr(io.StringIO()):
            code = profile_tool.main(["locate", "--profile", EXAMPLE, "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out.getvalue())["path"], EXAMPLE)


if __name__ == "__main__":
    unittest.main()
