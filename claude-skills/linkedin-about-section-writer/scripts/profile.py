#!/usr/bin/env python3
"""Find, check, and read the user's shared LinkedIn profile.

The profile (linkedin-profile.json) holds the ICP, voice, proof, and call
to action once, so skills stop asking for them. Its format is
profile.schema.json.

Usage:
    python3 profile.py locate
    python3 profile.py check
    python3 profile.py get <path>            for example icp, proof, voice.examples, proof.0.claim
    python3 profile.py missing --for <skill>
    python3 profile.py init [--path <file>]

Add --json for JSON output and --profile <file> to skip the lookup.

Lookup order (the first that is set or exists wins):
    1. The path in the LINKEDIN_PROFILE environment variable. If it is set
       and the file does not exist, the lookup stops there: an explicit
       setting is never silently ignored.
    2. ./linkedin-profile.json in the current working directory.
    3. ~/.claude/linkedin-profile.json.

Empty values ("", [], {}) count as missing, not as invalid, so a profile
fresh from init passes check and lists every field as missing.

Exit codes:
    0  done; for check, the profile is valid; for missing, nothing required is missing
    1  no profile found, profile does not match the schema, path not present,
       required fields missing, or init refused to overwrite a file
    2  invalid input: broken JSON, unknown skill, or bad arguments

Files: needs schema_lite.py next to this script and, in ../data/,
profile.schema.json, profile.example.json, and profile-requirements.json.
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import schema_lite  # noqa: E402

PROFILE_NAME = "linkedin-profile.json"
ENV_VAR = "LINKEDIN_PROFILE"
META_FIELDS = {"schema_version", "fictional", "updated_on"}


class InputError(Exception):
    """Invalid input: exit code 2."""


class Problem(Exception):
    """A blocking problem: exit code 1."""


def data_path(name):
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.normpath(os.path.join(here, "..", "data", name))


def load_data(name):
    path = data_path(name)
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except OSError as exc:
        raise InputError("cannot read %s next to this script: %s" % (name, exc.strerror or exc))
    except ValueError as exc:
        raise InputError("%s is not valid JSON: %s" % (name, exc))


def candidates(env=None, cwd=None, home=None):
    """Return the lookup list as (path, source) pairs, in order."""
    env = os.environ if env is None else env
    cwd = os.getcwd() if cwd is None else cwd
    home = os.path.expanduser("~") if home is None else home
    if env.get(ENV_VAR):
        return [(os.path.abspath(os.path.expanduser(env[ENV_VAR])), "%s environment variable" % ENV_VAR)]
    return [
        (os.path.join(cwd, PROFILE_NAME), "current directory"),
        (os.path.join(home, ".claude", PROFILE_NAME), "~/.claude"),
    ]


def locate(env=None, cwd=None, home=None, explicit=None):
    """Return {"path", "source", "found", "searched"}."""
    if explicit:
        pairs = [(os.path.abspath(explicit), "--profile option")]
    else:
        pairs = candidates(env, cwd, home)
    for path, source in pairs:
        if os.path.isfile(path):
            return {"found": True, "path": path, "source": source, "searched": [p for p, _ in pairs]}
    return {"found": False, "path": None, "source": None, "searched": [p for p, _ in pairs]}


def not_found_message(found):
    return "no profile found. Looked in: %s. Create one with: profile.py init" % ", ".join(found["searched"])


def read_profile(path):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            return json.load(handle)
    except OSError as exc:
        raise InputError("cannot read profile %s: %s" % (path, exc.strerror or exc))
    except ValueError as exc:
        raise InputError("profile %s is not valid JSON: %s" % (path, exc))


def prune(value):
    """Drop empty strings, lists, and objects, recursively."""
    if isinstance(value, dict):
        out = {}
        for key, item in value.items():
            item = prune(item)
            if item not in ("", [], {}, None):
                out[key] = item
        return out
    if isinstance(value, list):
        items = [prune(item) for item in value]
        return [item for item in items if item not in ("", [], {}, None)]
    if isinstance(value, str):
        return value.strip() and value
    return value


def field_paths(schema):
    """Dotted paths of the fields a user fills in, from the schema."""
    paths = []

    def walk(node, prefix):
        for key, sub in node.get("properties", {}).items():
            if not prefix and key in META_FIELDS:
                continue
            path = prefix + key
            if sub.get("type") == "object" and "properties" in sub:
                walk(sub, path + ".")
            else:
                paths.append(path)

    walk(schema, "")
    return paths


def lookup(data, path):
    """Return (True, value) for a dotted path, or (False, None)."""
    node = data
    for part in path.split("."):
        if isinstance(node, dict) and part in node:
            node = node[part]
        elif isinstance(node, list) and part.isdigit() and int(part) < len(node):
            node = node[int(part)]
        else:
            return False, None
    return True, node


def is_missing(data, path):
    present, value = lookup(data, path)
    return not present or value in ("", [], {}, None)


def check_profile(data, schema):
    pruned = prune(data) if isinstance(data, dict) else data
    errors = [{"path": p, "message": m} for p, m in schema_lite.validate(pruned, schema)]
    missing = [p for p in field_paths(schema) if is_missing(pruned if isinstance(pruned, dict) else {}, p)]
    warnings = []
    if isinstance(pruned, dict):
        if pruned.get("fictional"):
            warnings.append("this is a fictional example profile; skills must not use its data as the user's")
        for index, item in enumerate(pruned.get("proof", []) if isinstance(pruned.get("proof"), list) else []):
            if isinstance(item, dict) and not item.get("verified_on"):
                warnings.append("proof.%d has no verified_on date" % index)
            if isinstance(item, dict) and item.get("permission") == "private":
                warnings.append("proof.%d is private: skills may use it for judgment but never publish it" % index)
    return {"valid": not errors, "errors": errors, "missing": missing, "warnings": warnings}


def skeleton(value, key=None):
    """An empty profile with the example's shape and none of its data."""
    if key == "schema_version":
        return value
    if isinstance(value, dict):
        return {k: skeleton(v, k) for k, v in value.items() if k != "fictional"}
    if isinstance(value, list):
        if value and isinstance(value[0], dict):
            return [skeleton(value[0])]
        return []
    if isinstance(value, bool):
        return False
    return ""


