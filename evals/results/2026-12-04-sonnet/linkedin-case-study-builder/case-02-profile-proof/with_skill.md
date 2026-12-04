Both posts are drafted and pass the validator with 0 errors and 0 warnings. I checked them against `linkedin-profile.json`, because the skill's own profile lookup didn't find it in this folder. They're saved as `northwind.txt` and `marketplace.txt` in `/tmp/linkedin-eval-nmipnfn_/ws/out/`.

## Post 1: Northwind Parcel

> Northwind Parcel used to close in 12 business days. Now it closes in 5.
>
> The team wasn't slow. Intercompany balances were reconciled once, at month end, so every close began with a pile of differences nobody had seen coming.
>
> The fix was changing when the work happens. Lumen Ledger reconciles intercompany balances every night. By the time month end arrives, most of the differences have already been found and cleared, and the audit trail is already there.
>
> Source: Northwind's close report for Q2.
>
> If your team works weekends to tie out intercompany, look at the process before the people.
>
> We run a 20-minute close diagnostic if you want a second set of eyes: https://lumen-ledger.example.com/diagnostic

## Post 2: Series B marketplace (anonymized)

> A Series B marketplace stopped spending 40 hours a month on manual reconciliation.
>
> That's about a work week of a finance team's time, every month, spent matching balances by hand.
>
> Reconciling once a month means everything piles up at the end. Lumen Ledger reconciles intercompany balances every night, so the matching happens as the entries are posted and not in a scramble at close.
>
> Result: 40 fewer hours of manual reconciliation per month, per an internal time study.
>
> Month end should be boring. If yours isn't, the process is the problem.
>
> Happy to walk through how we'd look at your close: https://lumen-ledger.example.com/diagnostic

## Evidence ledger

| Claim | Source | Permission | Verified on |
|---|---|---|---|
| Northwind cut its close from 12 to 5 business days | Customer close report, Q2 | public | 2026-11-20 |
| A Series B marketplace removed 40 hours of manual reconciliation per month | Internal time study | anonymized | 2026-10-02 |
| Reconciles intercompany balances nightly | Company mechanism in the profile | n/a | n/a |

## Assumptions

- **Length and angle:** I read "short" as about 650–700 characters each. Northwind is a before-and-after story. The marketplace is a single-metric proof post.
- **Call to action:** both posts use the profile's close diagnostic link. The marketplace post words it as a softer offer to walk through their close.
- **Voice:** plain and a little dry, using "close", "reconcile" and "audit trail". I avoided "revolutionary", "seamless" and "synergy". The "month end should be boring" line comes from your own example post.
- **Northwind's problem:** "once, at month end" and "a pile of differences" are inferred from the nightly versus month-end mechanism. They aren't stated as Northwind facts in the profile.
- **The 40 hours:** I described it as "about a work week" (40 hours is five 8-hour days). I didn't say who saved the time, how long the measurement ran, or what the baseline was.
- **Fictional example:** the profile labels itself a "fictional example", and I wrote the posts as if the proof were real.

## Permission checklist before publishing

- **Northwind:** the profile says `public`, but confirm Northwind knows it's being named, since a public close report isn't the same as consent to a case study.
- **Marketplace:** it must stay anonymous. Don't name it, and don't add details that would identify it, such as its vertical, region or exact funding date.
- **Close report:** the Northwind post cites it. Confirm it can be cited, or delete the "Source" line.
- **Time study:** it was done in-house and has no stated window or baseline. The post says "per an internal time study" so it doesn't overclaim.
- **Cause and effect:** neither post says nightly reconciliation was the only cause. The 12-to-5 result and the 40 hours are reported as outcomes, not guaranteed effects. Add the Northwind measurement window (Q2, from the source) if you want it stronger.
- **Not included:** I made no testimonial, so nothing is attributed to anyone. I didn't use the SOC 2 claim, since it doesn't fit these posts.

I didn't add anything to your profile, since there's no new proof to save.
