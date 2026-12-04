# Brightpath Data: LinkedIn Company Page audit

## Diagnosis
Your page scores **3 / 14, tier Weak**. It never says who you help, what problem you solve, or which tools you use, so a Snowflake/dbt buyer searching LinkedIn can't find you and wouldn't know what you do if they did. Your real positioning is sharp: finance and marketing stop arguing about whose numbers are right. The page has none of it. The first job is to rewrite the conversion layer, which is the text.

**Assumptions I made, since you couldn't answer questions:**
- Location is filled in.
- Your website and founder profiles say roughly what you told me.
- "About 25 projects" is a verified number you can publish.
- No client names are cleared for public use.
- The 2-week audit has a booking or contact page.

## Scorecard
| Area | Score | Evidence |
|---|---|---|
| Completeness | 1/2 | Specialties are empty and the logo is blurry. |
| Positioning | 0/2 | The tagline and opening lines name no buyer or problem. |
| Discoverability | 0/2 | No Snowflake, dbt, pipeline, dashboard or e-commerce terms anywhere. |
| Trust | 0/2 | "Leading provider" with no proof behind it. |
| Conversion | 1/2 | One generic "Visit website" button, and About says only "Contact us". |
| Consistency | 1/2 | I couldn't see your website or founder profiles, so this is an assumed middle score. |
| Activity | 0/2 | One post in 4 months, a holiday greeting. No analytics were shared, so I used the visible-feed version. |

**Total: 3/14, Weak.**

## What to fix first (in the scorer's order)
1. **Positioning.** Replace the tagline and the first two lines of About with the buyer, problem and outcome. This is the biggest gain (+2).
2. **Trust.** Delete "leading" and "innovative". Use "about 25 projects" and add one named or anonymized result (+2).
3. **Discoverability.** Add specialties and put Snowflake, dbt and e-commerce in the copy (+2).

After those, fix the CTA, then the logo, then start posting. Posting matters, but it won't help much while the page itself is generic.

## Ready-to-paste copy
**Tagline** (pick one; each is under 120 characters):
- A: Snowflake and dbt data pipelines that end finance vs. marketing number fights
- B: Finance and marketing, one set of numbers. Snowflake and dbt for e-commerce.
- C: Data audits and Snowflake + dbt pipelines for $10M-$100M e-commerce brands

I recommend A. It names the tools and the pain.

**About:**
> Brightpath Data builds Snowflake and dbt data pipelines and dashboards for mid-size e-commerce brands ($10M to $100M in revenue).
>
> When finance and marketing report different revenue, ROAS, or margin numbers, leadership meetings turn into arguments about whose spreadsheet is right. We fix that at the source: one set of tested definitions, built in dbt, loaded into Snowflake, and shown in dashboards both teams use.
>
> We start with a 2-week data audit. We trace where each number comes from, find where finance and marketing diverge, and hand you a prioritized fix plan. We have delivered about 25 projects for e-commerce brands.
>
> We do not do general web analytics tagging or ad management.
>
> Next step: book a 2-week data audit at brightpath-data.example.com.

The "we do not do" line is my guess at a sensible exclusion. Edit or delete it if it's wrong. The audit deliverables ("trace where each number comes from", "prioritized fix plan") are also my inference. Change them to match what you actually hand over.

**Cover image:** replace the city stock photo with a text graphic. Headline: "Finance and marketing. One set of numbers." Support line: "Snowflake + dbt for e-commerce brands. Start with a 2-week data audit."

**CTA button:** keep "Visit website" if that's the only option. Better is "Contact us" or "Learn more" pointed at a dedicated audit page, not the homepage. Button labels depend on your admin permissions, and I haven't verified which ones your page offers.

**Specialties:** Snowflake, dbt, Data pipelines, E-commerce analytics, Data audit

**Content ideas to pin or repeat:**
1. "Why finance and marketing report different revenue": three real causes, such as refunds, attribution windows and timing. This is your point of view.
2. An anonymized audit walkthrough covering what you found and what changed. Add numbers only if they're verified.
3. A post explaining the 2-week audit: what happens on each day or week, and what the client gets at the end.

## Trust and proof gaps
- **[PROOF NEEDED]:** one result with a number and its context, for example "reconciled X reports into one definition". I haven't invented one.
- **[PROOF NEEDED]:** a client name or quote. If clients won't be named, use an anonymized case such as "a $40M apparel brand", but only if that description is true.
- Certifications or partner status: add Snowflake or dbt partner status only if you actually have it.

## 30-day checklist
- **Week 1:** paste the new tagline, About and specialties. Upload a sharp logo (a square, high-resolution file) and the text cover. Point the button at an audit page.
- **Week 2:** publish post 1.
- **Week 3:** publish post 2, and ask the founders to update their profile headlines to match the page (the same buyer and outcome).
- **Week 4:** publish post 3. Export the Page analytics so you have a baseline. They weren't available for this audit.
- Aim for 1 post a week after that. Posts that show expertise or proof are what lift the activity score.

## Checks
- Lengths: tagline A is 77 characters, About is 761, specialties are 5 items, and the button label is 13 characters. Taglines B and C are 76 and 74 characters.
- The validator returned 0 errors. Its only warnings were that the character limits are working values, not published by LinkedIn Help, so confirm them in the live fields.
- The proof check against a profile was skipped because no shared profile exists. I checked the copy by hand: the only numbers are the $10M-$100M range, "about 25 projects" and the 2-week audit, all from your message.
- Copy is a draft until the **[PROOF NEEDED]** items above are filled in.

The evaluation and copy files are saved in `/tmp/linkedin-eval-y69yhlxo/ws/out`.
