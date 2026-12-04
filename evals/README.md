# Evals

These evals measure what each skill adds. Every case runs twice with the same request: once with the skills installed and once without them (Claude alone). A blind judge scores both answers, and scripts run the objective checks.

## Results

The first saved run is being graded; its summary will appear here.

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
