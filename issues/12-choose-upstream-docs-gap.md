# Which unclaimed docs gap becomes the outside judge?

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:grilling (HITL)
**Status:** resolved
**Blocked by:** [Bootstrap the public repo and run the git loop by hand](11-bootstrap-repo-and-git-loop.md)

## Question

Two spots were verified unclaimed on 2026-12-11, both documentation rather than code. Pick
one, or rule both out.

- **Garak** `docs: tbsa` — https://github.com/NVIDIA/garak/issues/2373. Opened by the
  maintainer `leondz` on 2026-10-28, zero comments, six weeks idle. The doc defines the TBSA
  formula and says "1.0 to 5.0, higher is better" without explaining what the tiers mean.
- **Guardrails AI** validator listing — https://github.com/guardrails-ai/guardrails/issues/1709.
  Two independent maintainers asking where third-party validators are now listed, because
  the documented path 404s after the Hub retirement.

Decide by reading both threads in full, not the summary above: how much domain reading each
demands, whether a maintainer has signalled what they want, and whether the answer needs
knowledge Emmanuel does not have yet. Garak's needs enough understanding of TBSA scoring to
write a section an expert would accept. Guardrails' needs a walk of the current repo layout
and the confidence to propose a docs path.

Also decide the budget: one week, evenings, and it does not displace the main build.

## Resolution records

Which one, the first comment to post, and the reading list needed before posting it.

## Answer

**Choice:** **Garak** — [`NVIDIA/garak#2373`](https://github.com/NVIDIA/garak/issues/2373) (`docs: tbsa`), opened by maintainer `leondz`.

**Why:**
- Maintainer-requested and unblocked (no policy decision needed, unlike Guardrails AI `#1709`).
- Bounded scope that fits a 1-week evening budget without displacing the `phishing-triage` v1 build.

**Reading list before posting / drafting:**
1. Garak's TBSA scoring implementation in `NVIDIA/garak` (search for `tbsa` in the codebase).
2. The existing TBSA doc page that states `"1.0 to 5.0, higher is better"`.
3. Garak's `CONTRIBUTING.md` and docs build/style conventions.

**First comment to post on `#2373`:**
> Hi @leondz — I'd like to take this on and write clear descriptions for tiers `1.0` through `5.0` based on the TBSA scoring implementation. Before I open a PR, is there a specific doc file or format you'd like these added to?
