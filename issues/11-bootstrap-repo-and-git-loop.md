# Bootstrap the public repo and run the git loop by hand

**Map:** [Phishing-Report Triage Tool — Project Path](07-phishing-triage-project-path.md)
**Type:** wayfinder:task (HITL)
**Status:** resolved
**Blocked by:** none
**Claimed by:** Emmanuel (2026-12-17)
**Resolved:** 2026-12-19, partly by hand, second loop agent-run

## Question

Nothing to decide. This unblocks everything else: the public repository must exist, and
Emmanuel must be able to run the four-command git loop without asking.

## What to do

- Create the public repo with a licence, a `.gitignore`, and a README skeleton that already
  carries the "How this was built" disclosure paragraph and one sentence on what the tool
  will do.
- Then, from his own terminal, by hand: create a branch, make one commit, push it, open a
  pull request, merge it. Four commands, no agent driving the keyboard.
- Repeat the loop once more on a second branch so it lands.

## Resolved when

The repo is public, one PR is merged, and he can run branch, commit, push and PR without a
prompt. Record what he actually typed, and any command that bit.

## Answer

Public repo: <https://github.com/cybernuel2005/phishing-triage> — MIT licence,
default branch `main`, `LICENSE`, `.gitignore`, README skeleton with the one-sentence
description and "How this was built" paragraph. Verified with `gh repo view`:
`visibility: PUBLIC`, `licenseInfo: MIT License`.

### Loop 1 (Emmanuel's hands, 2026-12-19)

What he actually typed: `git init -b main`; `git add LICENSE .gitignore README.md`;
`git commit -m "chore: bootstrap repository with MIT lincence, ..."` (typo, see below);
`gh repo create phishing-triage --public --source=. --remote=origin --push`; then
on a new branch `git switch -c docs/first-decision-record`, `git add` the decision
record, `git commit`, `git push -u origin docs/first-decision-record`,
`gh pr create`, `gh pr merge --squash --delete-branch`. PR #1 merged; squash commit
`f8df62a`.

What bit: nothing failed. The root commit message said "lincence"; fixed while it
was the only commit with `git commit --amend -m ...` then
`git push --force-with-lease` (root commit became `50b33aa`). A
`remotes/origin/docs/first-decision-record` ref lingered in `git branch -a` after
the merge until `git fetch --prune`; the remote branch itself was already gone.
The transcript's prompt line once showed `pgishing-triage`; no stray folder existed.

### Loop 2 (agent-run at his request, 2026-12-19)

Branch `docs/evidence-page-decision`, decision record
`docs/decisions/0002-self-contained-html-evidence-page.md`, commit `a445ec3`
with `Co-authored-by: opencode`, PR #2 merged as squash commit `9da0ec7`; only
`main` remains locally and on GitHub.

### Honest caveat on "without a prompt"

He ran loop 1 by typing the commands, but after asking what to do, so the
independence half of "Resolved when" is only partly demonstrated, and the
repeat that was meant to make it stick was run by the agent. Suggest a third
branch from memory at the start of the next session to settle it.
