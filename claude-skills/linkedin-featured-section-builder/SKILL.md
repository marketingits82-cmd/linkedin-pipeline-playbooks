---
name: linkedin-featured-section-builder
description: Builds a focused LinkedIn Featured section from supplied posts, links, documents, case studies, lead magnets, and proof. Use when a user wants to choose, order, rewrite, audit, or refresh Featured items on a personal LinkedIn profile. Produces a three-item buyer journey with display copy, evidence checks, and no invented claims.
---

# LinkedIn Featured Section Builder

Turn an asset library into a short, useful path for the right profile visitor. Use only supplied assets and verifiable evidence.

## Gather the inputs

Ask for:

- Ideal customer and buying role
- Offer and primary outcome
- Desired next step
- Current headline and About section
- Every candidate post, article, link, document, image, video, case study, or lead magnet
- The audience, purpose, proof, date, URL, and permission status for each asset

If the user cannot share an asset, ask for an accurate summary and mark the review as provisional.

### Start from the shared profile

Paths in this skill are relative to this skill's folder. The scripts need `python3` 3.9 or later and nothing else. If `python3` is not available, ask for the inputs as usual, score by hand with the same rubric, and say in the Checks section that the scripts were not run.

1. Run `python3 scripts/profile.py missing --for linkedin-featured-section-builder --json`.
2. If a profile is found, read only what you need, such as `python3 scripts/profile.py get icp`, `get company`, `get cta`, and `get proof`. Ask only for the inputs that are still missing.
3. If no profile is found, offer once to create one with `python3 scripts/profile.py init` (it never overwrites a file), or continue by asking as usual.
4. A profile with `"fictional": true` is an example, never the user's data. Only claims in the profile's `proof` list count as verified evidence.

## Audit every asset

Assign one decision:

- **Keep:** accurate, current, useful, and aligned
- **Improve:** strategically useful but the title, description, proof, format, or destination needs work
- **Remove:** stale, redundant, weak, off-position, broken, or unsupported
- **Missing:** the sequence needs an asset that does not exist yet

Score every existing asset with the [Featured asset rubric](data/rubrics/featured-asset.json): ICP relevance, clarity before the click, evidence strength, freshness, and next-step value, each worth 0, 1, or 2, for a total out of 10. Read the rubric for the level descriptors and examples before scoring.

1. For each asset and criterion, choose the level whose descriptor matches what you can observe and write the evidence in one sentence.
2. Report a broken or logged-out-invisible destination, or an expired offer or event, as a disqualifier with its evidence.
3. Put one evaluation per asset in a list and run the scorer once for all of them:

```bash
python3 scripts/score.py --rubric data/rubrics/featured-asset.json --input assets.json
```

```json
[
  {
    "subject": "Asset title or URL",
    "rubric": "featured-asset",
    "criteria": {
      "icp_relevance": {"level": 2, "evidence": "Written for the ICP's exact problem."}
    },
    "disqualifiers": []
  }
]
```

The script's tier is the decision: **Keep**, **Improve**, or **Remove**. Use it as returned, with its total and top fixes. Engagement is not a criterion, and the rubric caps any asset with partial or no ICP relevance, so a high-engagement post never outranks a more relevant proof asset. **Missing** is your call when the sequence needs an asset that does not exist yet.

## Build the first three items

Use this default sequence:

1. **Recognition:** help the right buyer recognize the problem or point of view.
2. **Proof:** demonstrate credible expertise, process, or outcome.
3. **Next step:** offer one useful, low-friction action.

Treat this as an operating recommendation, not a LinkedIn limit. Change the order when the visitor's context supports a better sequence, and explain why.

## Write the display copy

For each selected item, provide:

- Position and job
- Asset type and source URL
- Display title
- One concise description
- Why it belongs in that position
- Proof or permission check
- Required improvement before publication

Keep the title specific and accurate. Make the description set a clear expectation for the click. Do not use vague labels such as "Learn more" or "Check this out."

## Check the copy before delivery

Run the validator on every title and description before showing it:

```bash
python3 scripts/validate.py --input featured.json
```

where `featured.json` holds `{"featured_title": "...", "featured_description": "..."}` for one item. It checks empty phrases from the [banned phrases list](data/banned-phrases.json), unresolved [placeholder markers](data/placeholder-markers.json), and, when a profile is found, numbers and client names that are not in its proof list. LinkedIn does not publish a limit for these fields, so the [character limits reference](data/linkedin-character-limits.json) has none and the length is not checked.

- Fix every error you can, such as a flagged phrase, using its suggestion.
- A blocking marker such as `[PROOF NEEDED]` or `[PERMISSION NEEDED]` stays until the user resolves it. Deliver that item as a draft and say what it needs.

## Produce the final package

Return:

1. A short diagnosis of the current Featured section
2. The recommended three-item sequence
3. One alternative sequence for a different visitor intent
4. A table of all assets: total out of 10, Keep, Improve, or Remove from the scorer, the top fix, plus any Missing items
5. Ready-to-paste titles and descriptions
6. A publication checklist
7. A quarterly refresh trigger
8. Checks: every remaining warning or blocking marker per item. If there is nothing to report, write "Checks: passed".

## Publication checklist

- Open every destination and confirm it works.
- Confirm customer names, quotes, metrics, and permissions.
- Check the order on desktop and mobile.
- Check what a logged-out visitor can see.
- Confirm the sequence matches the headline and About section.
- Remove expired offers, stale proof, and duplicated assets.
- Use one primary next step.

## Rules

- Never invent a customer, result, quote, URL, credential, or asset.
- Mark missing evidence with `[PROOF NEEDED]`.
- Mark permission uncertainty with `[PERMISSION NEEDED]`.
- Mark inaccessible assets with `[REVIEW NEEDED]`.
- Separate LinkedIn platform facts from this skill's recommendations.
- Prefer a smaller credible sequence over a full but confusing section.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../../NOTICE) for attribution.
