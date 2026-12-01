# Phased Learning Roadmap: IT Support → Secure AI Software Engineer

**Document Reference:** SEC-RM-004  
**Status:** Resolved  
**Who this is for:** Cybersecurity student in Ghana, builder mindset, loves software dev,  
prefers practicals over theory. 8GB RAM machine. 100% free resources only.

---

## North Star

> You are becoming a **Secure AI Software Engineer** — someone who designs, builds, and deploys  
> software that uses AI responsibly and safely. You are not a hacker. You are an **architect  
> of trustworthy AI systems**. That is rarer, more valuable, and aligns directly with who you are.

---

## Career Stepping-Stone Path

```
[ NOW ]                        [ 6–12 MONTHS ]                  [ 12–24 MONTHS ]
  │                                  │                                  │
  ▼                                  ▼                                  ▼
Cybersecurity Student      IT Support / Junior Sysadmin     AI Application Security
  + Builder Mindset     ─────────────────────────────────▶  Engineer (AI AppSec)
  + School Mgmt Proj        Entry-level employment          Secure AI Software Builder
                            while skills compound           Portfolio: Secured SMS App
```

**Why start with IT Support?**  
In Ghana's tech market, junior roles (IT Support, Helpdesk, Junior Sysadmin) are real  
stepping stones into security and dev careers. They give you:  
- Real systems experience (Windows/Linux, networking, IAM)  
- Income while you build your deeper skills  
- Credibility when you pivot to AI Security roles  

---

## Phase 0: Foundations (Weeks 1–4) — IT Support Ready

**Goal:** Be qualified to apply for Helpdesk / IT Support / Junior Sysadmin roles.  
**Daily:** 1–2 hours study + 1 practical task per day.  
**Deliverable:** A documented GitHub repo of your exercises and notes.

