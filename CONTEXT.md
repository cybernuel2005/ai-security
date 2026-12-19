# AI Security Learning Path — Session Context & Full Briefing

> **FOR THE NEXT AGENT:** Read this file first, then read `map.md`. Everything you need  
> to pick up exactly where we left off is in this folder. This is a live learning project.

---

## Who Is the Student

- **Name:** Emmanuel (Ghana 🇬🇭)
- **Background:** Cybersecurity student + AI-assisted software builder (not a traditional developer — builds with AI in the right way)
- **Current Project:** School Management System (Kanon Codebase — actively building)
- **Personality:** Strong builder identity — loves building and shipping software; does NOT enjoy pure offensive hacking. Lights up when creating things, not breaking them.
- **Learning style:** **Practicals over theory.** Hates learning just to learn. Needs hands-on deliverables and projects.
- **Machine:** Windows laptop, **8GB RAM, 512GB SSD, NO GPU** (integrated graphics only)
- **Budget:** 100% free resources preferred. Willing to do small \$20 top-up for Uncensored Labs when the time is right (Phase 2). Sometimes pays for Claude API but not reliably.

---

## What We Decided Together (Session 1 — 2026-11-28)

### Career Destination
**Secure AI Software Engineer / AI Application Security (AI AppSec) Engineer.**  
Focus: *Designing, coding, and deploying secure AI software systems* — not offensive pentesting.  
The right description: "An architect of trustworthy AI systems."

### Why Not Pure Hacking?
Emmanuel has tried offensive hacking briefly and found it did not give him the same excitement as building. We agreed his path is **defensive AI security** — the builder who knows how to engineer security into software rather than the attacker who breaks things.

### Why Software Engineering Is NOT Dead
The era of copy-pasting boilerplate is fading. But **system architecture, security boundaries, data integrity, and reliable AI integration** are more critical than ever. By combining Software Engineering + Cybersecurity + Practical AI Building, Emmanuel is positioning ahead of most developers.

### The Three Pillars We Are Building
```
Software Engineering  +  Cybersecurity  +  Practical AI Building
       │                      │                     │
  Architecture,           OWASP LLM         Guardrails, Evals,
  RBAC, APIs,             Top 10, NIST      Secure Tool Calling,
  Data Integrity          AI RMF, STRIDE    HITL, Adversarial Tests
```

### Career Stepping-Stone Strategy
**Ghana tech market reality:** Get entry-level IT Support / Junior Sysadmin role FIRST  
while building deeper skills toward AI AppSec Engineer.
```
Cybersecurity Student  →  IT Support / Helpdesk  →  AI AppSec Engineer
(Now)                    (6–12 months from now)    (12–24 months from now)
```

### The Capstone Project
**AI-Augmented School Management System (SMS):**
- Build it in Phase 1 (no AI, just secure API architecture)
- Add AI assistant in Phase 2
- Break it (simulate attacks)
- Defend it (guardrails, RBAC, HITL, eval suite)
- Final artifact: public GitHub repo with passing adversarial security eval suite

### Hardware Strategy
- **Local models via Ollama:** `qwen2.5:1.5b` (1GB RAM) as daily driver. `llama3.2:3b` when machine is free.
- **Env vars set:** `OLLAMA_MAX_LOADED_MODELS=1`, `OLLAMA_NUM_PARALLEL=1`, `OLLAMA_KEEP_ALIVE=5m`
- **Free cloud APIs:** Gemini 2.0 Flash free tier (best — 1M tokens/day), Groq (fastest for evals)
- **Database:** SQLite + WAL mode for local dev; PostgreSQL 16-Alpine via Docker for capstone
- **Will update this spec** when machine is upgraded (more RAM or GPU)

---

## Tools We Assessed This Session

### ✅ Uncensored Labs (uncensoredlabs.dev) — USE IN PHASE 2
**What it is:** Pay-as-you-go API serving uncensored / unrestricted LLMs with no built-in safety filters.  
OpenAI-compatible API endpoint (`https://uncensoredlabs.dev/v1`).

**Pricing:**
- Minimum top-up: **\$20** (not \$10 — common misconception)
- Input: ~\$0.15 per 1M tokens | Output: ~\$0.50 per 1M tokens
- Credits **never expire**
- Small free trial credit on new account

**Why it matters for AI security:**
Safety-tuned models like Gemini and Groq *refuse* to process adversarial payloads during security testing — which makes your eval suite useless. Uncensored models simulate a real attacker's LLM that has no guardrails. Use it as the **attacking model** in your Promptfoo / DeepEval adversarial eval suite.

**When to use it:** Phase 2, Week 12 — when running the full security eval suite.  
**Decision:** ✅ Use it then. \$20 will last months at these token rates.  
**NOT needed:** Weeks 1–8. Free APIs are sufficient for all Phase 0 and Phase 1 work.

---

