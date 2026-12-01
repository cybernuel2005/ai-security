# 03 - Threat Model & Attack Surface for AI-Augmented School Management System

Type: research
Status: resolved
Blocked by: none

## Question

For a practical School Management System incorporating an AI assistant (handling student records, grading, schedule queries, and assignment submissions):
1. What is the comprehensive STRIDE and OWASP Top 10 for LLMs threat model mapping out every trust boundary and data flow?
2. How do specific attack vectors manifest in this domain (e.g., indirect prompt injection hidden inside student assignment uploads, prompt injection attempting grade modification, prompt leakage of confidential disciplinary records or PII)?
3. What architectural security boundaries (API validation, role-based access control, tool-calling sandboxes, deterministic database constraints) are required to ensure the AI cannot execute unauthorized operations even if hijacked?

## Answer

Detailed STRIDE and OWASP LLM threat model documented in [research/03-school-management-system-threat-model.md](../research/03-school-management-system-threat-model.md).

