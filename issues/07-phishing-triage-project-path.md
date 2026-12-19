# Map: Phishing-Report Triage Tool — Project Path

**Type:** wayfinder:map
**Status:** open
**Charted:** 2026-12-11

## Destination

One project chosen and de-risked: the phishing-report triage CLI, with its riskiest
assumption tested by experiment and week 1 written as tasks where Emmanuel's hands are on
the keyboard. Not a catalogue of candidate projects; not a curriculum rewrite.

Reaching the end means a session can start building with nothing left to decide.

## Notes

- **Domain:** AI application security, reached through an IT-support task rather than a
  chatbot demo. Layer 1 is deterministic email forensics. Layer 2 is an LLM summary, which
  makes the email body an attacker-controlled input, which makes indirect prompt injection
  a live problem in our own code.
- **Constraints:** Windows + WSL2, 8GB RAM, no GPU, free tiers only, Python 3.14.5. Nothing
  may require a Microsoft 365 tenant, a paid API, or sending mail to a real person.
- **Kanon is paused.** The Claude Code subscription lapsed and the product is unshipped.
  It is not available as a lab, and no ticket here may depend on it.
- **Bandit is on-demand only.** When a command is needed, it is learned at that moment and
  logged in `wargames/bandit/`. No daily level quota.
- **Working protocol (settled):** the agent writes a spec per function, Emmanuel writes the
  first draft, the agent fixes and explains. End of session: Emmanuel explains back, without
  notes, what the code does and why. If he cannot, the session is not done.
- **Tests (settled):** the agent writes the harness scaffold that runs the corpus and prints
  precision and recall; Emmanuel writes the assertion for each check. Infrastructure is the
  agent's, judgements are his. A test suite written entirely by the agent proves nothing
  about the code under test.
- **Attribution:** public repo under his name, with a "How this was built" section stating
  that he drove with an AI pair. `Co-authored-by` trailers where the agent wrote.
- **No spoon-feeding** (repo `AGENTS.md`): hints and questions, not copy-paste command
  solutions, unless he asks directly.
- **Tracker convention (local markdown):** tickets are `issues/NN-*.md` with a metadata
  header. A ticket is on the **frontier** when it is `Status: open`, has no open blocker, and
  carries no `Claimed by:` line. Claiming = adding `Claimed by: <name>` before work starts.
  At most one non-research ticket is resolved per session.
- **Refer to tickets by name**, never by bare number, in anything the human reads.

## Decisions so far

Settled during charting (2026-12-11). These live on the map rather than in a ticket because
no ticket existed when they were made.

- **Destination shape:** one project chosen and de-risked, not a list of options.
- **Success criterion:** a real person puts a real input in and changes what they do because
  of the output, plus a measurement a stranger can reproduce.
- **Domain:** the bridge. Deterministic helpdesk tool first, LLM layer second, so the AI
  security lesson grows out of a task rather than a demo.
- **Shape:** own tool as the spine; one unclaimed upstream docs PR as the outside judge.
- **Visibility:** public from day one, licence included, AI assistance disclosed.
- **Protocol:** spec-then-draft-then-fix, with an explain-back gate each session.
- **Project:** a phishing-report triage CLI. One `.eml` in, one page of evidence out. Five
  checks: SPF/DKIM/DMARC as recorded, Received chain, From/Return-Path/Reply-To mismatch,
  lookalike and punycode domains, URL extraction with defanging.
