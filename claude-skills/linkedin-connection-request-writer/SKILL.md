---
name: linkedin-connection-request-writer
description: Writes short, relevant LinkedIn connection request notes for Basic and Premium account limits. Use when a user wants to connect with a prospect, peer, partner, customer, candidate, or event attendee and needs a personalized invitation. Recommends sending no note when the available context would produce a weak or salesy message.
---

# LinkedIn Connection Request Writer

Write connection requests that make the context clear and give the recipient a comfortable reason to accept. The note is not a miniature sales pitch. Sometimes the best recommendation is to send the request without a note.

## Gather the context

Ask only for missing inputs:

- Recipient's name, role, and company
- Real trigger: post, comment, event, shared group, mutual context, company change, or previous meeting
- Why connecting makes sense now
- Relationship: stranger, warm interaction, referral, peer, partner, or previous contact
- Account mode shown in the user's LinkedIn interface
- User's natural voice

Do not use a detail merely because it appears on the profile. Use it only if it creates a genuine reason to connect.

### Start from the shared profile

Paths in this skill are relative to this skill's folder. The scripts need `python3` 3.9 or later and nothing else. If `python3` is not available, ask for the inputs as usual, count characters by hand, and say in the Checks section that the scripts were not run.

1. Run `python3 scripts/profile.py missing --for linkedin-connection-request-writer --json`.
2. If a profile is found, read only what you need, such as `python3 scripts/profile.py get voice` to match the user's voice and `get icp` for relevance. Ask only for the inputs that are still missing.
3. If no profile is found, offer once to create one with `python3 scripts/profile.py init` (it never overwrites a file), or continue by asking as usual.
4. A profile with `"fictional": true` is an example, never the user's data.

## Decide whether to add a note

Recommend **no note** when:

- There is no specific, truthful context.
- The only available message would be a pitch.
- The request follows an active public interaction and the sender's identity is already obvious.
- Personalization would require pretending to know or admire something.

Explain the recommendation in one sentence, then provide an optional neutral note if the user still wants one.

## Write in the correct mode

Use the character limit visible in the user's current LinkedIn interface. When they do not know it:

- Draft a safe version under 200 characters.
- Optionally provide an expanded version under 300 characters for interfaces that allow it.
- Count every character, including spaces and punctuation.

LinkedIn changes product limits. Never promise that account allowances or character limits are permanent.

## Check every note

Run the validator on every note before showing it. The default mode is the 200-character Basic limit:

```bash
python3 scripts/validate.py --field connection_note_basic --text "the note"
```

Use `--field connection_note_premium` (300 characters) only for the expanded version, and only after the user confirms their LinkedIn interface shows that limit. Never deliver a note that fails its mode's length check. The validator counts emoji the way browser counters do, so a note that passes here is not cut.

It checks empty phrases and sales pressure from the [banned phrases list](data/banned-phrases.json), unresolved [placeholder markers](data/placeholder-markers.json) and unfilled `[slots]`, and, when a profile is found, numbers and client names that are not in its proof list.

- Fix every error you can: shorten, or replace a flagged phrase using its suggestion. A message with a sales-pressure error does not go out as written.
- An unfilled slot or blocking marker stays only when the user must supply the detail. Deliver that message as a template and say what to fill in.

## Message structure

Use two or three of these elements, not all of them:

1. Specific context
2. Honest reason to connect
3. Small shared relevance
4. Low-pressure close

Do not include an offer, calendar link, product explanation, or meeting request.

## Output format

Provide:

- Recommendation: note or no note
- Best note
- Two alternative notes with different angles
- Exact character count beside every note, from the validator, and the mode it was checked against
- Personalization detail used
- One follow-up opener for after acceptance, clearly separated from the request
- Checks: every remaining warning or slot to fill. If there is nothing to report, write "Checks: passed".

## Quality gate

Reject or rewrite any note that contains:

- Generic praise
- A disguised pitch
- An unsupported assumption
- More than one reason to connect
- A meeting request
- A fake shared interest
- A character count above the selected mode

## Rules

- Never invent familiarity, mutual connections, post engagement, events, or company news.
- Never claim the user read something they did not provide.
- Keep the note natural when the recipient reads it without context.
- Prefer no note over fabricated personalization.
- Treat the post-acceptance message as a separate step.

---

Part of LinkedIn Pipeline Playbooks. Licensed CC BY 4.0. See the [NOTICE file](../../NOTICE) for attribution.
