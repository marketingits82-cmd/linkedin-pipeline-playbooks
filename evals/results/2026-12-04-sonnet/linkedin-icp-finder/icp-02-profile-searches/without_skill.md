I've written the filters and Boolean strings to `sales-navigator-searches.md`. I haven't run any of them in Sales Navigator, so check the result counts when you paste them in.

**The searches**
1. **Core lead search:**
   - Geography: US and Canada.
   - Function: Finance and Accounting. Seniority: Director and VP.
   - Company headcount: 51-200 and 201-500.
   - Industries: Software Development, Technology/Information/Internet, and Online and Mail Order Retail.
   - Company type: Privately Held.
   - It includes a paste-ready title string: `(Controller OR "VP Finance" OR "VP of Finance" OR "Vice President of Finance" … ) NOT (Assistant OR Associate OR Intern …)`.
2. **Account search first:** build and save an account list, then run the lead search inside it.
3. **Trigger searches, run separately:**
   - New CFO: a CFO who has been in the role under six months.
   - Second entity: keywords like subsidiary, intercompany and multi-entity, from posts in the last 30 days.
   - First audit: keywords like audit-ready and SOC 2, plus accounting job postings such as Consolidation or Revenue Accountant.
4. **Wider net:** a broader title string to use if the core search returns fewer than about 500 leads.
5. **Free LinkedIn search:** a version for people without Sales Navigator.

**Assumptions I made**
- **Buyer:** the finance leader (Controller, VP Finance, Head of Accounting), not the CFO. The CFO appears only in the new-CFO trigger search.
- **Funding stage:** Sales Navigator has no Series A/B filter, so I used the headcount band as a stand-in. Confirm stage on Crunchbase before outreach.
- **E-commerce:** I mapped it to LinkedIn's Retail industries, and marketplaces to Technology, Information and Internet.
- **Triggers:** LinkedIn doesn't show legal entities or audit status, so these use keyword and job-posting stand-ins. They will be noisy.
- **Disqualifiers:**
  - "Fewer than 20 employees" is already excluded by the 51-200 headcount floor.
  - "Single entity" and "in-house ERP" can't be filtered, so they're in a manual checklist at the end of the file.
- **Optional filters:** the revenue range (USD 10M-100M) and finance-team size (2-10) are my guesses. Drop them if they cut the list too hard.
- **Menu names:** Sales Navigator occasionally renames filter options. Pick the closest match if one differs.

---

## Files saved by the run

### sales-navigator-searches.md

````
# Sales Navigator filters and Boolean strings: Lumen Ledger ICP

Source: linkedin-profile.json (updated 2026-12-04). Paste the quoted strings as written.
Filter names match the Sales Navigator UI as I know it. LinkedIn renames options occasionally, so pick the closest match if one differs.

## Assumptions
1. "Head of Accounting" also covers Director of Accounting, Head of Accounting and Accounting Director. "VP Finance" also covers "Vice President of Finance" and "VP, Finance".
2. The buyer is the finance leader, not the CFO. A CFO appears only in the "new CFO" trigger search (Search 3).
3. Sales Navigator has no native Series A/B filter. Stage is handled by (a) the headcount band, which usually matches those stages, and (b) a manual check on Crunchbase or the company's LinkedIn page. If your Sales Navigator plan shows a funding filter, use it.
4. "E-commerce" maps to the LinkedIn industries "Retail" / "Online and Mail Order Retail", plus "Technology, Information and Internet" for marketplaces.
5. The disqualifiers "single entity" and "in-house ERP" can't be filtered in Sales Navigator. They go in the manual checklist at the bottom. "Fewer than 20 employees" is already excluded by the 51-200 headcount floor.
6. Regions are the United States and Canada. Language is English.
7. Triggers are approximated with proxies, because LinkedIn doesn't show legal entities or audit status.

## Search 1: Core lead search (Lead filters)

| Filter | Value |
|---|---|
| Geography | United States; Canada |
| Seniority level | Director; VP; Manager (add Manager only if volume is too low) |
| Function | Finance; Accounting |
| Current job title | Controller; VP Finance; Vice President of Finance; Head of Accounting; Director of Accounting (set to "Current") |
| Company headcount | 51-200; 201-500 |
| Industry | Software Development; Technology, Information and Internet; Online and Mail Order Retail; Retail |
| Company type | Privately Held |
| Years in current position | Less than 2 years (optional, for a fresher list) |

Keywords box (leave Title filter as above, or use this instead of it):

```
(Controller OR "VP Finance" OR "VP of Finance" OR "Vice President of Finance" OR "Vice President, Finance" OR "Head of Accounting" OR "Director of Accounting") NOT (Assistant OR Associate OR Intern OR Junior OR "Senior Accountant")
```

