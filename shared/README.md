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
