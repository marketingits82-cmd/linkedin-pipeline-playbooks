I wrote the post and saved a copy to `/tmp/linkedin-eval-1zgwvfbs/ws/linkedin-post.md`.

---

We deleted 380 properties from a client's HubSpot portal last month.

That's 40% of everything in it.

Nothing broke.

No failed workflows. No blank reports. No angry messages from sales.

Most teams would never try this. Deleting anything in a CRM feels like defusing a bomb:

"What if a workflow uses it?"
"What if finance needs that field?"
"Who even made this?"

So nobody deletes anything, and the portal keeps growing.

Here's what those 380 properties actually were:
→ Fields that were empty on every record
→ Duplicates ("Lead Source," "Lead source (new)," "Lead_Source_2021")
→ Leftovers from tools they stopped using years ago
→ One-off fields from campaigns nobody remembers

Here's how we deleted them without breaking anything:
1. Checked how full each property was and when it was last updated
2. Checked every one against workflows, lists, reports, forms and integrations
3. Exported all the data before touching anything
4. Removed them in batches, with time to watch for problems between each one

It's not reckless. It's just boring, careful work that nobody makes time for.

And skipping it costs real money:
📉 Gartner estimates bad data costs organizations an average of $12.9M a year.
📉 IBM estimated bad data costs the US economy $3.1 trillion a year.
📉 In a 2022 Validity survey, 44% of companies said they lose more than 10% of their annual revenue to poor-quality CRM data.

Extra properties aren't harmless. Reps fill in the wrong field, reports pull from the wrong source, and nobody trusts the dashboard.

Your CRM doesn't need more fields. It needs fewer fields that people can trust.

Quick challenge: open your HubSpot property list right now. Could you explain what half of them do?

I run Northbeam Ops. We clean up HubSpot portals for B2B SaaS companies. If your portal feels like a junk drawer, send me a message.

#HubSpot #RevOps #CRM #B2BSaaS #DataQuality

---

**Assumptions I made:**
- **What you deleted:** I guessed at the four types of properties (empty, duplicates, old tools, old campaigns) and at the example field names. Change them to match what you really found.
- **How you did it:** I described a typical safe process in four steps. Edit it to match what you actually did. "Nothing broke" is only believable if the process is right.
- **Client:** I kept them anonymous.

**Check before posting:**
- **The stats:** I quoted these from memory and didn't check them online, so look up the original sources first.
  - Gartner's $12.9M is about bad data in general, not CRM data specifically.
  - IBM's $3.1T is an older estimate from 2016, also about bad data in general.
  - The Validity survey is the only one about CRM data specifically. Confirm the 44% and "more than 10%" figures in their "State of CRM Data Health" report.
- **"Viral":** I can't promise that. The opening is short and surprising, which works well in the feed, and the closing question should get people commenting.
- **Image:** A screenshot of the property count before and after (with client details hidden) would make the post much stronger.
