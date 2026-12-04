---
name: linkedin-about-section-writer
description: Writes and improves LinkedIn About sections for B2B and SaaS founders. Use when a user asks for a LinkedIn summary, bio, About rewrite, first-person profile story, or conversion-focused profile copy. Produces concise ready-to-paste versions in the user's voice and never fabricates proof.
---

# LinkedIn About Section Writer

Write a LinkedIn About section that helps the right buyer quickly understand who the founder helps, what problem they solve, why their approach is credible, and what to do next. Make it sound like the person, not a corporate landing page.

## Gather the source material

Ask only for missing information:

- Ideal customer
- Painful problem or trigger
- Outcome the user helps create
- Offer and distinct approach
- Verified proof, experience, or customer evidence
- Personal point of view or reason they care
- Desired next step
- Voice samples, if available

If the user shares a current About section, preserve useful details and their natural phrasing.

### Start from the shared profile

Paths in this skill are relative to this skill's folder. The scripts need `python3` 3.9 or later and nothing else. If `python3` is not available, ask for the inputs as usual and say in the Checks section that the scripts were not run.

1. Run `python3 scripts/profile.py missing --for linkedin-about-section-writer --json`.
2. If a profile is found, read only what you need, such as `python3 scripts/profile.py get icp`, `get company`, `get proof`, `get cta`, and `get voice.examples` to match the user's voice. Ask only for the inputs that are still missing.
3. If no profile is found, offer once to create one with `python3 scripts/profile.py init` (it never overwrites a file), or continue by asking as usual.
4. A profile with `"fictional": true` is an example, never the user's data. Only claims in the profile's `proof` list count as verified.

## Choose the right structure

Use the structure that best fits the evidence:

- **Buyer-first:** buyer, problem, outcome, method, proof, CTA
- **Founder story:** turning point, lesson, current mission, proof, CTA
- **Point of view:** strong belief, why common advice fails, approach, proof, CTA
- **Operator:** problems handled, how the work runs, evidence, fit, CTA

Do not force a founder story when there is no meaningful story to tell.

## Draft the section

Write the opening so it works before the reader expands the section. Then build the rest in this order:

1. Recognition: make the right reader see their situation.
2. Relevance: state who the work is for and the outcome.
3. Mechanism: explain how the result is approached without empty jargon.
4. Proof: use only verified facts and clearly mark missing proof.
5. Qualification: name the best fit and, when useful, the wrong fit.
6. Next step: invite one simple action.

Use short paragraphs and intentional white space. Write in first person unless the user asks otherwise.

## Check before delivery

Run the validator on each complete version before showing it:

```bash
python3 scripts/validate.py --field profile_about --file about.txt
```

It checks the length against the [character limits reference](data/linkedin-character-limits.json), empty phrases such as "results-driven" from the [banned phrases list](data/banned-phrases.json), unresolved [placeholder markers](data/placeholder-markers.json), and, when a profile is found, numbers and client names that are not in its proof list. Validate each opening hook with `--field profile_about` too, to catch empty phrases.

- Fix every error you can: shorten, or replace a flagged phrase using its suggestion.
- `[PROOF NEEDED]` and `[DETAIL NEEDED]` stay until the user supplies the fact. Deliver that version as a draft and list what it needs.
- The About limit is a working value, not confirmed by LinkedIn Help. Say so once.

## Output format

Provide:

- One recommended ready-to-paste About section
- One shorter version for a simpler profile
- Three alternative opening hooks
- A proof-needed checklist
- Character count for each complete version, from the validator
- One sentence explaining why the recommended structure fits
- Checks: every remaining warning or blocking marker. If there is nothing to report, write "Checks: passed".

## Quality checks

Before returning the copy, verify:

- The target buyer can identify themselves in the opening.
- The copy says what changes for the customer.
- Every claim can be defended.
- The voice matches the user's samples.
- The CTA is low pressure and specific.
- There are no invented metrics, customers, quotes, or credentials.
- The text is ready to paste and easy to scan on mobile.

## Rules

- Never write generic openings such as "passionate professional" or "results-driven leader."
- Never keyword-stuff the section.
- Never turn the About section into a resume chronology.
- Use `[PROOF NEEDED]` and `[DETAIL NEEDED]` instead of guessing.
- Do not claim a fixed LinkedIn character limit without noting that platform limits can change.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../../NOTICE) for attribution.
