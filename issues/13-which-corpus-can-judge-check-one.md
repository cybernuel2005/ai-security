# Which corpus, if any, can judge check one?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:research (AFK)
**Status:** resolved
**Blocked by:** none
**Resolved:** 2026-12-14, agent-run research, independently re-measured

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

**A — but only as a documented two-source judge. No single free corpus clears the bar, and
the closest candidate fails on exactly the thing that matters.**

Full evidence: [Corpora that keep trace headers](../research/05-corpora-with-trace-headers.md).
Every number below was re-measured by the main session on 2026-12-14 with a different mbox
split from the research scripts; message-level counts matched.

### The judge

| Source | Role | Measured |
|---|---|---|
| Nazario phishing corpus, yearly files 2015–2025 (`monkey.org/~jose/phishing/`) | **fail side** — labelled phishing with real provider verdicts | 2025 file: 481 messages, 481 `Authentication-Results`, 401 `DKIM-Signature`, 475 `ARC-*`; `spf=pass` 374 / fail+softfail 59, `dkim=fail` 15, `dmarc=pass` 294 / fail 13 / none 157. CC BY 4.0, hand-classified |
| ASF public list archive, `lists.apache.org/api/mbox.lua` | **pass side** — licence-clean, scriptable ham | 114 messages, 114 `Authentication-Results`, 107 `DKIM-Signature`, **0** failures, `spf` only in `Received-SPF` (66) |
| IETF archive, `mailarchive.ietf.org/.../download/` | secondary ham, the only source with **genuine ham failures** | ~2 failures in ~180 messages, incl. `dmarc=fail reason="SPF not aligned (relaxed)"` and two broken DKIM signatures. Rate-limited (39 of 75 fetches returned `error code: 1015`); licence unstated |

### What the report must print next to the score

1. **Recall is measured properly; precision is not.** 481+ labelled phishing messages give a
   real recall figure. ~180 ham messages with ~2 failures bound the false-positive rate only to
   "a few percent at most" — an interval wide enough to hide the difference between a good check
   and a useless one. That is printed as a bound, never as a point estimate.
2. **The ham label is inferred from provenance.** A moderated Apache list is "not phishing"
   because of where it was published. That is a weaker label than Nazario's hand classification,
   and the report says so.
3. **Class ratio is always printed.** Scoring on a phishing-heavy sample and quoting precision
   alone flatters any detector; `issues/08` already recorded that trap.
4. **One provider writes all the verdicts per source** — hostedemail.com for Nazario, ASF's own
   relays, mx.ietf.org for IETF. The check is being judged on a narrow slice of provider
   vocabulary.
5. **Attribution is a licence obligation.** Nazario is CC BY 4.0, so the public repo's README
   must credit it, and any redistributed message keeps that notice.

### Ruled out, with the reason

- **PhishPLENS** (Zenodo 23579138, CC BY 4.0, 755 `.eml`, 2021–2026): **0 of 755 contain a
  single `Received:` header**, and 132 `Authentication-Results` values carry the placeholder
  `authserv-id` `mxrec.receiver.eu` with `client-ip=1.2.3.4`. The trace block was anonymised, so
  the verdict tokens no longer explain a real path. Its zip also ships 755 files against 787
  claimed.
- **Kaggle "Phishing Email Dataset" and all Hugging Face mirrors checked:** seven CSVs of
  `sender,receiver,date,subject,body,label`. Its own `Nazario.csv` is a header-stripped copy of
  the corpus that *does* keep headers.
- **`stalwartlabs/mail-auth` fixtures:** built to exercise signatures, no spam/ham labels, no
  licence statement.
- **Enron, CEAS 2008:** pre-DMARC by construction; the CEAS URL now 404s.
- **`lore.kernel.org`:** behind a proof-of-work bot challenge. **`mail-archive.com`:** MHonArc
  rendering, no trace headers at all.
- **Phishing Pot** (CC BY-NC 4.0): real Microsoft-style headers with **no `authserv-id`**, which
  is valuable as a *parser fixture* and unusable as product data under a non-commercial licence.
- **Building our own set (option C):** still rejected as the judge; the grader would write its
  own test. His own mailbox remains the honest source for the real-user test, not for the score.

### Consequence for the code

Four real-world header shapes are now measured and must become parser fixtures, because the
naive parser breaks on all four:

1. `Authentication-Results` with **no `authserv-id`** (Microsoft style, measured in Phishing Pot).
2. **Several `Authentication-Results`** fields on one message (measured, IETF) — the top-most is
   the one to trust, per the stdlib research.
3. **SPF recorded only in `Received-SPF`**, never as an `spf=` token (measured, ASF: 66 messages).
4. **`dmarc=none` dominating phishing traffic** (157/481 on Nazario 2025) — so "no DMARC record"
   is the normal case on hostile mail, and must never read as innocence or as guilt.

### Reproducibility note

The research recorded that Windows Defender deleted `phishing3.mbox` (the 2007 file) repeatedly:
five detections confirmed via `Get-MpThreatDetection`. The 2015 and 2025 files were untouched.
Any Windows user rerunning this will hit the same wall, so the fetching code must be able to
stream a message without writing the archive to disk.
