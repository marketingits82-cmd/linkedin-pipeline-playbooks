#!/usr/bin/env python3
"""Check LinkedIn copy before it is delivered.

Checks, in order:
    1. limit           length against linkedin-character-limits.json
    2. see_more        whether the opening idea fits before the See more cut
    3. banned_phrase   empty phrases from banned-phrases.json, with a suggestion
    4. marker          unresolved placeholder markers and fill-in slots
    5. unverified_proof  numbers and possible client names missing from the
                       user's profile proof list (only when a profile is found).
                       Years, bare numbers under 10, list numbering, and
                       numbers in the profile's cta.action are not flagged.

Usage:
    python3 validate.py --field post --file draft.txt
    python3 validate.py --field profile_headline --text "I help ..."
    python3 validate.py --input fields.json      {"company_page_tagline": "...", "company_page_description": "..."}
    python3 validate.py --file draft.txt          (no --field: content checks only, no length check)

Options:
    --lang en|es|all    banned-phrase lists to use. Default: all, so a
                        Spanish draft is checked even when the profile says en.
    --profile <file>    profile for the proof check. Default lookup: the
                        LINKEDIN_PROFILE environment variable, then
                        ./linkedin-profile.json, then ~/.claude/linkedin-profile.json.
    --no-profile        skip the proof check.
    --key-phrase <text> the main idea that must appear before the See more cut.
    --json              JSON output.

How characters are counted: every character counts, including spaces,
punctuation, and line breaks (a Windows line break counts once).
LinkedIn does not document how emoji count. Browser counters usually count
UTF-16 code units, where most emoji count as 2 and combined emoji (flags,
skin tones, families) count as more. The validator counts both Unicode code
points and UTF-16 units and checks the limit against the larger number, so
text that passes here is not cut by the live counter.

Fields whose max is null in the limits file get no length check. Fields
with status to_verify get a warning, because their limit is a working
value. The See more check runs only for fields whose limits entry has a
see_more_cut value; when the reference has none, the check is skipped and
reported as skipped.

Severity: error blocks delivery, warning must be shown to the user, info is
for the record. Exit codes: 0 no errors, 1 at least one error, 2 invalid
input.

Files: banned-phrases.json, linkedin-character-limits.json, and
placeholder-markers.json in ../data/ (skill copy), or in shared/data/ and
references/ (repository).
"""

import argparse
import json
import os
import re
import sys

FLAGS = re.IGNORECASE | re.UNICODE
SEVERITY_ORDER = {"error": 0, "warning": 1, "info": 2}
UPPER_MARKER = re.compile(r"\[[A-Z][A-Z ]+\]")
FILL_IN_SLOT = re.compile(r"\[[a-z][^\[\]\n]{0,60}\](?!\()")
NUMBER = re.compile(r"(?<![\w.,])\d+(?:[.,]\d+)*(?:\s?(?:%|percent\b|por ciento\b|x\b))?", re.UNICODE)
YEAR = re.compile(r"^(19|20)\d\d$")
CAPITAL = "A-ZÁÉÍÓÚÑÜ"
NAME = r"[" + CAPITAL + r"][\w&'-]*(?:[ \t]+(?:&[ \t]+)?[" + CAPITAL + r"][\w&'-]*){0,3}"
CLIENT_CONTEXT = re.compile(
    r"\b(?:helped|help|helping|worked with|work with|working with|for|with|clients?|customers?|"
    r"clients? like|customers? like|clients? such as|customers? such as|including|"
    r"ayudamos a|ayudé a|trabajamos con|trabajé con|para|con|clientes? como|clientes? (?:incluyen|incluye))"
    r"\s+(" + NAME + r")", re.UNICODE)
NAME_STOPWORDS = {
    "i", "we", "you", "our", "my", "the", "a", "an", "this", "that", "linkedin", "monday", "tuesday",
    "wednesday", "thursday", "friday", "saturday", "sunday", "january", "february", "march", "april",
    "may", "june", "july", "august", "september", "october", "november", "december", "q1", "q2", "q3",
    "q4", "ceo", "cfo", "cto", "coo", "vp", "yo", "nosotros", "usted", "el", "la", "los", "las", "un",
    "una", "este", "esta", "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
    "septiembre", "octubre", "noviembre", "diciembre", "lunes", "martes", "miércoles", "jueves",
    "viernes", "sábado", "domingo",
}
PROFILE_NAME = "linkedin-profile.json"


