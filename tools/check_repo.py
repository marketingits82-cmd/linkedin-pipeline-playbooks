#!/usr/bin/env python3
"""Automated checks for the rules in CONTRIBUTING.md.

Checks:
  links      every local Markdown link resolves
  todo       no unfinished-work tokens outside plan/ and inline code
  dashes     no em dashes or en dashes
  skills     every SKILL.md has frontmatter with name and description,
             the name matches the folder, and the body is under 500 lines
  limits     references/linkedin-character-limits.md and .json agree
  markers    references/placeholder-markers.md and .json agree, and skills
             use only canonical markers

Recorded eval outputs in evals/results/ are skipped, except summary.md:
they are kept exactly as the model wrote them.

Usage:
    python3 tools/check_repo.py

Exit codes: 0 no problems, 1 problems found.
"""

import argparse
import datetime
import json
import os
import re
import sys

TEXT_EXTENSIONS = {".md", ".json", ".py", ".yml", ".yaml", ".csv", ".txt", ".toml", ".cfg"}
TEXT_NAMES = {"LICENSE", "NOTICE", ".gitignore"}
SKIP_DIRS = {".git", "__pycache__", "node_modules"}
# Recorded eval outputs are kept exactly as the model wrote them, so the
# style rules do not apply to them. The summary in each folder is checked.
RECORDED_OUTPUT = "evals/results/"
DASHES = {chr(0x2013): "en dash", chr(0x2014): "em dash"}
# Built from parts so this file does not flag itself.
UNFINISHED = "TO" + "DO"
MAX_SKILL_BODY_LINES = 500

LINK_RE = re.compile(r"!?\[[^\]\n]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
INLINE_CODE_RE = re.compile(r"`+[^`\n]*`+")
MARKER_RE = re.compile(r"\[[A-Z][A-Z ]+\]")
NUMBER_RE = re.compile(r"\d[\d,]*")
ROW_ID_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|")


def default_root():
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def is_text(path):
    name = os.path.basename(path)
    return name in TEXT_NAMES or os.path.splitext(name)[1].lower() in TEXT_EXTENSIONS


def walk_files(root, start=""):
    base = os.path.join(root, start)
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for filename in sorted(filenames):
            full = os.path.join(dirpath, filename)
            if is_text(full):
                yield os.path.relpath(full, root).replace(os.sep, "/")


def read_lines(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as handle:
        return handle.read().splitlines()


def prose_lines(lines):
    """Yield (line number, text) for Markdown lines outside fenced code blocks."""
    fence = None
    for number, line in enumerate(lines, 1):
        stripped = line.lstrip()
        if fence:
            if stripped.startswith(fence):
                fence = None
            continue
        if stripped.startswith("```") or stripped.startswith("~~~"):
            fence = stripped[:3]
            continue
        yield number, line


def check_links(root, files):
    problems = []
    for rel in files:
        if not rel.endswith(".md"):
            continue
        folder = os.path.dirname(os.path.join(root, rel))
        for number, line in prose_lines(read_lines(root, rel)):
            for match in LINK_RE.finditer(INLINE_CODE_RE.sub("", line)):
                target = match.group(1)
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                    continue
                path = target.split("#", 1)[0].split("?", 1)[0]
                if not path:
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(folder, path))):
                    problems.append((rel, number, "broken local link: %s" % target))
    return problems


def check_unfinished(root, files):
    problems = []
    for rel in files:
        if rel.startswith("plan/"):
            continue
        for number, line in enumerate(read_lines(root, rel), 1):
            text = INLINE_CODE_RE.sub("", line) if rel.endswith(".md") else line
            if re.search(r"\b%s\b" % UNFINISHED, text):
                problems.append((rel, number, "unfinished-work marker %s" % UNFINISHED))
    return problems


def check_dashes(root, files):
    problems = []
    for rel in files:
        for number, line in enumerate(read_lines(root, rel), 1):
            for char, name in DASHES.items():
                if char in line:
                    problems.append((rel, number, "%s found; use a comma, colon, period, or hyphen" % name))
    return problems


def check_skills(root):
    problems = []
    skills_dir = os.path.join(root, "claude-skills")
    if not os.path.isdir(skills_dir):
        return problems
    for folder in sorted(os.listdir(skills_dir)):
        if not os.path.isdir(os.path.join(skills_dir, folder)):
            continue
        rel = "claude-skills/%s/SKILL.md" % folder
        if not os.path.isfile(os.path.join(root, rel)):
            problems.append(("claude-skills/%s" % folder, 0, "skill folder has no SKILL.md"))
            continue
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", folder):
            problems.append((rel, 0, "folder name must be lowercase and hyphenated"))
        lines = read_lines(root, rel)
        if not lines or lines[0].strip() != "---":
            problems.append((rel, 1, "missing YAML frontmatter"))
            continue
        try:
            end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
        except StopIteration:
            problems.append((rel, 1, "frontmatter is not closed with ---"))
            continue
        fields = {}
        for line in lines[1:end]:
            match = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
            if match:
                fields[match.group(1)] = match.group(2).strip().strip("'\"")
        for key in ("name", "description"):
            if not fields.get(key):
                problems.append((rel, 1, "frontmatter needs a non-empty %s" % key))
        if fields.get("name") and fields["name"] != folder:
            problems.append((rel, 2, "name %r does not match folder %r" % (fields["name"], folder)))
        body = len(lines) - end - 1
        if body >= MAX_SKILL_BODY_LINES:
            problems.append((rel, end + 1, "body has %d lines; keep it under %d" % (body, MAX_SKILL_BODY_LINES)))
    return problems


def load_json(root, rel, problems):
    try:
        with open(os.path.join(root, rel), encoding="utf-8") as handle:
            return json.load(handle)
    except FileNotFoundError:
        problems.append((rel, 0, "file not found"))
    except ValueError as exc:
        problems.append((rel, 0, "invalid JSON: %s" % exc))
    return None