### ❌ ARTEX (github.com/BaaRai/ARTEX) — DO NOT USE
**What it is:** Autonomous AI-powered **offensive penetration testing system.** Uses LLM Planner + Worker agents to automatically discover and exploit vulnerabilities in real systems. The original repo was deleted by its author due to real-world misuse concerns. `BaaRai/ARTEX` is a community fork.

**Why we are skipping it:**
1. It is a pure **offensive** hacking tool — the opposite of what Emmanuel is building toward.
2. Emmanuel said clearly: hacking is not his thing; building is.
3. Requires Go backend + Next.js — heavier than the Python stack we are using.
4. Known security risks: malicious forks and backdoored Docker images in the wild.
5. Has zero defensive / builder value for the AI AppSec learning path we designed.
6. Using it on anything you do not own is illegal.

**Better alternative if Emmanuel ever wants to explore offensive concepts safely:**
TryHackMe (free tier) or Hack The Box — guided, legal, lab-only environments.

**Decision:** ❌ Permanently skipped. Not in scope.

---

## Full Folder Structure

```
AI security/
├── CONTEXT.md                          ← THIS FILE — read first in every new session
├── map.md                              ← Wayfinder map — decisions index
├── GLOSSARY.md                         ← Domain terminology definitions
├── profile-readme-draft.md             ← GitHub profile README draft
├── probes/                             ← disposable evidence scripts that had to be kept
│   ├── 08-corpus-probe.py              ← header-presence probe for the corpus question
│   └── 08-corpus-probe-output.txt      ← its full output
├── scratch/                            ← gitignored: corpora, throwaway files
│
├── research/
│   ├── 01-free-curriculum-resources.md
│   ├── 02-hardware-and-local-runtime-spec.md
│   ├── 03-school-management-system-threat-model.md
│   ├── 04-python-email-authentication-facts.md
│   ├── 05-corpora-with-trace-headers.md ← which corpus can judge check one
│   └── linkedin-storytelling-playbook.md
│
├── wargames/bandit/                    ← levels 0-15 writeups (on-demand only now)
│
└── issues/
    ├── 01-05  ← curriculum, hardware, threat model, roadmap, eval suite spec
    ├── 06-portfolio-and-documentation-map.md (resolved)
    ├── 07-phishing-triage-project-path.md  ← THE ACTIVE MAP
    ├── 08-corpus-supports-five-checks.md (resolved — kill criterion tripped)
    ├── 09-stdlib-email-authentication.md (resolved)
    ├── 10-definition-of-correct-verdict.md (resolved)
    ├── 11-bootstrap-repo-and-git-loop.md (resolved)
    ├── 12-choose-upstream-docs-gap.md (frontier)
    └── 13-which-corpus-can-judge-check-one.md (resolved)
```

---

## The 12-Week Roadmap at a Glance

**The full daily/weekly plan is in:**  
`issues/04-it-helpdesk-to-ai-security-stepping-stone-milestones.md`

```
PHASE 0 (Weeks 1–4): IT Support Foundations
  → Linux CLI (Linux Journey + OverTheWire Bandit)
  → Computer Networking (Professor Messer Network+)
  → IAM & Troubleshooting (CompTIA 6-step methodology)
  → Deliverable: GitHub repo with Bandit writeups + incident report

PHASE 1 (Weeks 5–8): Defensive Software Engineering
  → Architecture (Cosmic Python, Refactoring.Guru)
  → Secure API + FastAPI (OWASP API Top 10, JWT, RBAC, Pydantic)
  → Database Integrity (SQLAlchemy, SQLite constraints, transactions)
  → Deliverable: FastAPI SMS backend — no AI yet, just secure

PHASE 2 (Weeks 9–12): AI Application Security
  → OWASP LLM Top 10 + NIST AI RMF 1.0
  → Break your own SMS (try all 3 attack scenarios from threat model)
  → Build guardrails (NeMo / Guardrails AI, SecurityContext, HITL, canary tokens)
  → Run adversarial eval suite (Promptfoo + DeepEval + Garak + Uncensored Labs)
  → Deliverable: Public GitHub repo — secured AI SMS with passing eval suite
```

---

## Where Emmanuel Is Right Now

**Current effort (2026-12-19):** project-led. The active map is
[issues/07-phishing-triage-project-path.md](issues/07-phishing-triage-project-path.md) — a
phishing-report triage CLI: point it at a folder of exported `.eml` files, get a ranked triage
queue and one self-contained HTML evidence page per message, whose LLM layer becomes a real
indirect prompt-injection target in v2. Read that map before starting work. **Kanon is paused**
(subscription lapsed, product unshipped); do not plan around it as a lab. **Bandit is on-demand
only** — no level quota, learn a command when the work needs it and log it in `wargames/bandit/`.
Levels 0–15 are written up.

**What the last two sessions settled:**

