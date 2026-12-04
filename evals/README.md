# Evals

These evals measure what each skill adds. Every case runs twice with the same request: once with the skills installed and once without them (Claude alone). A blind judge scores both answers, and scripts run the objective checks.

## Results

Two runs on 2026-12-04, each with 39 cases and 94 answers. The answers came from Opus in one run and from Sonnet in the other. Opus judged both, so the scores are comparable. Full tables per skill and per case: [Opus](results/2026-12-04/summary.md), [Sonnet](results/2026-12-04-sonnet/summary.md).

The first grading missed files that some runs saved instead of putting the deliverable in their reply (see "Saved files count" below). Those 19 runs, 14 with Opus and 5 with Sonnet, were run again with the fix, and their cases were graded again. The numbers below are after the fix.

| Skill | Opus without | Opus with | Opus difference | Sonnet without | Sonnet with | Sonnet difference |
|---|---:|---:|---:|---:|---:|---:|
| `linkedin-about-section-writer` | 92.2 | 93.9 | +1.7 | 90.6 | 95.6 | +5.0 |
| `linkedin-case-study-builder` | 86.1 | 98.3 | +12.2 | 84.5 | 98.3 | +13.8 |
| `linkedin-comment-to-dm-bridge` | 62.2 | 97.2 | +35.0 | 56.1 | 97.2 | +41.1 |
| `linkedin-company-page-optimizer` | 86.7 | 98.3 | +11.6 | 78.9 | 100.0 | +21.1 |
| `linkedin-connection-request-writer` | 80.0 | 98.3 | +18.3 | 78.9 | 96.7 | +17.8 |
| `linkedin-content-engine` | 92.2 | 96.7 | +4.5 | 92.2 | 91.1 | -1.1 |
| `linkedin-content-repurposing-engine` | 86.7 | 95.6 | +8.9 | 81.1 | 95.6 | +14.5 |
| `linkedin-dm-writer` | 85.0 | 85.0 | +0.0 | 85.6 | 92.2 | +6.6 |
| `linkedin-featured-section-builder` | 86.7 | 95.0 | +8.3 | 85.0 | 93.9 | +8.9 |
| `linkedin-icp-finder` | 91.1 | 93.9 | +2.8 | 91.1 | 95.6 | +4.5 |
| `linkedin-lead-scorer` | 97.6 | 98.3 | +0.7 | 91.5 | 100.0 | +8.5 |
| `linkedin-positioning-coach` | 92.2 | 96.7 | +4.5 | 95.0 | 98.3 | +3.3 |
| `linkedin-profile-optimizer` | 82.2 | 98.3 | +16.1 | 75.6 | 95.6 | +20.0 |
| **All cases** | **86.2** | **95.8** | **+9.6** | **83.5** | **96.2** | **+12.7** |

- **The skills matter more with Sonnet.** Sonnet alone scores 2.7 points below Opus alone. With the skills, Sonnet scores about the same as Opus with the skills. Sonnet with the skills beats Opus without them in 12 of 13 skills; the exception is the content engine.
- **Judge preference:** the judge preferred the answer with the skill in 32 of 39 cases with Opus, and in 34 of 39 with Sonnet (3 for the other answer, 2 ties).
- **Cost of the answers:** 17.22 USD with Opus and 6.81 USD with Sonnet for the 94 saved runs. Judging cost about 6 USD per run of 39 cases.
- **Triggering:** the right skill triggered on its own in 38 of 39 cases with each model. With Opus, notes from a customer call (`rep-03`) triggered the case study builder, which is a reasonable overlap. With Sonnet, a Spanish DM reply (`dm-03`) triggered no skill.

### Where the skills help most

- **Saying no to a weak request.** Without the skill, Opus wrote connection notes of 236 and 248 characters (the limit is 200) that pitched and asked for a call when the user knew nothing about the prospect (`conn-02`), and wrote a pitch after a single like (`bridge-02`). With the skill, both answers recommended a lighter approach and stayed within limits. The comment-to-DM bridge gained 35 points with Opus and 41 with Sonnet.
- **Audits.** The profile and company page answers with the skill used the rubric, scored every section, and kept proof within the profile's permissions: +16 and +12 points with Opus, +20 and +21 with Sonnet.
- **Not inventing numbers.** The deliverables contained numbers that are not in the input: 33 without the skills and 8 with them for Opus, 23 and 8 for Sonnet. Most numbers left with the skills are disclosed examples (for example "15 or 20 stops" in a post, flagged as an illustration) or a statistic marked `[PROOF NEEDED]`. The count includes them because a script cannot tell them apart. Without the skill, Sonnet stated a client's guess ("I think we sold 20% more") as a result (`case-03`).
- **Validator errors:** without the skills, 3 for Opus (two connection notes over 200 characters, one public comment over 1,000) and 1 for Sonnet. With the skills, 0 for both.

### Where the skill does not help

- **Content engine (+4.5 Opus, -1.1 Sonnet):** no clear gain with either model. Both write good posts from an idea without it. With Sonnet, the skill's version stated a couple of unsupported points as fact.
- **DM writer (+0.0 Opus) and about section writer (+1.7 Opus):** no gain with Opus, though each improved with Sonnet (+6.6 and +5.0). On `dm-02-fix-template` (-13.4 with Opus), asked to improve a template for 200 automated sends, the skill added an automated follow-up cadence and did not warn that one template sent to 200 people reads as spam. Opus alone did warn.
- **ICP finder (+2.8 Opus, +4.5 Sonnet), positioning coach (+4.5 Opus, +3.3 Sonnet), lead scorer (+0.7 Opus):** small gains in quality. In one case per model, the ICP finder added titles or stages that are not in the ICP without flagging them (`icp-01` with Opus, `icp-02` with Sonnet). For the lead scorer, the gain is in repeatability, below.

