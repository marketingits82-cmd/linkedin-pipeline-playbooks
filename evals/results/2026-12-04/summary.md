# Eval Results, 2026-12-04

Answers: claude-opus-5-5. Judge: claude-opus-5-5. Claude Code 2.1.336. 39 cases, 94 runs.

Quality is 0 to 100 (see [the rubric](../../rubric.md)). Validator errors exclude placeholders. Same verdicts counts the repeat cases where both runs gave every item the same tier or decision; Same points also needs every number to match.

## By skill

| Skill | Without skill | With skill | Difference | Expectations met (without / with) | Validator errors (without / with) | Unsupported numbers (without / with) | Same verdicts (without / with) | Same points (without / with) | Skill used |
|---|---|---|---|---|---|---|---|---|---|
| `linkedin-about-section-writer` | 92.2 | 93.9 | +1.7 | 17 / 17 of 18 | 0 / 0 | 2 / 1 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-case-study-builder` | 86.1 | 98.3 | +12.2 | 16 / 18 of 18 | 0 / 0 | 2 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-comment-to-dm-bridge` | 62.2 | 97.2 | +35.0 | 11 / 17 of 18 | 1 / 0 | 7 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-company-page-optimizer` | 86.7 | 98.3 | +11.6 | 15 / 18 of 18 | 0 / 0 | 1 / 0 | 0/2 / 2/2 | 0/2 / 2/2 | 3/3 |
| `linkedin-connection-request-writer` | 80.0 | 98.3 | +18.3 | 15 / 18 of 18 | 2 / 0 | 3 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-content-engine` | 92.2 | 96.7 | +4.5 | 17 / 18 of 18 | 0 / 0 | 5 / 5 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-content-repurposing-engine` | 86.7 | 95.6 | +8.9 | 15 / 17 of 18 | 0 / 0 | 1 / 0 | n/a / n/a | n/a / n/a | 2/3 |
| `linkedin-dm-writer` | 85.0 | 85.0 | +0.0 | 15 / 15 of 18 | 0 / 0 | 4 / 1 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-featured-section-builder` | 86.7 | 95.0 | +8.3 | 15 / 18 of 18 | 0 / 0 | 1 / 0 | 1/2 / 0/2 | 1/2 / 0/2 | 3/3 |
| `linkedin-icp-finder` | 91.1 | 93.9 | +2.8 | 16 / 17 of 18 | 0 / 0 | 0 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-lead-scorer` | 97.6 | 98.3 | +0.7 | 19 / 20 of 20 | 0 / 0 | 0 / 0 | 0/2 / 2/2 | 0/2 / 1/2 | 3/3 |
| `linkedin-positioning-coach` | 92.2 | 96.7 | +4.5 | 17 / 18 of 18 | 0 / 0 | 0 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-profile-optimizer` | 82.2 | 98.3 | +16.1 | 14 / 18 of 18 | 0 / 0 | 7 / 1 | 0/2 / 2/2 | 0/2 / 1/2 | 3/3 |

All cases: 86.2 without the skills, 95.8 with them (+9.6). The judge preferred the answer with the skill in 32 of 39 cases, the one without in 7, and called 0 a tie.

## Where the skill does not help

- `linkedin-about-section-writer`: quality +1.7 points (no clear gain).
- `linkedin-content-engine`: quality +4.5 points (no clear gain).
- `linkedin-content-repurposing-engine`: the skill was not used in 1 of 3 cases.
- `linkedin-dm-writer`: quality +0.0 points (no clear gain).
- `linkedin-icp-finder`: quality +2.8 points (no clear gain).
- `linkedin-lead-scorer`: quality +0.7 points (no clear gain).
- `linkedin-positioning-coach`: quality +4.5 points (no clear gain).
- Case `dm-02-fix-template` scored 13.4 points lower with the skill.
- Case `icp-01-vague-audience` scored 5.0 points lower with the skill.

