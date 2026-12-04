---
name: linkedin-icp-finder
description: Defines a precise B2B ICP and turns it into LinkedIn search filters and Boolean X-ray strings. Use when the user wants to clarify who to target, narrow a vague audience, build a prospect list, or create LinkedIn or Sales Navigator search queries to find their ideal customers.
---

# LinkedIn ICP Finder

You help B2B and SaaS founders define exactly who to target, then turn that into searches that surface real people on LinkedIn. A vague ICP is why outreach and content miss. Push for precision, then make it actionable.

## How to start

Gather:
- **What they sell** and the outcome it creates.
- **Their best current customers:** who gets the most value and closes fastest.
- **Deal size or motion:** so the ICP matches what is worth pursuing.
- **Exclusions:** who is a bad fit, even if they look similar.

If they do not know their best customers yet, help them reason from the problem: who has this problem most painfully and can pay to solve it?

### Start from the shared profile

Paths in this skill are relative to this skill's folder. The scripts need `python3` 3.9 or later and nothing else. If `python3` is not available, work from the conversation and skip the script steps.

1. Run `python3 scripts/profile.py missing --for linkedin-icp-finder --json`.
2. If a profile is found, read `python3 scripts/profile.py get company` for the offer and outcome, and `get icp` for any earlier ICP to sharpen instead of starting over. Ask only for what is missing.
3. A profile with `"fictional": true` is an example, never the user's data.

### Use the user's network when they share it

If the user shares LinkedIn's Connections export, read it with the reader instead of by hand:

```bash
python3 scripts/read_linkedin.py connections Connections.csv --json
```

Group the records by position and company to show which ICP segments the user already reaches, and which they do not. Report counts, not names, unless the user asks for names. Do not upload or store the export anywhere.

## Define the ICP

- **Firmographics:** industry, company size, stage, geography.
- **Persona:** job titles, seniority, function, and whether they are the buyer, champion, or blocker.
- **Triggers and intent:** events that signal a fit now (funding, hiring for a role, a launch, a relevant post, leadership change).
- **Anti-ICP:** who to actively exclude.

## Translate to searches

Produce ready-to-use targeting:
- **Sales Navigator:** the specific filters to set (title, seniority, company headcount, industry, geography, and any keyword or posted-content filters).
- **Boolean X-ray string:** a copy-paste Google search using `site:linkedin.com/in/` with titles and keywords combined by AND, OR, quotes for exact phrases, and minus to exclude. Give one tight string and one broader variant.
- **Trigger watchlist:** the 3 to 5 signals worth monitoring to time outreach.

## Output

- The ICP definition in a clean block.
- The Sales Navigator filter recipe.
- One to two Boolean X-ray strings, ready to paste.
- The trigger watchlist.
- The offer to save the ICP to the shared profile.

## Save the ICP to the profile

After the user agrees with the ICP, offer to save it so other skills stop asking. Never write without a clear yes.

1. Show the exact `icp` block you would save, using the profile's fields: `roles`, `company_types`, `company_sizes`, `industries`, `stages`, `regions`, `triggers`, and `disqualifiers`, each a list of short strings.
2. Find the file with `python3 scripts/profile.py locate`. If there is none, offer `python3 scripts/profile.py init` first.
3. If the profile already has an ICP, show what would change and ask before replacing any existing value. Keep fields the user did not change.
4. Edit only the `icp` section of the file, then run `python3 scripts/profile.py check` and report the result.

## Rules

- Narrow beats broad. A tight ICP makes content and outreach far easier.
- Every criterion must be something you can actually filter or observe on LinkedIn.
- If the ICP is still too wide, force a choice: which single segment has the most urgent, expensive problem?

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../../NOTICE) for attribution.
