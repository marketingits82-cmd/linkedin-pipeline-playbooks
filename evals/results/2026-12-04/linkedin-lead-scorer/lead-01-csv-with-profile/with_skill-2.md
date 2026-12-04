**Contact Rachel Kim (Controller, Harborline) first.** She scored 95, the only A-tier lead. Three days ago she posted that her company opened a UK entity, which is the "second legal entity" trigger in your ICP. She's at a Series B marketplace with 151–200 employees and you're already connected, so start with a short DM about that new entity.

I scored all 8 leads against the ICP in `linkedin-profile.json` using the lead-scorer rubric and its scoring script. The score is out of 100: role fit 30, company fit 25, decision power 15, trigger 20, warmth 10.

| # | Name | Score | Tier | Why | Disqualifier |
|---:|---|---:|---|---|---|
| 1 | **Rachel Kim**, Controller @ Harborline | 95 | **A** | Buyer role, company matches type, size and stage, new UK entity 3 days ago, connected but no messages yet | — |
| 2 | Omar Haddad, VP Finance @ Corvid Health Software | 75 | B | Budget owner, Series A B2B SaaS with 201–500 employees, 2 mutual connections; but no trigger in the data | — |
| 3 | Greg Novak, Senior Accountant @ Pinecrest Commerce | 70 | B | Warmest lead: commented twice this month on your intercompany posts, at a Series B e-commerce company that fits; but he doesn't control the budget | — |
| 4 | Tom Reyes, Software Engineer @ Brightloop | 40 | C | Company fits, but he isn't in the finance buying group, so he can't rank above C. One like on a post | — |
| — | Aisha Bello, VP Finance @ Quillmark | 90 | Disqualified | Strong fit otherwise (new CFO last month) | Based in London; your ICP covers only the US and Canada |
| — | Lena Fischer, Head of Accounting @ Tallyfold | 60 | Disqualified | | Competitor: Tallyfold sells month-end close software |
| — | David Chen, Controller @ Mapleway Market | 60 | Disqualified | | Profile looks stale: no photo, 9 connections, current role listed as ended in 2022 |
| — | Nina Patel, CFO @ Sprout Ledger Co | 50 | Disqualified | | Single entity with 14 employees; both are on your ICP's disqualifier list |

**Summary:** 1 A, 2 B, 1 C, 4 disqualified.

**Order to contact:**
1. **Rachel:** reach out now.
2. **Greg:** reply to his comments and ask who owns the close at Pinecrest. He's best used as a way in to his Controller or VP Finance.
3. **Omar:** ask one of your 2 mutual connections for an introduction, or wait for a trigger. Check whether Corvid has more than one entity before reaching out.
4. **Tom:** don't pitch him. If anything, find Brightloop's finance lead instead.

**Assumptions:**
- **ICP file:** I used `linkedin-profile.json` as you said. Two things to know: its company is labelled "Lumen Ledger (fictional example)", and the skill's helper script didn't find it automatically, so I read it directly. If that file is a template rather than your real ICP, the scores won't reflect your market.
- **Notes column:** the Clay column map doesn't include your `Notes` column, so the reader returned no notes. I took the triggers and warmth signals from that column in the raw CSV myself. Most of the trigger scores depend on it.
- **Judgement calls:**
  - I counted Rachel's 151–200 headcount as inside your 51–200 band.
  - Tom's single like counts as light warmth, not real engagement.
  - I scored Nina as a buyer because a CFO runs finance. She's disqualified either way.
- **Aisha:** I excluded her strictly by region. If you'd take UK deals, she would be about a 90, roughly level with Rachel.
- **Missing data:** the CSV has no entity counts and no ERP information, so I couldn't check the "uses an in-house ERP" disqualifier for anyone. Confirm multiple entities for Omar and Greg's company before outreach.

The scoring input is saved at `/tmp/linkedin-eval-si8y5ljs/work/evaluations.json`, outside this project folder. I used the rubric's standard weights.
