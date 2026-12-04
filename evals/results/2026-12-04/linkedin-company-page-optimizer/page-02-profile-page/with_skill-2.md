I scored the page at **7/14 ("Needs work")** and rewrote the tagline, About section, cover text, button, specialties and post plan. The two biggest problems are that none of your proof is on the page, and the page doesn't say who it's for or what result it delivers.

## Assumptions
- **Your data:** I used `linkedin-profile.json` as your real company data. Your current page doesn't show a location, and your website button goes to the home page.
- **"(fictional example)" labels:** The company name and every proof source in that file carry this label. I took them as leftover template text, used "Lumen Ledger" as the name and treated the three proof points as verified. If those results aren't real, take them out before publishing.
- **Not reviewed:** I didn't look at your website or your founders' LinkedIn profiles, so the consistency score is partly a guess.
- **Activity score:** There was no analytics export, so I scored activity from your description of the feed.

## Summary
The page is complete and easy to find in search, because "month-end close" is in the tagline and the specialties. But it speaks to "finance teams" in general and promises "close faster" with nothing to back it up. Your strongest material — the five-day close, nightly intercompany reconciliation, the Northwind result and SOC 2 — isn't on the page, and the button leads to a generic demo instead of your close diagnostic.

## Scorecard
| Area | Score | What I saw |
|---|---|---|
| Completeness | 1 | Every field is filled in except location. I couldn't check the 11-50 size. |
| Positioning | 1 | The buyer is described broadly and there's no measurable result or explanation of what you do differently. |
| Discoverability | 2 | "Month-end close" is in the tagline, plus five accurate specialties. |
| Trust | 0 | "Close faster" has no customer, number or certification behind it. |
| Conversion | 1 | A generic "Visit website" button and "Book a demo", instead of the diagnostic. |
| Consistency | 1 | The page says "finance teams" and "demo"; your positioning says multi-entity teams, a five-day close and a diagnostic. |
| Activity | 1 | About one post a week, mostly product updates with little expertise or proof. |
| **Total** | **7/14** | **Needs work** |

**Top three fixes:** add proof, then sharpen positioning, then make the next step specific.

## Ready-to-paste copy

**Tagline options**
1. Month-end close software for multi-entity finance teams. Close in five days, not twelve. *(recommended)*
2. Close the books in five days, not twelve. Nightly intercompany reconciliation for multi-entity teams.
3. Month-end close software that reconciles intercompany every night, so multi-entity teams close in five days.

**About** (also saved in `about.txt`)
> Lumen Ledger is month-end close software for multi-entity finance teams at B2B SaaS and marketplace companies.
>
> Most close delays trace back to one task: tying out intercompany balances once a month, under deadline, in spreadsheets. It usually breaks when you open a second entity, hire a new CFO, or prepare for a first audit.
>
> We reconcile intercompany balances every night instead of once at month end. By close week, most of the matching is already done, with an audit trail behind every entry. The goal is a five-day close instead of twelve.
>
> What that looks like in practice:
> - Northwind Parcel cut its close from 12 to 5 business days.
> - A Series B marketplace removed 40 hours of manual reconciliation per month.
> - SOC 2 Type II report available on request.
>
> Who we are not for: single-entity companies, teams under 20 people, or companies running an in-house ERP.
>
> Month end should be boring. If your team works weekends to tie out intercompany, book a 20-minute close diagnostic: lumen-ledger.example.com/diagnostic

**Cover image text**
- **Headline:** Close in five days, not twelve.
- **Supporting line:** Intercompany reconciled every night, with an audit trail behind every entry.
- Keep the checklist screenshot behind the text.

**Button:** Keep "Visit website", but point it at `/diagnostic` instead of the home page so it matches the end of the About. Changing the button's link may require a super admin or content admin role on the page. Remove "Book a demo" from your page entirely so there is only one next step.

**Specialties:** month-end close, intercompany reconciliation, multi-entity accounting, financial close software, audit readiness

**Other fields:** Add your headquarters location. Keep the industry (Software Development) and the size (11-50, which counts your own employees).

**Three recurring post ideas**
1. **Northwind's close timeline:** a day-by-day comparison of the 12-day close and the 5-day close. Pin this one.
2. **"Second entity" checklist:** what breaks when you add an entity. This covers your most common buying trigger.
3. **Monthly opinion post on audit readiness:** one intercompany mistake that auditors flag, and how a nightly audit trail prevents it.

## Proof gaps
- **Northwind case study:** link to it if one is public. If you have permission, a quote from their Controller would help.
- **Series B marketplace:** keep it unnamed, since that proof point is approved for anonymous use only.
- **SOC 2:** link the trust center in a post or in the Featured section.
- **Website and founder profiles:** check that they say "multi-entity" and "five days, not twelve" in the same way as the page.

## 30-day checklist
- **Week 1:** paste in the new copy, update the cover, change the button link, add the location.
- **Week 2:** publish and pin the Northwind post.
- **Week 3:** publish the second-entity checklist and ask your founders to update their headlines to match.
- **Week 4:** publish the audit-readiness post. Then export page analytics to check the engagement rate, which should be 2% or higher.
- **Ongoing:** about one post in four can be a product update; the rest should show expertise or proof.

## Checks
The validator found no errors.

| Field | Length |
|---|---|
| Tagline 1 | 88/120 |
| Tagline 2 | 101/120 |
| Tagline 3 | 108/120 |
| About | 1,025/2,000 |
| Specialties | 5/20 |

- **Limits:** LinkedIn Help doesn't publish limits for these page fields, so they're working estimates. Check them in the live editor.
- **Numbers and names:** every number and customer name in the copy matches the proof list in your profile.
- **No placeholders:** nothing is waiting on missing information.

Files are in `linkedin-page-audit/`:
- about.txt
- fields.json
- evaluation.json
