# Shared code and data

This folder is the single source for scripts and data that several skills use. Skills are installed by copying one folder to `~/.claude/skills/<skill>/`, so anything a skill needs must live inside that folder. [tools/sync_shared.py](../tools/sync_shared.py) copies what each skill uses from here into the skill, and the copies are committed so a skill folder stays self-contained.

## Layout

| Path | Contents |
|---|---|
| `scripts/` | Python scripts that skills run, such as `validate.py`, `score.py`, `profile.py`, and `read_linkedin.py`. Python 3.9 or later, standard library only. |
| `data/` | Data the scripts read, such as banned phrases, rubrics, and the profile schema. |
| `manifest.d/<skill>.json` | The list of files one skill uses. One file per skill, so edits to different skills never touch the same manifest. |
| `tests/` | `unittest` tests for the scripts. |

The JSON files in [references/](../references/README.md), such as `linkedin-character-limits.json` and `placeholder-markers.json`, stay in `references/` next to their Markdown versions. Manifests can still list them.

## Scripts

Every script prints readable text by default and JSON with `--json`, so a skill can parse it. The examples run from the repository root; inside an installed skill, use `scripts/` and `data/` relative to the skill folder instead. Exit codes are 0 for success, 1 for a problem that blocks delivery, and 2 for invalid input, unless a script says otherwise.

### profile.py

Finds the user's profile, checks it against [profile.schema.json](data/profile.schema.json), and returns parts of it. Lookup order: the `LINKEDIN_PROFILE` environment variable, then `./linkedin-profile.json`, then `~/.claude/linkedin-profile.json`. Empty values count as missing, not as errors.

```bash
python3 shared/scripts/profile.py init --path ~/.claude/linkedin-profile.json   # empty profile, never overwrites
python3 shared/scripts/profile.py locate                                         # which file is used
python3 shared/scripts/profile.py check                                          # errors, missing fields, proof warnings
python3 shared/scripts/profile.py get icp                                        # one part: icp, proof, voice.examples, proof.0.claim
python3 shared/scripts/profile.py missing --for linkedin-lead-scorer             # what this skill still needs
python3 shared/scripts/profile.py check --profile shared/data/profile.example.json
```

`missing --for` reads [profile-requirements.json](data/profile-requirements.json), which lists the required and recommended fields of each skill, and exits 1 when a required field is missing.

### validate.py

Checks copy before delivery: length against [linkedin-character-limits.json](../references/linkedin-character-limits.json), the See more cut when the reference has a value for it, empty phrases from [banned-phrases.json](data/banned-phrases.json), markers from [placeholder-markers.json](../references/placeholder-markers.json) and unfilled lowercase slots, and, when a profile is found, numbers and possible client names missing from its proof list.

```bash
python3 shared/scripts/validate.py --field post --file draft.txt
python3 shared/scripts/validate.py --field profile_headline --text "I help finance teams close in five days"
python3 shared/scripts/validate.py --input shared/tests/fixtures/validate/fields.json --no-profile
python3 shared/scripts/validate.py --file dm.txt --lang en                      # no --field: content checks only
```

Field ids are the ones in the limits reference. Length counts every character, and the larger of Unicode code points and UTF-16 units is checked, because browser counters count most emoji as two. Each issue has a field, check, severity (`error`, `warning`, or `info`), position, and suggestion. Exit 1 means at least one error.

### score.py

Scores evaluations against a rubric in [data/rubrics/](data/rubrics/lead.json): `company-page`, `featured-asset`, `lead`, and `personal-profile`. Claude chooses the level of each criterion and writes the evidence; the script does the total, tier, gates, disqualifiers, and top three fixes. The rubric format is [rubric.schema.json](data/rubric.schema.json).

Save an evaluation like this one as `evaluation.json`, with one entry per criterion of the rubric:

```json
{
  "subject": "Dana Reyes (fictional), Controller at Northwind Parcel (fictional)",
  "rubric": "lead",
  "criteria": {
    "role_fit": {"level": 30, "evidence": "Title is Controller, an ICP buyer role."},
    "company_fit": {"level": 25, "evidence": "B2B SaaS, 180 employees, Series B."},
    "decision_power": {"level": 15, "evidence": "Owns the finance tooling budget."},
    "intent": {"level": 20, "evidence": "Posted about opening a second entity last month."},
    "reachability": {"level": 5, "evidence": "Connected, no messages yet."}
  },
  "disqualifiers": []
}
```

```bash
python3 shared/scripts/score.py --rubric shared/data/rubrics/lead.json --input evaluation.json
```

The rubric fixtures in `shared/tests/fixtures/` wrap an evaluation like this with its expected result, under the `evaluation` key.

Every criterion needs a level and evidence, or the script rejects the evaluation. A list of evaluations is scored in batch mode and comes back sorted by tier, then total. `--weights <file>` changes criterion weights for one user and is recorded in the output. Exit codes: 0 scored, 2 invalid rubric, weights, or evaluation.

### read_linkedin.py

Reads CSV exports into records with the same field names, whatever the source columns are called.

```bash
python3 shared/scripts/read_linkedin.py connections Connections.csv
python3 shared/scripts/read_linkedin.py leads leads.csv --map sales-navigator --json
```

`connections` reads LinkedIn's own Connections export, including its notes lines before the header. `leads` needs a column map: `clay`, `sales-navigator`, `generic-crm` from [data/lead-maps/](data/lead-maps/clay.json), or a path to your own map. Dates become ISO dates, and a missing required column gives an error that lists the expected and found columns. Exit codes: 0 read, 2 invalid input.

### schema_lite.py

The minimal JSON Schema validator that `profile.py` and `score.py` use. It supports only the keywords these schemas use and fails loudly on any other.

```bash
python3 shared/scripts/schema_lite.py shared/data/profile.schema.json shared/data/profile.example.json
```

## Tests

```bash
python3 -m unittest discover -s shared/tests
python3 -m unittest discover -s tools/tests
```

Fixtures in `shared/tests/fixtures/` are fictional. The rubric fixtures hold an evaluation and its expected result; `test_rubrics.py` checks that each one scores as expected and identically every time.

## Manifest format

```json
{
  "files": [
    "scripts/validate.py",
    "data/banned-phrases.json",
    "references/linkedin-character-limits.json"
  ]
}
```

| Manifest entry | Source | Copy in the skill |
|---|---|---|
| `scripts/<path>` | `shared/scripts/<path>` | `claude-skills/<skill>/scripts/<path>` |
| `data/<path>` | `shared/data/<path>` | `claude-skills/<skill>/data/<path>` |
| `references/<name>.json` | `references/<name>.json` | `claude-skills/<skill>/data/<name>.json` |

The `scripts/` and `data/` folders inside a skill belong to the sync tool. A file there that no manifest lists is removed by the next sync.

## Workflow

1. Edit files in `shared/` or `references/`, never the copy inside a skill.
2. Add the file to the manifest of each skill that uses it.
3. Run `python3 tools/sync_shared.py`.
4. Run `python3 tools/sync_shared.py --check` and the tests before committing. The CI runs the same checks.

## User profile

The user's profile (`linkedin-profile.json`) holds their ICP, voice, and proof. It never lives in this repository and is listed in `.gitignore`. Examples use fictional companies and people, marked as fictional.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../NOTICE) for attribution.
