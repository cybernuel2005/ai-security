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
│
├── research/
│   ├── 01-free-curriculum-resources.md ← Full primary-source resource guide (12-week plan)
│   ├── 02-hardware-and-local-runtime-spec.md ← 8GB RAM spec, Ollama config, free APIs
│   └── 03-school-management-system-threat-model.md ← STRIDE + OWASP LLM threat model
│
└── issues/
    ├── 01-free-curriculum-resources.md ← Status: resolved
    ├── 02-hardware-and-local-runtime-spec.md ← Status: resolved
    ├── 03-school-management-system-threat-model.md ← Status: resolved
    ├── 04-it-helpdesk-to-ai-security-stepping-stone-milestones.md ← THE ROADMAP (resolved)
    └── 05-automated-security-eval-testsuite-spec.md ← Eval suite spec (open — execute in Phase 2)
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

**Current effort (2026-12-11):** Bandit has been demoted to on-demand only, and the path is
now project-led. The active effort is
[issues/07-phishing-triage-project-path.md](issues/07-phishing-triage-project-path.md) — a
phishing-report triage CLI, built hands-on, whose LLM layer becomes a real indirect
prompt-injection target in v2. Read that map before starting work. **Kanon is paused** (Claude
Code subscription lapsed, product unshipped); do not plan around it as a lab.

**Status as of 2026-11-29:** Phase 0 Day 1 completed successfully!
- **WSL2 Ubuntu:** Installed and configured (`cybernuel@Cybernuel-PC`).
- **OverTheWire Bandit:** Completed Levels 0, 1, 2, 3, and 4.
- **Current Standing:** Ready to start **Level 5** next session.
- **Level 5 Password (Saved):** `6C7h9GD8M6ai5nr7wo1RonrzFjj9yIrG`

**Next Session Task:**
```
1. SSH into bandit5: ssh bandit5@bandit.labs.overthewire.org -p 2220
2. Password: 6C7h9GD8M6ai5nr7wo1RonrzFjj9yIrG
3. Complete Bandit Level 5 (find file by size 1033 bytes, human-readable, non-executable).
```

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
