#!/usr/bin/env python3
"""Run the skill evals: every case with the skills installed and without them.

Each run is a fresh, headless Claude Code session (`claude -p`) in its own
temporary folder with its own HOME, so no run can see another run, the
repository, or a real user profile. Both conditions get the same prompt,
the same files, and the same tools. The only difference is that the
"with_skill" workspace has every skill from claude-skills/ installed in
.claude/skills/.

Outputs go to evals/results/<date>/<skill>/<case id>/:
  with_skill.md, without_skill.md          final answer of each run, plus any
                                           file the run saved in its folder
  with_skill.json, without_skill.json      run facts: cost, turns, tools, skills used
  with_skill-2.*, without_skill-2.*        second run, for cases with "repeat": true

Existing outputs are kept, so an interrupted run can be resumed. Use
--force to run again.

Usage:
    python3 evals/run_evals.py                       # all cases, today's folder
    python3 evals/run_evals.py --skill linkedin-dm-writer --workers 2
    python3 evals/run_evals.py --dry-run             # list the runs only

Needs the `claude` command line and an account that can run it. Every run
costs money; --dry-run shows how many runs there are first.
"""

import argparse
import concurrent.futures
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

EVALS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(EVALS)
CASES = os.path.join(EVALS, "cases")
SKILLS = os.path.join(ROOT, "claude-skills")
PROFILE = os.path.join(ROOT, "shared", "data", "profile.example.json")

CONDITIONS = ("with_skill", "without_skill")
TOOLS = "Bash,Read,Write,Edit,Glob,Grep,Skill"
# Added to every prompt in both conditions: a headless run cannot ask questions.
SUFFIX = {
    "en": "\n\nI can't answer follow-up questions right now, so make reasonable assumptions and state them.",
    "es": "\n\nAhora no puedo responder preguntas, así que haz suposiciones razonables y dilas.",
}
# Variables that would point a run at the repository or the parent session.
DROP_ENV = ("CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD", "CLAUDE_ADDITIONAL_DIRECTORIES", "LINKEDIN_PROFILE")
PROFILE_NAME = "linkedin-profile.json"
MAX_SAVED_CHARS = 20000


def load_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def load_cases(skills=None, case_ids=None):
    """(skill, case) pairs from evals/cases/, filtered by skill and case id."""
    out = []
    for name in sorted(os.listdir(CASES)):
        if not name.endswith(".json"):
            continue
        data = load_json(os.path.join(CASES, name))
        if skills and data["skill"] not in skills:
            continue
        for case in data["cases"]:
            if case_ids and case["id"] not in case_ids:
                continue
            out.append((data["skill"], case))
    return out


def run_names(case):
    names = list(CONDITIONS)
    if case.get("repeat"):
        names += [c + "-2" for c in CONDITIONS]
    return names


def condition_of(run_name):
    return run_name.split("-", 1)[0]


def eval_profile():
    """The fictional example profile, without the flag that marks it as an example.

    Skills treat a profile marked fictional as an example and ignore it, so
    the eval copy drops the flag. The data stays the same fictional data.
    """
    profile = load_json(PROFILE)
    profile.pop("fictional", None)
    return profile


def full_prompt(case):
    return case["prompt"] + SUFFIX[case.get("language", "en")]


def prepare_workspace(base, case, condition):
    workspace, home = os.path.join(base, "ws"), os.path.join(base, "home")
    os.makedirs(workspace)
    os.makedirs(home)
    for name, content in sorted(case.get("files", {}).items()):
        with open(os.path.join(workspace, name), "w", encoding="utf-8") as handle:
            handle.write(content)
    if case.get("profile"):
        with open(os.path.join(workspace, PROFILE_NAME), "w", encoding="utf-8") as handle:
            json.dump(eval_profile(), handle, indent=2, ensure_ascii=False)
    if condition == "with_skill":
        target = os.path.join(workspace, ".claude", "skills")
        os.makedirs(target)
        for name in sorted(os.listdir(SKILLS)):
            if name.startswith("linkedin-") and os.path.isdir(os.path.join(SKILLS, name)):
                shutil.copytree(os.path.join(SKILLS, name), os.path.join(target, name),
                                ignore=shutil.ignore_patterns("__pycache__"))
    return workspace, home