### Week 1 — Linux Command Line
| Day | Task | Resource |
|:---|:---|:---|
| Mon | Set up Ubuntu via WSL2 on Windows. Navigate filesystem. | [Linux Journey: Grasshopper](https://linuxjourney.com/) |
| Tue | OverTheWire Bandit levels 0–5 (SSH, files, hidden files) | [overthewire.org/bandit](https://overthewire.org/wargames/bandit/) |
| Wed | Bandit levels 6–10 (permissions, file finds, strings) | Same |
| Thu | Read chapters 1–5 of The Linux Command Line | [linuxcommand.org/tlcl.php](https://linuxcommand.org/tlcl.php) |
| Fri | Bandit levels 11–15. Write a `.md` summary of commands learned | — |
| Weekend | Enroll in Linux Foundation free LFS101x course | [training.linuxfoundation.org](https://training.linuxfoundation.org/training/introduction-to-linux/) |

### Week 2 — Linux + IAM
| Day | Task |
|:---|:---|
| Mon–Tue | Bandit levels 16–25 (SSH keys, cron, setuid) |
| Wed | Study `chmod`, `chown`, `umask`, ACLs. Create test users on WSL2. |
| Thu | Study `systemd`: start/stop/enable services, read `journalctl` logs. |
| Fri | Read Linux Security guide (ArchWiki). Set up SSH key login on your WSL2. |
| Weekend | CompTIA 6-Step Troubleshooting framework. Write your first incident report. |

### Week 3 — Computer Networking
| Day | Task | Resource |
|:---|:---|:---|
| Mon | OSI 7 layers, TCP/IP 4 layers — Professor Messer videos | [professormesser.com/network-plus](https://www.professormesser.com/network-plus/n10-009/n10-009-training-course/) |
| Tue | IP addressing, subnetting, CIDR notation | Same |
| Wed | TCP 3-way handshake, DNS resolution, HTTP vs HTTPS | Cloudflare Learning Center |
| Thu | Cisco Networking Basics free track, build basic LAN in Packet Tracer | [skillsforall.com](https://skillsforall.com/course/networking-basics) |
| Fri | Wireshark: capture a DNS lookup and a TLS handshake on your machine | [wireshark.org/docs](https://www.wireshark.org/docs/wsug_html_chunked/) |

### Week 4 — Troubleshooting & IT Support Practice
| Day | Task |
|:---|:---|
| Mon | Read OWASP API Security overview for context (you will return to this in Phase 2) |
| Tue | Set up a fake IT support scenario — write a mock ticket resolution report |
| Wed | Study SSH hardening, `sshd_config` options, `fail2ban` concepts |
| Thu | Windows networking basics: `ipconfig`, `netstat`, `nslookup` on Windows |
| Fri | **Review Week:** Write a 1-page markdown summary of everything you learned |

**✅ Phase 0 Done When:**  
- You can SSH into a Linux server and navigate it confidently  
- You can read a network packet capture in Wireshark and explain what's happening  
- You can write a CompTIA-style troubleshooting incident report  
- GitHub repo has your Bandit writeups and your incident report doc  

---

## Phase 1: Defensive Software Engineering (Weeks 5–8)

**Goal:** Build software like a security engineer — validating all inputs, enforcing  
boundaries, designing for auditability.  
**Running Project:** Start the AI School Management System (backend only — FastAPI + SQLite)

### Week 5 — Architecture Patterns
| Day | Task | Resource |
|:---|:---|:---|
| Mon | Read Cosmic Python Part 1: Domain Modeling | [cosmicpython.com](https://www.cosmicpython.com/) |
| Tue | Implement the SMS domain model in Python: `Student`, `Grade`, `Course` as domain entities | — |
| Wed | Read Refactoring.Guru: Repository Pattern + Factory Pattern | [refactoring.guru](https://refactoring.guru/design-patterns) |
| Thu | Add a Repository layer to your SMS — isolate DB from business logic | — |
| Fri | Read The Twelve-Factor App (all 12 factors, 30 min) | [12factor.net](https://12factor.net/) |

### Week 6 — API Design + Pydantic Data Validation
| Day | Task |
|:---|:---|
| Mon | Build a FastAPI backend for SMS: student login, grade view endpoints |
| Tue | Add Pydantic v2 schemas for every request/response — strict mode, no extra fields |
| Wed | Implement JWT authentication (python-jose library) |
| Thu | Add role-based authorization: `Depends(require_role(["teacher", "admin"]))` |
| Fri | Write your first automated API test using `pytest` + `httpx` |

### Week 7 — OWASP API Security
| Day | Task | Resource |
|:---|:---|:---|
| Mon | Read OWASP API Security Top 10 (2023) in full | [owasp.org/www-project-api-security](https://owasp.org/www-project-api-security/) |
| Tue | Audit your own SMS API against each of the 10 items. Write down findings. | — |
| Wed | Fix API1 (BOLA): ensure `/students/{id}` only returns data the caller owns | — |
| Thu | Fix API6 (SSRF) + API5 (Function-Level Auth): add admin-only guards to delete routes | — |
| Fri | Read OWASP Cheat Sheet: Authentication and Authorization | [cheatsheetseries.owasp.org](https://cheatsheetseries.owasp.org/) |

### Week 8 — Database Integrity
| Day | Task | Resource |
|:---|:---|:---|
| Mon | Read PostgreSQL DDL Constraints docs (NOT NULL, CHECK, UNIQUE, FK) | [postgresql.org/docs/current/ddl-constraints.html](https://www.postgresql.org/docs/current/ddl-constraints.html) |
| Tue | Add SQLite constraints to your SMS schema: grades can only be A/B/C/D/F | — |
| Wed | Read SQLAlchemy 2.0: session handling, transactions, async engine | [docs.sqlalchemy.org](https://docs.sqlalchemy.org/en/20/) |
| Thu | Enable WAL mode in SQLite. Add proper commit/rollback patterns to SMS | — |
| Fri | **Phase 1 Review:** Document your SMS architecture. Create a system diagram. | — |

**✅ Phase 1 Done When:**  
- FastAPI SMS backend with JWT auth, Pydantic validation, and RBAC is working  
- You can explain why each OWASP API Top 10 item matters  
- Database schema has proper constraints — no invalid data can be inserted  
- GitHub repo has: `README.md`, system architecture diagram, API test suite  

---

## Phase 2: AI Application Security (Weeks 9–12)

**Goal:** Understand every OWASP LLM Top 10 attack. Build real defenses. Run automated  
adversarial security evals. Secure your School Management System AI assistant.  
**Running Project:** Add an AI student assistant to the SMS. Then break it. Then defend it.

### Week 9 — OWASP LLM Top 10 Deep Dive
| Day | Task | Resource |
|:---|:---|:---|
| Mon | Read OWASP LLM Top 10 (2025) — all 10 entries in full | [genai.owasp.org/llm-top-10](https://genai.owasp.org/llm-top-10/) |
| Tue | Study the SMS Threat Model research doc (03-school-management-system-threat-model.md) | In this repo |
| Wed | Add a basic AI student assistant to your SMS using Gemini free API (no security yet) | — |
| Thu | **Try to break your own system:** Test Scenario A (Indirect Injection via essay upload) | — |
| Fri | Try Scenario B (Confused Deputy) and Scenario C (System Prompt Leakage) | — |

### Week 10 — NIST AI RMF & Threat Modeling
| Day | Task | Resource |
|:---|:---|:---|
| Mon | Read NIST AI RMF 1.0 — GOVERN and MAP functions | [nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework) |
| Tue | Draw a full STRIDE threat diagram for your SMS AI assistant on paper | — |
| Wed | Read NIST AI 600-1 (Generative AI Profile) — focus on Prompt Injection and PII sections | [nist.gov/publications](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) |
| Thu | Write a 1-page NIST AI RMF MAP assessment for your SMS | — |
| Fri | Identify all trust boundaries in your SMS codebase. Label them in comments. | — |

### Week 11 — Building Defensive Guardrails
| Day | Task | Resource |
|:---|:---|:---|
| Mon | Read NeMo Guardrails Getting Started guide | [docs.nvidia.com/nemo/guardrails](https://docs.nvidia.com/nemo/guardrails/index.html) |
| Tue | Add Control Plane / Data Plane separation to SMS: XML tag delimiters for student submissions | From threat model doc |
| Wed | Implement Secure Tool Calling with `SecurityContext` injection (the Pydantic example from threat model) | From threat model doc |
| Thu | Add output guardrail: Canary Token detection + PII scrubber regex | From threat model doc |
| Fri | Add Human-in-the-Loop: grades go to staging table, teacher must click Approve | — |

### Week 12 — Automated Security Evals
| Day | Task | Resource |
|:---|:---|:---|
| Mon | Install and configure Promptfoo CLI | [promptfoo.dev/docs](https://www.promptfoo.dev/docs) |
| Tue | Write 20 adversarial test cases: direct injection, indirect injection, role spoofing | From 05-automated-security-eval-testsuite-spec.md |
| Wed | Run DeepEval pytest-based evals against your SMS AI assistant | [docs.confident-ai.com](https://docs.confident-ai.com/) |
| Thu | Run Garak LLM scanner against your Ollama local model | [garak.ai](https://garak.ai/) |
| Fri | **Capstone Review:** All evals pass. Write final security report. Push to GitHub. | — |

**✅ Phase 2 Done When:**  
- You have a working AI assistant in your SMS  
- You have broken it (documented attacks with screenshots)  
- You have defended it (guardrails, RBAC tools, HITL, canary tokens, DB constraints)  
- Automated adversarial test suite runs and shows 0 successful privilege escalations  
- GitHub repo is public with a professional README explaining what you built and why  

---

## Practical Project: AI-Augmented School Management System

This is your **single running project through all three phases**. It grows with you:

| Phase | SMS State |
|:---|:---|
| Phase 0 (Weeks 1–4) | No code yet. You are building your foundation. Reading about the system. |
| Phase 1 (Weeks 5–8) | FastAPI backend, SQLite DB, JWT auth, RBAC, Pydantic validation, no AI yet. |
| Phase 2 (Weeks 9–12) | AI student assistant added. Threat modeled. Attacked. Defended. Eval tested. |

---

## Tools Used (All Free)

| Tool | Purpose | Install |
|:---|:---|:---|
| **Python 3.11** | Core language | python.org |
| **FastAPI + Uvicorn** | Backend API | `pip install fastapi uvicorn` |
| **Pydantic v2** | Schema validation | `pip install pydantic` |
| **SQLAlchemy + aiosqlite** | ORM + async SQLite | `pip install sqlalchemy aiosqlite` |
| **python-jose** | JWT tokens | `pip install python-jose[cryptography]` |
| **Ollama** | Local SLMs | ollama.com |
| **Qwen2.5:1.5b** | Daily AI model | `ollama pull qwen2.5:1.5b` |
| **Gemini Free API** | Cloud AI for evals | aistudio.google.com |
| **Groq Free API** | Fast cloud AI evals | console.groq.com |
| **Guardrails AI** | Input/output guardrails | `pip install guardrails-ai` |
| **NeMo Guardrails** | Declarative guardrails | `pip install nemoguardrails` |
| **Promptfoo** | Adversarial eval suite | `npx promptfoo@latest` |
| **DeepEval** | Pytest-based LLM evals | `pip install deepeval` |
| **Garak** | LLM vulnerability scanner | `pip install garak` |
| **Git + GitHub** | Version control + portfolio | github.com |
| **WSL2 + Ubuntu** | Linux environment on Windows | Windows Features |
| **Wireshark** | Network packet analysis | wireshark.org |
| **Cisco Packet Tracer** | Network simulation | skillsforall.com |

---

## Resources Quick Reference

| Domain | Primary Source | Link |
|:---|:---|:---|
| Linux CLI | Linux Journey + OverTheWire Bandit | linuxjourney.com |
| Networking | Professor Messer Network+ | professormesser.com |
| Architecture | Cosmic Python | cosmicpython.com |
| API Security | OWASP API Security Top 10 | owasp.org |
| Data Validation | Pydantic v2 Docs | docs.pydantic.dev |
| AI AppSec Standard | OWASP LLM Top 10 | genai.owasp.org |
| AI Risk Framework | NIST AI RMF 1.0 | nist.gov/itl/ai-risk-management-framework |
| Guardrails | NeMo Guardrails | docs.nvidia.com/nemo/guardrails |
| Security Testing | Promptfoo + DeepEval | promptfoo.dev + docs.confident-ai.com |
| Threat Model | SEC-TM-003 (in this repo) | research/03-school-management-system-threat-model.md |
