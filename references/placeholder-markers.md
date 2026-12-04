# Placeholder Markers

Last verified: December 4, 2026

Skills in this repository never invent missing facts. When something is missing, they leave a marker in the draft so the user can see exactly what to supply, check, or approve. This file is the canonical list. Skills must use only these markers, and the shared validator reads the same list from [placeholder-markers.json](placeholder-markers.json).

## Canonical markers

| Marker | Meaning | Blocks delivery | Example |
|---|---|:---:|---|
| `[PROOF NEEDED]` | A claim, metric, result, or quote has no verified source yet. | Yes | `We cut onboarding time by 40% [PROOF NEEDED].` |
| `[DETAIL NEEDED]` | A factual detail only the user knows is missing, such as a name, date, number, or URL. | Yes | `Founded in [DETAIL NEEDED] by two former recruiters.` |
| `[PERMISSION NEEDED]` | The text names a client, person, logo, quote, or private detail that may not be approved for publication. | Yes | `Trusted by Northwind Labs (fictional) [PERMISSION NEEDED].` |
| `[REVIEW NEEDED]` | Something could not be checked from here, such as an inaccessible asset, a broken link, or a value in the live LinkedIn interface. | Yes | `Featured link: product demo video [REVIEW NEEDED].` |
| `[ANONYMIZED]` | An identity or commercial detail was hidden on purpose. The text is ready to publish as written. | No | `A Series B logistics company [ANONYMIZED] cut churn by half.` |

A blocking marker means the draft is not ready to publish or send. A skill may still deliver the draft, but it must list every blocking marker and what the user needs to do about it. `[ANONYMIZED]` is informational: it tells reviewers that the vagueness is deliberate and should not be "fixed" by adding names.

## Merged and retired markers

- `[CONFIRM]` is merged into `[PROOF NEEDED]`. It was used in the case study skill for "unsupported claims", which is exactly what `[PROOF NEEDED]` means. Two markers with one meaning produced inconsistent drafts and would force the validator to treat them as synonyms.
- `[ICP]` is not a marker. It was a fill-in slot in positioning templates, like `[category]` or `[mechanism]`. Skills now write it as a lowercase slot (`[the ICP]`) so it is not confused with a pending-information marker.

## Markers and fill-in slots

- Markers are uppercase and come only from the table above.
- Fill-in slots are lowercase descriptions in brackets, such as `[specific detail from their post]`. They show the user where to personalize a template. They are not part of this list and must be replaced before sending.
- Markdown link text, such as `[NOTICE file](../NOTICE)`, is neither.

## Rules for skill authors

- Use only the markers in this file. To add a marker, add it here and to the JSON file in the same change.
- Place the marker right after the text it qualifies.
- Never remove a blocking marker by guessing. Remove it only when the user supplies the fact, source, or approval.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../NOTICE) for attribution.
