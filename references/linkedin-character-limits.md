# LinkedIn Character Limits and Formatter Reference

Last verified: December 4, 2026

LinkedIn changes product limits and sometimes shows different limits by plan or product surface. Check the counter in the current LinkedIn interface before publishing. This reference separates limits confirmed in LinkedIn Help from limits that should be verified in the live field. The same values are available to scripts in [linkedin-character-limits.json](linkedin-character-limits.json). The `ID` column is the field id used in that file.

## Confirmed limits

| ID | LinkedIn field | Current maximum | Practical recommendation | Source |
|---|---|---:|---|---|
| `post` | Feed post | 3,000 characters | Use only the space the idea needs. Format for mobile before publishing. | [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a528176/) |
| `article` | Article | 125,000 characters | Structure long articles with clear sections and evidence. | [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a522483/differences-between-posting-updates-and-publishing?lang=en) |
| `connection_note_basic` | Basic connection note | 200 characters | Write one truthful reason to connect. Do not pitch. | [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a563153/personalize-invitations-to-connect?lang=en) |
| `connection_note_premium` | Premium connection note | 300 characters, on documented Premium surfaces | Check the live counter because LinkedIn Help pages currently describe different product experiences. | [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a6239760) |
| `inmail_subject` | InMail subject | 200 characters | Use a short, specific subject instead of filling the available space. | [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a546814/purchasing-and-sending-an-inmail?lang=en) |
| `inmail_body` | InMail body | 2,000 characters | Keep the message focused and easy to answer. | [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a546814/purchasing-and-sending-an-inmail?lang=en) |

## Common profile and engagement fields

These values can change without a matching LinkedIn Help update. Use them as working checks, then confirm against the counter shown in the live field:

| ID | LinkedIn field | Working limit to verify | What matters most |
|---|---|---:|---|
| `profile_headline` | Personal profile headline | 220 characters | Put the buyer and outcome before titles and credentials. |
| `profile_about` | Personal profile About section | 2,600 characters | Make the opening lines useful before the reader selects See more. |
| `comment` | Comment | 1,000 characters | Add one useful thought. Turn a longer response into a post when appropriate. |

## Company Page fields

LinkedIn Help explains how to [edit a Page](https://www.linkedin.com/help/linkedin/answer/a564346) and lists [key Page sections](https://www.linkedin.com/help/linkedin/answer/111872), but it does not publish character limits for them. The tagline and description values come from LinkedIn Learning, which is published by LinkedIn but is not product documentation. The specialties count is widely reported but has no official source. Treat every value in this table as a working limit to verify:

| ID | LinkedIn field | Working limit to verify | What matters most | Closest source |
|---|---|---:|---|---|
| `company_page_tagline` | Page tagline | 120 characters | Say who you help and with what, in plain words. | [LinkedIn Learning](https://www.linkedin.com/learning/growing-your-business-with-linkedin-pages-22873022/creating-your-tagline) |
| `company_page_description` | Page description (About overview) | 2,000 characters | Lead with the buyer, the problem, and the outcome before company history. | [LinkedIn Learning](https://www.linkedin.com/learning/growing-your-business-with-linkedin-pages-22873022/about-overview-and-company-description) |
| `company_page_specialties` | Page specialties | 20 specialties | Use terms buyers actually search for. Skip vague labels. | No official source |
| `company_page_specialty` | One Page specialty | Not documented | Keep each specialty to a short search phrase. | No official source |

The Page call-to-action button is not free text. Its label is chosen from a list, such as Visit website, Contact us, Learn more, Sign up, Register, Request demo, Buy now, or Request services. See [Custom call-to-action options](https://www.linkedin.com/help/linkedin/answer/a5970273) and [Add a custom call-to-action button](https://www.linkedin.com/help/linkedin/answer/a5993422). In the JSON file it is the `company_page_cta_button` field, with `options` instead of `max`.

## Featured section fields

LinkedIn Help confirms that a Featured item has an editable title and description, but it does not state a limit for either. See [Manage featured samples of your work](https://www.linkedin.com/help/linkedin/answer/a550399). Write short, specific text and check the live field:

| ID | LinkedIn field | Working limit to verify | What matters most |
|---|---|---:|---|
| `featured_title` | Featured item title | Not documented | Name the outcome or asset, not a generic label. |
| `featured_description` | Featured item description | Not documented | Say who it is for and what they get before they click. |

## Formatting workflow

1. Draft for clarity before counting characters.
2. Remove throat-clearing, repeated context, and filler.
3. Put the most useful information before any visible cutoff.
4. Use short paragraphs for mobile reading.
5. Confirm the final count in LinkedIn's current interface.
6. Preview the draft on mobile and desktop before publishing.
7. For About and headline copy, use the [About Section Writer](../claude-skills/linkedin-about-section-writer/SKILL.md) and [Profile Optimizer](../claude-skills/linkedin-profile-optimizer/SKILL.md) skills.

## Connection-note warning

LinkedIn Help currently has conflicting documentation about how many personalized connection notes Basic accounts can send each month. Do not design a workflow around a fixed monthly allowance. Check the user's current account interface. The 200-character Basic mode is the safest default, and an expanded 300-character version can be supplied for Premium interfaces that show that limit.

## Copy checklist

- Count spaces and punctuation.
- Preserve the specific detail that makes the message credible.
- Do not trade clarity for using the full limit.
- Do not split one coherent idea across several comments or messages merely to bypass a limit.
- Recheck limits when LinkedIn changes the editor or publishing experience.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../NOTICE) for attribution.
