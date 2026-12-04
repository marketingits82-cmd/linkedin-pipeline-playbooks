# Brightpath Data LinkedIn Company Page audit

**Assumptions** (you couldn't answer follow-ups):
- The page lists a location.
- Your website and founder profiles describe the same offer as the page.
- You can make a web page for booking the audit.
- You want e-commerce brands from $10M to $100M as buyers, not enterprise retailers.
- "About 25 projects" is accurate.
- You have no client names or measured results you can publish yet.

## Executive diagnosis
The page says almost nothing about what you do. Your offer is Snowflake and dbt work for e-commerce brands so finance and marketing agree on their numbers, but the page reads "innovative data solutions," which could describe thousands of companies. A buyer who lands on the page can't tell who you're for or what to do next, and LinkedIn search won't show you for Snowflake, dbt or e-commerce analytics.

## Scorecard
| Area | Level | Evidence |
|---|---|---|
| Completeness | 1/2 | No specialties are listed and the logo is blurry. Everything else is filled in (I assumed the location is too). |
| Positioning | 0/2 | The tagline and the start of About name no buyer, problem or outcome. |
| Discoverability | 0/2 | No search terms (Snowflake, dbt, e-commerce analytics, data pipelines) appear anywhere, and there are no specialties. |
| Trust | 0/2 | About calls you "a leading provider" with no proof. Your 25 projects aren't mentioned. |
| Conversion | 1/2 | "Visit website" plus "Contact us to learn more" is a vague next step. The 2-week audit never appears. |
| Consistency | 1/2 | I couldn't see your website or founder profiles. The page's vague wording doesn't match what you actually sell. |
| Activity | 0/2 | No analytics, so this is based on the visible feed: one holiday post in 4 months and nothing in the last 30 days. |

**Total: 3 / 14. Rated Weak.** At this level the rubric says to rewrite the tagline, About section and button before anything else.

## Fix these first
1. **Positioning:** Change the tagline and the first lines of About so they name the buyer (mid-size e-commerce brands), the problem (finance and marketing disagreeing on numbers) and how you fix it (Snowflake and dbt).
2. **Trust:** Delete "leading provider" and "innovative." Mention the ~25 projects, and add one named client or measured result.
3. **Discoverability:** Fill in the specialties, and put Snowflake, dbt and e-commerce analytics in the tagline and About.

Two quick fixes outside the top three: point the button at the audit, and upload a sharp logo (LinkedIn recommends 400×400 px).

## Ready-to-paste copy

**Tagline options**
1. *(recommended)* Snowflake and dbt data pipelines for e-commerce brands, so finance and marketing finally trust the same numbers
2. One source of truth for e-commerce finance and marketing teams, built in Snowflake and dbt
3. Ending the 'whose numbers are right?' argument for $10M-$100M e-commerce brands

**About** (a draft until you fill in the `[PROOF NEEDED]` line):

> Brightpath Data builds data pipelines and dashboards in Snowflake and dbt for mid-size e-commerce brands, usually $10M to $100M in revenue.
>
> The problem we fix: finance and marketing pull revenue and spend from different tools, get different numbers, and spend the meeting arguing about whose figures are right instead of deciding what to do next.
>
> How we fix it: we bring your sales, marketing, and finance data into Snowflake, model it in dbt with one agreed set of metric definitions, and build dashboards both teams read from. One number for revenue. One for margin. No more reconciling spreadsheets.
>
> We've delivered about 25 data projects. [PROOF NEEDED: one named client (with permission) or one measured result, such as hours saved on monthly reporting]
>
> We're a good fit if you're an e-commerce brand that has outgrown spreadsheets but doesn't need an in-house data team yet. We don't do general IT support or one-off ad-hoc reports.
>
> Start with our 2-week data audit: we find where your finance and marketing numbers disagree, why, and what to fix first. Use the Request services button on this page to book it.

The fit and "we don't do" lines are my assumptions. Change them if they're wrong.

**Cover image:** replace the city photo with plain text on a clean background.
- Main line: **"Finance and marketing, one set of numbers."**
- Supporting line: *Snowflake and dbt pipelines for e-commerce brands. Start with a 2-week data audit.*

**Button:** choose **Request services** and link it to a page for booking the audit, not your home page. The About section ends on the same action, so there's only one next step. If you don't have that page yet, use "Contact us" and link to a booking form. Some button options can depend on your admin role.

**Specialties:** Snowflake, dbt, Data pipelines, E-commerce analytics, Analytics engineering, Data audit, Revenue reporting, Marketing analytics, Finance dashboards

**Industry:** consider "Data Infrastructure and Analytics" if your admin settings offer it. It's closer to what you do than "IT Services and IT Consulting."

**Three post ideas to repeat or pin**
1. **"Why your revenue number has three versions"**: walk through common reasons finance and marketing numbers differ, using real examples from your projects with client details removed. Pin it.
2. **Audit findings series:** one specific problem found in an audit and how it was fixed, with the client anonymized.
3. **Metric definition of the month:** how you define net revenue, contribution margin and similar metrics in dbt, and why.

## Missing proof
- **Results and clients:** no named client, testimonial or measured result yet. This is the main gap in the About section.
- **Projects:** confirm the project count ("about 25").
- **Credentials:** if you're a Snowflake or dbt partner, or your team holds certifications, add that. I didn't claim either.
- **Personal profiles (not the Company Page):** the founders' headlines should use the same buyer and outcome wording. This is advice for their personal LinkedIn profiles.

## 30-day checklist
- **Week 1:** new tagline, About, specialties, logo, cover and button. Check that the button link works.
- **Weeks 1–4:** post at least once a week, and make at least two of those posts show what you know, starting with the three ideas above.
- **Week 2:** get permission for one client result and replace the `[PROOF NEEDED]` line.
- **Week 3:** make sure the website and founder headlines say the same thing as the page.
- **Week 4:** check Page analytics (visitors, follower growth, button clicks) and the number of audit requests from LinkedIn. Analytics access depends on your admin role.

## Checks
- **Character counts:** tagline 1 is 111 characters, tagline 2 is 90 and tagline 3 is 79. About is 1,121 characters. There are 9 specialties, and the button is "Request services." All are under the limits, and the copy has no flagged phrases.
- **Limits:** the 120-character tagline, 2,000-character About and 20-specialty limits are working figures that LinkedIn Help doesn't publish. Check them in the live fields.
- **Blocking:** About still contains `[PROOF NEEDED]`, so don't publish it until you add a real result or delete that sentence. The checker didn't flag the marker, so I'm flagging it here.
- **Proof check:** skipped because there's no saved company profile. I checked claims by hand against what you told me.

Files are in `brightpath-audit/`:
- `evaluation.json`
- `fields.json`
- `tagline2.json`
- `tagline3.json`