def parse_number(cell):
    if "not documented" in cell.lower():
        return None
    match = NUMBER_RE.search(cell)
    return int(match.group(0).replace(",", "")) if match else "unparsed"


def check_limits(root):
    md_rel = "references/linkedin-character-limits.md"
    json_rel = "references/linkedin-character-limits.json"
    problems = []
    if not os.path.isfile(os.path.join(root, md_rel)):
        return problems
    data = load_json(root, json_rel, problems)
    if data is None:
        return problems
    fields = data.get("fields")
    if not isinstance(fields, dict):
        return [(json_rel, 0, "expected a 'fields' object")]
    lines = read_lines(root, md_rel)
    text = "\n".join(lines)

    date_match = re.search(r"^Last verified:\s*(.+)$", text, re.M)
    if date_match:
        try:
            md_date = datetime.datetime.strptime(date_match.group(1).strip(), "%B %d, %Y").date().isoformat()
            if md_date != data.get("last_verified"):
                problems.append((json_rel, 0, "last_verified %r does not match Markdown date %s" % (data.get("last_verified"), md_date)))
        except ValueError:
            problems.append((md_rel, 0, "cannot parse Last verified date"))
    else:
        problems.append((md_rel, 0, "missing 'Last verified:' line"))

    section = ""
    seen = set()
    for number, line in enumerate(lines, 1):
        if line.startswith("## "):
            section = line[3:].strip().lower()
            continue
        match = ROW_ID_RE.match(line)
        if not match:
            continue
        field_id = match.group(1)
        seen.add(field_id)
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if field_id not in fields:
            problems.append((md_rel, number, "field %s is missing from %s" % (field_id, json_rel)))
            continue
        entry = fields[field_id]
        expected_max = parse_number(cells[2]) if len(cells) > 2 else "unparsed"
        if expected_max == "unparsed":
            problems.append((md_rel, number, "cannot read the limit for %s" % field_id))
        elif entry.get("max") != expected_max:
            problems.append((json_rel, 0, "%s: max is %r in JSON but %r in Markdown" % (field_id, entry.get("max"), expected_max)))
        expected_status = "confirmed" if section.startswith("confirmed") else "to_verify"
        if entry.get("status") != expected_status:
            problems.append((json_rel, 0, "%s: status is %r in JSON but %r in Markdown" % (field_id, entry.get("status"), expected_status)))

    for field_id, entry in sorted(fields.items()):
        if field_id not in seen and "`%s`" % field_id not in text:
            problems.append((json_rel, 0, "field %s is not described in %s" % (field_id, md_rel)))
        if not isinstance(entry, dict):
            problems.append((json_rel, 0, "%s: expected an object" % field_id))
            continue
        if entry.get("status") not in ("confirmed", "to_verify"):
            problems.append((json_rel, 0, "%s: status must be confirmed or to_verify" % field_id))
        if entry.get("status") == "confirmed" and not entry.get("source"):
            problems.append((json_rel, 0, "%s: confirmed fields need a source" % field_id))
    return problems


def check_markers(root, files):
    md_rel = "references/placeholder-markers.md"
    json_rel = "references/placeholder-markers.json"
    problems = []
    if not os.path.isfile(os.path.join(root, md_rel)):
        return problems
    data = load_json(root, json_rel, problems)
    if data is None:
        return problems
    json_markers = {}
    for entry in data.get("markers", []):
        if not isinstance(entry, dict) or not isinstance(entry.get("blocking"), bool) or not entry.get("meaning"):
            problems.append((json_rel, 0, "each marker needs marker, blocking (true or false) and meaning"))
            continue
        json_markers[entry.get("marker")] = entry["blocking"]

    md_markers = {}
    section = ""
    for number, line in enumerate(read_lines(root, md_rel), 1):
        if line.startswith("## "):
            section = line[3:].strip().lower()
            continue
        if section != "canonical markers":
            continue
        match = ROW_ID_RE.match(line)
        if match:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            blocking = cells[2].lower() if len(cells) > 2 else ""
            if blocking not in ("yes", "no"):
                problems.append((md_rel, number, "blocking column must be Yes or No"))
                continue
            md_markers[match.group(1)] = blocking == "yes"

    if md_markers != json_markers:
        problems.append((json_rel, 0, "markers differ from %s: Markdown %s, JSON %s" % (md_rel, sorted(md_markers.items()), sorted(json_markers.items()))))

    canonical = set(md_markers) | set(json_markers)
    for rel in files:
        if not rel.startswith("claude-skills/"):
            continue
        for number, line in enumerate(read_lines(root, rel), 1):
            for marker in MARKER_RE.findall(line):
                if marker not in canonical:
                    problems.append((rel, number, "%s is not a canonical marker; see %s" % (marker, md_rel)))
    return problems


def is_recorded_output(rel):
    return rel.startswith(RECORDED_OUTPUT) and os.path.basename(rel) != "summary.md"


def run_checks(root):
    files = [rel for rel in walk_files(root) if not is_recorded_output(rel)]
    problems = []
    problems += check_links(root, files)
    problems += check_unfinished(root, files)
    problems += check_dashes(root, files)
    problems += check_skills(root)
    problems += check_limits(root)
    problems += check_markers(root, files)
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check the repository against CONTRIBUTING.md.")
    parser.add_argument("--root", default=default_root(), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    problems = run_checks(args.root)
    for rel, line, message in problems:
        location = "%s:%d" % (rel, line) if line else rel
        print("%s: %s" % (location, message))
    if problems:
        print("%d problem(s) found" % len(problems), file=sys.stderr)
        return 1
    print("repository checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
