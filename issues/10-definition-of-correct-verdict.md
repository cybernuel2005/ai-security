# What exactly counts as a correct verdict?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:grilling (HITL)
**Status:** resolved
**Blocked by:** [Does the corpus support the five checks?](08-corpus-supports-five-checks.md)
**Claimed by:** Emmanuel (2026-12-19)
**Resolved:** 2026-12-19, grilling with Emmanuel

## Question

"Correctly triages ten emails, including two that look clean but are not" is a target that
can move after the fact. This ticket pins it down.

Decide, before any code:

- **The label set.** Does the tool emit a verdict at all, or only evidence and reasons? If
  it emits a verdict, what are the categories, and is there a middle one that lets it say
  "cannot tell"?
- **The rubric.** Which combination of check outcomes produces which verdict. Written down
  as a table, so a wrong answer is visibly wrong rather than an opinion.
- **The ten emails.** Who chooses them, from where, and in what order. It cannot be whoever
  wrote the check, or the test grades its own homework.
- **The two hard ones.** What makes an email "looks clean but is not" concrete: a lookalike
  domain with passing SPF? A compromised but legitimate sender? Name the mechanism.
- **The failure bar.** How many of the ten may it get wrong and still ship. Suggested: zero
  on the eight obvious ones, at most one on the hard pair, and never a false "clean" on a
  phishing sample.

## Answer

**Resolved 2026-12-19: a three-label verdict from a fixed truth table, ten
acceptance emails frozen from the two-source judge, two named hard mechanisms,
and a no-false-clean failure bar.**

Recorded in the public repo as `docs/decisions/0003-three-verdict-rubric.md`
(PR #3, merged 2026-12-19).

### 1. Verdict surface and labels

V1 emits one verdict per message, computed only from deterministic checks. No
LLM enters the verdict path. Queue order is `phishing` → `cannot tell` →
`clean`, with counts by verdict; the evidence page names the check(s) that
produced the verdict.

| Verdict | Meaning |
|---|---|
| `phishing` | At least one positive signal fired |
| `cannot tell` | No positive signal, and the evidence needed to look is missing, untrusted, or unparseable |
| `clean` | No positive signal, trusted top-most `Authentication-Results` exists, and the message parses. Means "checks ran and nothing fired", never "safe" |

`cannot tell` is the safety valve: without it, "we found no signal" would be
reported as `clean`.

### 2. Rubric

A lookalike is a confusable or punycode domain measured against one
configurable protected-domain list (the organisation's own domain plus a short
brand list).

| Check | Positive signal | Neutral / not evidence |
|---|---|---|
| 1. SPF/DKIM/DMARC as recorded | Trusted top-most `Authentication-Results` contains `spf=fail`/`softfail`, `dkim=fail`, or `dmarc=fail` | `pass`, `none`, absent; `dmarc=none`; any lower or untrusted `Authentication-Results` (reported untrusted and ignored) |
| 2. Received chain | None — the chain is display evidence only | Missing or unparseable trace feeds `cannot tell`, never `phishing` |
| 3. Address mismatch | `From:` / `Return-Path:` / `Reply-To:` mismatch **only when the message is not a mailing list** (no `List-Id`, `List-Post`, `Precedence: bulk`) | Mismatch on a list; absent headers |
| 4. Lookalike / punycode | Sender `From:` domain is a lookalike/punycode of a protected domain | Ordinary domain |
| 5. URL extraction | An extracted URL host is a lookalike/punycode of a protected domain; extraction and defanging themselves are display only | Ordinary URL host |

Decision table, first match wins:

| Condition | Verdict |
|---|---|
| Any positive signal from the table above | `phishing` |
| No positive signal, trusted top-most `Authentication-Results` exists, and the message parses | `clean` |
| No positive signal, and auth evidence is absent, untrusted, or unparseable | `cannot tell` |

`Date:` remains unverified and is never a verdict input or sort key. Absence of
an authentication header can never produce `phishing`.

### 3. The ten emails

- **Sources:** `phishing` samples from Nazario's `phishing-2025` file
  (hand-labelled, CC BY 4.0, real provider verdicts); `clean` samples from the
  Apache ASF `dev@httpd.apache.org` archive (ham by provenance, licence-clean,
  zero recorded failures). No IETF (rate limit + no licence statement) and no
  Phishing Pot (CC BY-NC) in this set.
- **Composition:** 4 obvious phishing + 4 obvious clean + 2 hard phishing = 10.
- **Who chooses and how:** a deterministic selection script applies the frozen
  criteria to the pinned external sources, sorts candidates by SHA-256 of raw
  bytes, and takes the first candidate per slot — never hand-picked by whoever
  writes the check. The check author develops against other messages; the ten
  run only at the acceptance gate.
- **Order and record:** slots 01–04 obvious phishing, 05–08 obvious clean,
  09–10 hard pair. A manifest records slot, source URL/file version, message
  index or id, SHA-256, truth label, corpus label, and mechanism; the manifest
  and ten `.eml` files are committed under `tests/acceptance/` with the Nazario
  CC BY 4.0 attribution notice and the ASF archive basis. The manifest is frozen
  before check code is written.
- **Availability check:** whether the pinned files contain a candidate for each
  hard slot is verified at selection time. If a slot has no candidate, the gap
  is reported and the source is widened to another CC BY 4.0 Nazario yearly
  file — the mechanism is not softened.

### 4. The two hard ones

1. **Lookalike sender with passing authentication.** The sender `From:` domain
   is a confusable/punycode lookalike of a protected domain and has valid
   SPF/DKIM/DMARC for that lookalike domain, so the trusted top-most record
   passes and aligns to the lookalike itself. Authentication looks clean; only
   the lookalike signal fires → `phishing`.
2. **Compromised legitimate sender with a lookalike link host.** The message
   authenticates fully as its real domain (trusted top-most record passes,
   aligns, no list-conditioned mismatch), but a URL in the body has a host that
   is a confusable/punycode lookalike of a protected domain. Only the URL-host
   lookalike signal fires → `phishing`.

A compromised sender with no lookalike link cannot be separated from legitimate
mail by v1's deterministic checks and would come out `clean`, so that variant
is not a testable mechanism in v1.

### 5. Failure bar

Truth labels are only `phishing` or `clean`; `cannot tell` is a tool verdict,
not a truth label.

- Obvious eight: every verdict must match truth exactly — zero wrong.
- Hard pair (both truth `phishing`): neither may be `clean`; at most one may be
  `cannot tell`; ideally both are `phishing`.
- Any `clean` verdict on any of the six phishing samples fails the gate
  outright.
- Any `phishing` verdict on a clean sample is a wrong obvious verdict and fails
  the gate.

The per-message pass/fail table goes in the PR evidence. Corpus precision and
recall from the two-source judge are reported separately, with class ratio
printed beside them.
