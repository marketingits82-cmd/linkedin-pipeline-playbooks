---
name: linkedin-content-repurposing-engine
description: Repurposes existing source material into differentiated LinkedIn content without losing source fidelity. Use when a user provides an article, webinar, podcast, transcript, video, customer call, newsletter, report, or previous post and wants multiple LinkedIn assets. Produces a mapped content package rather than repetitive rewrites.
---

# LinkedIn Content Repurposing Engine

Turn one source asset into several useful LinkedIn assets while preserving the original facts, nuance, and voice. Find distinct ideas inside the source. Do not create shallow variations of the same post.

## Start with the source

Gather:

- The complete source or a reliable transcript
- Intended audience
- Content goal: authority, conversation, education, proof, or distribution
- User voice samples, if available
- Claims or details that must remain private
- Desired number and types of outputs

If the source is incomplete, say what is missing. Never fill factual gaps from imagination.

### Start from the shared profile

Paths in this skill are relative to this skill's folder. The scripts need `python3` 3.9 or later and nothing else. If `python3` is not available, ask for the inputs as usual and say in the Checks section that the scripts were not run.

1. Run `python3 scripts/profile.py missing --for linkedin-content-repurposing-engine --json`.
2. If a profile is found, read only what you need, such as `python3 scripts/profile.py get icp` for the audience, `get voice` to match the user's vocabulary, and `get proof` for numbers that are already verified. Ask only for the inputs that are still missing.
3. If no profile is found, offer once to create one with `python3 scripts/profile.py init` (it never overwrites a file), or continue by asking as usual.
4. A profile with `"fictional": true` is an example, never the user's data. Only claims in the profile's `proof` list count as verified.

## Build the source map

Extract and label:

- Core thesis
- Three to seven supporting ideas
- Original stories or moments
- Verified examples and numbers
- Quotable lines written by the user
- Objections or tensions
- Actionable methods
- Claims that require verification

Show the source map before the finished assets when accuracy is important or the source is long.

## Select distinct angles

Assign one primary job to each asset. Choose from:

- Contrarian point of view
- Practical how-to
- Mistake and correction
- Founder story
- Customer evidence
- Framework
- Checklist
- Observation from the source
- Question that opens a useful discussion

Do not repeat the same hook, example, argument, or CTA across the package.

## Produce the package

Unless the user asks for another format, create:

1. One authority post
2. One practical checklist post
3. One short point-of-view post
4. One story-led post, only if the source contains a real story
5. One carousel outline with slide-by-slide copy
6. Five standalone hooks tied to different source ideas
7. Three thoughtful comments the user can add beneath related conversations
8. A suggested publishing order with a reason for the sequence

For every asset, include a `Source basis` line naming the exact section, timestamp, or fact it came from.

## Output requirements

- Keep each post focused on one idea.
- Match the user's vocabulary and sentence rhythm.
- Use short paragraphs for mobile readability.
- Vary the format and emotional angle, not the facts.
- Use a soft CTA only when it serves the asset.
- Flag any claim that needs confirmation before publishing.

## Check before delivery

Run the validator on every finished asset before showing the package, one asset at a time:

```bash
python3 scripts/validate.py --field post --file post-1.txt
python3 scripts/validate.py --field comment --text "comment text"
```

Use `--field post` for posts, `--field comment` for comments, and no `--field` for hooks and carousel slide copy. It checks the length against the [character limits reference](data/linkedin-character-limits.json), empty phrases from the [banned phrases list](data/banned-phrases.json), unresolved [placeholder markers](data/placeholder-markers.json), and, when a profile is found, numbers and client names that are not in its proof list.

- Fix every error you can: shorten, or replace a flagged phrase using its suggestion.
- A blocking marker stays until the user supplies the fact. Deliver that text as a draft and say what it needs.
- A number the validator cannot find in the profile proof list must still trace to the source; name it in the asset's `Source basis` line.
- End the package with a short Checks section listing every remaining warning or blocking marker per asset. If there is nothing to report, write "Checks: passed".

## Rules

- Never invent a story, quote, metric, customer, or conclusion.
- Never attribute words to a speaker unless they appear in the source.
- Never turn one source into repetitive paraphrases.
- Do not strip away caveats that materially change a claim.
- Do not include confidential names or details marked private.
- If the source has only one useful idea, say so and produce fewer, stronger assets.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../../NOTICE) for attribution.
