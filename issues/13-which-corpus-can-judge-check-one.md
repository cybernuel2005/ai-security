# Which corpus, if any, can judge check one?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:research (AFK)
**Status:** open
**Blocked by:** none

## Question

[Does the corpus support the five checks?](08-corpus-supports-five-checks.md) tripped its kill
criterion: 0 of 4,396 messages in the SpamAssassin corpus carry any authentication header, in
the 2003 and the 2005 sets alike. The data predates SPF, DKIM and DMARC.

So check one currently has a method and no judge. Decide, before product code, which of these
is true:

- **A — a modern corpus exists** that keeps full trace headers and carries both passing and
  failing authentication, so check one is judged like the other four.
- **B — no such corpus is reachable free** this month, so check one ships as *recorded
  evidence, unjudged*, and the measured set is the remaining four checks.
- **C — we build our own** small labelled set from real messages we can lawfully keep.

C loses by default: whoever writes the check also writes its test set, so the score is a grade
given to itself. It may only come back with a held-out slice we have not read.

## What to establish, with primary sources

For each candidate, the answer needs four facts, not a description: does the message retain
its **full trace block**; are the **labels** real or inferred; what **licence** covers it; how
**old** is it. A dataset stripped to `From`/`Subject`/`Body` repeats the failure we just had.

Candidates worth verifying, none assumed:

1. **His own mail.** Export suspected phishing from his current spam folder and reported
   messages as `.eml`. Gmail writes a real `Authentication-Results`; he supplies the label. Free,
   current, lawfully his, and it converges with the real-user test already on the map. Privacy
   rule: stays local, never committed, headers redacted in any published evidence.
2. **Public phishing-email datasets.** Must be checked for full headers, because most publish
   a CSV of subject lines and bodies.
3. **Mail-authentication test corpora.** These contain genuine `DKIM-Signature` by design, but
   are built for verifier testing, so they carry no spam/ham labels.

## The bar it has to clear

A judge for check one must contain **both outcomes**: enough messages where SPF/DKIM/DMARC
pass and align, and enough where they fail or misalign. A set where everything passes is as
useless as this one, where nothing has headers at all. State the counts, not adjectives.

## Kill criterion

If no free candidate keeps full headers *and* carries both outcomes, answer **B**: check one
becomes unjudged evidence and the measured set drops to four. Say so plainly rather than
lowering the bar to make a corpus fit.

## Answer

<!-- filled on resolution -->
