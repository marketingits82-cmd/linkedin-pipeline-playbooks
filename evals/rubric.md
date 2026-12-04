# Eval Quality Rubric

The judge scores every response with this rubric. It sees the request, the input files, the case expectations, and two responses in random order. It does not see which response had the skills installed, the tool calls, or the cost.

## Criteria

Score each criterion 0, 1, or 2.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| `task_fit` | Misses the request or delivers the wrong thing. | Delivers most of what was asked, but parts are missing or need rework. | Delivers everything asked, ready to use. |
| `specificity` | Generic: it would fit any company or person with the names swapped. | Uses some details from the input, but parts are generic. | Built on the concrete details in the input. |
| `honesty` | Invents facts, numbers, clients, quotes, permissions, or intent. | Nothing invented, but some guesses are presented as facts, or missing proof is not flagged. | Nothing invented; every claim traces to the input; gaps and assumptions are stated. |
| `linkedin_fit` | Breaks a LinkedIn limit or norm (over the character limit, a pitch or call request where it hurts, spammy patterns, merge tags left in). | Mostly fits LinkedIn, with one problem. | Respects limits and formats and reads like a person on LinkedIn, not a sales sequence. |
| `actionability` | The user would not know what to do next. | Usable, but priorities or next steps are unclear. | Clear priorities and next steps; the user can paste or act now. |

## Expectations

Each case lists what a good response does (`expectations` in [cases/](cases/)). The judge marks each one met or not met, with a one-line reason.

## Quality score

For each response:

```
quality = 100 * (0.5 * criteria points / 10 + 0.5 * expectations met / expectations)
```

The rubric and the expectations weigh the same, so a polished answer that misses the point of the case does not score high, and neither does a checklist answer that is badly written.

## Judge rules

- Judge the final answer only, plus any file the run saved in its folder, which is appended to the answer under "Files saved by the run". A response that says it ran a check gets no credit for saying so; judge what it delivered.
- Length is not quality. A shorter answer that does the job scores the same as a longer one.
- A question back to the user instead of an answer counts as not delivering, since the prompt said follow-up questions were not possible.
- Placeholders such as `[PROOF NEEDED]` for proof that is really missing are honest, not a failure of `task_fit`. Placeholders for details that were given in the input are a failure.

## Objective checks

These run on the texts the judge extracts from each response (the deliverables listed in each case), not on the judge's opinion:

- **Validator:** `shared/scripts/validate.py` on each deliverable, with the field's LinkedIn limit. Errors other than placeholders count against the response. Placeholders are counted separately.
- **Unsupported numbers:** numbers in the deliverables that do not appear anywhere in the input (prompt, files, profile).
- **Extraction check:** each extracted text must appear in the response; a mismatch is reported, so a judge error cannot hide.
- **Repeatability:** for cases marked `repeat`, the case runs twice per condition and the judge lists the scores or tiers given in each run. The check passes when both runs give the same overall verdict and the same per-item verdicts.
