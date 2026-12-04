---
name: linkedin-case-study-builder
description: Turns verified client notes, project details, testimonials, and outcomes into credible LinkedIn case study assets. Use when a user wants to write a case study post, customer story, proof post, Featured section asset, or sales proof from raw evidence. Separates verified facts from missing proof and never fabricates results.
---

# LinkedIn Case Study Builder

Turn raw delivery evidence into a useful customer story that demonstrates judgment, process, and outcomes. Protect credibility and client confidentiality. A smaller verified result is stronger than an impressive invented one.

## Build the evidence ledger

Gather and classify:

- Client identity and permission status
- Starting situation
- Business problem and consequences
- Constraints
- Work completed
- Key decision or insight
- Timeline
- Baseline and outcome metrics
- Client quotes with their exact source
- What cannot be disclosed
- Desired reader and next step

Create three lists before writing:

- **Verified:** supported by supplied evidence
- **Needs confirmation:** plausible but not yet supported
- **Private:** excluded or anonymized

Do not draft until the key outcome and permission status are clear. If they are unavailable, create an anonymized process story and label it accordingly.

### Start from the shared profile

Paths in this skill are relative to this skill's folder. The scripts need `python3` 3.9 or later and nothing else. If `python3` is not available, ask for the inputs as usual and say in the Checks section that the scripts were not run.

1. Run `python3 scripts/profile.py missing --for linkedin-case-study-builder --json`.
2. If a profile is found, read only what you need, such as `python3 scripts/profile.py get proof` for results that are already verified, with their source and permission, `get icp` for the desired reader, `get cta` for the next step, and `get voice`. Ask only for the inputs that are still missing.
3. If no profile is found, offer once to create one with `python3 scripts/profile.py init` (it never overwrites a file), or continue by asking as usual.
4. A profile with `"fictional": true` is an example, never the user's data. Only claims in the profile's `proof` list count as verified.

A proof item marked `private` may inform the story but is never published. An item marked `anonymized` is published only without names.

## Choose the right case study angle

- **Before and after:** use when baseline and outcome are verified.
- **Decision story:** use when the strongest value was a strategic choice.
- **Constraint story:** use when a difficult limit shaped the solution.
- **Process story:** use when metrics are unavailable but the method is useful.
- **Customer voice:** use when an approved testimonial carries the proof.

## Build the core narrative

Use this sequence:

1. Specific result or tension
2. Relevant starting situation
3. The real diagnosis
4. What changed and why
5. Verified outcome
6. Transferable lesson
7. Low-pressure next step

Focus on the customer's transformation, not the provider's self-praise.

## Produce the proof package

Create:

- One full LinkedIn case study post
- One short proof post
- One Featured section title and description
- Three proof snippets for profile, proposal, or DM use
- One carousel outline
- One evidence ledger showing the source behind every metric and quote
- A permission checklist before publication, including every validator warning
- The offer to save newly verified proof to the shared profile

## Check before delivery

Run the validator on every publishable piece: the full post, the short proof post, each proof snippet, and the Featured title and description.

```bash
python3 scripts/validate.py --field post --file case-study.txt
python3 scripts/validate.py --input featured.json
```

`featured.json` holds `{"featured_title": "...", "featured_description": "..."}`. It checks the length against the [character limits reference](data/linkedin-character-limits.json), empty phrases from the [banned phrases list](data/banned-phrases.json), unresolved [placeholder markers](data/placeholder-markers.json), and, when a profile is found, numbers and client names that are not in its proof list.

- Fix every error you can: shorten, or replace a flagged phrase using its suggestion.
- A blocking marker stays until the user supplies the fact. Deliver that text as a draft and say what it needs.
- Every number or client name the validator reports as not in the profile proof list is a warning to resolve: either it is in the evidence ledger with its source, or it gets `[PROOF NEEDED]`. List these warnings in the permission checklist.

## Save new proof to the profile

When the user confirms a result is verified and approved, offer to add it to the profile's `proof` list so other skills can cite it. Never write without a clear yes.

1. Show the exact item: `claim` (the exact statement, with its number or name), `type` (`client`, `metric`, `testimonial`, or `certification`), `source` (where someone can verify it), `permission` (`public`, `anonymized`, or `private`), and `verified_on` (today's date).
2. Find the file with `python3 scripts/profile.py locate`. If there is none, offer `python3 scripts/profile.py init` first.
3. Add the item without changing existing ones, then run `python3 scripts/profile.py check` and report the result.

## Rules

- Never invent or round up metrics.
- Never combine results from different customers.
- Never write a quote the client did not say.
- Never expose a client, employee, or commercial detail without permission.
- Use `[PROOF NEEDED]` for unsupported claims and `[ANONYMIZED]` for hidden identities. See the [placeholder markers reference](../../references/placeholder-markers.md).
- Distinguish correlation from causation.
- State the measurement window and baseline when reporting change.
- Remove vanity metrics when they do not support the business outcome.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../../NOTICE) for attribution.
