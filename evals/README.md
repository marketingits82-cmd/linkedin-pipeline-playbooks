# Evals

These evals measure what each skill adds. Every case runs twice with the same request: once with the skills installed and once without them (Claude alone). A blind judge scores both answers, and scripts run the objective checks.

## Results

Run of 2026-12-04: 39 cases, 94 runs, one model for writing and judging. Full tables per skill and per case are in [results/2026-12-04/summary.md](results/2026-12-04/summary.md).

| Skill | Without skill | With skill | Difference |
|---|---:|---:|---:|
| `linkedin-connection-request-writer` | 80.0 | 98.3 | +18.3 |
| `linkedin-comment-to-dm-bridge` | 62.2 | 97.2 | +35.0 |
| `linkedin-profile-optimizer` | 72.2 | 98.3 | +26.1 |
| `linkedin-company-page-optimizer` | 80.6 | 96.7 | +16.1 |
| `linkedin-icp-finder` | 81.7 | 95.6 | +13.9 |
| `linkedin-case-study-builder` | 86.1 | 98.3 | +12.2 |
| `linkedin-content-repurposing-engine` | 86.7 | 95.6 | +8.9 |
| `linkedin-positioning-coach` | 89.5 | 98.3 | +8.8 |
| `linkedin-featured-section-builder` | 86.7 | 95.0 | +8.3 |
| `linkedin-content-engine` | 93.9 | 96.7 | +2.8 |
| `linkedin-lead-scorer` | 96.0 | 98.3 | +2.3 |
| `linkedin-dm-writer` | 85.0 | 85.0 | +0.0 |
| `linkedin-about-section-writer` | 95.0 | 93.9 | -1.1 |
| **All cases** | **84.3** | **95.9** | **+11.6** |

The judge preferred the answer with the skill in 32 of 39 cases. The right skill triggered on its own in 38 of 39 cases; the one miss (`rep-03-es-customer-call`) used the case study builder for customer call notes, which is a reasonable overlap.

### Where the skills help most

- **Saying no to a weak request.** Without the skill, Claude wrote connection notes of 236 and 248 characters (the limit is 200) that pitched and asked for a call when the user knew nothing about the prospect (`conn-02`), and wrote a pitch after a single like (`bridge-02`). With the skill, both answers recommended a lighter approach and stayed within limits.
- **Not inventing numbers.** Across all cases, the deliverables had 34 numbers that are not in the input without the skills and 8 with them. Most of the 8 are disclosed examples (for example "15 or 20 stops" in a post, flagged as an illustration) or a statistic marked `[PROOF NEEDED]`; the count includes them because a script cannot tell.
- **Validator errors:** 3 without the skills (two connection notes over 200 characters, one public comment over 1,000), 0 with them.
- **Audits:** the profile and company page answers with the skill used the rubric, scored every section, and kept proof within the profile's permissions.

### Where the skill does not help

- **About section writer (-1.1), DM writer (+0.0), content engine (+2.8):** Claude alone already does these well on these cases. The difference is within noise.
- **DM writer, `dm-02-fix-template` (-13.4):** asked to improve a template for 200 automated sends, the skill wrote a good message but added an automated follow-up cadence and did not address that one template sent to 200 people reads as spam. Claude alone did.
- **About section writer, `about-02-from-profile` (-8.3):** the skill's version stated an invented backstory detail (a twelve-day close at the founder's old job) as fact; the version without the skill flagged its assumptions.
- **Lead scorer (+2.3):** Claude alone ranks and disqualifies these leads well. The gain is in repeatability, below.

### Repeatability

Two cases of each rubric skill ran twice per condition.

- **Company page:** with the skill, both cases gave the same tier and the same points for every criterion. Without it, one case gave no score in either run and the other gave different numbers in each run.
- **Lead scorer:** with the skill, every lead got the same tier in both runs (one disqualified lead got 35 and then 50 points). Without it, tiers changed for most leads between runs (2 of 8 and 2 of 6 the same).
- **Personal profile:** with the skill, one case was identical; in the other, one criterion moved by a point and the tier stayed Weak.
- **Featured section:** with the skill, neither case was identical. The script's arithmetic is fixed, but Claude chose a different level on one or two criteria for one or two of six items, which moved them between Improve and Keep. In one run Claude also overrode the rubric tier with its own advice ("Improve per the rubric. I recommend removing it"). The featured-asset rubric needs sharper level descriptors.

