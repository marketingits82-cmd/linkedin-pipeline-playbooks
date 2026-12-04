# Contributing

Contributions that make a playbook clearer, safer, more accurate, or easier to use are welcome.

## Repository structure

- `claude-skills/` contains installable skill folders with one required `SKILL.md` entry point.
- `prompts/` contains standalone prompt packs.
- `templates/` contains copy-and-adapt structures.
- `references/` contains source-linked, time-sensitive reference material.
- `shared/` is the single source for scripts and data that skills use. See [shared/README.md](shared/README.md).
- `tools/` contains repository tools, such as the shared-file sync and the repository checks.
- `evals/` contains the eval cases, runner, grader, and saved results. See [evals/README.md](evals/README.md).
- `plan/` contains the improvement plan and the status of its tickets.

Do not add a README inside every skill folder. Keep the skill's operating instructions in `SKILL.md`. Add a supporting file only when the skill explicitly references it and Claude should load it conditionally.

## Shared code

1. Edit scripts and data in `shared/` (or the JSON files in `references/`), never the copies inside a skill's `scripts/` or `data/` folder.
2. List the files a skill uses in `shared/manifest.d/<skill>.json`.
3. Run `python3 tools/sync_shared.py` and commit the copies with your change.
4. Before pushing, run `python3 tools/check_repo.py`, `python3 tools/sync_shared.py --check`, and the tests in `shared/tests` and `tools/tests`.

## Skill requirements

Every skill must:

- Use a lowercase, hyphenated folder name.
- Include a `SKILL.md` file.
- Include YAML frontmatter with `name` and `description`.
- Explain both what the skill does and when it should activate.
- Keep the main body under 500 lines.
- Use forward slashes in all repository paths.
- Define required inputs, workflow, output format, and important guardrails.
- Mark missing evidence instead of inventing it.
- Avoid unsupported time-sensitive platform claims.

## Content requirements

- Use plain, readable language.
- Keep examples concrete and factual.
- Cite official sources for platform rules and limits.
- Add a last-verified date to time-sensitive references.
- Link to official sources and trusted editorial sources.
- Keep the attribution in `NOTICE`. The CC BY 4.0 license of the original material requires it.
- Never include secrets, private customer data, or unapproved testimonials.
- Do not use em dashes or en dashes.

## Before opening a pull request

1. Confirm every local link resolves from its current folder.
2. Search for unfinished placeholders such as `TODO`.
3. Verify every claim, quote, example, and metric.
4. Test the skill with at least three realistic requests. For a skill change, rerun its evals (see [evals/README.md](evals/README.md)) and compare with the last saved results.
5. Confirm the skill does not duplicate an existing workflow.
6. Summarize what changed and which use case it improves.

## License

By contributing, you agree that your contribution is released under the repository's [CC BY 4.0 license](LICENSE).