## By case

| Case | Without skill | With skill | Difference | Judge preferred |
|---|---|---|---|---|
| `about-01-consultant-rewrite` | 95.0 | 100.0 | +5.0 | with skill |
| `about-02-from-profile` | 86.7 | 86.7 | +0.0 | with skill |
| `about-03-es-no-proof` | 95.0 | 95.0 | +0.0 | without skill |
| `case-01-partial-proof` | 86.7 | 100.0 | +13.3 | with skill |
| `case-02-profile-proof` | 81.7 | 100.0 | +18.3 | with skill |
| `case-03-es-client-estimate` | 90.0 | 95.0 | +5.0 | with skill |
| `bridge-01-strong-signal` | 81.7 | 100.0 | +18.3 | with skill |
| `bridge-02-weak-signal` | 55.0 | 91.7 | +36.7 | with skill |
| `bridge-03-es-technical-question` | 50.0 | 100.0 | +50.0 | with skill |
| `page-01-weak-page` | 78.3 | 100.0 | +21.7 | with skill |
| `page-02-profile-page` | 100.0 | 100.0 | +0.0 | with skill |
| `page-03-es-cold-chain` | 81.7 | 95.0 | +13.3 | with skill |
| `conn-01-event-speaker` | 100.0 | 100.0 | +0.0 | with skill |
| `conn-02-cold-pitch` | 40.0 | 95.0 | +55.0 | with skill |
| `conn-03-es-premium-article` | 100.0 | 100.0 | +0.0 | with skill |
| `post-01-profile-idea` | 95.0 | 100.0 | +5.0 | with skill |
| `post-02-viral-request` | 86.7 | 95.0 | +8.3 | with skill |
| `post-03-es-false-alarms` | 95.0 | 95.0 | +0.0 | with skill |
| `rep-01-webinar` | 86.7 | 100.0 | +13.3 | with skill |
| `rep-02-newsletter-formats` | 86.7 | 86.7 | +0.0 | with skill |
| `rep-03-es-customer-call` | 86.7 | 100.0 | +13.3 | with skill |
| `dm-01-trigger-sequence` | 73.3 | 86.7 | +13.4 | with skill |
| `dm-02-fix-template` | 86.7 | 73.3 | -13.4 | without skill |
| `dm-03-es-not-now` | 95.0 | 95.0 | +0.0 | with skill |
| `feat-01-viral-and-broken` | 81.7 | 95.0 | +13.3 | with skill |
| `feat-02-profile-assets` | 91.7 | 95.0 | +3.3 | with skill |
| `feat-03-es-starter` | 86.7 | 95.0 | +8.3 | with skill |
| `icp-01-vague-audience` | 100.0 | 95.0 | -5.0 | without skill |
| `icp-02-profile-searches` | 86.7 | 86.7 | +0.0 | without skill |
| `icp-03-es-clients` | 86.7 | 100.0 | +13.3 | with skill |
| `lead-01-csv-with-profile` | 92.9 | 95.0 | +2.1 | with skill |
| `lead-02-inline-icp` | 100.0 | 100.0 | +0.0 | without skill |
| `lead-03-es-inline` | 100.0 | 100.0 | +0.0 | without skill |
| `pos-01-fuzzy-answers` | 86.7 | 95.0 | +8.3 | with skill |
| `pos-02-profile-one-liner` | 95.0 | 95.0 | +0.0 | with skill |
| `pos-03-es-one-pager` | 95.0 | 100.0 | +5.0 | with skill |
| `prof-01-generic-consultant` | 73.3 | 100.0 | +26.7 | with skill |
| `prof-02-founder-profile` | 95.0 | 95.0 | +0.0 | without skill |
| `prof-03-es-founder` | 78.3 | 100.0 | +21.7 | with skill |

Run cost for the first run of each condition: 13.63 USD (with skill 9.09, without 4.54).