Title filter, if you enter one term at a time (use "Include"):
`Controller`, `VP Finance`, `Vice President of Finance`, `Head of Accounting`, `Director of Accounting`
Exclude: `Assistant`, `Associate`, `Intern`, `Staff Accountant`

Note: a plain "Controller" match also returns "Assistant Controller". Keep the NOT clause or the Exclude entries. Never use "Senior Controller" as an exclude.

## Search 2: Account search first (then save leads)

Account filters:

| Filter | Value |
|---|---|
| Headquarters location | United States; Canada |
| Company headcount | 51-200; 201-500 |
| Industry | Software Development; Technology, Information and Internet; Online and Mail Order Retail |
| Annual revenue (optional) | USD 10M-100M (assumed range for Series A/B at this headcount) |
| Department headcount, Finance (optional) | 2-10 (a finance team big enough to have a close problem, small enough to still be on spreadsheets) |

Account keyword box, for marketplace and SaaS:

```
("B2B SaaS" OR SaaS OR marketplace OR "multi-entity" OR subsidiary OR "international expansion") NOT ("in-house ERP" OR "proprietary ERP")
```

Then open "Save as account list" and run Search 1 inside that list.

## Search 3: Trigger searches (run separately, save each one)

**3a. New CFO (company just changed finance leadership)**
- Lead filters: Current job title = `CFO`; `Chief Financial Officer`. Time in current position: Less than 6 months. Same geography, headcount and industry as Search 1.
- Keywords:
```
("Chief Financial Officer" OR CFO) AND (Series A OR Series B OR "venture-backed")
```
- Use the matched account list as a target list. Then pull the Controller / VP Finance from Search 1 at those accounts. Hiring a CFO is the reason to reach out, not the person you pitch.

**3b. Second legal entity or international expansion (proxy)**
- Lead filter "Posted on LinkedIn" = past 30 days, Keywords:
```
("new entity" OR "second entity" OR subsidiary OR "UK entity" OR "Canadian entity" OR "Ltd" OR "GmbH" OR "intercompany" OR "multi-entity" OR "consolidation") AND (Controller OR "VP Finance" OR "Head of Accounting")
```
- Account filter "Headquarters location" US or Canada, plus Account news / keyword "subsidiary" or "opens office".

**3c. First audit coming (proxy)**
- Keywords:
```
(audit OR "SOC 2" OR "first audit" OR "audit ready" OR "audit-ready" OR "audit readiness") AND (Controller OR "VP Finance" OR "Head of Accounting" OR "Director of Accounting")
```
- Filter: Posted on LinkedIn (past 30 days), or Job change = Yes (past 90 days).
- Also search Account jobs: "Job opportunities" = hiring for `Accounting Manager`, `Senior Accountant`, `Revenue Accountant`, `Consolidation`, `Intercompany`. A first audit and a second entity both tend to show up as hiring.

## Search 4: Wider net (if Search 1 returns fewer than ~500 leads)

```
(Controller OR "Head of Accounting" OR "VP Finance" OR "Director of Finance" OR "Finance Director" OR "Head of Finance" OR "Corporate Controller") NOT (Assistant OR Intern OR Associate)
```
Add headcount 501-1000 only as a last resort, since the ICP stops at 500.

## Free LinkedIn search (non-Sales Navigator)
Search box:
```
(Controller OR "VP Finance" OR "Head of Accounting") AND (SaaS OR marketplace OR ecommerce OR "e-commerce")
```
Filters: People > Locations (United States, Canada) > Current company size (51-200, 201-500).

## Manual qualification checklist (disqualifiers)
Check each lead's company page and profile before outreach:
- [ ] Two or more legal entities (look for "Inc." plus "Ltd/GmbH/ULC" subsidiaries, or international offices). Single entity means skip.
- [ ] No in-house or custom-built ERP mentioned (check job posts, tech stack in the company's job listings, or the "Technologies used" filter). In-house ERP means skip.
- [ ] Employee count on LinkedIn is at least 20 and in range. Shown headcount can lag.
- [ ] Funding stage is Series A or B (Crunchbase). Skip seed-only and Series D+.
- [ ] Not already a customer or in your CRM.

## Suggested workflow
1. Run Search 2, save the accounts, and apply "Save as account list".
2. Run Search 1 scoped to that list. Save it as "ICP core".
3. Run 3a, 3b, 3c and save each. Anyone in "ICP core" who also appears in a trigger search goes to the top of the queue.
4. Tag the saved leads with the matching trigger, so the opener can mention it (for example, "saw your note about the second entity").
````
