# What can Python's standard library tell us about email authentication?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:research (AFK)
**Status:** open
**Blocked by:** none

## Question

Which parts of the five checks can be done with `email` and `email.utils` alone, and which
need a third-party library? The answer sets v1's dependency count, and a beginner project
with five dependencies is a beginner project that never runs.

## What to establish, with primary sources

- How `email.parser` and `email.policy` expose raw headers, and the difference between
  `msg['From']` and the parsed address forms. Which policy preserves the raw header text
  needed for signature checking.
- Whether `Authentication-Results` is standardised (RFC 8601) and how Gmail and Microsoft
  express their verdicts in it in practice.
- What DMARC alignment actually requires computing: identifier alignment, relaxed versus
  strict mode, and whether that needs a library or is arithmetic over strings.
- The realistic candidates if a library is needed: `checkdmarc`, `dnspython`, `parsedmarc`.
  Licence, maintenance status, install weight, Python 3.11 support, and whether any of them
  drags in a service dependency.
- What a real `.eml` exported from Gmail and from Outlook actually looks like, as a file,
  including header ordering and folding.

## Deliverable

A short note in `research/`, with URLs, ending in a recommended minimal dependency set for
v1 and a list of what was ruled out. No code beyond illustrative snippets.

## Answer

<!-- filled on resolution -->
