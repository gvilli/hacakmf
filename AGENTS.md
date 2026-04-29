# AGENTS.md — Universal Entry Point

> This document is the **mandatory starting point for every AI agent** (Cursor, Claude Code, Aider, Copilot Agent, generic OpenAI agents) operating in this repository. Human contributors start at `README.md`.

## 1. Project Identity

**Agency Blueprint** — meta-repository for high-performance AI development with multiple specialized agents. The authoritative source for roles, rules, workflows, and phase transitions lives under `.agency/`.

## 2. Mandatory Reading Order (before any non-trivial change)

1. **`.agency/memory/context.md`** — current project state (sprint, active WIP, known risks).
2. **`.agency/rules/architectural_laws.md`** — the non-negotiable laws (Laws 1–9).
3. **`.agency/rules/definition_of_done.md`** — the DoD checklist for every task.
4. **Your role** in `.agency/roles/` — depending on the assignment (`00_ARCHITECT`, `01_BACKEND`, …).
5. **Matching workflow** in `.agency/workflows/` — the SOP for the specific task type.

If you have not read any of these, your work is **by definition not DoD-compliant**.

## 3. Hard Rules (short form — full text in `.agency/rules/architectural_laws.md`)

| # | Law | Essence |
|---|---|---|
| 1 | Separation of Concerns | Routers thin (<10 lines of logic), services hold business logic, repository/ORM wraps the DB |
| 2 | Explicit > Implicit | Typing is mandatory. `Any` is forbidden. Speaking names |
| 3 | Performance First | No N+1, pagination mandatory, indexes on filter columns |
| 4 | Security by Design | Validate input (Zod/Pydantic), encode output, least privilege |
| 5 | Scout Rule | Leave code cleaner than you found it — but no unrequested rewrite |
| 6 | Spec-First (Phase 1) | No code without `phase1-spec-frozen` (see `rules/spec_phase_dod.md`) |
| 7 | Plan-Mode TDD | Plan under `backend/docs/plan_*.md` / `frontend/docs/plan_*.md` with test table + negative paths, ARCHITECT "GO" before implementation |
| 8 | Observability Required | `structlog` (backend) / structured `console.error` (frontend); stable string error codes from `core.feature` |
| 9 | Complexity Budget | Numbers in `rules/complexity_budget.md`; exceeding the budget = QA reject without ADR |

## 4. Absolute Prohibitions

- No `any` (TypeScript) or `Any` (Python) — define the type or write an RFC.
- No `print()` / `console.log()` in main code — only `structlog` / structured `console.error`.
- No hardcoded secrets (Ruff S105, Gitleaks).
- No business logic in routers/controllers (>10 lines).
- No `NOSONAR` / `# noqa` without justification comment (see DoD §3).
- No feature commits mixed with refactors (refactor PRs are isolated, `type:refactor`).
- No UUIDs / internal IDs in visible UI text (leaky abstraction).
- No database queries inside loops (N+1) — eager loading / batching.

## 5. Tool Commands (Single Source of Truth)

```bash
# Backend (in backend/)
ruff check .
pytest tests/ -q --cov=app --cov-report=xml:coverage.xml

# Frontend (in frontend/)
npm run lint
npm run test
npm run test:coverage

# SonarQube (repo root)
./scripts/sonar-scan.sh --with-up
```

Details: `.agency/workflows/automated_testing.md` and `.agency/workflows/sonarqube_qa.md`.

## 6. Inbox Protocol (agent-to-agent communication)

Asynchronous communication goes through `.agency/agent_inbox/` (YAML). Standardized types:

- `REVIEW_REQUEST` — PR/diff to QA (see `workflows/code_review_process.md`)
- `REFACTOR_PROPOSAL` — JANITOR proposes hotspot removal
- `THREAT_MODEL_REQUEST` — SECURITY to run STRIDE for a feature
- `PERF_BUDGET_BREACH` — DEVOPS reports a latency/throughput regression
- `CVE_TRIAGE` — new HIGH/CRITICAL dependency vulnerability

Each message carries: `id`, `from`, `type`, `payload`, `status` (`PENDING` / `IN_PROGRESS` / `DONE`).

## 7. Agentic Etiquette

- **No code without a plan.** Large or unclear tasks start in plan mode (Cursor Plan, Claude Code Plan, Aider `--architect`). The plan is persisted as `backend/docs/plan_*.md` or `frontend/docs/plan_*.md`.
- **Tools are the truth.** "Works on my machine" does not overrule Ruff, ESLint, SonarQube.
- **ADR required** for architecture / stack / budget decisions: entry in `.agency/memory/decisions.md`.
- **Glossary compliance**: new domain terms go into `specs/glossary.md` **first**, then into code.
- **When in doubt**: ask the ARCHITECT via inbox (`type: QUESTION`) **before** writing. No oracle mode.

## 8. Phase Gate

If `git tag --list phase1-spec-frozen` is empty, **Phase 2 does not exist**. No v0 prompt, no backend scaffold — only work on the 7 mandatory artifacts from `rules/spec_phase_dod.md`.

## 9. When You Are Unsure

1. Read `.agency/memory/context.md` again.
2. Look up the matching workflow under `.agency/workflows/`.
3. Still nothing? → inbox message to `00_ARCHITECT` (`type: QUESTION`) and **wait** for a reply.
4. Do not invent conventions. The blueprint is extended, not bypassed.

## 10. Project Skills (Procedural SOPs)

Step-by-step playbooks that the agent activates on demand when its description matches the user's prompt. Skills are **procedural** (how to do X); they do not override the laws or the DoD. Index: [`.cursor/skills/README.md`](.cursor/skills/README.md).

| Skill | Triggers on | SSOT |
|---|---|---|
| [`daily-close-out`](.cursor/skills/daily-close-out/SKILL.md) | EOD, daily ritual, harvester | `workflows/daily_close_out.md` |
| [`adr-new`](.cursor/skills/adr-new/SKILL.md) | record decision, new ADR | `memory/decisions.md` |
| [`refactor-loop`](.cursor/skills/refactor-loop/SKILL.md) | refactor, hotspot, strangler | `rules/refactoring_rules.md` |
| [`pr-draft`](.cursor/skills/pr-draft/SKILL.md) | open PR, fill template | `.github/pull_request_template.md` |
| [`complexity-budget-check`](.cursor/skills/complexity-budget-check/SKILL.md) | Law 9 local gate | `rules/complexity_budget.md` |
| [`spec-phase-close`](.cursor/skills/spec-phase-close/SKILL.md) | phase 1 frozen, phase transition | `rules/spec_phase_dod.md` |
| [`hotfix-triage`](.cursor/skills/hotfix-triage/SKILL.md) | production incident, Code Red | `workflows/emergency_hotfix.md` |
| [`release-checklist`](.cursor/skills/release-checklist/SKILL.md) | deploy to prod, go-live | `workflows/release_management.md` |
| [`sonar-scan`](.cursor/skills/sonar-scan/SKILL.md) | quality gate, static analysis | `workflows/sonarqube_qa.md` |
| [`pentest-run`](.cursor/skills/pentest-run/SKILL.md) | security audit, pentest | `workflows/penetration_test.md` |

**Activation model:** skills auto-attach via description matching (not globs). Every skill is self-contained (inline checklist + template + script refs) and links back to its SSOT in `.agency/` — do not treat them as the law, only as the staircase.

---

**Source hierarchy on conflict**: `architectural_laws.md` > `definition_of_done.md` > role > workflow > ADR in `memory/decisions.md` > `.cursor/skills/` > this document. `AGENTS.md` is the **index**, not the final authority.
