import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import sync_shared  # noqa: E402


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


class SyncSharedTest(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        write(self.root, "claude-skills/demo-skill/SKILL.md", "---\nname: demo-skill\n---\n")
        write(self.root, "claude-skills/other-skill/SKILL.md", "---\nname: other-skill\n---\n")
        write(self.root, "shared/scripts/tool.py", "print('tool')\n")
        write(self.root, "shared/data/rubrics/lead.json", "{}\n")
        write(self.root, "references/limits.json", "{\"fields\": {}}\n")

    def tearDown(self):
        shutil.rmtree(self.root)

    def run_tool(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = sync_shared.main(list(args) + ["--root", self.root])
        return code, out.getvalue() + err.getvalue()

    def manifest(self, skill, files):
        write(self.root, "shared/manifest.d/%s.json" % skill, json.dumps({"files": files}))

    def skill_path(self, *parts):
        return os.path.join(self.root, "claude-skills", "demo-skill", *parts)

    def test_no_manifests(self):
        self.assertEqual(self.run_tool("--check")[0], 0)
        self.assertEqual(self.run_tool()[0], 0)

    def test_sync_then_check(self):
        self.manifest("demo-skill", ["scripts/tool.py", "data/rubrics/lead.json", "references/limits.json"])
        code, output = self.run_tool("--check")
        self.assertEqual(code, 1)
        self.assertIn("missing copy", output)
        self.assertEqual(self.run_tool()[0], 0)
        self.assertTrue(os.path.isfile(self.skill_path("scripts", "tool.py")))
        self.assertTrue(os.path.isfile(self.skill_path("data", "rubrics", "lead.json")))
        self.assertTrue(os.path.isfile(self.skill_path("data", "limits.json")))
        self.assertFalse(os.path.exists(os.path.join(self.root, "claude-skills", "other-skill", "scripts")))
        self.assertEqual(self.run_tool("--check")[0], 0)

    def test_edited_copy_fails_check(self):
        self.manifest("demo-skill", ["scripts/tool.py"])
        self.run_tool()
        write(self.root, "claude-skills/demo-skill/scripts/tool.py", "print('edited')\n")
        code, output = self.run_tool("--check")
        self.assertEqual(code, 1)
        self.assertIn("differs", output)
        self.run_tool()
        self.assertEqual(self.run_tool("--check")[0], 0)

    def test_stale_copy_is_removed(self):
        self.manifest("demo-skill", ["scripts/tool.py"])
        self.run_tool()
        os.remove(os.path.join(self.root, "shared/manifest.d/demo-skill.json"))
        code, output = self.run_tool("--check")
        self.assertEqual(code, 1)
        self.assertIn("not listed", output)
        self.run_tool()
        self.assertFalse(os.path.exists(self.skill_path("scripts")))
        self.assertEqual(self.run_tool("--check")[0], 0)

    def test_invalid_manifests(self):
        cases = [
            ["../secret.py"],
            ["other/tool.py"],
            ["scripts/missing.py"],
            ["references/nested/limits.json"],
            ["scripts/tool.py", "scripts/tool.py"],
            [7],
        ]
        for files in cases:
            with self.subTest(files=files):
                self.manifest("demo-skill", files)
                self.assertEqual(self.run_tool()[0], 2)

    def test_manifest_for_unknown_skill(self):
        self.manifest("no-such-skill", ["scripts/tool.py"])
        self.assertEqual(self.run_tool("--check")[0], 2)

    def test_broken_json_manifest(self):
        write(self.root, "shared/manifest.d/demo-skill.json", "{not json")
        self.assertEqual(self.run_tool()[0], 2)


if __name__ == "__main__":
    unittest.main()
