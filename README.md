# 🏛️ Universal Agency Setup (Template)

This document describes the **Agency Setup** for a new project, derived from the "Iron Pipeline" principles of Compana CRM. It serves as a blueprint for **high-performance AI development** with multiple agents.

---

## 📂 1. Directory Structure (.agency)

In your project root, create a folder `.agency/` with the following structure:

```text
.agency/
├── roles/                  # Agent role definitions
│   ├── 00_ARCHITECT.md     # Planning & big picture
│   ├── 01_BACKEND.md       # Server implementation
│   ├── 02_FRONTEND.md      # UI implementation
│   ├── 04_QA_ENGINEER.md   # Quality gate & review
│   └── 07_SECURITY.md      # Security audit
├── rules/                  # Non-negotiable laws
│   ├── architectural_laws.md
│   ├── business_rules.md
│   └── tech_stack_rules.md
├── specs/                  # Technical specifications
│   └── api/                # OpenAPI / GraphQL specs
├── workflows/              # Standard Operating Procedures (SOPs)
│   ├── onboarding.md
│   └── deployment.md
├── memory/                 # Project memory
│   ├── decisions.md        # ADRs (Architecture Decision Records)
│   └── context.md          # Current project state
└── agent_inbox/            # For asynchronous communication (see Parallelism)
    ├── BACKEND.yml
    └── QA_ENGINEER.yml
```

---

## 🛡️ 2. QA & PROD Ready: The "Iron Pipeline"

For stable operation, strict rules apply. These are **not optional**.

### 🔴 Mandatory Gates (Auto-REJECT)

A Pull Request or task **must not** be completed if any of the following fail:

1.  **Code quality (linting & formatting):**
    - **Backend:** `ruff check` (no errors, no security findings).
    - **Frontend:** `eslint` (no `any`, no hook-rule violations).
    - **Style:** Prettier/Black must pass.

2.  **Tests:**
    - New features **must** have tests (unit or integration).
    - Legacy refactoring **must** have regression tests.

3.  **Architecture violations:**
    - **Fat controllers:** API routes with >10 lines of logic → **REJECT**. Logic belongs in services.
    - **Leaky abstractions:** UI must not expose database internals (e.g. UUIDs).
    - **Security:** no secrets in code, no SQL injection (use the ORM).

### 🚀 Production Readiness Laws

Derived from painful learnings (`prod_debug_rules.md`):

1.  **Law of NGINX caching:**
    - When containers restart, their IPs change. NGINX caches them.
    - **Rule:** always `docker restart nginx` after backend deployments.

2.  **Law of environment parity:**
    - `localhost` does not exist in production. Use service names (e.g. `http://backend:8000`).
    - Auth headers are mandatory in PROD (no "dev-mode bypass").

3.  **Law of route matching:**
    - Use path parameters (`/api/items/123`) instead of query parameters (`/api/items?id=123`) for resource identification.
    - Avoids routing conflicts between frontend proxy and backend.

---

## 🤝 3. Peer & Parallel Agents

How do we scale from 1 agent to n agents?

### The concept: Peering vs. Parallelism

- **Parallelism:** agents work **simultaneously** on _different_ files/modules.
- **Peering:** agents **review each other's** work before the merge.

### 🚦 The parallelism matrix

When can agents work in parallel?

| Agent A      | Agent B      | Status     | Condition                                                                       |
| :----------- | :----------- | :--------- | :------------------------------------------------------------------------------ |
| **BACKEND**  | **FRONTEND** | 🟢 GO      | When the API contract (spec) is defined. Setup: mock server or interface-first. |
| **DOCS**     | **SECURITY** | 🟢 GO      | Documentation and security audit do not interfere (read-only).                  |
| **TEST_DEV** | **DEV**      | 🟢 GO      | TDD: tests (red) are written while dev implements (green).                      |
| **BACKEND**  | **BACKEND**  | 🟡 CAUTION | Only when working on strictly separate modules (merge conflicts!).              |
| **JANITOR**  | **ANY**      | 🔴 STOP    | Large-scale refactoring blocks feature development.                             |

### 🛠️ Implementation: Agent Outbox Pattern

To implement "Parallel Agents" technically, we use an async inbox system on the filesystem:

1.  **Session start:**
    - Agent A (`BACKEND`) starts task "User API".
    - Agent B (`FRONTEND`) starts task "User UI".

2.  **Synchronization (staging):**
    - Each agent works in its own branch or folder (`.agency/staging/session-ID/AGENT_NAME/`).

3.  **Peer review protocol (cross-check):**
    - Before agent A commits, they write to `agent_inbox/QA_ENGINEER.yml`:

      ```yaml
      request: "Review User API"
      path: "backend/api/users.py"
      criteria: ["Security", "Standards"]
      ```

    - Agent C (`QA_ENGINEER`) reads the inbox, inspects the code, and writes feedback back.

4.  **Merge:**
    - Only when **two agents** (implementer + reviewer) have approved is the merge performed.

---

## 📝 Checklist for a new project

1.  [ ] Create the `.agency/` folder structure.
2.  [ ] Copy `roles/04_QA_ENGINEER.md` and adapt (your quality gates).
3.  [ ] Configure `ruff.toml` and `.eslintrc.js` strictly.
4.  [ ] Write `workflows/deployment.md` (your "Iron Pipeline").
5.  [ ] Set up a CI/CD pipeline that enforces lint/test on every push.

This is the way. 🤖✨

---

## App scaffold: `frontend/` & `backend/`

The `frontend/` and `backend/` folders are **intentionally empty placeholders** in the Blueprint distribution. They mark where the Next.js + FastAPI scaffold is created live during **Phase 5 (Implementation)** of the hackathon, guided by the specs produced in Phases 1–4.

See `frontend/README.md` and `backend/README.md` for details. The previous v1 Next.js demo (restaurant dashboard) is archived under `_archive/v1_hackathon/` for reference.