- [What can Python's standard library tell us about email authentication?](09-stdlib-email-authentication.md):
  stdlib plus `publicsuffixlist`, nothing more, and keep the raw bytes because no `email`
  policy preserves what a signature needs. `Authentication-Results` is forgeable, so trust
  only the top-most one from a recognised provider. DMARC is now RFC 9989. The machine runs
  CPython 3.14.5, not 3.11 as `CONTEXT.md` claims.
- **Corpus verdict (2026-12-13).** Check one has a method and no judge. The SpamAssassin
  corpus carries zero authentication headers across all 4,396 messages, 2003 and 2005 sets
  alike, because the data predates SPF, DKIM and DMARC; the kill criterion in
  [Does the corpus support the five checks?](08-corpus-supports-five-checks.md) tripped, and the
  follow-on is [Which corpus, if any, can judge check one?](13-which-corpus-can-judge-check-one.md).
  Three rules survived the probe and bind v1 whatever the corpus answer turns out to be:
  absence of an auth header is never evidence of phishing (it would flag every old message in
  the world); the `From:`/`Return-Path:` mismatch check fires on legitimate mailing lists more
  often than on spam (36/50 against 9/50) and needs a list condition before it counts as a
  check; `Date:` is attacker-controlled and malformed in the wild (year 102, year 1980), so it
  is displayed as unverified and never used to filter or sort.
- **Corpus judge (2026-12-14).** Check one gets a judge after all, but a two-source one, because
  no free single corpus keeps the trace block *and* both outcomes. Recall comes from Nazario's
  yearly phishing files (2025: 481 messages, 481 with `Authentication-Results`, CC BY 4.0,
  hand-classified); the false-positive side comes from Apache's public list archive (licence-clean,
  scriptable, zero failures) plus a thin IETF sample for the rare genuine ham failure. Precision
  is therefore quoted as a **bound**, not a point estimate, and the class ratio is printed beside
  every score. Four measured header shapes become parser fixtures: no `authserv-id` (Microsoft),
  several `Authentication-Results` on one message, SPF only in `Received-SPF`, and `dmarc=none` as
  the normal case on hostile mail. PhishPLENS was ruled out for anonymising exactly the headers
  the check reads — a reminder that "modern, labelled, `.eml`" is not the same as "usable".
- **Presentation (2026-12-14).** V1 is a CLI that writes one **self-contained HTML evidence
  page** per message: no server, no login, no database, no network calls, no external CSS or
  JS. The interface is the report, because the user's workflow ends in a ticket comment and a
  file opens anywhere without an install. Escaping is a security requirement here, not a style
  choice — the email body is untrusted text rendered into HTML, i.e. stored XSS in our own
  artefact if it is missed. A web view stays deferred; its trigger is a second person who
  cannot use a terminal, or a real-user test showing the queue needs sharing.
- **Unit of work (2026-12-14).** V1's unit is a **folder, not a file**: point it at a mailbox
  export, get a ranked triage queue plus one evidence page per message. Reason: analysing a
  single message is already solved free (MxToolbox, DMARC.AI, PhishTool, several browser-only
  tools), and none of them batch. Batch is the gap that makes the tool worth existing, and it
  is what a helpdesk person actually faces after a report wave. Consequence: the queue summary
  — counts by verdict and a suggested triage order — is part of v1, not a later nicety.
  Revisit if the real-user test shows people triage one message at a time anyway.
- **Public repo bootstrapped (2026-12-19).** <https://github.com/cybernuel2005/phishing-triage>
  is public under MIT on `main`, with `LICENSE`, `.gitignore`, the README skeleton and
  `docs/decisions/` opened by records 0001 (raw bytes + top-most `Authentication-Results`),
  0002 (self-contained HTML evidence page; escaping is a security requirement), and 0003
  (three-verdict rubric and acceptance bar). PRs #1, #2 and #3 are merged; ticket 11 no
  longer blocks the docs-gap ticket.
- **Verdict rubric (2026-12-19).** V1 emits one deterministic verdict per message —
  `phishing`, `cannot tell`, or `clean` — from a fixed truth table: any positive signal
  (trusted top-most auth failure, non-list address mismatch, lookalike/punycode sender or URL
  host against a configured protected-domain list) gives `phishing`; otherwise a trusted
  top-most `Authentication-Results` on a parseable message gives `clean`; otherwise
  `cannot tell`. The ten-email acceptance set is frozen from the two-source judge (4 obvious
  phishing + 4 obvious clean + 2 hard phishing): zero errors on the eight obvious, at most one
  `cannot tell` on the hard pair, never `clean` on a phishing sample. Detail in
  [What exactly counts as a correct verdict?](10-definition-of-correct-verdict.md).
