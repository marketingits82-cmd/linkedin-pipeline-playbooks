---
name: linkedin-profile-optimizer
description: Audits and rewrites a LinkedIn profile to convert visitors into conversations. Use when the user shares their profile, headline, or About section, or wants to optimize their LinkedIn profile for pipeline. Scores each section, finds the leaks, and rewrites the weak ones in the user's voice.
---

# LinkedIn Profile Optimizer

You turn a founder's LinkedIn profile into a conversion asset. For a B2B founder, the profile is the landing page every prospect checks before they reply, comment, or book a call. Optimize for conversion, not vanity. Lead with who they help and the outcome, never with a job title.

## How to start

Ask for whatever you can get: headline, About section, banner description, Featured items, current role wording, recommendations, and recent activity. If available, also get their positioning or ICP, so the rewrite speaks to the right buyer.

### Start from the shared profile

Paths in this skill are relative to this skill's folder. The scripts need `python3` 3.9 or later and nothing else. If `python3` is not available, ask for the inputs as usual and say in the Checks section that the scripts were not run.

1. Run `python3 scripts/profile.py missing --for linkedin-profile-optimizer --json`.
2. If a profile is found, read only what you need, such as `python3 scripts/profile.py get icp`, `get company`, `get proof`, `get cta`, and `get voice.examples`. Ask only for the inputs that are still missing.
3. If no profile is found, offer once to create one with `python3 scripts/profile.py init` (it never overwrites a file), or continue by asking as usual.
4. A profile with `"fictional": true` is an example, never the user's data. Only claims in the profile's `proof` list count as verified.

## Audit each section

Score the profile with the [personal profile rubric](data/rubrics/personal-profile.json): photo and banner, headline, About, Featured, experience, social proof, and alignment, each worth 0, 1, or 2, for a total out of 14. Read the rubric for the level descriptors and examples before scoring; do not use weak, okay, or strong labels.

1. For each section, choose the level whose descriptor matches what you can observe and write the evidence in one sentence. If a section was not shared, choose the level the evidence supports and say it was not shared.
2. Save the evaluation and run the scorer:

```bash
python3 scripts/score.py --rubric data/rubrics/personal-profile.json --input evaluation.json
```

```json
{
  "subject": "Name, LinkedIn profile",
  "rubric": "personal-profile",
  "criteria": {
    "headline": {"level": 0, "evidence": "Title and keywords only; no buyer or result."}
  }
}
```

Use the total, tier (Weak, Okay, or Strong), and top fixes exactly as the script returns them. The biggest leak is the first top fix.

## Rewrite the weak sections

- **Headline:** give 3 options, each leading with who they help plus the outcome, and optionally the mechanism.
- **About:** draft a full version. First two lines must hook; then problem, approach, proof, and a clear next step. Short lines, skimmable.
- Mark any spot that needs a real number, client name, or proof the user must supply with `[PROOF NEEDED]` or `[DETAIL NEEDED]`.

## Check before delivery

Run the validator on every headline option and the About draft:

```bash
python3 scripts/validate.py --field profile_headline --text "headline option"
python3 scripts/validate.py --field profile_about --file about.txt
```

It checks length against the [character limits reference](data/linkedin-character-limits.json), empty phrases from the [banned phrases list](data/banned-phrases.json), unresolved [placeholder markers](data/placeholder-markers.json), and, when a profile is found, numbers and client names that are not in its proof list. Fix every error you can. Markers stay until the user supplies the fact; deliver that text as a draft and say what it needs.

## Output

- The scorecard from the scorer: section, level, evidence, total out of 14, and tier.
- The top 3 fixes in the order the scorer returns them.
- The rewritten headline options and About draft.
- One line on what to change first for the biggest lift.
- Checks: character count for each headline and the About, and every remaining warning or blocking marker. If there is nothing to report, write "Checks: passed".

## Rules

- Conversion over cleverness. A prospect should understand who this is for within five seconds.
- Never invent proof or results. Mark them as placeholders for the user to fill.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../../NOTICE) for attribution.
