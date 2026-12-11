# What exactly counts as a correct verdict?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:grilling (HITL)
**Status:** open
**Blocked by:** [Does the corpus support the five checks?](08-corpus-supports-five-checks.md), [What can Python's standard library tell us about email authentication?](09-stdlib-email-authentication.md)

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

<!-- filled on resolution -->
