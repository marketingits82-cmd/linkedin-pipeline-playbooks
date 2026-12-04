I've turned your ICP into a Sales Navigator search pack in **`sales-navigator-search.md`**, saved in this folder. I haven't run these searches in Sales Navigator, so the filter names and result counts aren't confirmed yet. The two parts of your ICP that matter most can't be filtered directly: funding stage and having more than one legal entity. The file works around both, but you'll need to check those by hand.

**How it works:**
1. **Account search:** 51–500 employees, headquartered in the US or Canada, in software and marketplace industries, with funding in the past 12 months and a finance team of at least 3. It includes keyword strings for "SaaS or marketplace" and for signs of more than one entity. Save the results as an Account List.
2. **Lead search:** limited to that Account List, with a Boolean string for current job title. It covers Controller, VP Finance and Head of Accounting plus close variants, and excludes look-alikes such as Credit Controller, Project Controller and Air Traffic Controller.
3. **Trigger searches:**
   - **New CFO:** a separate account view using the filter for senior leadership changes in the past 3 months, plus a CFO title string paired with "changed jobs in past 90 days".
   - **Second entity:** keyword strings for intercompany, multi-entity and consolidation.
   - **First audit:** keyword strings for audit readiness.
   - **High-intent list:** a combined string for a smaller, sharper list.
4. **Regular LinkedIn:** one combined string you can use without Sales Navigator.

**Assumptions I made:**
- **Stage:** "Funding events in past 12 months" plus the headcount range stands in for Series A/B, which isn't a filter. For an exact list, upload a Crunchbase or PitchBook CSV as an Account List.
- **Multi-entity:** there's no filter for this. Keywords about international offices and subsidiaries make it more likely, but you'll need to check each company before reaching out.
- **In-house ERP:** this disqualifier can't be filtered. There's only a light NOT on "custom/in-house ERP", so it also needs a manual check.
- **Industries:** "Software" and "E-commerce" map to LinkedIn's current industry names (Software Development, Internet Marketplace Platforms and similar). If LinkedIn has renamed any, swap in the closest match.
- **Second tier:** Assistant Controller and Accounting Manager are in an optional second search, not the main one.
- **Language:** the search is English only. There's an optional French title string for Québec.

If Sales Navigator rejects a long Boolean string, split it in two and run both. AND, OR and NOT must be uppercase, and wildcards (`*`) don't work.

---

## Files saved by the run

### sales-navigator-search.md

````
# Sales Navigator search pack: Lumen Ledger ICP

Source: `linkedin-profile.json` (updated 2026-12-04)

ICP summary: Controllers, VPs of Finance and Heads of Accounting at 51–500 person B2B SaaS companies and marketplaces in the US and Canada, at Series A or B, with more than one legal entity.

---

## Assumptions

1. **Two-step workflow.** Account search first, save the results as an Account List, then run Lead search filtered to that list. Sales Navigator can't filter people by funding stage or entity count, so the account step does most of the qualifying.
2. **Industry mapping.** "Software" maps to LinkedIn's *Software Development* and *IT Services and IT Consulting*. "E-commerce" maps to *Internet Marketplace Platforms*, *Online and Mail Order Retail* and *Technology, Information and Internet*. LinkedIn changes its industry list now and then, so pick the closest matches if any of these names are missing.
3. **Stage proxy.** Sales Navigator has no "Series A/B" filter. I used *Funding events in past 12 months* together with the 51–500 headcount range as a stand-in. For an exact list, export Series A/B companies from Crunchbase, PitchBook or a similar tool and upload them as a CSV Account List.
4. **Multi-entity proxy.** No filter for "has more than one legal entity" exists. I used keywords (intercompany, multi-entity, consolidation, subsidiary) and international expansion signals. Check this by hand before outreach.
5. **Role scope.** Primary titles are Controller, VP Finance and Head of Accounting, plus close equivalents (Corporate Controller, Director of Accounting, Head of Finance, Chief Accounting Officer). Assistant Controller is a separate, optional second tier, not part of the primary search.
6. **"Controller" noise.** Titles like Credit Controller, Project Controller, Inventory Controller and Air Traffic Controller are excluded with NOT.
7. **In-house ERP disqualifier.** This can't be filtered reliably. I added a light NOT on "custom ERP" / "in-house ERP" keywords and left the rest to manual review.
8. **Canada.** The search is English only. A French-language variant for Québec is listed as optional.

---

## Step 1: Account search

| Filter | Value |
|---|---|
| Company headcount | **51–200**, **201–500** |
| Headquarters location | **United States**, **Canada** |
| Industry | Software Development; IT Services and IT Consulting; Technology, Information and Internet; Internet Marketplace Platforms; Online and Mail Order Retail |
| Funding events in past 12 months | **On** (stage proxy; turn it off if results are too thin) |
| Department headcount | Finance: **3+** (a finance team big enough to have a controller or accounting lead) |
| Headcount growth | Optional: 10%+ over 1 year (growing companies tend to add entities) |
| Keywords | Use **Account Boolean A** below |

Save the results as an Account List named **ICP – Multi-entity SaaS/Marketplace**.

