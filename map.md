# Map: Practical AI Security Engineering Roadmap & Portfolio

## Destination

A battle-tested, practical learning roadmap and project specification to transition from IT/Helpdesk/Student into a Secure AI Software Engineer (Defensive AI / AI AppSec), executing hands-on projects with 0-cost open resources on an 8GB RAM machine.

## Notes

- **Domain**: AI Application Security (AI AppSec), LLM Guardrails, Secure Agent Architecture, Defensive AI Systems Engineering.
- **Constraints**: 8GB RAM, 512GB SSD, no discrete GPU (strictly lightweight local models / quantizations or free-tier cloud APIs), 100% free & open-source resources, hands-on/practical builder focus (no theoretical fluff, no offensive pentesting focus).
- **Target Location**: All issues, research notes, maps, and code prototypes live strictly within `AI security/`.
- **Primary Running Project**: AI-Augmented School Management System (progressively secured through all 3 phases).
- **Stepping Stone**: IT Support / Junior Sysadmin foundations integrated to secure immediate entry-level tech employment in Ghana while leveling up into AI AppSec.
- **Hardware Note**: 8GB RAM spec applies until machine upgrade. Update when hardware changes.

## Decisions so far

- [Primary Free Curriculum & Resources](issues/01-free-curriculum-resources.md): Use Linux Journey + OverTheWire Bandit (Linux/IAM), Professor Messer Network+ (Networking), Cosmic Python + OWASP API Top 10 (Defensive Software Eng), OWASP LLM Top 10 + NIST AI RMF + NeMo/Guardrails AI + Promptfoo/DeepEval (AI AppSec). 12-week progressive plan documented.

- [Hardware & Runtime Spec](issues/02-hardware-and-local-runtime-spec.md): Daily driver = `qwen2.5:1.5b` via Ollama (1GB RAM), `OLLAMA_MAX_LOADED_MODELS=1`, context capped at 2048 tokens. Free cloud APIs: Gemini 2.0 Flash free tier (best), Groq Cloud (fastest for evals). Database: SQLite + WAL mode for dev; PostgreSQL 16-Alpine via Docker for capstone. Python 3.11 + venv + FastAPI stack. (Correction 2026-12-13: the machine runs CPython 3.14.5.)

- [School Management System Threat Model](issues/03-school-management-system-threat-model.md): Full STRIDE + OWASP LLM Top 10 threat model completed. 5 trust boundaries identified (TB-1 to TB-5). Critical threats: Indirect Prompt Injection via essay uploads, Confused Deputy in tool calling, System Prompt Leakage. Defensive blueprint: Deterministic RBAC via SecurityContext injection, Control/Data plane separation with XML delimiters, Dual-boundary guardrail pipeline, HITL for grade mutations, PostgreSQL Row-Level Security.

- [Phased Roadmap & Stepping Stone Plan](issues/04-it-helpdesk-to-ai-security-stepping-stone-milestones.md): 3-phase, 12-week weekly plan. Phase 0 (Weeks 1–4): IT Support/Linux/Networking foundations for immediate entry-level employment. Phase 1 (Weeks 5–8): FastAPI + Pydantic + RBAC secure API engineering. Phase 2 (Weeks 9–12): AI AppSec — OWASP LLM Top 10, guardrails, HITL, adversarial evals. Running project is the AI-Augmented School Management System.

## Not yet specified

- Resume packaging for Ghanaian and remote tech markets. (Portfolio *presentation* is partly
  settled now: the two-layer surface — private notebook for the why, public tool repo for the
  what, one release and one post per milestone — is recorded in
  [Phishing-Report Triage Tool — Project Path](issues/07-phishing-triage-project-path.md).)
- Open-source AI security contribution pathway — now ticketed inside the project effort, see [Phishing-Report Triage Tool — Project Path](issues/07-phishing-triage-project-path.md).
- Production deployment of secured SMS on zero-cost free tiers (Render, Supabase free tier, Hugging Face Spaces).
- Specification of the capstone security evaluation test suite (Ticket #05 is drafted but not yet executed).

## Out of scope

- Training frontier LLMs from scratch or local fine-tuning of 70B models (requires dedicated multi-GPU clusters).
- Pure offensive penetration testing / exploit development / malware reverse engineering.
- Paid bootcamps, paid course platforms, and paid API subscriptions.
