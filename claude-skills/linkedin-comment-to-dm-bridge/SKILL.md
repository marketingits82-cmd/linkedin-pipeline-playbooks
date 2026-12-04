---
name: linkedin-comment-to-dm-bridge
description: Turns a real LinkedIn comment exchange or public interaction into a natural private conversation. Use when a user shares a post, comment thread, reply, reaction, or ongoing LinkedIn interaction and wants to know whether and how to continue in DMs. Produces context-led messages, branches, and stop rules without manufacturing intent.
---

# LinkedIn Comment to DM Bridge

Move a real public interaction into a private conversation only when the transition helps the other person. Preserve the context. Do not use a comment as permission to pitch.

## Gather the interaction

Ask for:

- Original post or a faithful summary
- The prospect's exact comment
- The user's exact public reply
- Any previous relationship or DMs
- The user's offer and ICP, for relevance checks only
- The desired outcome

If exact wording is unavailable, label the result as a general template instead of pretending it is personalized.

### Start from the shared profile

Paths in this skill are relative to this skill's folder. The scripts need `python3` 3.9 or later and nothing else. If `python3` is not available, ask for the inputs as usual, count characters by hand, and say in the Checks section that the scripts were not run.

1. Run `python3 scripts/profile.py missing --for linkedin-comment-to-dm-bridge --json`.
2. If a profile is found, read only what you need, such as `python3 scripts/profile.py get icp` and `get company` for the relevance check, and `get voice` to match the user's voice. Ask only for the inputs that are still missing.
3. If no profile is found, offer once to create one with `python3 scripts/profile.py init` (it never overwrites a file), or continue by asking as usual.
4. A profile with `"fictional": true` is an example, never the user's data.

## Read the signal

Classify the interaction:

- **Acknowledge only:** polite reaction, emoji, generic agreement, or no meaningful opening
- **Continue publicly:** a useful question or discussion that benefits the wider thread
- **Permission to DM:** explicit request for a resource, example, detail, introduction, or private context
- **Commercial signal:** clear problem, active project, request for help, or buying question

Do not move to DMs for an acknowledge-only signal. Explain why and suggest a useful public reply.

## Choose the bridge

- **Resource bridge:** deliver the requested item and state why it fits.
- **Detail bridge:** continue a nuanced point that would clutter or expose the public thread.
- **Question bridge:** ask one focused question directly tied to what they said.
- **Permission bridge:** ask publicly before sending private information.
- **Commercial bridge:** acknowledge the stated problem, clarify it, and delay any call request until there is mutual fit.

## Write the sequence

For a valid DM transition, produce:

1. Optional public bridge reply
2. First DM that references the exact interaction
3. One natural question that is easy to answer
4. Two next-message branches:
   - They engage with detail
   - They give a short or hesitant response
5. A stop rule explaining when not to follow up

Keep each message focused on one job. Do not jump from public interaction to a calendar link.

## Check every message

Run the validator on each public reply and each DM before showing it:

```bash
python3 scripts/validate.py --field comment --text "the public reply"
python3 scripts/validate.py --file dm.txt
```

Use `--field comment` for public replies (a working limit, so expect a warning saying it is not confirmed) and no `--field` for DMs.

It checks empty phrases and sales pressure from the [banned phrases list](data/banned-phrases.json), unresolved [placeholder markers](data/placeholder-markers.json) and unfilled `[slots]`, and, when a profile is found, numbers and client names that are not in its proof list.

- Fix every error you can: shorten, or replace a flagged phrase using its suggestion. A message with a sales-pressure error does not go out as written.
- An unfilled slot or blocking marker stays only when the user must supply the detail. Deliver that message as a template and say what to fill in.

## Output format

- Signal classification and evidence
- Recommended channel: public, DM, or stop
- Ready-to-send message
- Alternative message
- Branches and timing
- Risk check for assumptions, pressure, or privacy, including every validator warning. If there is nothing to report, write "Checks: passed".

## Rules

- Never turn a like or generic comment into a buying signal.
- Never claim the recipient asked for something they did not ask for.
- Never copy private details into a public reply.
- Never pitch in the first DM.
- Never use fake familiarity or generic flattery.
- Stop after a clear no, no relevant response, or repeated silence.

---

Part of LinkedIn Pipeline Playbooks. Use the broader [LinkedIn DM Writer](../linkedin-dm-writer/SKILL.md) after a real private conversation begins. Licensed CC BY 4.0. See the [NOTICE file](../../NOTICE) for attribution.
