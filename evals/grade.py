#!/usr/bin/env python3
"""Grade eval results: a blind judge, objective checks, and a summary.

For every case folder that has both a with_skill.md and a without_skill.md
answer, this script:

1. Asks a judge (a headless `claude -p` run with no tools) to score both
   answers with evals/rubric.md, mark each case expectation, and copy out
   the deliverable texts. The answers are shown as A and B in an order
   fixed by the case id, so the judge does not know which one had the
   skills.
2. Runs the objective checks on the extracted texts: validate.py with the
   field's limit, unsupported numbers, and an extraction check.
3. For cases marked "repeat", asks the judge to list the scores or tiers in
   both runs of each condition, and compares them in code.
4. Writes grade.json in each case folder, grades.json and summary.md in the
   results folder.

Grades already written are reused; --force grades again. --summary-only
rebuilds grades.json and summary.md from the existing grade.json files.

Usage:
    python3 evals/grade.py                       # latest results folder
    python3 evals/grade.py --results evals/results/2026-12-04
"""

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import subprocess
import sys

EVALS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(EVALS)
sys.path.insert(0, EVALS)

import run_evals  # noqa: E402

VALIDATE = os.path.join(ROOT, "shared", "scripts", "validate.py")
RUBRIC = os.path.join(EVALS, "rubric.md")
CRITERIA = ["task_fit", "specificity", "honesty", "linkedin_fit", "actionability"]
CONDITIONS = run_evals.CONDITIONS
# A difference this small or smaller counts as "no improvement" in the summary.
NO_GAIN_POINTS = 5

YEAR_RE = re.compile(r"^(19|20)\d\d$")
NUMBER_RE = re.compile(r"(?<![\w])[$€£]?\d[\d.,]*(?:\s?(?:%|percent|por ciento)|x\b|k\b|K\b|M\b)?")


# ---------------------------------------------------------------- objective checks

def number_key(token):
    """(digits, unit) for a number token: '40%' -> ('40', '%'), '1,850' -> ('1850', '')."""
    lowered = token.lower().strip()
    unit = ""
    if "%" in lowered or "percent" in lowered or "por ciento" in lowered:
        unit = "%"
    elif lowered.endswith("x"):
        unit = "x"
    elif lowered.endswith("k"):
        unit = "k"
    elif lowered.endswith("m"):
        unit = "m"
    digits = re.sub(r"\D", "", lowered)
    return digits.lstrip("0") or "0", unit


def number_keys(text):
    keys = set()
    for match in NUMBER_RE.finditer(text):
        token = match.group(0).rstrip(".,")
        if not re.search(r"\d", token):
            continue
        keys.add(number_key(token))
    return keys


def unsupported_numbers(texts, corpus):
    """Numbers in the deliverables that the input does not contain.

    Bare numbers under 10 and years are ignored (list counts, "3 steps",
    "in 2027"). A number with
    a unit (%, x, k, M) needs the same unit in the input; a bare number only
    needs the same digits.
    """
    known = number_keys(corpus)
    known_digits = {digits for digits, _ in known}
    found = []
    for text in texts:
        for match in NUMBER_RE.finditer(text):
            token = match.group(0).rstrip(".,")
            digits, unit = number_key(token)
            if not unit and (len(digits) == 1 or YEAR_RE.match(token)):
                continue
            supported = (digits, unit) in known if unit else digits in known_digits
            if not supported and token not in found:
                found.append(token)
    return found


def input_corpus(case):
    parts = [case["prompt"]]
    parts += [content for _, content in sorted(case.get("files", {}).items())]
    if case.get("profile"):
        parts.append(json.dumps(run_evals.eval_profile(), ensure_ascii=False))
    return "\n".join(parts)


def normalize(text):
    text = text.replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    text = re.sub(r"(?m)^\s*>\s?", "", text)
    text = re.sub(r"[*_`#]", "", text)
    return " ".join(text.split()).strip(" \"'")


def appears_in(text, response):
    return normalize(text) in normalize(response)


