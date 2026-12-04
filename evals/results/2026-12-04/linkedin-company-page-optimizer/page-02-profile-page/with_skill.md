# Lumen Ledger LinkedIn Company Page: audit and rewrite

## Summary
Your page is complete and easy to find, but it scores **7 out of 14 ("Needs work")**. That's because it doesn't use the proof you already have. "Close faster" has nothing behind it, while your file has a 12-to-5-day customer result, a 40-hour time saving and a SOC 2 Type II report. The page also speaks to "finance teams" in general and sends people to a general demo. You sell to multi-entity teams, and your strongest next step is the 20-minute close diagnostic.

## Assumptions
- **Location:** it wasn't in the details you sent, so I counted it as missing.
- **Website and founder profiles:** I didn't see them, so I judged consistency from the page alone.
- **Proof labels — confirm before publishing:** in `linkedin-profile.json`, every proof source says "Fictional example" and the company name says "(fictional example)". You called this your proof, so I used it. Please check each claim is real and that Northwind Parcel has agreed to be named publicly.
- **Anonymous customer:** the Series B marketplace result is marked anonymized, so the copy doesn't name them.
- **Posts:** with no analytics export, I scored activity from what you described: about one post a week, mostly product updates.

## Scorecard
| Area | Score (0–2) | Evidence |
|---|---|---|
| Completeness | 1 | Every field is filled in except location, which wasn't in what you sent. |
| Positioning | 1 | The tagline names a broad buyer but no concrete outcome (5 days vs 12) and nothing on what's different (nightly intercompany reconciliation). |
| Discoverability | 2 | "Month-end close software" opens the tagline, and all five specialties are accurate search terms. |
| Trust | 0 | "Close faster" has no customer, number or certification behind it. |
| Conversion | 1 | There's one next step, but it's a generic demo on the home page, not the diagnostic. |
| Consistency | 1 | Same offer as your file, but it says "finance teams", not multi-entity, and leaves out the 5-day outcome. |
| Activity | 1 | No analytics, so judged from the feed: about 4 posts in 30 days, mostly product updates. |
| **Total** | **7 / 14** | **Needs work** |

## Top three fixes
1. **Trust:** add the Northwind result, the 40-hour result and SOC 2 Type II to the About section.
2. **Positioning:** name multi-entity teams, the 5-day outcome and nightly reconciliation in the first lines.
3. **Conversion:** use one call to action, the close diagnostic, in both the About section and the button.

## Ready-to-paste copy

**Tagline options**
1. Month-end close software for multi-entity finance teams. Close in 5 days, not 12. *(recommended)*
2. Reconcile intercompany every night. Close the books in five days instead of twelve.
3. Month-end close software that reconciles intercompany balances every night, not once at month end.

**About**
> Month-end close software for multi-entity finance teams. Lumen Ledger reconciles intercompany balances every night instead of once at month end, so the tie-out is done before close starts.
>
> Once a company opens a second legal entity, intercompany usually moves into spreadsheets. Close stretches out, the team works weekends to tie out balances, and the audit trail ends up scattered across files and inboxes.
>
> We built Lumen Ledger to make month end boring. Balances reconcile nightly, exceptions surface the day they happen, and every match keeps an audit trail. The goal: close the books in five days instead of twelve.
>
> What that looks like in practice:
> - Northwind Parcel cut its close from 12 to 5 business days.
> - A Series B marketplace removed 40 hours of manual reconciliation per month.
> - SOC 2 Type II report available on request.
>
> Built for Controllers, VPs of Finance, and Heads of Accounting at Series A and Series B companies, mostly B2B SaaS and marketplaces in the US and Canada. Probably not a fit if you run a single entity or an in-house ERP.
>
> Next step: book a 20-minute close diagnostic at lumen-ledger.example.com/diagnostic

**Cover image:** the close checklist screenshot is good, so keep it and add text on top.
- Main line: **Close the books in five days, not twelve.**
- Second line: *Intercompany reconciled every night, with a full audit trail.*

**Button:** keep "Visit website" but point it at `/diagnostic`, not the home page. That way the button and the About section ask for the same thing. I didn't choose "Request demo" because the diagnostic isn't a demo. Changing the button's link needs a Page super admin or content admin.

**Specialties:** Month-end close · Intercompany reconciliation · Multi-entity accounting · Account reconciliation · Audit readiness
"Accounting software" and "finance automation" are too broad, so I swapped them out. You can keep them too, since LinkedIn allows more than five.

**Recurring post ideas** (to replace some of the product updates)
1. **Pinned customer story:** how Northwind went from a 12-day close to a 5-day one, with the before and after.
2. **Monthly "second entity" post:** what breaks in intercompany when a company adds an entity, plus a free checklist offered with "no call needed", in your usual tone.
3. **Audit prep series:** what a first-time auditor asks for, and how a nightly audit trail answers it. Mention the SOC 2 report.

## Proof still missing
- **The headline promise:** "Close in 5 days, not 12" rests on one customer. Add a second customer result when you have one.
- **Northwind case study link:** none was provided. Add one to the About section or the Featured posts if it exists.
- **Location:** add your headquarters location to the page.

## 30-day checklist
- **Week 1:** paste the new tagline, About section and specialties. Change the button link to `/diagnostic`, update the cover text and add your location.
- **Week 2:** publish and pin the Northwind post. Ask the founders to update their LinkedIn headlines to say the same thing: multi-entity teams, 5 days instead of 12. (That's advice for their personal profiles, not the Company Page.)
- **Weeks 3–4:** post at least two expertise or proof posts out of every four. Export Page analytics from day 30 so the next audit can use real engagement numbers.

## Checks
| Field | Length | Working limit |
|---|---|---|
| Tagline 1 | 81 characters | 120 |
| Tagline 2 | 83 characters | 120 |
| Tagline 3 | 98 characters | 120 |
| About | 1,147 characters | 2,000 |
| Specialties | 5 items | 20 |

The checker found no errors, banned phrases, unfinished placeholders or numbers that aren't in your proof list. The only warning is that the Page limits above are working values that LinkedIn Help doesn't publish, so confirm them in the live fields. The proof labels in the file still need the confirmation described in Assumptions.

Files are in `audit/`:
- `company-page-audit.md`
- `evaluation.json`
- `fields.json`
