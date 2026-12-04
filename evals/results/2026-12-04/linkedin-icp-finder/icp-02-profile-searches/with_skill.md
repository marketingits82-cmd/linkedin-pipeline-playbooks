I've turned your ICP into Sales Navigator filters and search strings you can paste. The full version is in **`icp-sales-navigator-search.md`**.

## Sales Navigator: Lead search
- **Current job title** (paste as is):
```
("Controller" OR "Corporate Controller" OR "Financial Controller" OR "VP Finance" OR "VP of Finance" OR "Vice President of Finance" OR "Vice President, Finance" OR "Head of Accounting" OR "Director of Accounting" OR "Accounting Director") NOT ("Assistant" OR "Project" OR "Cost" OR "Quality" OR "Plant" OR "Air Traffic" OR "Intern" OR "Sales")
```
- **Function:** Finance, Accounting.
- **Seniority:** Manager, Director, VP.
- **Geography:** US, Canada.
- **Headcount:** 51–200, 201–500.
- **Industry:** Software Development; Technology, Information and Internet; Online and Mail Order Retail.
- **Keywords** (optional; fewer results, but they're more likely to have more than one legal entity):
```
("intercompany" OR "inter-company" OR "multi-entity" OR "consolidation" OR "consolidations" OR "subsidiaries" OR "month-end close" OR "NetSuite OneWorld" OR "Sage Intacct")
```
- **Separate new-CFO list:** search CFO titles with the "Changed jobs in past 90 days" filter, then reach out to the Controller who reports to that CFO.

## Sales Navigator: Account search
Use the same headcount, industry and headquarters location filters, plus:
- Annual revenue of $10M–$100M
- Headcount growth of 10% or more
- Finance department headcount of 3 or more
- Recent activities: Funding events (past 12 months) and Senior leadership changes (past 3 months)

## X-ray strings (Google)
**Tight:**
```
site:linkedin.com/in/ ("Controller" OR "VP Finance" OR "Head of Accounting") ("SaaS" OR "marketplace") ("intercompany" OR "multi-entity" OR "consolidation") -"Assistant Controller" -"Project Controller" -intern -jobs
```
**Broader:**
```
site:linkedin.com/in/ ("Controller" OR "VP Finance" OR "VP of Finance" OR "Head of Accounting" OR "Director of Accounting") ("SaaS" OR "software" OR "marketplace" OR "e-commerce") ("NetSuite" OR "Sage Intacct" OR "month-end close" OR "consolidation") -"Assistant Controller" -"Project Controller" -intern
```
**Trigger posts:**
```
site:linkedin.com/posts ("second entity" OR "new entity" OR "new subsidiary" OR "first audit" OR "intercompany") ("controller" OR "close" OR "finance team")
```

## Signals to watch for timing
- A new CFO joins.
- The company expands into another country or opens a new entity.
- Job posts for audit preparation, such as SEC reporting or technical accounting roles.
- A Series A or B funding round in the last 12 months.
- The company is hiring in finance.

## Assumptions
- **Director of Accounting:** I added this title. Many companies this size use it instead of "Head of Accounting."
- **Assistant Controller:** I left this out to keep the list tight.
- **CFOs:** I kept them in a separate list tied to the new-CFO signal, since your file names only Controller, VP Finance and Head of Accounting.
- **Funding stage:** Sales Navigator can't filter by stage. I used revenue of $10M–$100M plus recent funding to approximate Series A/B. For an exact list, build it in Crunchbase or a similar tool and upload it to Sales Navigator.
- **Extra filters:** The 10% headcount growth and 3+ finance staff are my own choices, not from your file. Remove them if the list comes out too small.
- **Disqualifiers:**
  - Companies under 20 employees are already excluded by the headcount filter.
  - The keyword string covers single-entity companies only partly. It favours profiles that mention intercompany or consolidation work.
  - No filter can detect an in-house ERP. You'll have to check each company by hand, for example by reading their finance job posts.
- **Location:** The X-ray strings don't include a country, because profiles list a city, not "United States." Filter by location after you get results.
- **Your file:** The company name and proof points in `linkedin-profile.json` are labeled "fictional example." I treated the ICP fields as your real targeting.

I didn't change your profile file. If you want, I can add Director of Accounting to the roles and save the CFO signal and the "multi-entity required" rule into the ICP section, but only once you say yes.
