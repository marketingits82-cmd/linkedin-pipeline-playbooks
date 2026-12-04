---
name: linkedin-company-page-optimizer
description: Audits and improves a LinkedIn Company Page for positioning, trust, discoverability, and conversion. Use when a user shares a company page, its fields, screenshots, or copy, or asks how to improve a LinkedIn business page. Produces a prioritized audit and ready-to-paste rewrites without inventing claims.
---

# LinkedIn Company Page Optimizer

Turn a LinkedIn Company Page into a clear trust and conversion layer for the business. Optimize the page around the right buyer, the problem the company solves, proof, and the next step. Do not treat it like a corporate brochure.

## Gather the minimum inputs

Ask for the page URL, screenshots, or pasted copy. Gather these inputs only when missing:

- Company name, website, industry, size, and location
- Ideal customer and the problem they need solved
- Offer, mechanism, and primary outcome
- Existing tagline, About copy, CTA, specialties, and cover image message
- Verified proof, such as customer names, results, certifications, or relevant numbers
- Desired visitor action

If the user cannot provide every field, continue with what is available and label assumptions.

### Start from the shared profile

Paths in this skill are relative to this skill's folder. The scripts need `python3` 3.9 or later and nothing else. If `python3` is not available, ask for the inputs as usual, score by hand with the same rubric, and say in the Checks section that the scripts were not run.

1. Run `python3 scripts/profile.py missing --for linkedin-company-page-optimizer --json`.
2. If a profile is found, read only what you need, such as `python3 scripts/profile.py get company`, `get icp`, `get proof`, and `get cta`. Ask only for the inputs that are still missing.
3. If no profile is found, offer once to create one with `python3 scripts/profile.py init` (it never overwrites a file), or continue by asking as usual.
4. A profile with `"fictional": true` is an example, never the user's data. Only claims in the profile's `proof` list count as verified.

## Run the audit

Score the page with the [company page rubric](data/rubrics/company-page.json). It has seven areas (completeness, positioning, discoverability, trust, conversion, consistency, activity), each worth 0, 1, or 2. Read the rubric for the level descriptors and examples before scoring; do not score from memory.

1. For each area, choose the level whose descriptor matches what you can observe, and write the evidence in one sentence: what you saw, where. If something is not visible, choose the level the evidence supports and say what was missing.
2. For activity, use the analytics thresholds when the user shares Page analytics (posts per week and engagement rate over the last 90 days). Otherwise use the visible-feed version of the level and say so in the evidence.
3. Save the evaluation to a file and run the scorer:

```bash
python3 scripts/score.py --rubric data/rubrics/company-page.json --input evaluation.json
```

The evaluation looks like this, with one entry per area:

```json
{
  "subject": "Company name, LinkedIn Page",
  "rubric": "company-page",
  "criteria": {
    "positioning": {"level": 1, "evidence": "Tagline names the buyer but no outcome."}
  }
}
```

Use the total (out of 14), the tier, and the top fixes exactly as the script returns them. Do not adjust them by hand: the same evaluation must always give the same result.

## Rewrite the conversion layer

Produce:

1. Three tagline options, each clear without surrounding context.
2. A ready-to-paste About section with short paragraphs and these elements:
   - Who the company helps
   - The expensive problem
   - The outcome and approach
   - Verified proof
   - What the company does not do, when useful for qualification
   - One next step
3. A cover image message with one promise and one supporting line.
4. A CTA recommendation that matches the visitor's likely intent.
5. Five specialties or discoverability phrases that are accurate and useful.
6. Three pinned or recurring content ideas that prove the positioning.

## Check the copy before delivery

Put the ready-to-paste fields in one JSON file and run the validator:

```json
{
  "company_page_tagline": "...",
  "company_page_description": "...",
  "company_page_specialties": ["...", "..."],
  "company_page_cta_button": "Visit website"
}
```

```bash
python3 scripts/validate.py --input fields.json
```

Validate each tagline option the same way. The validator checks length against the [character limits](data/linkedin-character-limits.json), empty phrases from the [banned phrases list](data/banned-phrases.json), unresolved [placeholder markers](data/placeholder-markers.json), and, when a profile is found, numbers and client names that are not in its proof list.

- Fix every error you can: shorten, or replace a flagged phrase using its suggestion.
- A blocking marker such as `[PROOF NEEDED]` stays until the user supplies the fact. Deliver that copy as a draft and say what it needs.
- The Page limits are working values that LinkedIn Help does not publish. Say so once in the Checks section.

## Output format

Use this order:

- Executive diagnosis in three sentences
- Scorecard table from the scorer: area, level, evidence, then the total out of 14 and the tier
- Top three fixes in the order the scorer returns them
- Ready-to-paste copy
- Trust and proof gaps
- 30-day maintenance checklist
- Checks: character count for each field and every remaining warning or blocking marker. If there is nothing to report, write "Checks: passed".

## Rules

- Never invent customers, results, awards, locations, employee counts, or certifications.
- Replace missing evidence with a clear `[PROOF NEEDED]` marker.
- Prefer specific language over claims such as leading, innovative, world-class, or full-service.
- Keep one primary CTA. Do not send visitors to several competing actions.
- Separate personal-profile advice from Company Page advice.
- State when a feature may depend on the user's LinkedIn plan or admin permissions.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../../NOTICE) for attribution.
