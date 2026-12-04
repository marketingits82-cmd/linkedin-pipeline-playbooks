# References

Source-linked working references for LinkedIn fields, limits, and publishing decisions.

## Available references

### [LinkedIn Character Limits and Formatter](linkedin-character-limits.md)

Use it to check current working limits for posts, articles, connection notes, InMail, headlines, About sections, comments, Company Page fields, and Featured items. Scripts read the same values from [linkedin-character-limits.json](linkedin-character-limits.json).

The reference distinguishes between:

- Limits confirmed in official LinkedIn Help
- Working limits that should be checked in the live LinkedIn field
- Practical recommendations that help readability but are not platform limits

### [Placeholder Markers](placeholder-markers.md)

The canonical list of markers skills leave in a draft when a fact, source, permission, or check is missing, such as `[PROOF NEEDED]`. It says which markers block delivery. Scripts read the same list from [placeholder-markers.json](placeholder-markers.json).

## Quick workflow for limits

1. Find the field you are writing.
2. Check the source and last-verified date.
3. Draft for clarity instead of trying to fill the maximum.
4. Confirm the final count in your current LinkedIn interface.
5. Preview the draft on mobile and desktop before publishing.

Skills run the same check automatically: `validate.py` reads the JSON versions of both references, errors on a confirmed limit that is exceeded, and warns when a limit is only a working value. See [shared/README.md](../shared/README.md).

Platform limits can change. If the live interface conflicts with this repository, trust the live field and open an issue with the date, account type, and screenshot when possible.
