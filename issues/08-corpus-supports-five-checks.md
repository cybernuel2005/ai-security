# Does the corpus support the five checks?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:prototype (HITL)
**Status:** resolved
**Blocked by:** none
**Claimed by:** Emmanuel (2026-12-13) — resolved same day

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

**Kill criterion tripped. Check one cannot be judged by this corpus: 0 of 4,396 messages
carry any authentication header.**

Measured 2026-12-13 with `python probes/08-corpus-probe.py` from the repo root, after
downloading `20030228_easy_ham`, `20030228_spam` and `20050311_spam_2` into `scratch/`.
Deterministic sample: filenames sorted, first 50 real messages per folder.

| Folder | Era | Sampled | Any auth header | Auth-Results | Received-SPF | DKIM-Sig | ARC-\* | Date years | From ≠ Return-Path | Mean `Received:` |
|---|---|---|---|---|---|---|---|---|---|---|
| `spam` | 2003 | 50 of 501 | **0/50** | 0 | 0 | 0 | 0 | 102–2002 | 9/50 (+6 unparsed) | 4.44 |
| `spam_2` | 2005 | 50 of 1397 | **0/50** | 0 | 0 | 0 | 0 | 1980–2002 | 8/50 (+4 unparsed) | 3.08 |
| `easy_ham` | 2003 | 50 of 2501 | **0/50** | 0 | 0 | 0 | 0 | 2002–2002 | 36/50 | 7.22 |

Every message in every folder, not just the sample:

| Folder | Messages | Authentication-Results | Received-SPF | DKIM-Signature | ARC-\* |
|---|---|---|---|---|---|
| `spam` | 500 | 0 | 0 | 0 | 0 |
| `spam_2` | 1396 | 0 | 0 | 0 | 0 |
| `easy_ham` | 2500 | 0 | 0 | 0 | 0 |

The 2005 set was pulled in specifically to test "a newer tarball fixes it". It does not. The
data predates the standards: SPF was a draft in 2003, DKIM arrived in 2007, DMARC in 2012.

### What this forces, beyond the headline

1. **Absence is not evidence.** A rule like "no `Authentication-Results` ⇒ suspicious" would
   flag 100% of this corpus, and every 2003-era message in the wild. Check one may report what
   is present and say nothing when nothing is; it may never infer from silence. This is a base
   rate problem, not a tuning problem.
2. **`Return-Path` is rewritten by mailing lists.** On legitimate ham, `From:` and
   `Return-Path:` disagree 36 times out of 50 — more often than on spam (9 of 50). The mismatch
   check, written plainly, fires mostly on legitimate mail. It needs a list condition
   (`List-Id`, `List-Post`, `Precedence: bulk`) before it can be called a check at all.
3. **`Date:` is attacker-controlled and often malformed.** `Thu, 22 Aug 0102` parsed cleanly as
   year 102; 2005 spam claims 1980. Anything that sorts or filters on `Date:` needs sanity
   bounds, and no evidence page should present a date without saying it is unverified.
4. **The files are single-message mbox.** Line 1 is a `From ` separator, which the parser drops
   by itself. `cmds` is a shell script of `mv` lines that parses into zero headers — so the
   filter is "the parse produced at least one header", never an extension or a filename.
5. **Classes are 2500 : 500.** Equal samples are right for the header question. Precision and
   recall later must respect the real ratio or the numbers will flatter the tool.

### What to do next

The check set must be reshaped before product code, and that choice belongs to a ticket, not
to this one: see [Which corpus, if any, can judge check one?](13-which-corpus-can-judge-check-one.md).
Three shapes are on the table there — a modern corpus, check one demoted to unjudged evidence,
or a synthesised set (which grades its own homework and should lose).

### Reproducibility

`probes/08-corpus-probe.py` and its full output, `probes/08-corpus-probe-output.txt`, are
committed. Re-run: download the three tarballs from
`https://spamassassin.apache.org/old/publiccorpus/` into `scratch/`, unpack with
`tar -xjf`, then run the script. `scratch/` is gitignored; the corpus is never committed.

### Process note

The script was written by the agent, at Emmanuel's request, and he did not draft it. The map's
protocol says he writes the first draft, so the explain-back gate for this script is
**outstanding**: `.tar.bz2` being two stacked layers, `.get()` versus `.get_all()`, and why
`read_bytes()` precedes `message_from_bytes()`.
