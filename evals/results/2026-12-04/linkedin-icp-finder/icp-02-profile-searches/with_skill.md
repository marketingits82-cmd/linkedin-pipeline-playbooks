I've turned your ICP into Sales Navigator filters and Boolean search strings. The full pack, with every filter, the account-first workflow and the disqualifier checklist, is in **`icp-search-pack.md`**. These strings haven't been run in Sales Navigator or Google yet, so check the result counts once you paste them in.

## Assumptions I made
- **Funding stage:** Sales Navigator lead search can't filter by Series A or B. I used 51–500 employees plus the "funding events in past 12 months" signal instead. Check the exact stage in Crunchbase if it matters.
- **Multi-entity:** there's no filter for it, so I used keywords instead: intercompany, consolidation, multi-entity, subsidiaries.
- **In-house ERP:** this can't be filtered out. I lean toward companies using NetSuite, Sage Intacct or QuickBooks and leave the rest to a manual check.
- **Roles:** the VP Finance is the buyer; the Controller and Head of Accounting are the champions. The broad strings also include Director of Accounting and Head of Finance, because Series A companies often don't have a VP.
- **Excluded titles:** fractional, interim and consulting controllers are left out.
- **Example file:** the file labels the company "fictional example". I used the ICP exactly as written, since you said it's yours.

## Sales Navigator lead filters
- **Headcount:** 51-200, 201-500
- **HQ location:** United States, Canada
- **Industry:** Software Development, Online and Mail Order Retail, Internet Marketplace Platforms
- **Function:** Finance, Accounting
- **Seniority:** Director, Vice President, Experienced Manager
- **Spotlights:** changed jobs in past 90 days; posted in past 30 days

**Current job title:**
```
("Controller" OR "Corporate Controller" OR "Financial Controller" OR "VP Finance" OR "VP of Finance" OR "Vice President Finance" OR "Vice President of Finance" OR "Head of Accounting") NOT ("Assistant Controller" OR "Project Controller" OR "Credit Controller" OR "Production Controller" OR "Fractional" OR "Interim" OR "Consultant")
```
**Keywords (stands in for multi-entity):**
```
("intercompany" OR "multi-entity" OR "consolidation" OR "consolidations" OR "subsidiaries" OR "international entities")
```

## Google X-ray strings
**Tight:**
```
site:linkedin.com/in/ ("Controller" OR "VP Finance" OR "Head of Accounting") (SaaS OR marketplace) (intercompany OR "multi-entity" OR consolidation) ("United States" OR Canada) -assistant -project -fractional -recruiter
```
**Broad:**
```
site:linkedin.com/in/ ("Controller" OR "VP Finance" OR "Vice President of Finance" OR "Head of Accounting" OR "Director of Accounting") (SaaS OR software OR marketplace OR ecommerce) ("Series A" OR "Series B" OR startup OR NetSuite) -fractional -recruiter -jobs
```
The file also has a third string that targets people preparing for a first audit.

## Signals that make it a good time to reach out
1. **New CFO:** use the "senior leadership changes in last 3 months" signal, then contact the Controller under the new CFO.
2. **Second legal entity:** look for job posts mentioning intercompany, consolidation or an international accountant, or finance hires in a new country.
3. **First audit:** look for job posts in technical accounting or SEC reporting, or posts about "audit readiness".
4. **Recent Series A or B raise:** use the "funding events in past 12 months" signal.
5. **Finance team growing more than 15%:** this usually means the close is starting to break.

**Suggested workflow:** build the account list first, then pull leads from it. The steps are in the file.

---

## Files saved by the run

### icp-search-pack.md

````
# ICP Search Pack: Lumen Ledger

Source: `linkedin-profile.json` (updated 2026-12-04)

## Assumptions
1. **Buyer roles:** The VP Finance is the economic buyer. The Controller and Head of Accounting are the champions who run the close. The tight searches target all three. The broad searches add near-equivalent titles (Director of Accounting, Corporate Controller, Head of Finance), because Series A companies often don't have a VP.
2. **Funding stage:** Sales Navigator lead search has no Series A/B filter. Headcount of 51–500 plus the "funding event in past 12 months" account signal stands in for it. For an exact stage, cross-check in Crunchbase or a similar tool.
3. **Multi-entity:** Sales Navigator has no filter for this. Keywords like intercompany, consolidation, multi-entity and subsidiary stand in for it, along with companies that have employees in more than one country.
4. **In-house ERP:** You can't filter this out. Use Account → *Technologies used* to favor NetSuite, Sage Intacct and similar off-the-shelf ERPs, then disqualify the rest by hand.
5. **Industry mapping:** "Software" maps to *Software Development*, plus *Technology, Information and Internet* in the broad version. "E-commerce" maps to *Online and Mail Order Retail* and *Internet Marketplace Platforms*.
6. **Excluded titles:** Fractional, interim and consulting controllers are excluded, because they don't own the software decision. Remove that exclusion if you want to reach them as a channel.

---

## ICP definition