def input_files(case):
    """Name and content of every file the workspace starts with."""
    files = dict(case.get("files", {}))
    if case.get("profile"):
        files[PROFILE_NAME] = json.dumps(eval_profile(), indent=2, ensure_ascii=False)
    return files


def saved_files(workspace, case, limit=MAX_SAVED_CHARS):
    """Files the run created or changed in its workspace, outside .claude/.

    Claude sometimes saves the deliverable to a file and only summarizes it
    in its reply. These files are kept with the answer so the judge sees
    what the user would have.
    """
    inputs = input_files(case)
    found = []
    for dirpath, dirnames, filenames in os.walk(workspace):
        dirnames[:] = sorted(d for d in dirnames if d != ".claude" and d != "__pycache__")
        for filename in sorted(filenames):
            path = os.path.join(dirpath, filename)
            rel = os.path.relpath(path, workspace).replace(os.sep, "/")
            try:
                with open(path, encoding="utf-8") as handle:
                    content = handle.read()
            except (UnicodeDecodeError, OSError):
                continue
            if rel in inputs and (content == inputs[rel] or rel == PROFILE_NAME):
                continue
            if len(content) > limit:
                content = content[:limit] + "\n[file cut at %d characters]" % limit
            found.append((rel, content))
    return found


def answer_text(result, files):
    text = result.rstrip() + "\n"
    if files:
        text += "\n---\n\n## Files saved by the run\n"
        for rel, content in files:
            text += "\n### %s\n\n````\n%s\n````\n" % (rel, content.rstrip())
    return text


def build_command(claude, prompt, model=None, budget=None):
    command = [claude, "-p", prompt, "--output-format", "stream-json", "--verbose",
               "--tools", TOOLS, "--allowedTools", TOOLS, "--no-session-persistence"]
    if model:
        command += ["--model", model]
    if budget:
        command += ["--max-budget-usd", str(budget)]
    return command


def child_env(home):
    env = {k: v for k, v in os.environ.items() if k not in DROP_ENV}
    env["HOME"] = home
    return env


def short(value, limit=160):
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    return text if len(text) <= limit else text[:limit] + "..."


def parse_stream(lines):
    """Facts about one run from its stream-json lines."""
    facts = {"result": "", "model": None, "cost_usd": None, "num_turns": None, "duration_s": None,
             "is_error": False, "tool_calls": [], "skills_invoked": [], "scripts_run": []}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            event = json.loads(line)
        except ValueError:
            continue
        kind = event.get("type")
        if kind == "system" and event.get("subtype") == "init":
            facts["model"] = event.get("model")
        elif kind == "assistant":
            for block in event.get("message", {}).get("content", []):
                if block.get("type") != "tool_use":
                    continue
                name, data = block.get("name"), block.get("input", {})
                facts["tool_calls"].append({"tool": name, "input": short(data)})
                if name == "Skill" and data.get("skill") not in facts["skills_invoked"]:
                    facts["skills_invoked"].append(data.get("skill"))
                if name == "Bash":
                    for script in ("profile.py", "validate.py", "score.py", "read_linkedin.py"):
                        if script in data.get("command", "") and script not in facts["scripts_run"]:
                            facts["scripts_run"].append(script)
        elif kind == "result":
            facts["result"] = event.get("result") or ""
            facts["cost_usd"] = event.get("total_cost_usd")
            facts["num_turns"] = event.get("num_turns")
            facts["is_error"] = bool(event.get("is_error"))
            if event.get("duration_ms") is not None:
                facts["duration_s"] = round(event["duration_ms"] / 1000.0, 1)
    return facts