A fixed rubric makes the arithmetic repeatable, but not Claude's choice of level. The page, lead, and profile rubrics held up; the Featured one did not.

## How a case runs

- **Cases:** [cases/](cases/) has one file per skill with 3 realistic requests each, 39 in all. Each skill has at least one case in Spanish. Some cases include a lead CSV, and some use the fictional example profile from [shared/data/profile.example.json](../shared/data/profile.example.json). Every name, company, and number in the cases is fictional.
- **Isolation:** each run is a fresh headless Claude Code session (`claude -p`) in its own temporary folder with its own home folder. It cannot see the repository, other runs, or a real profile.
- **Same conditions:** both runs get the same request, the same files, the same tools (`Bash, Read, Write, Edit, Glob, Grep, Skill`), and the same model. The only difference is that the "with skill" folder has all 13 skills installed in `.claude/skills/`, as a user who installs the whole folder would have. Whether the right skill triggers is part of the test.
- **No follow-up questions:** a headless run cannot ask anything, so every prompt ends with the same sentence asking Claude to make reasonable assumptions and state them.
- **Profile:** when a case uses the profile, the example profile is copied into the run folder without its `"fictional": true` flag, because the skills treat a profile with that flag as an example and ignore it. The data is still the fictional example.
- **Repeat cases:** two cases of each rubric skill (company page, Featured, lead, personal profile) run twice per condition to check that the same input gets the same score.

## How answers are graded

See [rubric.md](rubric.md) for the full rules.

1. **Judge:** a headless Claude run with no tools sees the request, the files, the case expectations, and both answers as A and B, in an order fixed by the case id. It scores five criteria from 0 to 2, marks each expectation as met or not, lists invented claims, and copies out the deliverable texts. Quality is 0 to 100, half from the criteria and half from the expectations.
2. **Objective checks** on the copied texts: [validate.py](../shared/scripts/validate.py) with the field's LinkedIn limit (errors other than placeholders), numbers that do not appear in the input, and a check that each copied text really is in the answer.
3. **Repeatability:** for repeat cases, the judge lists the verdicts and points of both runs and the grader compares them in code.

## Run the evals

You need the `claude` command line logged in to an account that can run it. Every run costs money: the saved run cost about 0.10 USD per run without the skills and about 0.25 USD with them, plus the judge.

```bash
python3 evals/run_evals.py --dry-run
python3 evals/run_evals.py --workers 4
python3 evals/grade.py
```

`run_evals.py` writes to `evals/results/<today>/` and keeps answers that already exist, so an interrupted run can be resumed. `--skill` and `--case` run a subset. `grade.py` grades the latest results folder and writes `grade.json` per case, plus `grades.json` and `summary.md`.

To check a skill change, run that skill's cases into a new folder and compare its `summary.md` with the last saved one:

```bash
python3 evals/run_evals.py --skill linkedin-dm-writer --out evals/results/2026-12-04-dm-change
python3 evals/grade.py --results evals/results/2026-12-04-dm-change
```

## Files

```text
evals/
|-- cases/        One file per skill: requests, files, expectations, deliverables
|-- rubric.md     Judge criteria, quality score, objective checks
|-- run_evals.py  Runs every case with and without the skills
|-- grade.py      Judge, objective checks, repeatability, summary
|-- results/      One folder per run date
    |-- <date>/summary.md, grades.json, run-config.json
    |-- <date>/<skill>/<case>/with_skill.md, without_skill.md, *.json, grade.json
```

The answers in `results/` are kept exactly as the model wrote them, so the repository style checks skip them (except `summary.md`). They are fictional examples, not approved copy.

## Limits of this measurement

- **Small sample:** 3 cases per skill, one run each outside the repeat cases. A difference of a few points between two conditions is noise, not a result.
- **Same model as judge:** the judge is the same model that wrote the answers. It is told to ignore length and claims about checks, but it can share the writer's blind spots.
- **Not fully blind:** answers with the skill often end with a "Checks" section, which tells the judge which answer had the skill.
- **Fictional inputs:** the cases are realistic but invented. They do not show how the skills do on a real user's profile or on real LinkedIn data.
- **Model and date:** results hold for the model and Claude Code version in `run-config.json` and the skill versions at that commit. Rerun after changing a skill or the model.
- **Why not skill-creator:** the `skill-creator` skill has an eval flow with and without a skill, built on subagents in the same session. These evals use separate headless sessions instead, so the run without the skill cannot see the skill text, and the runner and grader are scripts in this repository that anyone can rerun.
