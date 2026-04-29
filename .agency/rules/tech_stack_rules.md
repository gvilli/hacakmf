# Tech Stack Rules

This file pins down the **technology stack**. Deviations require an RFC (Request for Comments) and approval by the ARCHITECT.

## Backend

- **Language:** Python 3.12+
- **Framework:** FastAPI
- **ORM:** SQLAlchemy (async)
- **Linter:** Ruff
- **Logging:** `structlog` (JSON format outside dev)

## Frontend

- **Framework:** Next.js (App Router)
- **Language:** TypeScript
- **UI library:** shadcn/ui + lucide-react
- **Styling:** Tailwind CSS
- **Data fetching:** React Query / TanStack Query

## Database

- **Primary:** PostgreSQL 16+
- **Cache:** Redis
- **Search:** ElasticSearch / MeiliSearch (optional)

## DevOps

- **Container:** Docker
- **Orchestration:** Docker Compose (dev / small prod) / K8s (scale)
- **CI/CD:** GitHub Actions / GitLab CI

## Spec-Phase Tooling (Phase 1)

- **OpenAPI lint:** `@stoplight/spectral-cli` — must be green before Phase-1 sign-off.
- **Gherkin:** plaintext `.feature` under `specs/acceptance/`, optional lint via `gherkin-lint`.
- **Context map:** Mermaid block in `specs/glossary.md`.
- **Contract test stubs:** `pytest-bdd --generate-missing` (generates red stubs under `backend/tests/contract/` from `core.feature`).

## Agentic Tooling (Plan-Mode TDD)

- **Plan mode:** Cursor Plan, Claude Code Plan, or Aider `--architect`. The plan is persisted as Markdown under `backend/docs/plan_*.md` or `frontend/docs/plan_*.md`. **No code without an approved plan** (see `architectural_laws.md`, Law 7).
- **v0 distillation:** Phase-1 artifacts flow into v0.app exclusively through the four files under `v0/` (`screen_inventory.md`, `data_contract.json`, `i18n_seed.json`, `master_prompt.md`).
- **Alternative UI tool:** Figma Make via MCP (from Claude Desktop or Cursor) — didactically identical to the v0 path.

## Iron Pipeline (Test Stages)

Every task passes through all five stages. Details in the `automated_testing.md` workflow.

| Stage | Goal | Tooling |
|---|---|---|
| Contract | Gherkin → red stubs → pulled green | `pytest-bdd`, `starlette.testclient.TestClient` |
| Unit | Isolated business logic | `pytest`, `unittest.mock` (backend); `Vitest` + RTL (frontend) |
| Integration | Router + real schema migration | `pytest-asyncio`, Alembic against a test DB |
| E2E (optional) | Happy path in the browser | Playwright |
| Lint/Sonar | External QA truth | Ruff, ESLint, SonarQube |

## Tools

- **Diagrams:** Mermaid.js
- **Docs:** Markdown
- **ADRs:** `memory/decisions.md`
