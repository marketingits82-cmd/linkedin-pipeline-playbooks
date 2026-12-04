#!/usr/bin/env python3
"""Copy shared code and data into each skill folder.

Each skill that uses shared files has a manifest at
shared/manifest.d/<skill>.json:

    {"files": ["scripts/validate.py", "data/banned-phrases.json",
               "references/linkedin-character-limits.json"]}

Sources and destinations:

    scripts/<path>          shared/scripts/<path>  -> claude-skills/<skill>/scripts/<path>
    data/<path>             shared/data/<path>     -> claude-skills/<skill>/data/<path>
    references/<name>.json  references/<name>.json -> claude-skills/<skill>/data/<name>.json

The scripts/ and data/ folders inside a skill are managed by this tool.
Files there that no manifest lists are removed by a sync and reported by
--check.

Usage:
    python3 tools/sync_shared.py           copy everything
    python3 tools/sync_shared.py --check   exit 1 if any copy is missing,
                                           different or stale

Exit codes: 0 ok, 1 copies out of date (--check), 2 invalid manifest.
"""

import argparse
import filecmp
import json
import os
import shutil
import sys

MANAGED_DIRS = ("scripts", "data")
IGNORED_NAMES = {"__pycache__", ".DS_Store"}


class ManifestError(Exception):
    pass


def default_root():
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def resolve(root, entry):
    """Return (source path, destination path relative to the skill)."""
    if not isinstance(entry, str) or not entry:
        raise ManifestError("each entry in 'files' must be a non-empty string")
    norm = entry.replace("\\", "/")
    parts = norm.split("/")
    if norm.startswith("/") or ".." in parts or "" in parts:
        raise ManifestError("invalid path: %r" % entry)
    head, rest = parts[0], parts[1:]
    if not rest:
        raise ManifestError("path needs a folder and a file: %r" % entry)
    if head in ("scripts", "data"):
        return os.path.join(root, "shared", head, *rest), os.path.join(head, *rest)
    if head == "references":
        if len(rest) != 1 or not rest[0].endswith(".json"):
            raise ManifestError("only top-level JSON files can come from references/: %r" % entry)
        return os.path.join(root, "references", rest[0]), os.path.join("data", rest[0])
    raise ManifestError("path must start with scripts/, data/ or references/: %r" % entry)


def load_manifests(root):
    """Return {skill: {relative destination: source path}}."""
    manifest_dir = os.path.join(root, "shared", "manifest.d")
    skills_dir = os.path.join(root, "claude-skills")
    result = {}
    if not os.path.isdir(manifest_dir):
        return result
    for name in sorted(os.listdir(manifest_dir)):
        if not name.endswith(".json"):
            continue
        skill = name[: -len(".json")]
        path = os.path.join(manifest_dir, name)
        where = os.path.relpath(path, root)
        if not os.path.isfile(os.path.join(skills_dir, skill, "SKILL.md")):
            raise ManifestError("%s: no skill folder claude-skills/%s/ with a SKILL.md" % (where, skill))
        try:
            with open(path, encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, ValueError) as exc:
            raise ManifestError("%s: cannot read JSON (%s)" % (where, exc))
        if not isinstance(data, dict) or not isinstance(data.get("files"), list):
            raise ManifestError("%s: expected an object with a 'files' list" % where)
        files = {}
        for entry in data["files"]:
            try:
                source, dest = resolve(root, entry)
            except ManifestError as exc:
                raise ManifestError("%s: %s" % (where, exc))
            if not os.path.isfile(source):
                raise ManifestError("%s: source not found: %s" % (where, os.path.relpath(source, root)))
            if dest in files:
                raise ManifestError("%s: two entries copy to %s" % (where, dest))
            files[dest] = source
        result[skill] = files
    return result


def managed_files(skill_dir):
    """Relative paths of every file currently in the skill's managed folders."""
    found = set()
    for managed in MANAGED_DIRS:
        base = os.path.join(skill_dir, managed)
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in IGNORED_NAMES]
            for filename in filenames:
                if filename in IGNORED_NAMES or filename.endswith(".pyc"):
                    continue
                full = os.path.join(dirpath, filename)
                found.add(os.path.relpath(full, skill_dir))
    return found


def plan(root):
    """Return a list of (action, skill, relative destination, source) to bring copies up to date."""
    manifests = load_manifests(root)
    skills_dir = os.path.join(root, "claude-skills")
    actions = []
    skills = sorted(
        d for d in (os.listdir(skills_dir) if os.path.isdir(skills_dir) else [])
        if os.path.isdir(os.path.join(skills_dir, d))
    )
    for skill in skills:
        skill_dir = os.path.join(skills_dir, skill)
        wanted = manifests.get(skill, {})
        present = managed_files(skill_dir)
        for dest in sorted(wanted):
            source = wanted[dest]
            target = os.path.join(skill_dir, dest)
            if dest not in present:
                actions.append(("missing", skill, dest, source))
            elif not filecmp.cmp(source, target, shallow=False):
                actions.append(("different", skill, dest, source))
        for dest in sorted(present - set(wanted)):
            actions.append(("stale", skill, dest, None))
    return actions


def remove_empty_dirs(skill_dir):
    for managed in MANAGED_DIRS:
        base = os.path.join(skill_dir, managed)
        for dirpath, _dirnames, _filenames in sorted(os.walk(base), key=lambda x: -len(x[0])):
            remaining = [n for n in os.listdir(dirpath) if n not in IGNORED_NAMES]
            if not remaining:
                shutil.rmtree(dirpath)


def apply(root, actions):
    skills_dir = os.path.join(root, "claude-skills")
    touched = set()
    for action, skill, dest, source in actions:
        target = os.path.join(skills_dir, skill, dest)
        if action == "stale":
            os.remove(target)
        else:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            shutil.copyfile(source, target)
        touched.add(skill)
    for skill in touched:
        remove_empty_dirs(os.path.join(skills_dir, skill))


def describe(action, skill, dest):
    path = "claude-skills/%s/%s" % (skill, dest.replace(os.sep, "/"))
    return {
        "missing": "missing copy: %s",
        "different": "copy differs from source: %s",
        "stale": "file not listed in any manifest: %s",
    }[action] % path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Copy shared/ files into skill folders.")
    parser.add_argument("--check", action="store_true", help="report out-of-date copies and exit 1 instead of copying")
    parser.add_argument("--root", default=default_root(), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    try:
        actions = plan(args.root)
    except ManifestError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    if args.check:
        for action, skill, dest, _source in actions:
            print(describe(action, skill, dest))
        if actions:
            print("Run: python3 tools/sync_shared.py", file=sys.stderr)
            return 1
        print("shared copies are up to date")
        return 0
    apply(args.root, actions)
    for action, skill, dest, _source in actions:
        verb = "removed" if action == "stale" else "copied"
        print("%s claude-skills/%s/%s" % (verb, skill, dest.replace(os.sep, "/")))
    if not actions:
        print("nothing to do")
    return 0


if __name__ == "__main__":
    sys.exit(main())
