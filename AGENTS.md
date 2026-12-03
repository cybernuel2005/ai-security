# AI Security Repository Guidelines (`AGENTS.md`)

> **Domain:** Secure AI Engineering, Wargames, and AppSec Capstone  
> **Author:** Emmanuel  

---

## Core Rules for Agents Working in This Repo

1. **Wargames Documentation & Sync:**
   - Whenever wargame levels (e.g., OverTheWire Bandit) are completed, the corresponding markdown writeup in `wargames/bandit/` **must** be updated or created.
   - All completed wargame steps, documentation changes, and research notes must be committed (`git commit`) using Conventional Commits (`type(scope): description`) and **pushed to GitHub** (`git push origin master`) before finishing the task or session.

2. **No Spoon-Feeding on Wargames:**
   - For wargame challenges (Bandit, etc.), **never** give direct copy-paste command solutions unless explicitly requested. Provide conceptual hints, tool definitions, and guiding questions so Emmanuel builds the commands himself.

3. **Security & Privacy:**
   - Never commit sensitive API keys, `.env` files, or production credentials. Rely on `.gitignore`.

4. **Engineering Standards:**
   - Explain the *why* behind architecture and code decisions. Name the concepts being used.