def require_profile(args):
    found = locate(explicit=args.profile)
    if not found["found"]:
        raise Problem(not_found_message(found))
    return found, read_profile(found["path"])


def cmd_locate(args):
    found = locate(explicit=args.profile)
    text = ("Profile: %s (from %s)" % (found["path"], found["source"])) if found["found"] else not_found_message(found)
    return (0 if found["found"] else 1), found, text


def cmd_check(args):
    found, data = require_profile(args)
    result = check_profile(data, load_data("profile.schema.json"))
    result = dict({"path": found["path"], "source": found["source"]}, **result)
    lines = ["Profile: %s (from %s)" % (found["path"], found["source"]),
             "Valid: %s" % ("yes" if result["valid"] else "no")]
    for error in result["errors"]:
        lines.append("  error at %s: %s" % (error["path"], error["message"]))
    lines.append("Missing (%d): %s" % (len(result["missing"]), ", ".join(result["missing"]) or "none"))
    for warning in result["warnings"]:
        lines.append("Warning: %s" % warning)
    return (0 if result["valid"] else 1), result, "\n".join(lines)


def cmd_get(args):
    found, data = require_profile(args)
    schema = load_data("profile.schema.json")
    pruned = prune(data) if isinstance(data, dict) else {}
    if schema_lite.validate(pruned, schema):
        print("warning: the profile does not match the schema; run profile.py check", file=sys.stderr)
    present, value = lookup(pruned, args.path)
    if not present:
        raise Problem("%s is not in the profile %s" % (args.path, found["path"]))
    if pruned.get("fictional"):
        print("warning: this is a fictional example profile, not the user's data", file=sys.stderr)
    text = value if isinstance(value, str) else json.dumps(value, indent=2, ensure_ascii=False)
    return 0, value, text


def cmd_missing(args):
    requirements = load_data("profile-requirements.json")["skills"]
    if args.skill not in requirements:
        raise InputError("unknown skill %r. Known skills: %s" % (args.skill, ", ".join(sorted(requirements))))
    needs = requirements[args.skill]
    found = locate(explicit=args.profile)
    data = {}
    if found["found"]:
        raw = read_profile(found["path"])
        data = prune(raw) if isinstance(raw, dict) else {}
    result = {
        "skill": args.skill,
        "path": found["path"],
        "profile_found": found["found"],
        "missing_required": [p for p in needs["required"] if is_missing(data, p)],
        "missing_recommended": [p for p in needs.get("recommended", []) if is_missing(data, p)],
    }
    lines = ["Skill: %s" % args.skill,
             ("Profile: %s" % found["path"]) if found["found"] else "Profile: none found; every field is missing",
             "Missing required (%d): %s" % (len(result["missing_required"]), ", ".join(result["missing_required"]) or "none"),
             "Missing recommended (%d): %s" % (len(result["missing_recommended"]), ", ".join(result["missing_recommended"]) or "none")]
    return (1 if result["missing_required"] else 0), result, "\n".join(lines)


def cmd_init(args):
    path = os.path.abspath(os.path.expanduser(args.path))
    if os.path.exists(path):
        raise Problem("%s already exists; init never overwrites a file" % path)
    profile = skeleton(load_data("profile.example.json"))
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    try:
        with open(path, "x", encoding="utf-8") as handle:
            json.dump(profile, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
    except FileExistsError:
        raise Problem("%s already exists; init never overwrites a file" % path)
    result = {"path": path, "created": True}
    return 0, result, "Created an empty profile at %s. Fill it in, then run: profile.py check" % path


def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON instead of text")
    common.add_argument("--profile", help="use this profile file instead of the lookup order")
    parser = argparse.ArgumentParser(description="Find, check, and read the shared LinkedIn profile.")
    sub = parser.add_subparsers(dest="command")
    sub.required = True
    sub.add_parser("locate", parents=[common], help="say which profile file is used")
    sub.add_parser("check", parents=[common], help="validate the profile and list missing fields")
    get = sub.add_parser("get", parents=[common], help="print one part of the profile")
    get.add_argument("path", help="dotted path, such as icp, proof, voice.examples")
    missing = sub.add_parser("missing", parents=[common], help="list fields a skill needs that are missing")
    missing.add_argument("--for", dest="skill", required=True, help="skill folder name, such as linkedin-lead-scorer")
    init = sub.add_parser("init", parents=[common], help="create an empty profile")
    init.add_argument("--path", default=PROFILE_NAME, help="where to write it (default: ./%s)" % PROFILE_NAME)
    return parser


COMMANDS = {"locate": cmd_locate, "check": cmd_check, "get": cmd_get, "missing": cmd_missing, "init": cmd_init}


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        code, result, text = COMMANDS[args.command](args)
    except InputError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    except Problem as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}, indent=2, ensure_ascii=False))
        else:
            print(str(exc), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else text)
    return code


if __name__ == "__main__":
    sys.exit(main())