### Account Boolean A: company type (paste into Keywords)
```
("B2B SaaS" OR SaaS OR "software platform" OR marketplace OR "two-sided marketplace" OR "B2B platform")
```

### Account Boolean B: multi-entity signal (tighter; run as a second pass)
```
(SaaS OR marketplace) AND (international OR global OR subsidiary OR subsidiaries OR offices OR EMEA OR UK OR Europe)
```

### Account Boolean C: exclusions (add to A or B if noise appears)
```
NOT (agency OR consultancy OR "staffing" OR "in-house ERP" OR "custom ERP" OR nonprofit)
```

**Trigger view, new CFO:** on the same account search, turn on **Senior leadership changes in past 3 months**. Save it as a separate list, **ICP – New CFO**. This is your highest-priority segment.

---

## Step 2: Lead search

| Filter | Value |
|---|---|
| Account lists | **ICP – Multi-entity SaaS/Marketplace** (or **ICP – New CFO**) |
| Current job title | Use the **Title Boolean** below |
| Function | Finance, Accounting |
| Seniority level | Director, VP, Experienced Manager, CXO |
| Geography | United States, Canada |
| Company headcount | 51–200, 201–500 (keep this on as a backstop) |
| Years in current company | Optional; leave it open. If you add it, 1–2 years catches people still fixing the process |

Optional add-on filters:
- **Posted on LinkedIn in past 30 days**: more likely to reply
- **Changed jobs in past 90 days**: new controllers or VPs who are rebuilding the close

### Title Boolean, primary (paste into Current job title)
```
("Controller" OR "Corporate Controller" OR "Financial Controller" OR "Comptroller" OR "VP Finance" OR "VP of Finance" OR "Vice President Finance" OR "Vice President of Finance" OR "Head of Finance" OR "Head of Accounting" OR "Director of Accounting" OR "Accounting Director" OR "Chief Accounting Officer") NOT ("Assistant Controller" OR "Credit Controller" OR "Project Controller" OR "Inventory Controller" OR "Air Traffic" OR "Financial Controller Intern" OR Intern OR Student)
```

### Title Boolean, second tier (optional)
```
("Assistant Controller" OR "Senior Accounting Manager" OR "Accounting Manager" OR "Director of Finance" OR "Finance Director") NOT (Intern OR Student OR "Credit Controller")
```

### Title Boolean, CFO trigger (pair with "Changed jobs in past 90 days")
```
("CFO" OR "Chief Financial Officer" OR "VP Finance" OR "VP of Finance")
```
Use this to find new CFOs, then reach their Controller or Head of Accounting with the primary title string on the same account.

### Title Boolean, Québec (optional)
```
("Contrôleur financier" OR "Contrôleuse financière" OR "Directeur des finances" OR "Directrice des finances" OR "Vice-président finances")
```

---

## Trigger and pain keyword strings (lead Keywords field)

Run these on top of the Step 2 lead search to find people already talking about the problem. Each one can be used alone.

**Second entity / intercompany**
```
(intercompany OR "inter-company" OR "multi-entity" OR "multi entity" OR consolidation OR "legal entity" OR subsidiaries)
```

**Audit readiness**
```
("first audit" OR "audit readiness" OR "audit ready" OR "financial audit" OR "SOX readiness" OR "GAAP audit" OR "audit trail")
```

**Slow close**
```
("month-end close" OR "month end close" OR "close process" OR "close the books" OR "faster close" OR reconciliation OR "account reconciliation")
```

**Combined, high-intent (smaller, sharper list)**
```
("month-end close" OR "month end close" OR reconciliation) AND (intercompany OR "multi-entity" OR consolidation OR audit)
```

---

## Same search on regular LinkedIn (no Sales Navigator)

Paste into the main search bar, open **People**, then add Locations = United States, Canada.
```
("Controller" OR "VP Finance" OR "VP of Finance" OR "Head of Accounting" OR "Director of Accounting") AND (SaaS OR marketplace) NOT ("Credit Controller" OR "Project Controller" OR "Air Traffic" OR Intern)
```

---

## Disqualifiers and how each is handled

| Disqualifier | How it's handled |
|---|---|
| Fewer than 20 employees | Already excluded by the 51–500 headcount filter |
| Single entity | **Can't be filtered.** Keywords make it less likely; check by hand (look for subsidiaries, international offices, or "Inc." plus "Ltd." entities on the company site or in filings) |
| In-house ERP | **Can't be filtered reliably.** There's a light NOT on keywords; check job posts and the tech stack (e.g., postings for "ERP developer") before outreach |

---

## Tips

- **Boolean syntax:** AND, OR and NOT must be uppercase. Put exact phrases in "straight quotes". Use parentheses to group terms. Sales Navigator doesn't support wildcards (`*`).
- If a string gets rejected or returns 0 results, split it in two and run both. Long strings sometimes hit field limits.
- Add **Lead filter → Exclude** for current customers and open opportunities (via CRM sync or a saved Lead List), so you don't pitch people who are already in your pipeline.
- Save each Step 2 search with alerts turned on. New matches (new hires, job changers) will then appear weekly.
````