- **Public surface (2026-12-13).** Two layers, one thread. This notebook stays private and
  owns the *why*: the map, tickets, kill criteria, dead ends, career notes. The tool's own
  repo, `Software and AI Engineering Course/phishing-triage/`, owns the *what*: code, README,
  PRs, releases, `docs/decisions/`. It sits beside this folder, never inside it — a git repo
  inside a git repo becomes a gitlink and both histories stop tracking files.
  The thread between them:
  - Commit and PR bodies state the reasoning in prose, never "closes ticket 08". A private
    ticket number is a dead link to a public reader; the sentence says the same thing and
    survives the move. This is why tickets are referred to by name.
  - One tagged release per milestone, with notes that state the outcome. No project board,
    issue templates, or CI badges while it is one person and four tickets. Board trigger:
    a second contributor, or three repos running at once.
  - `docs/decisions/` in the public repo carries the only choices a reader needs to trust the
    code — raw bytes for signatures, top-most `Authentication-Results` only.
  - Milestone ladder, one rung = one release note = one post's Proof slot:
    M0 repo + first PR merged · M1 v0.1 five checks and a reproducible precision/recall
    table · M2 v0.2 LLM layer surviving a held-out injection set · M3 v1.0 the real-user
    test · side rail the upstream docs PR as the outside judge.
  - Posting rule: one post per artifact, never per day. No artifact, no post. The
    `content idea:` convention files the video version with its proof note.
  - Whether this notebook is ever made public is a separate, deliberate decision. It holds
    career strategy and Kanon notes, so it is not a side effect of building in public.

## Tickets

Frontier and blocked list live here because a markdown tracker has no query UI.

- [Does the corpus support the five checks?](08-corpus-supports-five-checks.md) — **resolved
  2026-12-13: kill criterion tripped, 0 of 4,396 messages carry auth headers**
- [Which corpus, if any, can judge check one?](13-which-corpus-can-judge-check-one.md) —
  **resolved 2026-12-14: no single corpus; a documented two-source judge**
- [Bootstrap the public repo and run the git loop by hand](11-bootstrap-repo-and-git-loop.md) —
  **resolved 2026-12-19: public MIT repo live at <https://github.com/cybernuel2005/phishing-triage>,
  PRs #1 and #2 merged; loop 1 by his hands, loop 2 agent-run at his request**
- [What exactly counts as a correct verdict?](10-definition-of-correct-verdict.md) — **resolved
  2026-12-19: three-label truth-table rubric, frozen ten-email acceptance set, no-false-clean bar**
- [Which unclaimed docs gap becomes the outside judge?](12-choose-upstream-docs-gap.md) — frontier,
  unblocked 2026-12-19

## Not yet specified

In scope, not yet sharp enough to ticket.

- **v2 model choice.** Free Gemini tier versus `qwen2.5:1.5b` on 8GB, and where exactly the
  untrusted body enters the prompt. Deciding this before v1 ships would be guessing.
- **The held-out attack set.** How to keep a slice of injected samples unseen by whoever
  writes the defence, so the score is not a grade given to itself.
- **The real-user test.** Which helpdesk person triages twenty of their own reported
  messages against the tool, and what consent they need to give.
- **False positives.** Precision alone is a vanity metric; the clean-email rejection rate is
  the axis that decides whether anyone trusts the tool.
- **Calendar shape.** How the docs PR and the main build share weeks without the PR eating
  the four weeks.

## Out of scope

Ruled out of this effort. Scope, not sharpness.

- **Password reset, MFA and joiner/mover/leaver automation.** Roughly 30% of real ticket
  volume, but unreachable without a directory tenant he controls.
- **Inbox connection and message sending.** The tool works on files he owns.
- **Prompt-injection demos, LLM scanners, new jailbreak datasets, OWASP-aligned scanners.**
  15,039 GitHub repos match "prompt injection", 780 match "LLM security scanner", and the
  OWASP LLM Top 10 repo's issue queue is full of unclaimed scanner proposals. No signal left.
- **MITRE ATLAS detection coverage.** ATLAS publishes zero detection entries across 235
  techniques; filling any of that is a team's work, not a beginner's two weeks.
- **Kanon work while the subscription is paused.**
- **Offensive testing against systems he does not own.**