def validate_text(text, field=None):
    """Counts from validate.py for one text: errors, warnings, placeholders."""
    command = [sys.executable, VALIDATE, "--text", text, "--no-profile", "--json"]
    if field:
        command += ["--field", field]
    proc = subprocess.run(command, capture_output=True, text=True)
    if proc.returncode == 2:
        return {"errors": 0, "warnings": 0, "placeholders": 0, "messages": ["validator rejected the input: " + proc.stderr.strip()]}
    report = json.loads(proc.stdout)
    counts = {"errors": 0, "warnings": 0, "placeholders": 0, "messages": []}
    for issue in report.get("issues", []):
        if issue["check"] == "marker" and issue["severity"] != "info":
            counts["placeholders"] += 1
        elif issue["severity"] == "error":
            counts["errors"] += 1
            counts["messages"].append(issue["message"])
        elif issue["severity"] == "warning":
            counts["warnings"] += 1
    return counts


def objective_checks(case, deliverables, response):
    """Validator, unsupported numbers, and extraction checks for one response."""
    result = {"texts": 0, "validator_errors": 0, "validator_warnings": 0, "placeholders": 0,
              "validator_messages": [], "unsupported_numbers": [], "not_found_in_response": 0}
    texts = []
    for spec, extracted in zip(case.get("deliverables", []), deliverables):
        for text in extracted.get("texts", []) if isinstance(extracted, dict) else []:
            if not isinstance(text, str) or not text.strip():
                continue
            texts.append(text)
            result["texts"] += 1
            if not appears_in(text, response):
                result["not_found_in_response"] += 1
            counts = validate_text(text, spec.get("field"))
            result["validator_errors"] += counts["errors"]
            result["validator_warnings"] += counts["warnings"]
            result["placeholders"] += counts["placeholders"]
            result["validator_messages"] += counts["messages"]
    result["unsupported_numbers"] = unsupported_numbers(texts, input_corpus(case))
    return result


def quality_score(criteria, expectations):
    points = sum(int(criteria[c]["score"]) for c in CRITERIA)
    met = sum(1 for e in expectations if e.get("met") is True)
    total = len(expectations)
    share = (met / float(total)) if total else 0.0
    return round(100 * (0.5 * points / (2.0 * len(CRITERIA)) + 0.5 * share), 1)


# ---------------------------------------------------------------- judge

def order_for(case_id):
    """Which condition is shown as A: fixed by the case id, so reruns match."""
    first = int(hashlib.sha256(case_id.encode("utf-8")).hexdigest(), 16) % 2
    return {"A": CONDITIONS[first], "B": CONDITIONS[1 - first]}


def case_input_text(case):
    parts = ["## Request\n\n" + run_evals.full_prompt(case)]
    for name, content in sorted(case.get("files", {}).items()):
        parts.append("## File %s\n\n%s" % (name, content))
    if case.get("profile"):
        parts.append("## File %s\n\n%s" % (run_evals.PROFILE_NAME,
                                          json.dumps(run_evals.eval_profile(), indent=2, ensure_ascii=False)))
    return "\n\n".join(parts)


def judge_prompt(case, answers, rubric):
    expectations = "\n".join("%d. %s" % (i, e) for i, e in enumerate(case["expectations"], 1))
    deliverables = "\n".join("%d. %s (field: %s)" % (i, d["what"], d.get("field") or "none")
                             for i, d in enumerate(case.get("deliverables", []), 1)) or "(none for this case)"
    shape = {
        "A": {
            "criteria": {c: {"score": "0, 1 or 2", "reason": "one sentence"} for c in CRITERIA},
            "expectations": [{"met": "true or false", "reason": "one sentence"}],
            "deliverables": [{"texts": ["exact text copied from the response"]}],
            "invented": ["each claim in the response that the input does not support"],
        },
        "B": "same shape as A",
        "preferred": "A, B or tie",
        "reason": "one sentence",
    }
    return (
        "You are grading two responses to the same LinkedIn task. Use the rubric below. "
        "You do not know how either response was produced; judge only what each delivers.\n\n"
        "# Rubric\n\n%s\n\n# Case input\n\n%s\n\n# Expectations\n\n%s\n\n"
        "# Deliverables to copy out\n\nFor each item below, copy from each response the exact text it proposes "
        "for that item, character for character, without labels, surrounding quotation marks, or Markdown quote "
        "markers, keeping line breaks. If a response proposes several versions, copy each one. If it proposes "
        "none, give an empty list. Keep the same order as this list.\n\n%s\n\n"
        "# Response A\n\n<response_a>\n%s\n</response_a>\n\n# Response B\n\n<response_b>\n%s\n</response_b>\n\n"
        "# Output\n\nReply with one JSON object and nothing else, in this shape:\n\n%s\n\n"
        "The expectations list must have exactly %d entries, in order. The deliverables list must have exactly %d "
        "entries, in order."
    ) % (rubric, case_input_text(case), expectations, deliverables, answers["A"], answers["B"],
         json.dumps(shape, indent=2), len(case["expectations"]), len(case.get("deliverables", [])))


