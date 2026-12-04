#!/usr/bin/env python3
"""Score evaluations against a rubric, repeatably.

Claude chooses the level of each criterion and writes the evidence. This
script does the arithmetic, the tier, and the order of fixes, so the same
evaluation always gets the same result.

Usage:
    python3 score.py --rubric <rubric.json> --input <evaluation.json> [--weights <weights.json>] [--json]
    python3 score.py --rubric <rubric.json> --input -          (read the evaluation from stdin)

An evaluation:

    {
      "subject": "Dana Reyes (fictional), Controller at Northwind Parcel (fictional)",
      "rubric": "lead",
      "criteria": {
        "role_fit": {"level": 30, "evidence": "Title is Controller; owns the close process."}
      },
      "disqualifiers": [{"id": "competitor", "evidence": "Works at a close-software vendor."}]
    }

"level" is the points value of one of the criterion's levels. Every
criterion needs a level and non-empty evidence. "rubric" and
"disqualifiers" are optional. --input may also hold a list of evaluations
(batch mode); results come back sorted by tier (best first, disqualified
last), then by total, then in input order. Sorting by tier first keeps an
item capped by a gate below the items of the tier above it.

A weights file changes the relative weight of criteria for one user and is
recorded in the output:

    {"description": "Intent matters more for this campaign", "weights": {"intent": 1.5}}

Files: needs schema_lite.py next to this script. Validates the rubric with
rubric.schema.json when it is found in ../data/ (skill copy) or ../data/
relative to shared/scripts (repository).

Exit codes: 0 scored, 2 invalid rubric, weights, or evaluation.
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import schema_lite  # noqa: E402


class InputError(Exception):
    pass


def _num(value):
    """Round to two decimals and drop a trailing .0 for readability."""
    value = round(float(value), 2)
    return int(value) if value == int(value) else value


def find_schema():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "data", "rubric.schema.json")
    return os.path.normpath(path) if os.path.isfile(path) else None


def load_json_file(path, what):
    try:
        if path == "-":
            return json.load(sys.stdin)
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except OSError as exc:
        raise InputError("cannot read %s %s: %s" % (what, path, exc.strerror or exc))
    except ValueError as exc:
        raise InputError("%s %s is not valid JSON: %s" % (what, path, exc))


def check_rubric(rubric, schema=None):
    """Raise InputError if the rubric is unusable. Returns the rubric."""
    problems = []
    if schema is not None:
        try:
            problems += ["%s: %s" % e for e in schema_lite.validate(rubric, schema)]
        except schema_lite.SchemaError as exc:
            raise InputError("rubric schema is not supported: %s" % exc)
        if problems:
            raise InputError("invalid rubric:\n  " + "\n  ".join(problems))
    if not isinstance(rubric, dict) or not isinstance(rubric.get("criteria"), list) or not rubric["criteria"]:
        raise InputError("invalid rubric: needs a non-empty criteria list")

    ids = [c.get("id") for c in rubric["criteria"]]
    if len(set(ids)) != len(ids):
        problems.append("criterion ids must be unique")
    for criterion in rubric["criteria"]:
        cid = criterion.get("id")
        levels = criterion.get("levels") or []
        points = [level.get("points") for level in levels]
        if ("max_points" in criterion) == ("weight" in criterion):
            problems.append("%s: set exactly one of max_points or weight" % cid)
        if len(set(points)) != len(points):
            problems.append("%s: two levels have the same points" % cid)
        descriptors = [level.get("descriptor", "").strip().lower() for level in levels]
        if len(set(descriptors)) != len(descriptors):
            problems.append("%s: two levels have the same descriptor" % cid)
        if "max_points" in criterion and points and max(points) != criterion["max_points"]:
            problems.append("%s: highest level is %s but max_points is %s" % (cid, max(points), criterion["max_points"]))
        if points and min(points) != 0:
            problems.append("%s: the lowest level must be worth 0 points" % cid)

    tiers = rubric.get("tiers") or []
    names = [t.get("name") for t in tiers]
    if len(set(names)) != len(names):
        problems.append("tier names must be unique")
    if len({t.get("min_percent") for t in tiers}) != len(tiers):
        problems.append("two tiers have the same min_percent")
    if not any(t.get("min_percent") == 0 for t in tiers):
        problems.append("one tier must have min_percent 0")
    if rubric.get("disqualified_tier") and rubric["disqualified_tier"] not in names:
        problems.append("disqualified_tier %r is not a tier" % rubric["disqualified_tier"])
    dq_ids = [d.get("id") for d in rubric.get("hard_disqualifiers", [])]
    if len(set(dq_ids)) != len(dq_ids):
        problems.append("hard disqualifier ids must be unique")
    for gate in rubric.get("gates", []):
        if gate.get("criterion") not in ids:
            problems.append("gate refers to unknown criterion %r" % gate.get("criterion"))
        if gate.get("tier") not in names:
            problems.append("gate refers to unknown tier %r" % gate.get("tier"))
    for cid in rubric.get("fix_priority", []):
        if cid not in ids:
            problems.append("fix_priority refers to unknown criterion %r" % cid)
    if problems:
        raise InputError("invalid rubric:\n  " + "\n  ".join(problems))
    return rubric


def load_weights(path, rubric):
    if not path:
        return {"source": None, "description": None, "overrides": {}}
    data = load_json_file(path, "weights file")
    weights = data.get("weights") if isinstance(data, dict) else None
    if not isinstance(weights, dict) or not weights:
        raise InputError("weights file needs a non-empty 'weights' object")
    ids = {c["id"] for c in rubric["criteria"]}
    for cid, value in weights.items():
        if cid not in ids:
            raise InputError("weights file: unknown criterion %r" % cid)
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise InputError("weights file: weight for %r must be a number of at least 0" % cid)
    return {"source": path, "description": data.get("description"), "overrides": weights}


def criterion_factor(criterion, weights):
    base = criterion.get("weight", 1)
    return base * weights["overrides"].get(criterion["id"], 1)


def tier_rank(rubric):
    """Tier names from worst to best."""
    return [t["name"] for t in sorted(rubric["tiers"], key=lambda t: t["min_percent"])]


def score_one(rubric, evaluation, weights):
    if not isinstance(evaluation, dict):
        raise InputError("an evaluation must be a JSON object")
    if evaluation.get("rubric") not in (None, rubric["id"]):
        raise InputError("evaluation is for rubric %r, not %r" % (evaluation.get("rubric"), rubric["id"]))
    given = evaluation.get("criteria")
    if not isinstance(given, dict):
        raise InputError("evaluation needs a 'criteria' object keyed by criterion id")

    problems = []
    known = {c["id"] for c in rubric["criteria"]}
    for cid in given:
        if cid not in known:
            problems.append("unknown criterion %r" % cid)

    results = []
    for criterion in rubric["criteria"]:
        cid = criterion["id"]
        entry = given.get(cid)
        if not isinstance(entry, dict):
            problems.append("%s: missing; choose a level and give evidence" % cid)
            continue
        evidence = entry.get("evidence")
        if not isinstance(evidence, str) or not evidence.strip():
            problems.append("%s: no evidence; every level needs the observation that justifies it" % cid)
        levels = sorted(criterion["levels"], key=lambda level: level["points"])
        chosen = next((level for level in levels if level["points"] == entry.get("level") and not isinstance(entry.get("level"), bool)), None)
        if chosen is None:
            problems.append("%s: level %r is not one of %s" % (cid, entry.get("level"), [level["points"] for level in levels]))
            continue
        factor = criterion_factor(criterion, weights)
        points = chosen["points"] * factor
        max_points = levels[-1]["points"] * factor
        higher = [level for level in levels if level["points"] > chosen["points"]]
        results.append({
            "id": cid,
            "name": criterion["name"],
            "level": chosen["points"],
            "points": _num(points),
            "max_points": _num(max_points),
            "gap": _num(max_points - points),
            "descriptor": chosen["descriptor"],
            "evidence": evidence.strip() if isinstance(evidence, str) else evidence,
            "_next": higher[0] if higher else None,
            "_top": levels[-1],
        })

    disqualifiers = []
    declared = {d["id"]: d for d in rubric.get("hard_disqualifiers", [])}
    raw_dq = evaluation.get("disqualifiers", [])
    if not isinstance(raw_dq, list):
        problems.append("'disqualifiers' must be a list")
        raw_dq = []
    for item in raw_dq:
        did = item.get("id") if isinstance(item, dict) else None
        if did not in declared:
            problems.append("unknown disqualifier %r" % did)
            continue
        evidence = item.get("evidence")
        if not isinstance(evidence, str) or not evidence.strip():
            problems.append("disqualifier %s: no evidence" % did)
            continue
        disqualifiers.append({"id": did, "descriptor": declared[did]["descriptor"], "evidence": evidence.strip()})

    if problems:
        raise InputError("; ".join(problems))

    total = sum(r["points"] for r in results)
    max_total = sum(r["max_points"] for r in results)
    percent = 100.0 * total / max_total if max_total else 0.0

    by_threshold = sorted(rubric["tiers"], key=lambda t: t["min_percent"], reverse=True)
    tier = next(t["name"] for t in by_threshold if percent + 1e-9 >= t["min_percent"])
    reason = "score"
    rank = tier_rank(rubric)

    for gate in rubric.get("gates", []):
        result = next(r for r in results if r["id"] == gate["criterion"])
        if result["level"] <= gate["max_level_points"] and rank.index(gate["tier"]) < rank.index(tier):
            tier = gate["tier"]
            reason = "gate: %s" % (gate.get("reason") or gate["criterion"])

    if disqualifiers:
        tier = rubric.get("disqualified_tier") or rank[0]
        reason = "disqualifier: %s" % ", ".join(d["id"] for d in disqualifiers)

    priority = rubric.get("fix_priority", [])
    order = {c["id"]: i for i, c in enumerate(rubric["criteria"])}
    candidates = [r for r in results if r["gap"] > 0]
    candidates.sort(key=lambda r: (-r["gap"], priority.index(r["id"]) if r["id"] in priority else len(priority), order[r["id"]]))
    top_fixes = []
    for r in candidates[:3]:
        top_fixes.append({
            "id": r["id"],
            "name": r["name"],
            "gain": r["gap"],
            "current": r["descriptor"],
            "next_level": {"level": r["_next"]["points"], "descriptor": r["_next"]["descriptor"], "example": r["_next"]["example"]},
            "best_level": {"level": r["_top"]["points"], "descriptor": r["_top"]["descriptor"]},
        })
    for r in results:
        del r["_next"], r["_top"]

    return {
        "rubric": {"id": rubric["id"], "name": rubric["name"], "version": rubric["version"]},
        "subject": evaluation.get("subject"),
        "total": _num(total),
        "max_total": _num(max_total),
        "percent": round(percent, 1),
        "tier": tier,
        "tier_reason": reason,
        "disqualified": bool(disqualifiers),
        "disqualifiers": disqualifiers,
        "criteria": results,
        "top_fixes": top_fixes,
        "weights": weights,
    }


def score_batch(rubric, evaluations, weights):
    results, problems = [], []
    for index, evaluation in enumerate(evaluations, 1):
        try:
            result = score_one(rubric, evaluation, weights)
            result["input_index"] = index
            results.append(result)
        except InputError as exc:
            label = evaluation.get("subject") if isinstance(evaluation, dict) else None
            problems.append("evaluation %d%s: %s" % (index, " (%s)" % label if label else "", exc))
    if problems:
        raise InputError("\n".join(problems))
    best_first = list(reversed(tier_rank(rubric)))
    results.sort(key=lambda r: (r["disqualified"], best_first.index(r["tier"]), -r["total"], r["input_index"]))
    summary = {name: 0 for name in reversed(tier_rank(rubric))}
    for position, result in enumerate(results, 1):
        result["rank"] = position
        summary[result["tier"]] += 1
    return {
        "rubric": {"id": rubric["id"], "name": rubric["name"], "version": rubric["version"]},
        "count": len(results),
        "summary": summary,
        "weights": weights,
        "results": results,
    }


def format_one(result):
    lines = [
        "%s: %s / %s (%s%%), tier %s" % (result["subject"] or "Result", result["total"], result["max_total"], result["percent"], result["tier"]),
    ]
    if result["tier_reason"] != "score":
        lines.append("Tier set by %s" % result["tier_reason"])
    for d in result["disqualifiers"]:
        lines.append("Disqualified: %s (%s)" % (d["descriptor"], d["evidence"]))
    lines.append("")
    for r in result["criteria"]:
        lines.append("- %s: %s / %s. %s Evidence: %s" % (r["name"], r["points"], r["max_points"], r["descriptor"], r["evidence"]))
    if result["top_fixes"]:
        lines.append("")
        lines.append("Top fixes:")
        for i, fix in enumerate(result["top_fixes"], 1):
            lines.append("%d. %s (+%s possible). Next: %s" % (i, fix["name"], fix["gain"], fix["next_level"]["descriptor"]))
    if result["weights"]["source"]:
        lines.append("")
        lines.append("Custom weights from %s: %s" % (result["weights"]["source"], json.dumps(result["weights"]["overrides"], sort_keys=True)))
    return "\n".join(lines)


def format_batch(batch):
    lines = ["%s: %d scored. %s" % (batch["rubric"]["name"], batch["count"], ", ".join("%s %d" % kv for kv in batch["summary"].items())), ""]
    lines.append("| Rank | Subject | Score | Tier | Why | Top fix |")
    lines.append("|---:|---|---:|---|---|---|")
    for r in batch["results"]:
        why = r["tier_reason"] if r["tier_reason"] != "score" else "%s%%" % r["percent"]
        fix = r["top_fixes"][0]["name"] if r["top_fixes"] else ""
        subject = (r["subject"] or "evaluation %d" % r["input_index"]).replace("|", "/")
        lines.append("| %d | %s | %s | %s | %s | %s |" % (r["rank"], subject, r["total"], r["tier"], why, fix))
    if batch["weights"]["source"]:
        lines.append("")
        lines.append("Custom weights from %s: %s" % (batch["weights"]["source"], json.dumps(batch["weights"]["overrides"], sort_keys=True)))
    return "\n".join(lines)


def run(rubric_path, input_path, weights_path=None, schema_path=None):
    """Score and return the result object. Raises InputError on bad input."""
    rubric = load_json_file(rubric_path, "rubric")
    schema_path = schema_path or find_schema()
    schema = load_json_file(schema_path, "rubric schema") if schema_path else None
    check_rubric(rubric, schema)
    weights = load_weights(weights_path, rubric)
    data = load_json_file(input_path, "evaluation")
    if isinstance(data, list):
        if not data:
            raise InputError("the evaluation list is empty")
        return score_batch(rubric, data, weights)
    return score_one(rubric, data, weights)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Score evaluations against a rubric.")
    parser.add_argument("--rubric", required=True, help="rubric JSON file")
    parser.add_argument("--input", required=True, help="evaluation JSON file, a list of them, or - for stdin")
    parser.add_argument("--weights", help="optional weights file that changes criterion weights")
    parser.add_argument("--schema", help=argparse.SUPPRESS)
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = parser.parse_args(argv)
    try:
        result = run(args.rubric, args.input, args.weights, args.schema)
    except InputError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    elif "results" in result:
        print(format_batch(result))
    else:
        print(format_one(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
