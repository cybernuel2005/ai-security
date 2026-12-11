# Does the corpus support the five checks?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:prototype (HITL)
**Status:** open
**Blocked by:** none

## Question

The whole tool rests on one assumption: that a public, labelled corpus of real emails
contains enough messages carrying SPF, DKIM and DMARC headers for the authentication check
to mean anything. If the corpus is 2002-era spam with no authentication headers at all, the
core check is untestable, the measurement is meaningless, and the project must be reshaped
before a single line of real code is written.

So: does the SpamAssassin public corpus support the five checks, and are its labels good
enough to be the judge?

## What to do

Download the corpus. Take a sample of 100 messages, 50 spam and 50 ham. Write a throwaway
script, 20 to 30 lines, no tests, no structure, and have it report per message:

- whether an `Authentication-Results`, `Received-SPF`, `DKIM-Signature` or `ARC-*` header
  exists at all
- the `Date:` header, so the corpus age is visible
- the `From:` domain, and whether it matches `Return-Path:`
- how many `Received:` hops there are

Then produce a small table of counts and a one-line verdict on whether the measurement is
viable. The script is disposable; it is evidence, not product.

## Kill criterion

If fewer than half the spam samples carry any authentication header, the SPF/DKIM/DMARC
check is not testable against this corpus. Stop and reshape the check set before writing
real code. That is a cheap, early, honest failure and the reason this ticket exists.

## Answer

<!-- filled on resolution -->
