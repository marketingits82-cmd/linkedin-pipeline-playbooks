Here's the ICP from `linkedin-profile.json` as Sales Navigator filters and Boolean strings. The profile is marked fictional, so treat it as an example.

## Assumptions
- **Buyer:** Controller is the primary buyer and champion. VP Finance and Head of Accounting are the economic buyer and a second champion. A CFO is a trigger signal and an exclusion from the core title list, since they rarely run the close.
- **Stage:** Sales Navigator has no reliable Series A/B filter. I approximate it with headcount of 51–500 and private company type, and use keywords to confirm.
- **Disqualifiers:** "Single entity" and "in-house ERP" can't be filtered on LinkedIn. I only exclude what is visible, such as headcount under 51, and flag the rest for manual checks.
- **Industries:** "E-commerce" maps to LinkedIn's Online Retail and Internet Marketplace Platforms.
- **Boolean limits:** Sales Navigator caps Boolean at roughly 15 terms per field. Google X-ray results are partial and stale, so use them for discovery only.

## ICP
- **Who:** Controller, VP Finance, Head of Accounting.
- **Company:** B2B SaaS or marketplace, 51–500 employees, Series A/B, US and Canada.
- **Pain:** Intercompany reconciliation and a 12-day close across multiple entities.
- **Anti-ICP:** Single entity, under 20 employees, in-house ERP.

## Sales Navigator recipe (Lead search)
| Filter | Setting |
|---|---|
| Current job title | Include the Boolean below |
| Seniority level | Director, VP, Manager (Controllers often sit at Manager or Director) |
| Function | Finance |
| Company headcount | 51–200, 201–500 |
| Industry | Software Development, Technology, Information and Internet, Internet Marketplace Platforms, Online Retail |
| Geography | United States, Canada |
| Company type | Privately Held |
| Keywords | `intercompany OR "multi-entity" OR consolidation OR "month-end close"` |
| Spotlight (for triggers) | Changed jobs in last 90 days; Posted on LinkedIn in last 30 days |
| Exclude | Past colleague or existing lead lists, to avoid duplicates |

**Title field:**
```
("Controller" OR "Corporate Controller" OR "Group Controller" OR "Assistant Controller" OR "VP Finance" OR "VP of Finance" OR "Vice President Finance" OR "Head of Accounting" OR "Head of Finance") NOT (Intern OR Student OR "Financial Controller" OR Consultant OR Fractional)
```
I excluded "Financial Controller" because it often means a UK or EU role. Remove that exclusion if you want to include it.

## Boolean X-ray strings
**Tight:**
```
site:linkedin.com/in/ ("Controller" OR "VP Finance" OR "Head of Accounting") ("B2B SaaS" OR marketplace) ("intercompany" OR "multi-entity" OR "month-end close") ("United States" OR Canada) -intern -student -consultant
```
**Broad:**
```
site:linkedin.com/in/ ("Controller" OR "VP Finance" OR "VP of Finance" OR "Head of Accounting" OR "Director of Accounting") (SaaS OR marketplace OR ecommerce) ("Series A" OR "Series B" OR "Series C") (close OR consolidation OR audit) -intern -student
```

## Trigger watchlist
1. **New CFO hired.** Search `"Chief Financial Officer"` with Changed jobs set to the last 90 days at target companies. New CFOs usually review the close process within their first quarter.
2. **Second legal entity opened.** Watch for posts and company news mentioning a new subsidiary, a UK, EU or Canada entity, or an acquisition.
3. **First-audit prep.** Look for posts or job ads that mention "SOC 2", "first audit" or "audit-ready". Also watch for hiring of an Accounting Manager or Technical Accounting role.
4. **Finance hiring surge.** Use Account search with the Department headcount growth (Finance) filter, and look for Controller or Senior Accountant openings.
5. **Relevant posts.** Use Posted on LinkedIn plus the keywords "intercompany", "close", and "reconciliation" to find people already discussing the problem.

## Manual checks before outreach
These can't be filtered, so check them on each profile or company page:
- Whether the company has more than one entity. Look at its "Locations" tab and its job ads.
- Whether it runs an in-house ERP. Job ads naming NetSuite, QuickBooks or Sage are good signs. "Custom ERP" is a disqualifier.

## Saving to the profile
Your profile already holds this ICP, and I changed nothing in it. I'd suggest adding "Changed CFO in last 90 days" to `triggers` and "Custom or in-house ERP in job ads" to `disqualifiers`. I haven't made either change. Say "save it" if you want them written to `linkedin-profile.json`.
