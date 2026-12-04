I've written the Sales Navigator filters and Boolean strings to **`sales-navigator-search.md`** in this folder. I haven't run any of the strings in Sales Navigator, so check the first page of results before you rely on them.

**Core lead search filters:**
- **Current job title:** paste Boolean A from the file
- **Function:** Finance, Accounting
- **Seniority:** CXO, VP, Director, Experienced Manager
- **Geography:** United States, Canada
- **Company headcount:** 51–200 and 201–500
- **Company type:** Privately Held
- **Industry:** Software Development; Technology, Information and Internet; Internet Marketplace Platforms; Online and Mail Order Retail

**Title Boolean you can paste now:**
```
("controller" OR "financial controller" OR "corporate controller" OR "VP Finance" OR "VP of Finance" OR "Vice President Finance" OR "Vice President of Finance" OR "Head of Accounting" OR "Head of Finance" OR "Director of Accounting" OR "Accounting Director" OR "Chief Accounting Officer") NOT ("assistant" OR "intern" OR "project controller" OR "stock controller" OR "credit controller" OR "inventory controller" OR "quality controller" OR "financial controls" OR "game" OR "air traffic" OR "sales" OR "FP&A")
```

**Also in the file:**
- A strict title string with only your three roles, plus an optional French version for Quebec.
- Keyword strings for multi-entity fit, close pain and accounting tools, and audit readiness, plus an optional NOT to filter out in-house ERPs.
- Six saved searches, one for each trigger:
  - **Second legal entity:** multi-entity keywords
  - **New CFO:** "Senior leadership changes in last 3 months"
  - **First audit:** audit keywords
  - **Newly hired Controller or VP Finance:** "Changed jobs in past 90 days"
  - **Series A/B:** "Funding events in past 12 months"
- An optional account list to scope every lead search, and a checklist for what you have to confirm by hand.

**Assumptions:**
1. **Series A/B has no filter in Sales Navigator.** I used "Funding events in past 12 months" plus the headcount range instead, so you'll need to confirm the stage by hand.
2. **"Multi-entity" has no filter either.** I used keywords like intercompany and subsidiaries, which miss some companies. That's why the core search leaves them out and only the trigger searches use them.
3. **I added close equivalents to your three roles,** such as Corporate Controller, Director of Accounting and Head of Finance. The strict string sticks to your three.
4. **"Controller" brings in noise,** like project, stock and credit controllers, so the NOT clause removes those titles. I also excluded FP&A; delete that term if you want FP&A leaders too.
5. **Your disqualifiers:** "Fewer than 20 employees" is already covered by the 51+ headcount floor. "Single entity" and "in-house ERP" can't be filtered reliably, so they're on the manual checklist.
