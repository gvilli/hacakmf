---
description: The "Iron Pipeline" strategy for agentic generation of multi-level automated tests (unit, integration, E2E).
---

# 🧪 Automated Testing Strategy (The Iron Pipeline)

This workflow defines how the role `03_TEST_DEV` is commissioned to build a full, multi-layer test pyramid within minutes in our agentic setup. AI does not write reliable production code without automated verification mechanisms.

## 1. Prerequisites

The test infrastructure strictly follows our tech stack from `.agency/rules/tech_stack_rules.md`:

- **Backend (Python/FastAPI):** `pytest` with `pytest-asyncio`; API tests use the **`starlette.testclient.TestClient`** (sync, compatible with async SQLAlchemy). Dev dependencies: `backend/requirements-dev.txt` (`pip install -r requirements.txt -r requirements-dev.txt`).
- **Frontend (Next.js/React):** we use `Vitest` (for fast unit tests) and React Testing Library.
- **Database mocking:** backend tests against the DB use an isolated in-memory SQLite (`sqlite:///:memory:`) or a test-specific Postgres schema freshly migrated via Alembic.

## 2. The Test Levels (the Test Pyramid)

Your local agent must generate the tests iteratively from the bottom up. Force it to work through the levels sequentially:

### Level 1: Unit Tests (Micro Level)

- **Goal:** test isolated business logic without external dependencies (no database, no network).
- **Backend focus:** Pydantic validator logic, margin/calculation functions, pure data parsing.
- **Frontend focus:** dumb components (`components/ui`), helpers (e.g. date formatters in `utils/`).
- **Agent instructions:** _"Generate pure unit tests. Mock away all database repositories and external API calls rigorously (via 'unittest.mock' / 'jest.mock')."_

### Level 2: Integration Tests (Service Level)

- **Goal:** test the interplay of several components, especially routing and the fundamental database structure.
- **Backend focus:** test FastAPI endpoints by sending real JSON payloads via `TestClient`. Validate schema integrity (Alembic setup + CRUD tests).
- **Frontend focus:** hook tests (e.g. data-fetching containers), auth flows (stateful).
- **Agent instructions:** _"Use the FastAPI TestClient. Build a test fixture ('conftest.py') that spins up a fresh in-memory database per test. Test CRUD behavior end-to-end through the public routes."_

### Level 3: E2E Tests (Optional / Browser Level)

- **Goal:** simulate real user clicks in the browser. This level is extremely maintenance-intensive and is often skipped during MVP Phase 1.
- **Tooling:** `Playwright`
- **Agent instructions:** _"Create a basic Playwright test that simulates the login flow and creation of the main entity in a real Chromium browser."_

## 3. The Agentic Test Workflow (Execution)

In practice, you (as prompt engineer) proceed as follows:

1. **Structure the test folder:** ask your agent to create a clean directory under `backend/tests/` (e.g. `test_api/`, `test_models/`) or `frontend/__tests__/`.
2. **Create the setup file:** have the agent create the central test fixture.
   > _"Agent: create a `conftest.py` that mocks the database connection and provides the FastAPI client as a fixture."_
3. **Generate tests step by step:** let the agent write test cases iteratively (file by file, entity by entity). Make sure it also tests _edge cases_ (e.g. malformed JSON, missing permissions) and _negative paths_ ("is it only testing the happy path?").
4. **Iterative repair (red-green-refactor):** run `pytest` (or `npm run test`) manually in the terminal.
   - On errors (red build), paste the raw stacktrace into the agent chat and instruct it: _"The integration test fails with a database integrity error. Fix the test setup block or the underlying logic."_

## 4. Commands and Coverage (for SonarQube)

**Backend** (in the `backend/` directory):

```bash
pip install -r requirements.txt -r requirements-dev.txt
export TEST_DATABASE_URL="postgresql+asyncpg://USER:PASS@127.0.0.1:5432/DBNAME"   # e.g. blueprint_test_db or a dev DB with seed
pytest tests/ -q --cov=app --cov-report=xml:coverage.xml
```

Without `TEST_DATABASE_URL` only unit tests run; integration tests are skipped.

**Frontend** (in the `frontend/` directory):

```bash
npm install
npm run test
npm run test:coverage
```

**SonarQube scan** (in the repo root): first produce the reports as above, then `./scripts/sonar-scan.sh`. [`sonar-project.properties`](../../sonar-project.properties) points at `backend/coverage.xml` and `frontend/coverage/lcov.info`.