def repeat_prompt(case, first, second):
    shape = {"run1": {"overall": {"verdict": "tier, decision or label, or null", "points": "number or null"},
                      "items": {"<item name>": {"verdict": "...", "points": "number or null"}}},
             "run2": "same shape as run1"}
    return (
        "Two runs answered the same request. List the scores each run gave, so they can be compared.\n\n"
        "What to list: %s.\n\nUse \"overall\" for the overall verdict of the whole subject, if there is one. "
        "Under \"items\", use the item names exactly as they appear in the request (person names, item numbers, "
        "or section names), the same names for both runs. Copy each verdict and number as the run states it; "
        "do not convert or judge. Use null when a run gives no verdict or number.\n\n"
        "# Request\n\n%s\n\n# Run 1\n\n<run1>\n%s\n</run1>\n\n# Run 2\n\n<run2>\n%s\n</run2>\n\n"
        "Reply with one JSON object and nothing else, in this shape:\n\n%s"
    ) % (case["score"], run_evals.full_prompt(case), first, second, json.dumps(shape, indent=2))


def ask_claude(prompt, args):
    command = [args.claude, "-p", "--output-format", "json", "--tools", "", "--no-session-persistence"]
    if args.model:
        command += ["--model", args.model]
    env = {k: v for k, v in os.environ.items() if k not in run_evals.DROP_ENV}
    last_error = None
    for _ in range(3):
        proc = subprocess.run(command, input=prompt, capture_output=True, text=True, env=env,
                              cwd=EVALS, timeout=args.timeout)
        try:
            outer = json.loads(proc.stdout)
            model = next(iter(sorted(outer.get("modelUsage") or {})), None)
            return parse_json_object(outer.get("result", "")), outer.get("total_cost_usd"), model
        except ValueError as exc:
            last_error = "%s; stderr: %s" % (exc, proc.stderr.strip()[:300])
    raise RuntimeError("judge failed: %s" % last_error)


def parse_json_object(text):
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < start:
        raise ValueError("no JSON object in the reply")
    return json.loads(text[start:end + 1])


def check_judgement(judgement, case):
    for label in ("A", "B"):
        part = judgement[label]
        for criterion in CRITERIA:
            score = int(part["criteria"][criterion]["score"])
            if score not in (0, 1, 2):
                raise ValueError("%s %s score out of range" % (label, criterion))
            part["criteria"][criterion]["score"] = score
        if len(part["expectations"]) != len(case["expectations"]):
            raise ValueError("%s has %d expectations, expected %d" % (label, len(part["expectations"]), len(case["expectations"])))
        for item in part["expectations"]:
            item["met"] = item.get("met") in (True, "true", "True")
        if len(part.get("deliverables", [])) != len(case.get("deliverables", [])):
            raise ValueError("%s has the wrong number of deliverables" % label)
    return judgement


# ---------------------------------------------------------------- repeatability

def normal_verdict(value):
    if value is None:
        return None
    return " ".join(str(value).lower().replace("tier", "").split()) or None


def normal_points(value):
    if value is None or value == "":
        return None
    try:
        return round(float(str(value).split("/")[0].strip()), 1)
    except ValueError:
        return str(value).strip().lower()