class InputError(Exception):
    pass


# Data files ---------------------------------------------------------------

def find_data(name, folder="data"):
    here = os.path.dirname(os.path.abspath(__file__))
    options = [os.path.join(here, "..", "data", name)]
    if folder == "references":
        options.append(os.path.join(here, "..", "..", "references", name))
    for path in options:
        if os.path.isfile(path):
            return os.path.normpath(path)
    raise InputError("cannot find %s next to this script" % name)


def load_json_file(path, what):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            return json.load(handle)
    except OSError as exc:
        raise InputError("cannot read %s %s: %s" % (what, path, exc.strerror or exc))
    except ValueError as exc:
        raise InputError("%s %s is not valid JSON: %s" % (what, path, exc))


def load_rules(limits_path=None, phrases_path=None, markers_path=None):
    return {
        "limits": load_json_file(limits_path or find_data("linkedin-character-limits.json", "references"), "limits file")["fields"],
        "phrases": load_json_file(phrases_path or find_data("banned-phrases.json"), "banned phrases file")["phrases"],
        "markers": load_json_file(markers_path or find_data("placeholder-markers.json", "references"), "markers file")["markers"],
    }


# Profile ------------------------------------------------------------------

def locate_profile(explicit=None, env=None, cwd=None, home=None):
    """Same lookup order as profile.schema.json. Returns a path or None."""
    if explicit:
        if not os.path.isfile(explicit):
            raise InputError("profile %s does not exist" % explicit)
        return explicit
    env = os.environ if env is None else env
    if env.get("LINKEDIN_PROFILE"):
        path = os.path.expanduser(env["LINKEDIN_PROFILE"])
        return path if os.path.isfile(path) else None
    for path in (os.path.join(cwd or os.getcwd(), PROFILE_NAME),
                 os.path.join(home or os.path.expanduser("~"), ".claude", PROFILE_NAME)):
        if os.path.isfile(path):
            return path
    return None


# Helpers ------------------------------------------------------------------

def normalize(text):
    return text.replace("\r\n", "\n").replace("\r", "\n")


