No saved profile exists, so I worked from your message.

## Assumptions
- **Offer:** a fixed-scope HubSpot cleanup covering dedupe, property and field rationalization, workflow and lifecycle repair, and data-model cleanup. The outcome is trustworthy reporting and a CRM that sales and marketing actually use.
- **Deal size:** a mid-four to low-five-figure project, so the buyer needs budget authority or an easy path to it.
- **Geography:** US, Canada, UK and Ireland. English-language markets are easier to start in, and you can change this.
- **Exclusions:** you didn't give any, so I chose them below.
- **Your pattern:** your three wins are 90 to 220 people, B2B tech or SaaS, a RevOps lead as buyer, and a recent migration or portal merge. I treated "just migrated or merged" as the main trigger and everything else as a supporting filter.

## ICP

**Segment:** B2B tech and SaaS companies with 80 to 250 employees that are mid-way through, or just finished, a CRM migration or HubSpot portal consolidation.

- **Firmographics:** B2B SaaS, robotics, hardware-adjacent, logistics tech, analytics and data. Headcount is 80 to 250 and the stage is Series A to C or profitable. They use HubSpot as the system of record.
- **Buyer:** Head, Director or Manager of Revenue Operations, or Marketing Operations. Sales Ops or a HubSpot admin works as a fallback.
- **Champion or escalation:** VP Sales, CRO, VP Marketing or COO. At 90 to 220 people these roles often own the budget and the RevOps lead sponsors the work.
- **Blocker:** an in-house agency or incumbent HubSpot partner who feels threatened.
- **Anti-ICP:**
  - Companies under 50 people. They have no RevOps owner and little budget.
  - Companies over 500 people. They have a full ops team and a procurement process.
  - B2C and ecommerce.
  - HubSpot partners and agencies, who are competitors.
  - Consultants and freelancers.
  - Companies mid-migration with an active implementation partner. That partner will likely do the cleanup themselves.

## Sales Navigator recipe (Lead search)
- **Seniority:** Manager, Director, VP, CXO
- **Current job title (include):** "Revenue Operations", "RevOps", "Marketing Operations", "Sales Operations", "GTM Operations", "HubSpot Admin"
- **Title (exclude):** Intern, Student, Consultant, Freelance, Agency
- **Company headcount:** 51-200 and 201-500. Sales Navigator has no 80 to 250 filter, so screen manually.
- **Industry:** Software Development, IT Services and IT Consulting (screen manually), Data Infrastructure and Analytics, Robotics Engineering, Transportation/Logistics/Supply Chain, Computer Software
- **Geography:** United States, Canada, United Kingdom, Ireland
- **Keywords:** `HubSpot` AND (`Salesforce` OR `migration` OR `portal`)
- **Additional filters:**
  - Changed jobs in the last 90 days. New RevOps hires often inherit a messy portal.
  - Posted on LinkedIn in the last 30 days, for warmer leads.
  - Exclude people you've already messaged.

Save two searches, one with the keyword filter and one without. The keyword filter is tighter, but many people don't put "HubSpot" in their profile.

## Boolean X-ray strings (paste into Google)

**Tight:**
```
site:linkedin.com/in/ ("Revenue Operations" OR "RevOps" OR "Marketing Operations") ("HubSpot") ("Salesforce" OR "migration" OR "migrated" OR "portal") ("SaaS" OR "robotics" OR "logistics" OR "analytics") -recruiter -consultant -freelance -agency -"HubSpot partner"
```

**Broad:**
```
site:linkedin.com/in/ ("Head of RevOps" OR "Director of Revenue Operations" OR "Revenue Operations Manager" OR "Sales Operations" OR "Marketing Operations" OR "HubSpot Admin") "HubSpot" -recruiter -consultant -agency -freelance
```

Google X-ray results are sparse and often stale, so use them to find names and then check each profile. Sales Navigator is the main tool.

## Trigger watchlist
1. **Migration or merge signals:** job posts or profile posts mentioning "Salesforce to HubSpot", "HubSpot migration", "consolidating portals", or "post-merger CRM". This is your strongest signal.
2. **M&A:** a funding or acquisition announcement for a company in your size band. Acquisitions create the two-portal problem.
3. **New RevOps hire:** someone in the role for under 6 months, or a company hiring its first RevOps person.
4. **Job postings:** HubSpot admin or RevOps roles that mention "clean up", "data hygiene", or "CRM audit". A company hiring for this has the pain but may prefer to outsource it.
5. **Complaints:** posts or comments about duplicates, broken attribution, or messy properties.

## Suggested workflow
1. Run the Sales Navigator search with the keyword filter and save it with alerts on.
2. Screen results against headcount. Look for evidence of HubSpot use through job posts, a HubSpot badge on the company site, or integration mentions.
3. Prioritise anyone matching two or more triggers.
4. Start outreach with a trigger-based note rather than a pitch. I can draft the connection notes and DMs next.

## Save to profile?
I haven't saved anything. If you want it saved so other skills stop asking, here is the block I'd write:

```json
"icp": {
  "roles": ["Head of RevOps", "Director of Revenue Operations", "RevOps Manager", "Marketing Operations Manager", "Sales Operations Manager", "HubSpot Admin"],
  "company_types": ["B2B SaaS", "B2B tech", "robotics", "logistics tech", "analytics/data"],
  "company_sizes": ["80-250 employees"],
  "industries": ["Software", "Robotics", "Logistics/Supply Chain", "Data & Analytics"],
  "stages": ["Series A-C", "profitable"],
  "regions": ["US", "Canada", "UK", "Ireland"],
  "triggers": ["Salesforce to HubSpot migration", "HubSpot portal merge or M&A", "New RevOps hire", "Job post mentioning CRM cleanup"],
  "disqualifiers": ["<50 employees", ">500 employees", "B2C/ecommerce", "HubSpot agencies and partners", "active implementation partner mid-migration"]
}
```

There's no profile file yet, so I'd run `profile.py init` first. Say yes and I'll do it.