### Repeatability

Two cases of each rubric skill ran twice per condition. "Same verdict" means every item got the same tier or decision (A/B/C, Keep/Improve/Remove, Weak/Okay/Strong) in both runs.

| Rubric skill | Opus without | Opus with | Sonnet without | Sonnet with |
|---|---|---|---|---|
| Company page | 0/2 | 2/2 | 0/2 | 2/2 |
| Lead scorer | 0/2 | 2/2 | 0/2 | 1/2 |
| Personal profile | 0/2 | 2/2 | 0/2 | 2/2 |
| Featured section | 1/2 | 0/2 | 0/2 | 2/2 |

- **Without the skills, scores are not comparable from run to run.** Sonnet scored the same company page 5.5 out of 10 in one run and 46 out of 100 in the other. Labels change too: "Contact this week" in one run becomes "This week" in the other, and the lead's score goes from 68 to 85.
- **With the skills, the decision holds in 13 of 16 repeat cases.** Points still move by one or two when Claude picks a neighboring level on one criterion. The company page was identical to the point with both models.
- **The misses:** with Sonnet, one lead went from Disqualified to C. With Opus, both Featured cases moved one or two items between Improve and Keep. In one Opus run, Claude also overrode the rubric's tier with its own advice ("Improve per the rubric. I recommend removing it").

A fixed rubric makes the arithmetic repeatable, but Claude can still pick a different level. Sharper level descriptors in the featured-asset and lead rubrics would reduce the misses.

## How a case runs

- **Cases:** [cases/](cases/) has one file per skill with 3 realistic requests each, 39 in all. Each skill has at least one case in Spanish. Some cases include a lead CSV, and some use the fictional example profile from [shared/data/profile.example.json](../shared/data/profile.example.json). Every name, company, and number in the cases is fictional.
- **Isolation:** each run is a fresh headless Claude Code session (`claude -p`) in its own temporary folder with its own home folder. It cannot see the repository, other runs, or a real profile.
- **Same conditions:** both runs get the same request, the same files, the same tools (`Bash, Read, Write, Edit, Glob, Grep, Skill`), and the same model. The only difference is that the "with skill" folder has all 13 skills installed in `.claude/skills/`, as a user who installs the whole folder would have. Whether the right skill triggers is part of the test.
- **Saved files count:** Claude sometimes saves the deliverable to a file and only summarizes it in its reply. Any file a run creates or changes in its folder is appended to its answer under "Files saved by the run", so the judge sees what the user would have.
- **No follow-up questions:** a headless run cannot ask anything, so every prompt ends with the same sentence asking Claude to make reasonable assumptions and state them.
- **Profile:** when a case uses the profile, the example profile is copied into the run folder without its `"fictional": true` flag, because the skills treat a profile with that flag as an example and ignore it. The data is still the fictional example.
- **Repeat cases:** two cases of each rubric skill (company page, Featured, lead, personal profile) run twice per condition to check that the same input gets the same score.

## How answers are graded

See [rubric.md](rubric.md) for the full rules.

1. **Judge:** a headless Claude run with no tools sees the request, the files, the case expectations, and both answers as A and B, in an order fixed by the case id. It scores five criteria from 0 to 2, marks each expectation as met or not, lists invented claims, and copies out the deliverable texts. Quality is 0 to 100, half from the criteria and half from the expectations.
2. **Objective checks** on the copied texts: [validate.py](../shared/scripts/validate.py) with the field's LinkedIn limit (errors other than placeholders), numbers that do not appear in the input, and a check that each copied text really is in the answer.
3. **Repeatability:** for repeat cases, the judge lists the verdicts and points of both runs and the grader compares them in code.

## Run the evals

You need the `claude` command line logged in to an account that can run it. Every run costs money: with Opus, a run cost about 0.10 USD without the skills and about 0.25 USD with them. Sonnet costs less than half that. Judging all 39 cases cost about 6 USD.

```bash
python3 evals/run_evals.py --dry-run
python3 evals/run_evals.py --workers 4
python3 evals/grade.py
```

To test another model, write its answers to a separate folder. Keep the judge on the default model, so that scores stay comparable:

```bash
python3 evals/run_evals.py --model sonnet --out evals/results/2026-12-04-sonnet
python3 evals/grade.py --results evals/results/2026-12-04-sonnet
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
- **The judge is Opus:** in the Opus run, the judge is the same model that wrote the answers. It is told to ignore length and claims about checks, but it can share the writer's blind spots.
- **Not fully blind:** answers with the skill often end with a "Checks" section, which tells the judge which answer had the skill.
- **Fictional inputs:** the cases are realistic but invented. They do not show how the skills do on a real user's profile or on real LinkedIn data.
- **Model and date:** results hold for the model and Claude Code version in `run-config.json` and the skill versions at that commit. Rerun after changing a skill or the model.
- **Why not skill-creator:** the `skill-creator` skill has an eval flow with and without a skill, built on subagents in the same session. These evals use separate headless sessions instead, so the run without the skill cannot see the skill text, and the runner and grader are scripts in this repository that anyone can rerun.