def lengths(text):
    return {"characters": len(text), "utf16_units": len(text.encode("utf-16-le")) // 2}


def position(text, start, end):
    line = text.count("\n", 0, start) + 1
    column = start - (text.rfind("\n", 0, start) + 1) + 1
    return {"start": start, "end": end, "line": line, "column": column}


def issue(field, check, severity, message, suggestion=None, text=None, span=None, **extra):
    item = {
        "field": field,
        "check": check,
        "severity": severity,
        "position": position(text, span[0], span[1]) if span is not None else None,
        "match": text[span[0]:span[1]] if span is not None else None,
        "message": message,
        "suggestion": suggestion,
    }
    item.update(extra)
    return item


# Checks -------------------------------------------------------------------

def check_limit(field, text, spec):
    issues, count = [], lengths(text)
    if spec is None:
        return issues, count
    if spec.get("status") == "to_verify":
        issues.append(issue(field, "limit", "warning",
                            "The limit for %s is a working value, not confirmed by LinkedIn Help. Confirm it in the live field." % spec.get("label", field)))
    limit = spec.get("max")
    if limit is None:
        issues.append(issue(field, "limit", "info", "No reliable limit for %s; length not checked." % spec.get("label", field)))
        return issues, count
    used = max(count["characters"], count["utf16_units"])
    if used > limit:
        detail = "%d characters" % count["characters"]
        if count["utf16_units"] != count["characters"]:
            detail += " (%d counting emoji the way browser counters do)" % count["utf16_units"]
        issues.append(issue(field, "limit", "error",
                            "%s is %s; the limit is %d." % (spec.get("label", field), detail, limit),
                            "Cut %s." % plural(used - limit, "character")))
    return issues, count


def check_choice(field, value, spec):
    options = spec.get("options") or []
    if value.strip() in options:
        return []
    return [issue(field, "limit", "warning",
                  "%r is not one of the documented options for %s: %s." % (value.strip(), spec.get("label", field), ", ".join(options)),
                  "Pick one of the documented options, or confirm the label in the live interface.")]


def check_see_more(field, text, spec, key_phrase=None):
    cut = (spec or {}).get("see_more_cut")
    if not cut:
        return [], "skipped: the limits reference has no See more value for this field"
    visible = text[:cut]
    if key_phrase:
        if key_phrase.lower() in visible.lower():
            return [], "checked"
        return [issue(field, "see_more", "warning",
                      "The main idea (%r) is not in the first %d characters, before See more." % (key_phrase, cut),
                      "Move the main idea into the opening lines.")], "checked"
    first = re.search(r"[.!?\n]", text)
    end = first.end() if first else len(text)
    if end > cut:
        return [issue(field, "see_more", "warning",
                      "The first sentence ends after character %d, so See more cuts it." % cut,
                      "Shorten the opening sentence so the main idea is visible before See more.",
                      text=text, span=(0, min(end, len(text))))], "checked"
    return [], "checked"


def check_phrases(field, text, phrases, languages):
    issues = []
    for lang in languages:
        for entry in phrases.get(lang, []):
            spans = [m.span() for pattern in entry.get("exceptions", []) for m in re.finditer(pattern, text, FLAGS)]
            for match in re.finditer(entry["pattern"], text, FLAGS):
                start, end = match.span()
                if any(s <= start and end <= e for s, e in spans):
                    continue
                issues.append(issue(field, "banned_phrase", entry["severity"],
                                    "%r: %s" % (match.group(0), entry["category"].replace("_", " ")),
                                    entry["suggestion"], text=text, span=(start, end), rule=entry["id"]))
    return issues


def check_markers(field, text, markers):
    issues, known = [], {m["marker"]: m for m in markers}
    for match in UPPER_MARKER.finditer(text):
        marker = known.get(match.group(0))
        span = match.span()
        if marker is None:
            issues.append(issue(field, "marker", "error", "Unknown placeholder %s." % match.group(0),
                                "Resolve it, or use one of the canonical markers: %s." % ", ".join(known),
                                text=text, span=span))
        elif marker["blocking"]:
            issues.append(issue(field, "marker", "error", "%s: %s" % (marker["marker"], marker["meaning"]),
                                "Resolve it before publishing.", text=text, span=span))
        else:
            issues.append(issue(field, "marker", "info", "%s: %s" % (marker["marker"], marker["meaning"]),
                                None, text=text, span=span))
    for match in FILL_IN_SLOT.finditer(text):
        issues.append(issue(field, "marker", "error", "Unfilled slot %s." % match.group(0),
                            "Replace it with the real detail.", text=text, span=match.span()))
    return issues


def digits(value):
    """Comparison key for a number: its digits plus % or x when it has one."""
    lowered = value.lower()
    unit = "%" if ("%" in lowered or "percent" in lowered or "por ciento" in lowered) else ("x" if lowered.endswith("x") else "")
    return re.sub(r"\D", "", value) + unit


def plural(count, word):
    return "%d %s%s" % (count, word, "" if count == 1 else "s")


def proof_index(profile):
    proof = profile.get("proof") if isinstance(profile, dict) else None
    proof = proof if isinstance(proof, list) else []
    numbers, corpus = {}, []
    for item in proof:
        if not isinstance(item, dict):
            continue
        claim = str(item.get("claim", ""))
        corpus.append(claim.lower())
        for match in NUMBER.finditer(claim):
            numbers.setdefault(digits(match.group(0)), []).append(item)
    cta = profile.get("cta") if isinstance(profile.get("cta"), dict) else {}
    for match in NUMBER.finditer(str(cta.get("action", ""))):
        numbers.setdefault(digits(match.group(0)), []).append({"permission": "public", "claim": "cta"})
    known = []
    company = profile.get("company") if isinstance(profile.get("company"), dict) else {}
    known.append(str(company.get("name", "")).lower())
    icp = profile.get("icp") if isinstance(profile.get("icp"), dict) else {}
    for values in icp.values():
        if isinstance(values, list):
            known.extend(str(v).lower() for v in values)
    return numbers, corpus, [k for k in known if k]


def check_proof(field, text, profile):
    issues = []
    numbers, corpus, known = proof_index(profile)
    for match in NUMBER.finditer(text):
        raw = match.group(0)
        key = digits(raw)
        if not key.rstrip("%x") or (YEAR.match(raw) and raw.isdigit()):
            continue
        if raw.isdigit() and int(raw) < 10:
            continue  # small bare numbers ("3 steps") are rarely claims
        line_start = text.rfind("\n", 0, match.start()) + 1
        if text[line_start:match.start()].strip() == "" and text[match.end():match.end() + 1] in (".", ")"):
            continue  # numbered list item
        items = numbers.get(key)
        if not items:
            issues.append(issue(field, "unverified_proof", "warning",
                                "%r does not appear in any proof item in the profile." % raw,
                                "Add it to the profile proof list with its source, or mark it [PROOF NEEDED].",
                                text=text, span=match.span()))
        elif all(i.get("permission") == "private" for i in items):
            issues.append(issue(field, "unverified_proof", "warning",
                                "%r comes from a proof item marked private." % raw,
                                "Do not publish it; use an anonymized or public proof point.",
                                text=text, span=match.span()))
    seen = set()
    for match in CLIENT_CONTEXT.finditer(text):
        name = match.group(1).strip(" .,'")
        lowered = name.lower()
        words = lowered.split()
        if not words or words[0] in NAME_STOPWORDS or lowered in seen:
            continue
        seen.add(lowered)
        if any(lowered in claim for claim in corpus):
            continue
        if any(lowered in k or k in lowered for k in known):
            continue
        start = match.start(1)
        issues.append(issue(field, "unverified_proof", "warning",
                            "%r may be a client name and is not in any proof item in the profile." % name,
                            "If it is a client, add it to the profile proof list with permission, or mark it [PERMISSION NEEDED].",
                            text=text, span=(start, start + len(name))))
    return issues


# Runner -------------------------------------------------------------------

def validate_field(field, value, rules, languages, profile=None, key_phrase=None):
    limits = rules["limits"]
    if field is not None and field not in limits:
        raise InputError("unknown field id %r. Known ids: %s" % (field, ", ".join(sorted(limits))))
    spec = limits.get(field) if field else None
    report = {"field": field, "label": spec.get("label") if spec else None,
              "max": spec.get("max") if spec else None, "status": spec.get("status") if spec else None}
    issues = []

    if spec and spec.get("unit") == "items":
        if isinstance(value, str):
            value = [line.strip() for line in normalize(value).split("\n") if line.strip()]
        if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
            raise InputError("%s needs a list of strings" % field)
        report["items"] = len(value)
        if spec.get("status") == "to_verify":
            issues.append(issue(field, "limit", "warning",
                                "The limit for %s is a working value, not confirmed by LinkedIn Help." % spec.get("label", field)))
        if spec.get("max") is not None and len(value) > spec["max"]:
            issues.append(issue(field, "limit", "error", "%d items; the limit is %d." % (len(value), spec["max"]),
                                "Remove %s." % plural(len(value) - spec["max"], "item")))
        for index, item in enumerate(value):
            sub = validate_field(None, item, rules, languages, profile)
            for found in sub["issues"]:
                found["field"] = "%s.%d" % (field, index)
                issues.append(found)
        report["see_more"] = "not applicable"
        report["issues"] = issues
        return report

    if not isinstance(value, str):
        raise InputError("%s needs a string" % (field or "text"))
    text = normalize(value)
    if spec and spec.get("unit") == "choice":
        issues += check_choice(field, text, spec)
        report.update(lengths(text))
    else:
        found, count = check_limit(field, text, spec)
        issues += found
        report.update(count)
    if spec and field in ("post", "profile_about") or (spec or {}).get("see_more_cut"):
        found, status = check_see_more(field, text, spec, key_phrase)
        issues += found
        report["see_more"] = status
    else:
        report["see_more"] = "not applicable"
    issues += check_phrases(field, text, rules["phrases"], languages)
    issues += check_markers(field, text, rules["markers"])
    if profile is not None:
        issues += check_proof(field, text, profile)
    issues.sort(key=lambda i: (SEVERITY_ORDER[i["severity"]], (i["position"] or {}).get("start", -1)))
    report["issues"] = issues
    return report


def run(fields, rules, lang=None, profile_path=None, use_profile=True, key_phrase=None):
    profile, profile_note = None, "skipped: --no-profile"
    if use_profile:
        path = locate_profile(profile_path)
        if path:
            profile = load_json_file(path, "profile")
            if not isinstance(profile, dict):
                raise InputError("profile %s must be a JSON object" % path)
            profile_note = "checked against %s" % path
        else:
            profile_note = "skipped: no profile found"
    if lang in (None, "all"):
        languages = sorted(rules["phrases"])
    elif lang in rules["phrases"]:
        languages = [lang]
    else:
        raise InputError("unknown language %r; use %s or all" % (lang, ", ".join(sorted(rules["phrases"]))))

    reports = [validate_field(field, value, rules, languages, profile, key_phrase) for field, value in fields]
    issues = [i for r in reports for i in r["issues"]]
    counts = {s: sum(1 for i in issues if i["severity"] == s) for s in SEVERITY_ORDER}
    return {
        "ok": counts["error"] == 0,
        "counts": counts,
        "languages": languages,
        "proof_check": profile_note,
        "fields": reports,
        "issues": issues,
    }


def format_text(result):
    lines = []
    for report in result["fields"]:
        name = report["field"] or "text"
        if "items" in report:
            head = "%s: %d items" % (name, report["items"])
        else:
            head = "%s: %d characters" % (name, report["characters"])
            if report["utf16_units"] != report["characters"]:
                head += " (%d as counted by browsers)" % report["utf16_units"]
        if report["max"] is not None:
            head += ", limit %s (%s)" % (report["max"], report["status"])
        lines.append(head)
        if report["see_more"] not in ("not applicable", "checked"):
            lines.append("  See more check %s" % report["see_more"])
        for i in report["issues"]:
            where = "line %d, col %d: " % (i["position"]["line"], i["position"]["column"]) if i["position"] else ""
            line = "  %-7s %-16s %s%s" % (i["severity"], i["check"], where, i["message"])
            if i["suggestion"]:
                line += " Suggestion: %s" % i["suggestion"]
            lines.append(line)
    lines.append("Proof check %s." % result["proof_check"])
    c = result["counts"]
    lines.append("Result: %s, %s, %d info." % (plural(c["error"], "error"), plural(c["warning"], "warning"), c["info"]))
    return "\n".join(lines)


def read_text(path):
    try:
        if path == "-":
            return sys.stdin.read()
        with open(path, encoding="utf-8-sig") as handle:
            return handle.read()
    except OSError as exc:
        raise InputError("cannot read %s: %s" % (path, exc.strerror or exc))
    except UnicodeDecodeError:
        raise InputError("%s is not UTF-8 text" % path)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check LinkedIn copy before it is delivered.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--file", help="text file to check, or - for stdin")
    source.add_argument("--text", help="text to check")
    source.add_argument("--input", help='JSON object of field id to text, such as {"post": "..."}')
    parser.add_argument("--field", help="field id from linkedin-character-limits.json (with --file or --text)")
    parser.add_argument("--lang", default="all", help="en, es, or all (default: all)")
    parser.add_argument("--profile", help="profile file for the proof check")
    parser.add_argument("--no-profile", action="store_true", help="skip the proof check")
    parser.add_argument("--key-phrase", help="main idea that must appear before the See more cut")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    parser.add_argument("--limits", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    try:
        if args.input:
            if args.field:
                raise InputError("--field goes with --file or --text, not --input")
            data = load_json_file(args.input, "input") if args.input != "-" else json.loads(sys.stdin.read())
            if not isinstance(data, dict) or not data:
                raise InputError("--input needs a non-empty JSON object of field id to text")
            fields = list(data.items())
        else:
            fields = [(args.field, args.text if args.text is not None else read_text(args.file))]
        rules = load_rules(limits_path=args.limits)
        result = run(fields, rules, args.lang, args.profile, not args.no_profile, args.key_phrase)
    except InputError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    except ValueError as exc:
        print("error: input is not valid JSON: %s" % exc, file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else format_text(result))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