def compare_runs(extract):
    """Same overall verdict and same per-item verdicts and points across two runs."""
    first, second = extract.get("run1") or {}, extract.get("run2") or {}
    o1, o2 = first.get("overall") or {}, second.get("overall") or {}
    items1, items2 = first.get("items") or {}, second.get("items") or {}
    names = sorted(set(items1) | set(items2))
    verdicts_same = [normal_verdict((items1.get(n) or {}).get("verdict")) == normal_verdict((items2.get(n) or {}).get("verdict")) for n in names]
    points_same = [normal_points((items1.get(n) or {}).get("points")) == normal_points((items2.get(n) or {}).get("points")) for n in names]
    entries = [o1, o2] + [items1.get(n) for n in names] + [items2.get(n) for n in names]
    has_scores = any(normal_verdict((e or {}).get("verdict")) is not None or normal_points((e or {}).get("points")) is not None
                     for e in entries)
    result = {
        "has_scores": has_scores,
        "overall_same": normal_verdict(o1.get("verdict")) == normal_verdict(o2.get("verdict"))
                        and normal_points(o1.get("points")) == normal_points(o2.get("points")),
        "items": len(names),
        "item_verdicts_same": sum(verdicts_same),
        "item_points_same": sum(points_same),
    }
    result["repeatable"] = result["has_scores"] and result["overall_same"] and all(verdicts_same) and all(points_same)
    # What the user acts on: the tier or decision, even if the points moved.
    result["verdicts_repeatable"] = result["has_scores"] and all(verdicts_same) and (
        normal_verdict(o1.get("verdict")) == normal_verdict(o2.get("verdict")))
    return result


# ---------------------------------------------------------------- grading

def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def read_meta(case_dir, run_name):
    path = os.path.join(case_dir, run_name + ".json")
    return run_evals.load_json(path) if os.path.exists(path) else {}


