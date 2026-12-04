# Claude Skills

Installable skills for focused LinkedIn jobs. Each folder contains one `SKILL.md` entry point with the workflow, quality checks, and output contract Claude follows.

## Requirements

- Claude Code, or another Claude surface that loads skills.
- `python3` 3.9 or later for the scripts inside each skill. They use only the Python standard library, so there is nothing else to install. Check with `python3 --version`.

Without `python3`, the skills still work: Claude follows the same rubric and rules by hand and says in its Checks section that the scripts were not run.

## Install a skill in Claude Code

Choose one skill folder, then copy the complete folder, including its `scripts/` and `data/` folders, to one of these locations:

- Personal use across all projects: `~/.claude/skills/<skill-name>/`
- One project only: `.claude/skills/<skill-name>/`

Example:

```bash
mkdir -p ~/.claude/skills
cp -R claude-skills/linkedin-about-section-writer ~/.claude/skills/
```

Start Claude Code after copying the folder. Claude can activate the skill automatically when your request matches its description, or you can invoke it directly:

```text
/linkedin-about-section-writer
```

Claude Code watches existing skill directories for changes. If this is the first skill directory created during an active session, restart Claude Code so it can discover the directory.

Official documentation: [Extend Claude with skills](https://code.claude.com/docs/en/skills)

## What the scripts add

Each skill folder carries copies of the shared scripts it needs. Claude runs them during the task:

| Script | What it does | Used by |
|---|---|---|
| `scripts/profile.py` | Finds your shared profile and tells the skill which inputs are still missing, so Claude stops asking the same questions | Every skill |
| `scripts/validate.py` | Checks ready-to-paste copy against LinkedIn character limits, empty phrases, unresolved placeholder markers, and the proof in your profile | Every skill that writes copy |
| `scripts/score.py` | Turns a rubric evaluation into a total, a tier, and the top fixes, so the same evaluation always gets the same score | Company Page Optimizer, Featured Section Builder, Lead Scorer, Profile Optimizer |
| `scripts/read_linkedin.py` | Reads LinkedIn's Connections export and lead lists from Clay, Sales Navigator, or a CRM | Lead Scorer, ICP Finder |

Output that went through the validator ends with a short **Checks** section listing anything still to fix or confirm. The scripts are documented in [shared/README.md](../shared/README.md).

## Create your shared profile

The profile is one JSON file with your company, ICP, voice, verified proof, and main call to action. Every skill reads it, so you answer those questions once. It is optional: without it, skills ask as before.

1. Create an empty profile with any installed skill. It never overwrites an existing file:

   ```bash
   python3 ~/.claude/skills/linkedin-lead-scorer/scripts/profile.py init --path ~/.claude/linkedin-profile.json
   ```

2. Open `~/.claude/linkedin-profile.json` and fill in what you know. Leave anything unknown empty. The fields are described in `data/profile.schema.json` inside any skill folder, and `data/profile.example.json` shows a complete fictional example.
3. Check it:

   ```bash
   python3 ~/.claude/skills/linkedin-lead-scorer/scripts/profile.py check --profile ~/.claude/linkedin-profile.json
   ```

   `check` reports errors and lists empty fields. To see what one skill still needs, run `profile.py missing --for <skill-name>`.

Skills look for the profile in this order and use the first one found:

1. The path in the `LINKEDIN_PROFILE` environment variable
2. `linkedin-profile.json` in the current working directory, for a per-project profile
3. `~/.claude/linkedin-profile.json`

Only list proof you can verify: anything outside the `proof` list is treated as unverified. Mark each proof item `public`, `anonymized`, or `private`; skills never publish a private one. Your profile holds private business details, so keep it out of any repository. This repository ignores `linkedin-profile.json` in `.gitignore`.

Some skills offer to save their result to the profile: the ICP Finder saves your ICP, the Positioning Coach saves your offer, mechanism, and outcome, and the Case Study Builder adds newly verified proof. They show the exact change and write only after you confirm.

## Run your first audit

With the Profile Optimizer installed and your profile filled in, start Claude Code and ask:

```text
/linkedin-profile-optimizer Audit my LinkedIn profile. Here is my headline, About section, and Featured list: ...
```

Claude reads your profile, asks only for what is missing, scores each section with the rubric through `score.py`, rewrites the weakest sections, validates the rewrites, and ends with the Checks section. Run the same audit again with the same input and the score is the same.

## Use a skill from this repository without installing it

Give Claude access to the repository, point it to the selected `SKILL.md`, and ask it to follow that skill for the task. Installing the folder is better for repeated use because Claude can discover it automatically.

## Available skills

| Skill | Best for | Starter prompt |
|---|---|---|
| [LinkedIn About Section Writer](linkedin-about-section-writer/SKILL.md) | Writing one conversion-focused About section | `Write my LinkedIn About section from these positioning notes and keep my voice.` |
| [LinkedIn Case Study Builder](linkedin-case-study-builder/SKILL.md) | Turning verified outcomes into proof assets | `Build a LinkedIn case study from these client notes. Mark anything that needs confirmation.` |
| [LinkedIn Comment to DM Bridge](linkedin-comment-to-dm-bridge/SKILL.md) | Deciding if a public interaction should move to DMs | `Review this post and comment exchange. Should I reply publicly, DM, or stop?` |
| [LinkedIn Company Page Optimizer](linkedin-company-page-optimizer/SKILL.md) | Auditing and rewriting a Company Page | `Audit this LinkedIn Company Page and give me the three highest-impact fixes.` |
| [LinkedIn Connection Request Writer](linkedin-connection-request-writer/SKILL.md) | Writing relevant 200 or 300 character notes | `Write a connection request for this prospect and tell me if no note is better.` |
| [LinkedIn Content Engine](linkedin-content-engine/SKILL.md) | Turning a new idea into a founder-led post | `Turn this idea into a LinkedIn post for my ICP in my voice.` |
| [LinkedIn Content Repurposing Engine](linkedin-content-repurposing-engine/SKILL.md) | Extracting distinct assets from an existing source | `Repurpose this transcript into a source-traceable LinkedIn content package.` |
| [LinkedIn DM Writer](linkedin-dm-writer/SKILL.md) | Writing warm DMs and follow-ups after contact | `Write the next DM in this conversation without pitching too early.` |
| [LinkedIn Featured Section Builder](linkedin-featured-section-builder/SKILL.md) | Turning proof and resources into a focused Featured sequence | `Audit these assets and build my first three LinkedIn Featured items.` |
| [LinkedIn ICP Finder](linkedin-icp-finder/SKILL.md) | Defining an ICP and practical search filters | `Turn this offer and customer evidence into a focused LinkedIn ICP.` |
| [LinkedIn Lead Scorer](linkedin-lead-scorer/SKILL.md) | Ranking prospects against a defined ICP | `Score these prospects against my ICP and explain every disqualifier.` |
| [LinkedIn Positioning Coach](linkedin-positioning-coach/SKILL.md) | Clarifying and pressure-testing positioning | `Build and pressure-test my positioning from these customer notes.` |
| [LinkedIn Profile Optimizer](linkedin-profile-optimizer/SKILL.md) | Auditing the complete personal profile | `Audit my LinkedIn profile and rewrite the weakest sections first.` |

## Choose the right skill

- Use the **Profile Optimizer** for the full personal profile and the **About Section Writer** for a deeper About-section draft.
- Use the **Content Engine** when starting from an idea and the **Content Repurposing Engine** when starting from an existing source.
- Use the **Featured Section Builder** to choose and order proof assets, and the **Case Study Builder** when the proof asset still needs to be created.
- Use the **Connection Request Writer** before connection, the **Comment to DM Bridge** for a public-to-private transition, and the **DM Writer** after a real private conversation begins.
- Use the **ICP Finder** to define fit and the **Lead Scorer** to evaluate actual prospects against that fit.

## Get better outputs

1. Provide source material instead of asking Claude to guess.
2. Fill in your shared profile, or include your ICP, objective, and natural voice when relevant.
3. Label confidential details before sharing them.
4. Verify claims, customer names, quotes, and metrics before publishing.
5. Treat the first result as a working draft and give specific feedback.

## Safety and accuracy

These skills are designed to mark missing evidence instead of inventing it. The validator flags numbers and client names that are not in your profile's proof list, but it only checks against what you listed. You remain responsible for checking claims, permissions, platform limits, and final copy before using an output publicly.
