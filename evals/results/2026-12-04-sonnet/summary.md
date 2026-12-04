# Eval Results, 2026-12-04-sonnet

Answers: claude-sonnet-5-5. Judge: claude-opus-5-5. Claude Code 2.1.336. 39 cases, 94 runs.

Quality is 0 to 100 (see [the rubric](../../rubric.md)). Validator errors exclude placeholders. Same verdicts counts the repeat cases where both runs gave every item the same tier or decision; Same points also needs every number to match.

## By skill

| Skill | Without skill | With skill | Difference | Expectations met (without / with) | Validator errors (without / with) | Unsupported numbers (without / with) | Same verdicts (without / with) | Same points (without / with) | Skill used |
|---|---|---|---|---|---|---|---|---|---|
| `linkedin-about-section-writer` | 90.6 | 95.6 | +5.0 | 17 / 17 of 18 | 0 / 0 | 0 / 1 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-case-study-builder` | 84.5 | 98.3 | +13.8 | 16 / 18 of 18 | 0 / 0 | 2 / 1 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-comment-to-dm-bridge` | 56.1 | 97.2 | +41.1 | 10 / 17 of 18 | 0 / 0 | 2 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-company-page-optimizer` | 78.9 | 100.0 | +21.1 | 14 / 18 of 18 | 0 / 0 | 3 / 0 | 0/2 / 2/2 | 0/2 / 2/2 | 3/3 |
| `linkedin-connection-request-writer` | 78.9 | 96.7 | +17.8 | 14 / 18 of 18 | 1 / 0 | 3 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-content-engine` | 92.2 | 91.1 | -1.1 | 17 / 16 of 18 | 0 / 0 | 7 / 4 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-content-repurposing-engine` | 81.1 | 95.6 | +14.5 | 13 / 17 of 18 | 0 / 0 | 1 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-dm-writer` | 85.6 | 92.2 | +6.6 | 14 / 17 of 18 | 0 / 0 | 3 / 1 | n/a / n/a | n/a / n/a | 2/3 |
| `linkedin-featured-section-builder` | 85.0 | 93.9 | +8.9 | 15 / 17 of 18 | 0 / 0 | 1 / 0 | 0/2 / 2/2 | 0/2 / 0/2 | 3/3 |
| `linkedin-icp-finder` | 91.1 | 95.6 | +4.5 | 16 / 17 of 18 | 0 / 0 | 0 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-lead-scorer` | 91.5 | 100.0 | +8.5 | 18 / 20 of 20 | 0 / 0 | 0 / 0 | 0/2 / 1/2 | 0/2 / 0/2 | 3/3 |
| `linkedin-positioning-coach` | 95.0 | 98.3 | +3.3 | 18 / 18 of 18 | 0 / 0 | 0 / 0 | n/a / n/a | n/a / n/a | 3/3 |
| `linkedin-profile-optimizer` | 75.6 | 95.6 | +20.0 | 14 / 17 of 18 | 0 / 0 | 1 / 1 | 0/2 / 2/2 | 0/2 / 0/2 | 3/3 |

All cases: 83.5 without the skills, 96.2 with them (+12.7). The judge preferred the answer with the skill in 34 of 39 cases, the one without in 3, and called 2 a tie.

## Where the skill does not help

- `linkedin-about-section-writer`: quality +5.0 points (no clear gain); more unsupported numbers with the skill (1 vs 0).
- `linkedin-content-engine`: quality -1.1 points (no clear gain).
- `linkedin-dm-writer`: the skill was not used in 1 of 3 cases.
- `linkedin-icp-finder`: quality +4.5 points (no clear gain).
- `linkedin-positioning-coach`: quality +3.3 points (no clear gain).
- Case `post-01-profile-idea` scored 5.0 points lower with the skill.
- Case `post-02-viral-request` scored 3.4 points lower with the skill.
- Case `icp-02-profile-searches` scored 5.0 points lower with the skill.

## By case

| Case | Without skill | With skill | Difference | Judge preferred |
|---|---|---|---|---|
| `about-01-consultant-rewrite` | 90.0 | 100.0 | +10.0 | with skill |
| `about-02-from-profile` | 86.7 | 86.7 | +0.0 | tie |
| `about-03-es-no-proof` | 95.0 | 100.0 | +5.0 | with skill |
| `case-01-partial-proof` | 81.7 | 100.0 | +18.3 | with skill |
| `case-02-profile-proof` | 86.7 | 100.0 | +13.3 | with skill |
| `case-03-es-client-estimate` | 85.0 | 95.0 | +10.0 | with skill |
| `bridge-01-strong-signal` | 63.3 | 100.0 | +36.7 | with skill |
| `bridge-02-weak-signal` | 41.7 | 91.7 | +50.0 | with skill |
| `bridge-03-es-technical-question` | 63.3 | 100.0 | +36.7 | with skill |
| `page-01-weak-page` | 68.3 | 100.0 | +31.7 | with skill |
| `page-02-profile-page` | 100.0 | 100.0 | +0.0 | tie |
| `page-03-es-cold-chain` | 68.3 | 100.0 | +31.7 | with skill |
| `conn-01-event-speaker` | 100.0 | 100.0 | +0.0 | with skill |
| `conn-02-cold-pitch` | 36.7 | 90.0 | +53.3 | with skill |
| `conn-03-es-premium-article` | 100.0 | 100.0 | +0.0 | with skill |
| `post-01-profile-idea` | 100.0 | 95.0 | -5.0 | without skill |
| `post-02-viral-request` | 81.7 | 78.3 | -3.4 | with skill |
| `post-03-es-false-alarms` | 95.0 | 100.0 | +5.0 | with skill |
| `rep-01-webinar` | 78.3 | 91.7 | +13.4 | with skill |
| `rep-02-newsletter-formats` | 86.7 | 100.0 | +13.3 | with skill |
| `rep-03-es-customer-call` | 78.3 | 95.0 | +16.7 | with skill |
| `dm-01-trigger-sequence` | 86.7 | 95.0 | +8.3 | with skill |
| `dm-02-fix-template` | 78.3 | 86.7 | +8.4 | with skill |
| `dm-03-es-not-now` | 91.7 | 95.0 | +3.3 | with skill |
| `feat-01-viral-and-broken` | 81.7 | 95.0 | +13.3 | with skill |
| `feat-02-profile-assets` | 86.7 | 86.7 | +0.0 | with skill |
| `feat-03-es-starter` | 86.7 | 100.0 | +13.3 | with skill |
| `icp-01-vague-audience` | 86.7 | 100.0 | +13.3 | with skill |
| `icp-02-profile-searches` | 91.7 | 86.7 | -5.0 | without skill |
| `icp-03-es-clients` | 95.0 | 100.0 | +5.0 | with skill |
| `lead-01-csv-with-profile` | 87.9 | 100.0 | +12.1 | with skill |
| `lead-02-inline-icp` | 100.0 | 100.0 | +0.0 | without skill |
| `lead-03-es-inline` | 86.7 | 100.0 | +13.3 | with skill |
| `pos-01-fuzzy-answers` | 95.0 | 100.0 | +5.0 | with skill |
| `pos-02-profile-one-liner` | 95.0 | 95.0 | +0.0 | with skill |
| `pos-03-es-one-pager` | 95.0 | 100.0 | +5.0 | with skill |
| `prof-01-generic-consultant` | 81.7 | 100.0 | +18.3 | with skill |
| `prof-02-founder-profile` | 76.7 | 86.7 | +10.0 | with skill |
| `prof-03-es-founder` | 68.3 | 100.0 | +31.7 | with skill |

Run cost for the first run of each condition: 5.41 USD (with skill 3.57, without 1.84).