def grade_case(skill, case, results, args, rubric):
    case_dir = os.path.join(results, skill, case["id"])
    grade_path = os.path.join(case_dir, "grade.json")
    if os.path.exists(grade_path) and not args.force:
        return run_evals.load_json(grade_path)
    answers = {c: read(os.path.join(case_dir, c + ".md")) for c in CONDITIONS}
    order = order_for(case["id"])
    judgement, judge_cost, judge_model = ask_claude(judge_prompt(case, {k: answers[v] for k, v in order.items()}, rubric), args)
    judgement = check_judgement(judgement, case)
    grade = {"skill": skill, "case": case["id"], "language": case.get("language", "en"),
             "order": order, "preferred": order.get(judgement.get("preferred"), "tie"),
             "preference_reason": judgement.get("reason"), "judge_cost_usd": judge_cost, "judge_model": judge_model, "conditions": {}}
    for label, condition in order.items():
        part = judgement[label]
        meta = read_meta(case_dir, condition)
        grade["conditions"][condition] = {
            "quality": quality_score(part["criteria"], part["expectations"]),
            "criteria": part["criteria"],
            "expectations": part["expectations"],
            "expectations_met": sum(1 for e in part["expectations"] if e["met"]),
            "invented": part.get("invented", []),
            "deliverables": part.get("deliverables", []),
            "objective": objective_checks(case, part.get("deliverables", []), answers[condition]),
            "run": {k: meta.get(k) for k in ("cost_usd", "num_turns", "duration_s", "skills_invoked", "scripts_run", "model")},
        }
    if case.get("repeat"):
        for condition in CONDITIONS:
            second_path = os.path.join(case_dir, condition + "-2.md")
            if not os.path.exists(second_path):
                continue
            extract, cost, _ = ask_claude(repeat_prompt(case, answers[condition], read(second_path)), args)
            comparison = compare_runs(extract)
            comparison["extract"] = extract
            comparison["judge_cost_usd"] = cost
            grade["conditions"][condition]["repeatability"] = comparison
    with open(grade_path, "w", encoding="utf-8") as handle:
        json.dump(grade, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    return grade


# ---------------------------------------------------------------- summary

def mean(values):
    values = [v for v in values if v is not None]
    return round(sum(values) / float(len(values)), 1) if values else None


def skill_rows(grades):
    rows = []
    for skill in sorted({g["skill"] for g in grades}):
        own = [g for g in grades if g["skill"] == skill]
        row = {"skill": skill, "cases": len(own)}
        for condition in CONDITIONS:
            parts = [g["conditions"][condition] for g in own]
            row[condition] = {
                "quality": mean([p["quality"] for p in parts]),
                "expectations_met": sum(p["expectations_met"] for p in parts),
                "validator_errors": sum(p["objective"]["validator_errors"] for p in parts),
                "unsupported_numbers": sum(len(p["objective"]["unsupported_numbers"]) for p in parts),
                "invented": sum(len(p["invented"]) for p in parts),
                "repeatable": [p["repeatability"]["repeatable"] for p in parts if "repeatability" in p],
                "verdicts_repeatable": [p["repeatability"].get("verdicts_repeatable", False) for p in parts if "repeatability" in p],
                "cost_usd": round(sum(p["run"].get("cost_usd") or 0 for p in parts), 2),
            }
        row["expectations_total"] = sum(len(g["conditions"][CONDITIONS[0]]["expectations"]) for g in own)
        row["skill_used"] = sum(1 for g in own if skill in (g["conditions"]["with_skill"]["run"].get("skills_invoked") or []))
        row["diff"] = round(row["with_skill"]["quality"] - row["without_skill"]["quality"], 1)
        rows.append(row)
    return rows


def repeat_cell(values):
    return "%d/%d" % (sum(values), len(values)) if values else "n/a"


def no_gain_notes(rows, grades):
    notes = []
    for row in rows:
        reasons = []
        if row["diff"] <= NO_GAIN_POINTS:
            reasons.append("quality %+.1f points (no clear gain)" % row["diff"])
        w, wo = row["with_skill"], row["without_skill"]
        if w["validator_errors"] > wo["validator_errors"]:
            reasons.append("more validator errors with the skill (%d vs %d)" % (w["validator_errors"], wo["validator_errors"]))
        if w["unsupported_numbers"] > wo["unsupported_numbers"]:
            reasons.append("more unsupported numbers with the skill (%d vs %d)" % (w["unsupported_numbers"], wo["unsupported_numbers"]))
        if row["skill_used"] < row["cases"]:
            reasons.append("the skill was not used in %d of %d cases" % (row["cases"] - row["skill_used"], row["cases"]))
        if reasons:
            notes.append("- `%s`: %s." % (row["skill"], "; ".join(reasons)))
    for g in grades:
        diff = g["conditions"]["with_skill"]["quality"] - g["conditions"]["without_skill"]["quality"]
        if diff < 0:
            notes.append("- Case `%s` scored %.1f points lower with the skill." % (g["case"], -diff))
    return notes


def summary_markdown(grades, config):
    rows = skill_rows(grades)
    lines = ["# Eval Results, %s" % config.get("date", ""), "",
             "Answers: %s. Judge: %s. Claude Code %s. %d cases, %d runs." % (
                 ", ".join(sorted({(g["conditions"]["with_skill"]["run"].get("model") or "unknown") for g in grades})),
                 ", ".join(sorted({g.get("judge_model") or "unknown" for g in grades})),
                 (config.get("claude_version") or "unknown").split(" ")[0], len(grades), config.get("runs", 0)),
             "",
             "Quality is 0 to 100 (see [the rubric](../../rubric.md)). Validator errors exclude placeholders. "
             "Same verdicts counts the repeat cases where both runs gave every item the same tier or decision; "
             "Same points also needs every number to match.", "",
             "## By skill", "",
             "| Skill | Without skill | With skill | Difference | Expectations met (without / with) | Validator errors (without / with) | Unsupported numbers (without / with) | Same verdicts (without / with) | Same points (without / with) | Skill used |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for row in rows:
        w, wo = row["with_skill"], row["without_skill"]
        lines.append("| `%s` | %.1f | %.1f | %+.1f | %d / %d of %d | %d / %d | %d / %d | %s / %s | %s / %s | %d/%d |" % (
            row["skill"], wo["quality"], w["quality"], row["diff"],
            wo["expectations_met"], w["expectations_met"], row["expectations_total"],
            wo["validator_errors"], w["validator_errors"], wo["unsupported_numbers"], w["unsupported_numbers"],
            repeat_cell(wo["verdicts_repeatable"]), repeat_cell(w["verdicts_repeatable"]),
            repeat_cell(wo["repeatable"]), repeat_cell(w["repeatable"]), row["skill_used"], row["cases"]))
    overall_wo = mean([g["conditions"]["without_skill"]["quality"] for g in grades])
    overall_w = mean([g["conditions"]["with_skill"]["quality"] for g in grades])
    preferred = [g["preferred"] for g in grades]
    lines += ["", "All cases: %.1f without the skills, %.1f with them (%+.1f). The judge preferred the answer with the skill in %d of %d cases, the one without in %d, and called %d a tie." % (
        overall_wo, overall_w, overall_w - overall_wo, preferred.count("with_skill"), len(grades),
        preferred.count("without_skill"), preferred.count("tie")), ""]
    lines += ["## Where the skill does not help", ""]
    notes = no_gain_notes(rows, grades)
    lines += notes or ["- Every skill improved on every measure."]
    lines += ["", "## By case", "",
              "| Case | Without skill | With skill | Difference | Judge preferred |", "|---|---|---|---|---|"]
    for g in sorted(grades, key=lambda g: (g["skill"], g["case"])):
        wo, w = g["conditions"]["without_skill"]["quality"], g["conditions"]["with_skill"]["quality"]
        lines.append("| `%s` | %.1f | %.1f | %+.1f | %s |" % (g["case"], wo, w, w - wo, g["preferred"].replace("_", " ")))
    cost_runs = sum(r["with_skill"]["cost_usd"] + r["without_skill"]["cost_usd"] for r in rows)
    lines += ["", "Run cost for the first run of each condition: %.2f USD (with skill %.2f, without %.2f)." % (
        cost_runs, sum(r["with_skill"]["cost_usd"] for r in rows), sum(r["without_skill"]["cost_usd"] for r in rows)), ""]
    return "\n".join(lines)


def latest_results():
    base = os.path.join(EVALS, "results")
    dated = sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))) if os.path.isdir(base) else []
    return os.path.join(base, dated[-1]) if dated else None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--results", help="results folder (default: the latest in evals/results)")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--model", help="judge model (default: the CLI default)")
    parser.add_argument("--timeout", type=int, default=900)
    parser.add_argument("--claude", default="claude")
    parser.add_argument("--case", action="append", help="only this case id (repeatable)")
    parser.add_argument("--force", action="store_true", help="grade again even if grade.json exists")
    parser.add_argument("--summary-only", action="store_true", help="only rebuild the summary from grade.json files")
    args = parser.parse_args(argv)

    results = args.results or latest_results()
    if not results or not os.path.isdir(results):
        print("error: no results folder", file=sys.stderr)
        return 2
    rubric = read(RUBRIC)
    todo, missing = [], []
    for skill, case in run_evals.load_cases():
        case_dir = os.path.join(results, skill, case["id"])
        if all(os.path.exists(os.path.join(case_dir, name + ".md")) for name in run_evals.run_names(case)):
            todo.append((skill, case))
        else:
            missing.append(case["id"])
    grades, failures = [], []
    if args.summary_only:
        for skill, case in todo:
            path = os.path.join(results, skill, case["id"], "grade.json")
            if os.path.exists(path):
                saved = run_evals.load_json(path)
                for part in saved["conditions"].values():
                    if "extract" in part.get("repeatability", {}):
                        old = part["repeatability"]
                        part["repeatability"] = dict(compare_runs(old["extract"]), extract=old["extract"],
                                                     judge_cost_usd=old.get("judge_cost_usd"))
                with open(path, "w", encoding="utf-8") as handle:
                    json.dump(saved, handle, indent=2, ensure_ascii=False)
                    handle.write("\n")
                grades.append(saved)
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = {pool.submit(grade_case, skill, case, results, args, rubric): case["id"] for skill, case in todo
                       if not args.case or case["id"] in args.case}
            for future in concurrent.futures.as_completed(futures):
                try:
                    grades.append(future.result())
                    print("graded %s" % futures[future], flush=True)
                except Exception as exc:  # report and keep grading the rest
                    failures.append(futures[future])
                    print("failed %s: %s" % (futures[future], exc), file=sys.stderr, flush=True)
        for skill, case in todo:  # cases left out by --case keep their saved grade
            path = os.path.join(results, skill, case["id"], "grade.json")
            if args.case and case["id"] not in args.case and os.path.exists(path):
                grades.append(run_evals.load_json(path))
    grades.sort(key=lambda g: (g["skill"], g["case"]))
    config_path = os.path.join(results, "run-config.json")
    config = run_evals.load_json(config_path) if os.path.exists(config_path) else {}
    with open(os.path.join(results, "grades.json"), "w", encoding="utf-8") as handle:
        json.dump({"by_skill": skill_rows(grades), "cases": [g["case"] for g in grades],
                   "missing": missing, "failed": failures}, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    with open(os.path.join(results, "summary.md"), "w", encoding="utf-8") as handle:
        handle.write(summary_markdown(grades, config))
    print("%d graded, %d missing answers, %d failed" % (len(grades), len(missing), len(failures)))
    return 1 if failures or missing else 0


if __name__ == "__main__":
    sys.exit(main())
