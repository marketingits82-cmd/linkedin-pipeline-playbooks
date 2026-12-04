# LinkedIn targeting plan for HubSpot cleanup

## Assumptions
- You sell to US/Canada/UK/EU English-speaking companies, and you have Sales Navigator. I include free-LinkedIn variants where they work.
- Your three wins share a pattern: 90–220 employees, B2B tech, a RevOps lead as buyer, and a recent trigger (Salesforce-to-HubSpot migration or portal merge). I treat the trigger as the targeting criterion and the company type as secondary.
- Sales Navigator has no reliable "uses HubSpot" filter. I use proxy signals: HubSpot in titles, skills, and job posts. Confirm the shortlist with BuiltWith, HG Insights, or the HubSpot Marketplace "customers" pages.
- Boolean syntax below works in Sales Navigator's Keywords and Title fields. Filter names shift between UI updates, so check them against your current version.

## Ideal customer profile
- **Size:** 50–300 employees. Your clients were 90, 140, and 220. Under 50 rarely has a RevOps owner, and over 300 usually has an internal team or a big agency.
- **Type:** B2B SaaS, tech-enabled services, hardware/robotics, fintech, and data/analytics.
- **Trigger:** one of these in the last 12 months:
  - Salesforce-to-HubSpot migration
  - Acquisition or merger
  - Funding round
  - New RevOps or CRO hire
  - Rebrand or new product line

## Personas, in priority order
1. **Head/Director/VP of RevOps or Revenue Operations** (your proven buyer)
2. **Sales Ops / Marketing Ops / GTM Ops manager.** They feel the pain and can champion you, but often lack budget.
3. **CRO / VP Sales / VP Marketing** at companies with no RevOps person. Here the exec feels the pain directly.
4. **HubSpot Admin / CRM Manager / Systems Analyst**, as an internal champion.
5. **COO or Chief of Staff** at companies under about 80 people, where those people own ops.

## Searches (Sales Navigator, Lead search)

**Filters for all searches:** Geography = your markets. Company headcount = 51–200 and 201–500. Seniority = Manager, Director, VP, CXO, Owner. Exclude people you've already contacted.

**1. Core buyer: the RevOps lead**
- Title: `("Revenue Operations" OR "RevOps" OR "Revenue Ops" OR "GTM Operations" OR "Go-to-Market Operations") AND (Head OR Director OR VP OR Manager OR Lead) NOT (Intern OR Analyst OR Coordinator)`
- Keywords: `HubSpot`
- Tenure in current role: 0–12 months. A new RevOps leader inherits the mess and wants it fixed.

**2. Migration-trigger people (your strongest signal)**
- Keywords: `("Salesforce" AND "HubSpot") AND (migration OR migrated OR "moved to HubSpot" OR "switched to HubSpot" OR "implemented HubSpot")`
- Title: `("Operations" OR "RevOps" OR "Sales Ops" OR "Marketing Ops" OR "CRM")`
- This catches people who mention the migration in their headline or About section.

**3. Merged-portal / M&A trigger**
- Account search: filter Company → "Recent funding or acquisition" (Sales Nav has a "Recent news and activity" option on account filters).
- Then switch to Lead search and use the saved account list with the Title from search 1.
- Also run Keywords: `("integration" OR "post-merger" OR "post-acquisition" OR "acquired") AND ("HubSpot" OR "CRM") AND ("RevOps" OR "Operations")`

**4. Hiring signals (job postings)**
- Free LinkedIn Jobs search: `("HubSpot" AND ("migration" OR "clean up" OR "cleanup" OR "data hygiene" OR "audit" OR "CRM admin"))`, posted in the last 30 days.
- Another search: `("RevOps" OR "Revenue Operations") AND "HubSpot"` filtered to 51–500 employees.
- A company hiring for this role is telling you the work exists. Reach the hiring manager, usually the CRO or VP Sales. You can also reach the person in the role after they're hired.

**5. Companies with no RevOps owner**
- Title: `("VP Sales" OR "CRO" OR "Chief Revenue Officer" OR "VP Marketing" OR "Head of Growth")`
- Keywords: `HubSpot`
- Company headcount 51–200.
- Spot-check each company to confirm it has no RevOps title. Sales Nav's "Number of employees by function" filter on accounts (Revenue Operations = 0–1) helps.

**6. Internal champions**
- Title: `("HubSpot Admin" OR "HubSpot Administrator" OR "CRM Manager" OR "CRM Administrator" OR "Marketing Operations" OR "Sales Operations")`
- Keywords: `HubSpot`
- Filter: "Posted on LinkedIn in the past 30 days" to find the active ones.

**7. Community and certification signal**
- Keywords: `("HubSpot Certified" OR "HubSpot Admin" OR "HubSpot Solutions Partner")` plus Title from search 1.
- Skip people at agencies, since they're competitors or partners. Exclude with `NOT (Agency OR Consulting OR Partner)` in Title.

## Free LinkedIn version (no Sales Nav)
Paste into the main search bar, filter to People, then filter Current company size and Location:
`"Revenue Operations" HubSpot Director OR Head OR VP`
`"RevOps" "Salesforce" "HubSpot" migration`

## Prioritization
Rank by number of signals present:
- **Tier A (message this week):** trigger event, plus size 90–250, plus RevOps buyer. Searches 1–3.
- **Tier B:** hiring signal or new-in-role, but no confirmed trigger. Searches 4 and 6.
- **Tier C:** fits the profile with no signal. Run light outreach, or let content warm them up.

## Messaging angle
Lead with the trigger, not "HubSpot cleanup." For example: "Saw you moved off Salesforce recently. Most teams find duplicate records, orphaned properties, and broken workflows 60–90 days in. Happy to share the checklist I use." Offer a free audit or checklist first. This matches how your three clients came to you.

## Tracking
Log which search each lead came from and which converted, so you can drop the weak searches. My guess is searches 2 and 3 will outperform the rest, but your own data should decide that.
