# What can Python's standard library tell us about email authentication?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:research (AFK)
**Status:** resolved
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

Resolved 2026-12-11. Full note: [research/04-python-email-authentication-facts.md](../research/04-python-email-authentication-facts.md).

**Dependencies: the standard library plus `publicsuffixlist`.** `publicsuffixlist` (MPL-2.0,
pure Python, no transitive dependencies, PSL bundled, works offline) is needed only for
relaxed DMARC alignment, which is string arithmetic plus the Public Suffix List. Everything
else is `email.parser`, `email.policy`, `email.headerregistry`, `urllib.parse`, `ipaddress`,
`re`. A zero-dependency v1 shipping strict alignment only is a legitimate fallback.

**Four findings that change how the code is written:**

- **Keep the raw bytes.** No `email.policy` preserves what a signature needs. Re-serialising
  converts 8-bit headers to encoded words, normalises line endings, and refolds long lines.
  `raw_items()` keeps the source text but is an internal API absent from the 3.11 docs.
- **`Authentication-Results` is forgeable by the sender** (RFC 8601 §1.2). Trust only the
  top-most instance whose `authserv-id` is a provider we recognise, and report lower ones as
  untrusted rather than as evidence.
- **DMARC moved to RFC 9989** (May 2026), which obsoletes 7489 and 9091. `pct`, `rf` and `ri`
  are now historic tags. Most tutorials still teach 7489.
- **A header line with no colon deletes the whole header block**, recording only a defect.
  A phishing message can therefore arrive looking headerless, which must surface as a
  finding, not a crash.

**One correction to the project's assumptions:** the machine has CPython 3.14.5, not 3.11 as
`CONTEXT.md` claims. Pin whatever is actually installed, and confirm it during the bootstrap
ticket.

**Deliberately deferred to v2:** `dnspython` for live `_dmarc` lookups and `dkimpy` for
signature verification. Both need the network, and v1 is offline by design.