def run_one(skill, case, run_name, out_dir, args):
    case_dir = os.path.join(out_dir, skill, case["id"])
    answer_path = os.path.join(case_dir, run_name + ".md")
    if os.path.exists(answer_path) and not args.force:
        return run_name, case["id"], "kept"
    os.makedirs(case_dir, exist_ok=True)
    condition = condition_of(run_name)
    started = time.time()
    with tempfile.TemporaryDirectory(prefix="linkedin-eval-") as base:
        workspace, home = prepare_workspace(base, case, condition)
        command = build_command(args.claude, full_prompt(case), args.model, args.budget)
        try:
            proc = subprocess.run(command, cwd=workspace, env=child_env(home), capture_output=True,
                                  text=True, timeout=args.timeout)
            lines, stderr, code = proc.stdout.splitlines(), proc.stderr, proc.returncode
        except subprocess.TimeoutExpired as exc:
            out = exc.stdout or ""
            lines = (out.decode("utf-8", "replace") if isinstance(out, bytes) else out).splitlines()
            stderr, code = "timeout after %ss" % args.timeout, None
        files = saved_files(workspace, case)
    facts = parse_stream(lines)
    facts["files_saved"] = [rel for rel, _ in files]
    facts.update({"skill": skill, "case": case["id"], "run": run_name, "condition": condition,
                  "exit_code": code, "wall_s": round(time.time() - started, 1)})
    if code != 0 or not facts["result"]:
        facts["error"] = short(stderr.strip() or "no result", 600)
    with open(os.path.join(case_dir, run_name + ".json"), "w", encoding="utf-8") as handle:
        json.dump(facts, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    if facts["result"] and code == 0:
        with open(answer_path, "w", encoding="utf-8") as handle:
            handle.write(answer_text(facts["result"], files))
        return run_name, case["id"], "done"
    return run_name, case["id"], "failed: " + facts.get("error", "")


def claude_version(claude):
    try:
        return subprocess.run([claude, "--version"], capture_output=True, text=True, timeout=60).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


def write_config(out_dir, args, jobs):
    """Record how the folder was produced. A later partial run (--case, --skill)
    into the same folder keeps the first record."""
    if os.path.exists(os.path.join(out_dir, "run-config.json")):
        return
    config = {
        "date": os.path.basename(out_dir.rstrip(os.sep)),
        "claude_version": claude_version(args.claude),
        "model": args.model or "default",
        "tools": TOOLS,
        "prompt_suffix": SUFFIX,
        "skills_installed_with_skill": sorted(n for n in os.listdir(SKILLS) if n.startswith("linkedin-")),
        "runs": len(jobs),
    }
    with open(os.path.join(out_dir, "run-config.json"), "w", encoding="utf-8") as handle:
        json.dump(config, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", help="results folder (default: evals/results/<today>)")
    parser.add_argument("--skill", action="append", help="only this skill (repeatable)")
    parser.add_argument("--case", action="append", help="only this case id (repeatable)")
    parser.add_argument("--run", action="append", choices=["with_skill", "without_skill", "with_skill-2", "without_skill-2"],
                        help="only this run of each case (repeatable)")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--model", help="model for every run (default: the CLI default)")
    parser.add_argument("--budget", type=float, default=4.0, help="maximum USD per run")
    parser.add_argument("--timeout", type=int, default=1200, help="seconds per run")
    parser.add_argument("--claude", default="claude", help="path to the claude command")
    parser.add_argument("--force", action="store_true", help="run again even if an output exists")
    parser.add_argument("--dry-run", action="store_true", help="list the runs and stop")
    args = parser.parse_args(argv)

    out_dir = args.out or os.path.join(EVALS, "results", datetime.date.today().isoformat())
    jobs = [(skill, case, name) for skill, case in load_cases(args.skill, args.case) for name in run_names(case)
            if not args.run or name in args.run]
    if args.dry_run:
        for skill, case, name in jobs:
            print("%s  %s  %s" % (skill, case["id"], name))
        print("%d runs" % len(jobs))
        return 0
    if shutil.which(args.claude) is None:
        print("error: the claude command was not found", file=sys.stderr)
        return 2
    os.makedirs(out_dir, exist_ok=True)
    write_config(out_dir, args, jobs)
    failures = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(run_one, skill, case, name, out_dir, args) for skill, case, name in jobs]
        for done, future in enumerate(concurrent.futures.as_completed(futures), 1):
            name, case_id, status = future.result()
            failures += status.startswith("failed")
            print("[%d/%d] %s %s: %s" % (done, len(jobs), case_id, name, status), flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
