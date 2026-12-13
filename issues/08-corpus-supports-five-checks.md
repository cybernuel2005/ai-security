# Does the corpus support the five checks?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:prototype (HITL)
**Status:** open
**Blocked by:** none
**Claimed by:** Emmanuel (2026-12-13)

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

## Spec for the probe script

Written by the agent; Emmanuel writes the first draft. Disposable: no tests, no classes, no
CLI arguments beyond what is needed to run it once. Runs on CPython 3.14.5, stdlib only.

**Input.** Two directories of message files, one known spam and one known ham. The corpus is
at `https://spamassassin.apache.org/old/publiccorpus/`; the two files that cover 50 + 50 are
`20030228_easy_ham.tar.bz2` (1.5M) and `20030228_spam.tar.bz2` (1.1M). Download into
`scratch/` and unpack there. Nothing from `scratch/` is committed.

**Sampling.** Sort the filenames, take the first 50 from each directory. Deterministic on
purpose: a stranger must reproduce the same 100 messages, so no `random` unless the seed is
printed. State the rule in the output.

**Per message, emit one row:**

- `file` — the basename
- auth headers present, each as a yes/no: `Authentication-Results`, `Received-SPF`,
  `DKIM-Signature`, `ARC-Seal` (and `ARC-*` generally)
- `authserv_id` — the value after `Authentication-Results:` up to the first `;`, whatever is
  there, even if it looks like a domain the sender invented
- `date` — the raw `Date:` value as written (do not parse into a datetime yet; the point is
  to see how old the messages are)
- `from_domain` — the domain part of the `From:` address, lowercased
- `return_path_domain` — same for `Return-Path:`, with the angle brackets stripped
- `from_matches_return_path` — boolean, comparing the two domains above
- `received_count` — integer, number of `Received:` fields

**Aggregate, per class (spam, ham):** message count; how many carry *any* authentication
header; a count per header type; the year range in `Date:`; how many mismatch
From/Return-Path; the mean `Received:` hop count.

**Verdict line.** Compare the spam count carrying any auth header against the kill criterion
(half of the 50). Say pass or trip in one sentence. Do not soften it.

**Traps the draft has to survive** — each is a question, not an instruction:

1. The 2003 tarballs contain a file called `cmds` that is not an email. How does the script
   decide what counts as a message, without hard-coding one filename?
2. A message may be unparseable. Does one bad file kill the run, or get counted and named?
3. `Received:` appears many times per message. Which `email` API returns all of them, and
   what does the default policy do to a folded header when you ask for it as a string?
4. Unpacking `.bz2` on Windows: which tool on this machine opens it without installing
   anything?

**Deliverable.** The counts table and the verdict line, pasted into `## Answer` below,
together with the final script so the measurement is reproducible.

## Answer

<!-- filled on resolution -->