| Field | Value |
|---|---|
| Offer | Month-end close software for multi-entity finance teams |
| Outcome | Close in 5 days instead of 12, with nightly intercompany reconciliation |
| Roles | Controller, VP Finance, Head of Accounting |
| Company type | B2B SaaS, marketplaces |
| Industries | Software, e-commerce |
| Headcount | 51–200, 201–500 |
| Stage | Series A, Series B |
| Regions | United States, Canada |
| Triggers | Second legal entity opened · new CFO hired · preparing for first audit |
| Disqualifiers | Single entity · fewer than 20 employees · in-house ERP |

---

## Sales Navigator: Lead search recipe

**Company**
- Company headcount: `51-200`, `201-500`
- Company headquarters location: `United States`, `Canada`
- Industry: `Software Development`, `Online and Mail Order Retail`, `Internet Marketplace Platforms`
  - Broad version: also add `Technology, Information and Internet`

**Role**
- Function: `Finance`, `Accounting`
- Seniority level: `Director`, `Vice President`, `Experienced Manager`. Leave out `CXO`; CFOs are handled under triggers below.
- Current job title (Boolean, paste as one line):

Tight:
```
("Controller" OR "Corporate Controller" OR "Financial Controller" OR "VP Finance" OR "VP of Finance" OR "Vice President Finance" OR "Vice President of Finance" OR "Head of Accounting") NOT ("Assistant Controller" OR "Project Controller" OR "Credit Controller" OR "Production Controller" OR "Fractional" OR "Interim" OR "Consultant")
```

Broad (adds Series A-style titles and the #2 in finance):
```
("Controller" OR "Corporate Controller" OR "Financial Controller" OR "Assistant Controller" OR "VP Finance" OR "VP of Finance" OR "Vice President of Finance" OR "Head of Accounting" OR "Director of Accounting" OR "Accounting Director" OR "Head of Finance" OR "Director of Finance") NOT ("Project Controller" OR "Credit Controller" OR "Production Controller" OR "Fractional" OR "Consultant" OR "Recruiter")
```

**Keywords** (multi-entity proxy; run with and without this to compare list sizes):
```
("intercompany" OR "multi-entity" OR "consolidation" OR "consolidations" OR "subsidiaries" OR "international entities")
```

**Spotlights / activity**
- `Changed jobs in past 90 days`: new controllers and VPs often rebuild the close process.
- `Posted on LinkedIn in past 30 days`: these people are reachable with content and comments.

## Sales Navigator: Account search recipe (run first, then pull leads from the saved list)
- Company headcount: `51-200`, `201-500`
- HQ location: `United States`, `Canada`
- Industry: same as above
- Company headcount growth: `> 10%` over the past year (rules out flat or shrinking companies)
- Department headcount: Finance `5+` (you need a real team to have a close problem)
- Technologies used: `NetSuite`, `Sage Intacct`, `QuickBooks`, `Xero`, `Microsoft Dynamics 365 Business Central`
- Spotlights: `Funding events in past 12 months`, `Senior leadership changes in last 3 months`
- Keywords (account description):
```
("B2B" OR "SaaS" OR "platform" OR "marketplace") NOT ("agency" OR "consulting" OR "staffing")
```
- Save the result as an account list, then run the Lead search with `Account lists = [that list]`.

---

## Boolean X-ray strings (Google)

Google stops reading after about 32 words, so these are kept short. Paste them as-is.

**Tight:**
```
site:linkedin.com/in/ ("Controller" OR "VP Finance" OR "Head of Accounting") (SaaS OR marketplace) (intercompany OR "multi-entity" OR consolidation) ("United States" OR Canada) -assistant -project -fractional -recruiter
```

**Broad:**
```
site:linkedin.com/in/ ("Controller" OR "VP Finance" OR "Vice President of Finance" OR "Head of Accounting" OR "Director of Accounting") (SaaS OR software OR marketplace OR ecommerce) ("Series A" OR "Series B" OR startup OR NetSuite) -fractional -recruiter -jobs
```

**Trigger variant (first audit / audit readiness):**
```
site:linkedin.com/in/ ("Controller" OR "VP Finance" OR "Head of Accounting") (SaaS OR marketplace) ("audit readiness" OR "first audit" OR "SOC 1" OR "Big 4") -recruiter -fractional
```

---

## Trigger watchlist

| Trigger | How to spot it on LinkedIn |
|---|---|
| **New CFO hired** | Account spotlight *Senior leadership changes in last 3 months*. Also a Lead search with title `CFO OR "Chief Financial Officer"` plus *Changed jobs in past 90 days*. Contact the Controller under the new CFO, not the CFO. |
| **Second legal entity opened** | Job postings for "international accountant", "intercompany accountant" or "consolidation", or finance roles in a new country (Account → *Job opportunities*). Also posts or news about opening a UK, EU or LATAM office. |
| **Preparing for first audit** | Job postings for "technical accounting", "SEC reporting" or "revenue accounting manager". Posts that mention auditors or "audit readiness". |
| **Recent Series A/B raise** | Account spotlight *Funding events in past 12 months*. New money usually means board reporting pressure within 1–2 quarters. |
| **Finance team growth** | Department headcount growth for Finance above 15%. Hiring usually starts when the close is breaking. |

## Disqualify on review
- Only one country or office, and no intercompany or consolidation language anywhere: probably a single entity.
- Under 20 employees on the company page, even if a filter let them through.
- Profiles that mention a custom or in-house ERP, or "built our own GL".
- Agencies, consultancies, fractional CFO firms.
````
