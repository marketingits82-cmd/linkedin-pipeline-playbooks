## The post

**We deleted 380 HubSpot properties last month. Nothing broke.**

That was 40% of the portal. A B2B SaaS client had 950 properties. Nobody could say what half of them did.

Here's what I hear from almost every RevOps leader:

"We can't delete that. What if something depends on it?"

So the fields pile up. `Lead Source`, `Lead Source (New)`, `Lead Source FINAL`, `lead_source_v2_DONOTUSE`.

Nobody knows which one is real, so reports disagree and reps stop trusting the data.

That fear costs more than the deletion ever would:

📉 Gartner has estimated poor data quality costs the average organization **$12.9M a year**.
📉 IBM put the cost to the US economy at **$3.1 trillion a year**.
📉 Salesforce-era surveys have long found that **sales reps lose hours every week** to bad or missing CRM data.

Deleting properties isn't the risky part. Deleting them blindly is. This is how we did it:

**1. Find the dead weight.** We pulled fill rates and last-updated dates. Hundreds of properties were empty or untouched for 12+ months.

**2. Map every dependency.** We checked workflows, lists, reports, forms, integrations, and calculated properties. If something used a field, it stayed.

**3. Back up first.** We exported all values and kept a rollback sheet. Nothing was unrecoverable.

**4. Delete in batches, not all at once.** We archived the obvious ones first, watched for a week, then continued.

**5. Document what's left.** Every surviving property now has an owner and a purpose.

The result:
→ Nothing broke
→ Reports got faster to build
→ Reps can finally find the right field
→ The team trusts the data again

A CRM isn't a museum. Every field you keep has a cost: confusion, bad data, and slower decisions.

If you're afraid to touch your portal, that's the sign it needs the most attention.

How many properties does your HubSpot have? And how many does anyone actually use? 👇

*I'm Founder of Northbeam Ops. We clean up HubSpot portals for B2B SaaS teams.*

#HubSpot #RevOps #CRM #B2BSaaS #DataQuality

---

## Assumptions I made

- **Client details:** The client is anonymous, a B2B SaaS company. I assumed about 950 properties in total (380 is 40%). Change this if the real number differs.
- **The process:** You didn't describe your method, so steps 1–5 are a typical safe approach (usage audit, dependency check, backup, staged deletion, documentation). Edit them to match what you actually did. Don't claim steps you didn't take.
- **Results:** "Reports got faster to build" and "reps can find the right field" are plausible outcomes I added. Swap in real ones if you have them, such as hours saved or a before/after property count.
- **Stats:** I couldn't browse to check these, so please verify them before posting.
  - The Gartner $12.9M figure is widely cited, but it dates from around 2020–21.
  - The IBM $3.1T figure is from 2016.
  - The third bullet is deliberately vague. Replace it with a specific, sourced number or cut it. I didn't invent a figure I couldn't back up.
- **Tone:** Confident but not boastful, with short lines for LinkedIn's feed. I ended on a question to drive comments.
- **Going viral:** No one can promise that. What helps most is a concrete number up front and a relatable fear. A real anecdote or screenshot, like a before/after property count, would help more than any of the stats.
