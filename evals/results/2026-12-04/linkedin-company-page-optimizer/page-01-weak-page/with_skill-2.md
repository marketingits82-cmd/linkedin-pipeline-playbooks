# Brightpath Data: LinkedIn Company Page audit

## Summary
The page could belong to almost any data company, so a buyer sees no reason to care. It never mentions e-commerce, Snowflake, dbt, or the finance-versus-marketing numbers problem you actually solve. It also uses "leading provider" without proof, has nothing in Specialties, has had no real post in 4 months, and never mentions your 2-week audit.

**Fix first:** rewrite the tagline and About section around your real buyer and problem. It takes about 15 minutes and fixes positioning, discoverability and conversion together.

## Assumptions I made
- **Location** isn't on the page because you didn't list it.
- **Website and founder profiles:** I didn't see them, so I scored consistency in the middle.
- **Audit page:** your website doesn't have a page just for the 2-week audit yet. You'll need one for the button to point to.
- **Proof:** about 25 projects is the only fact you gave me. There are no client names or results you have permission to share.
- **Stack:** you only take Snowflake and dbt work. Delete that line in the About if that's wrong.

## Scorecard (scoring script output)

| Area | Score | What I saw |
|---|---|---|
| Completeness | 1/2 | Specialties and location are missing. The logo is blurry and the cover is generic stock. |
| Positioning | 0/2 | The tagline and opening line name no buyer, problem or outcome. |
| Discoverability | 0/2 | No buyer search terms (Snowflake, dbt, e-commerce analytics) appear anywhere, and Specialties is empty. |
| Trust | 0/2 | "Leading provider" has nothing to back it up, and the 25 projects aren't mentioned. |
| Conversion | 1/2 | "Visit website" and "Contact us to learn more" are generic, and neither leads to the audit. |
| Consistency | 1/2 | Assumed, since I didn't see the website or founder profiles. |
| Activity | 0/2 | There are no analytics, so I used what's visible: one holiday post in 4 months. |

**Total: 3/14, rated Weak.**

## Top 3 fixes, in order
1. **Positioning:** name the buyer (mid-size e-commerce brands), the problem (finance and marketing disagreeing about the numbers) and how you fix it (Snowflake and dbt) in the tagline and the first lines of About.
2. **Trust:** delete "leading" and "innovative" and use real proof: the 25 projects, plus one client result once you can share one.
3. **Discoverability:** fill in Specialties and put Snowflake, dbt and e-commerce in the About text.

After those, do the quick ones: point the button at an audit page, add your location, re-upload a sharp logo (LinkedIn recommends 400×400 px), and replace the cover.

## Copy you can paste in

**Tagline options**
1. Snowflake + dbt pipelines and dashboards so e-commerce finance and marketing finally agree on the numbers *(recommended)*
2. One source of truth for $10M-$100M e-commerce brands, built in Snowflake and dbt
3. Data pipelines and dashboards for mid-size e-commerce brands. Start with a 2-week data audit.

**About section**
> We help mid-size e-commerce brands ($10M to $100M in revenue) get one set of numbers their finance and marketing teams both trust.
>
> The usual problem: finance reports one revenue figure, marketing reports another, and the weekly meeting turns into a debate about whose spreadsheet is right. Decisions on spend, inventory and margin wait while people reconcile.
>
> We fix this at the source. We build data pipelines and dashboards in Snowflake and dbt, with shared metric definitions so revenue, orders, CAC and margin mean the same thing in every report.
>
> We have delivered about 25 data projects. [PROOF NEEDED]
>
> What we do not do: generic IT support, or data work outside the Snowflake and dbt stack.
>
> Most clients start with our 2-week data audit: we map where your numbers come from, find where they disagree, and give you a prioritized plan to fix it. Use the Visit website button to book one.

Replace [PROOF NEEDED] with one client result, such as hours of reconciliation saved or faster reporting, that the client has agreed you can share. The line can be anonymous, for example "a $40M apparel brand." If you don't have one yet, delete the marker and publish with only the 25 projects.

**Cover image:** replace the city photo with a plain branded banner.
- Main line: *"Finance and marketing, one set of numbers."*
- Smaller line underneath: *"Snowflake + dbt for e-commerce brands. Start with a 2-week data audit."*

**Button:** keep **Visit website**, but change its link from your homepage to the audit booking page. Use one button and one next step. Who can edit the button and its link depends on your Page admin role.

**Specialties:** Snowflake, dbt, E-commerce analytics, Data pipelines, Finance and marketing dashboards

**Posts to pin or repeat**
1. "Why your Shopify revenue never matches finance's number": a breakdown of the usual causes (refunds, timing, tax, attribution).
2. What a 2-week audit finds: an anonymized before and after (how many metric definitions you found and how many you merged).
3. A monthly teardown of one metric (CAC, contribution margin, repeat rate), showing how you define it in dbt.

## Missing proof
- **Client results:** you have no shareable result yet. Even one anonymous result would move trust from 0 to 1.
- **Logos and quotes:** no client logos or testimonials. Get written permission before you name anyone.
- **Partner listings:** if you're listed as a Snowflake or dbt partner, add it. Only claim it if it's true.
- **Founder profiles:** their headlines should match the new tagline. That's personal profile work, separate from the Page.

## 30-day plan
- **Week 1:** publish the new tagline, About and Specialties. Add your location, upload a sharp logo, swap the cover, and point the button at the audit page.
- **Weeks 1 to 4:** post once a week using the three ideas above. Ask employees to reshare.
- **Week 2:** ask two past clients for permission to share their results.
- **Week 4:** check Page analytics (posts per week, and engagement rate, meaning reactions, comments, reposts and clicks divided by views), then fill in [PROOF NEEDED].

## Checks
- **Lengths:** tagline 105 characters (options 2 and 3 are 80 and 93), About 1,001 (counted with a draft proof line; the marker version will be a little shorter), Specialties 5 items, button 13. All are within the limits I used (120 for the tagline, 2,000 for About), but those are working estimates that LinkedIn doesn't publish, so check the counter in the live field.
- **Copy check:** no errors except one item that blocks publishing: [PROOF NEEDED] in the About section. Your client facts couldn't be checked automatically because there's no saved company profile.

The scoring and copy files are in `audit/`: `evaluation.json`, `fields.json` and `tagline1–3.json`.