- Check one (SPF/DKIM/DMARC as recorded) began with a method and no judge. The SpamAssassin
  corpus carries **zero** authentication headers across all 4,396 messages, 2003 and 2005 sets
  alike, because the data predates the standards; the kill criterion tripped, evidence in
  `probes/`. **Resolved 2026-12-14:** no free single corpus clears the bar, so the judge is
  two-source — Nazario's yearly phishing files for recall, Apache/IETF archives for the
  false-positive bound, which is quoted as a bound and never as a point estimate. Detail in
  [Which corpus, if any, can judge check one?](issues/13-which-corpus-can-judge-check-one.md)
  and [the research note](research/05-corpora-with-trace-headers.md).
- Three rules bind v1 regardless: absence of an auth header is never phishing evidence; the
  `From:`/`Return-Path:` mismatch check fires on legitimate mailing lists more than on spam
  (36/50 vs 9/50) and needs a list condition; `Date:` is attacker-controlled and malformed in
  the wild, so it is shown as unverified and never used to filter or sort.
- Presentation and unit of work are decided: a CLI writing self-contained HTML pages, no server
  or database, and the unit is a **folder** rather than one file, because single-message
  analysis is already solved free and batch is not.
- Two-layer public surface: this notebook owns the *why*, the tool's own repo
  (`Software and AI Engineering Course/phishing-triage/`, beside this folder, never inside it)
  owns the *what*. One tagged release and one post per milestone.
- The machine runs **CPython 3.14.5**; every mention of 3.11 in this repo has been corrected.

- **Verdict rubric settled (2026-12-19, grilling).** One deterministic verdict per message:
  `phishing`, `cannot tell`, or `clean`. Positive signals are a trusted top-most auth failure,
  a non-list address mismatch, and a lookalike/punycode sender or URL host against a configurable
  protected-domain list; any signal gives `phishing`, otherwise a trusted top-most
  `Authentication-Results` on a parseable message gives `clean`, otherwise `cannot tell`. Ten
  acceptance emails are frozen from the two-source judge (4 obvious phishing + 4 obvious clean
  + 2 hard phishing): zero errors on the eight obvious, at most one `cannot tell` on the hard
  pair, never `clean` on a phishing sample. Detail in
  [What exactly counts as a correct verdict?](issues/10-definition-of-correct-verdict.md).
- **Public repo is live (2026-12-19).** Sibling repo
  <https://github.com/cybernuel2005/phishing-triage> (public, MIT, `main`) carries `LICENSE`,
  `.gitignore`, README skeleton and `docs/decisions/` 0001–0003. Three PRs merged:
  #1 (parsing decisions), #2 (HTML evidence page + escaping) and #3 (three-verdict rubric and
  acceptance bar, record 0003). **Ticket 11 is resolved**,
  with a caveat recorded in it: loop 1 was Emmanuel's hands; the second loop was agent-run at
  his request, so a from-memory loop at the next session would settle the "lands" half.

**Next session task:** the frontier ticket is
[Which unclaimed docs gap becomes the outside judge?](issues/12-choose-upstream-docs-gap.md)
(unblocked 2026-12-19: pick Garak's TBSA docs issue or Guardrails AI's validator-listing issue).
Optionally open with a from-memory branch/PR loop to close ticket 11's caveat.

**Open debt:** the corpus probe script was written by the agent at his request, so the
explain-back for it is **outstanding**, recorded in
[Does the corpus support the five checks?](issues/08-corpus-supports-five-checks.md): `.tar.bz2`
as two stacked layers, `.get()` versus `.get_all()`, and why `read_bytes()` precedes
`message_from_bytes()`. Do not treat it as done.

---

## Skills & Methodology Used in This Session

- `/sharpen` — deepened the prompt from "make a roadmap" to "build a testable, adversarial-eval-verified learning system grounded in OWASP + NIST primary sources"
- `/wayfinder` — charted a decision map with 5 tickets; resolved 4 via research subagents
- `/research` — 3 background research subagents dispatched; produced primary-source docs in `research/`
- `/domain-modeling` — established canonical terms in `GLOSSARY.md`

---

## Rules for the Next Agent

1. **Read this file first. Then read `map.md`.** Both together give you the full picture.
2. **All research and artifacts go in `AI security/`** — nothing else goes in the parent folder or anywhere else.
3. **All research uses the `/research` skill** with background subagents reading primary sources, not secondary summaries.
4. **Hardware constraint is real:** 8GB RAM, no GPU. Any suggestion that requires running a 7B+ model locally needs to route to Groq or Gemini free API instead.
5. **Never suggest offensive hacking tools** to Emmanuel. His path is defensive AI AppSec. ARTEX is permanently out of scope.
6. **Uncensored Labs:** Bring it up only in Phase 2 (Weeks 9–12) when running the adversarial eval suite. Not before.
7. **The capstone project is the AI-Augmented School Management System.** When in doubt, relate everything back to that project.
8. **Emmanuel will update you if his machine specs change.** When he does, update `research/02-hardware-and-local-runtime-spec.md`.
