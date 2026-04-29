# 🚢 Release Management & The Iron Pipeline

**Goal:** a structured, low-risk, traceable process to get code safely from staging to production. Zero downtime, zero surprises.

## 1. The Gates (CI/CD)

Before every merge into `main` or deployment (release candidate), these checks must be green ("The Iron Pipeline"):

- **Linting Gate:** `ruff check` (backend), `npm run lint` (frontend). Code must be formatted.
- **Testing Gate:** unit tests and integration tests (against the test DB) must run without errors.
- **Build Gate:** Docker image build and Next.js build must not throw any type errors or dead links.

## 2. Pre-Flight Check (the Approval Phase)

- [ ] **Code Freeze:** create a branch (e.g. `release/v2.1.0`). From now on, bugfixes only.
- [ ] **Sanity Test (QA):** does the code run stably in the staging environment?
- [ ] **PO Sign-Off (the most important step!):**
  - The `PRODUCT_OWNER` verifies the acceptance criteria of the included epics against the staging environment.
  - The PO documents their formal "GO" for the release in the ticket. Without PO sign-off there is no deployment!

## 3. Environment Parity & Secrets

**Law:** "What doesn't run locally, doesn't run in prod."
**Law:** "What runs locally may still break in prod."

- **Secrets:** `.env` is in `.gitignore`. **Never** commit secrets! Prod uses a secret manager or a protected `.env` (chmod 600) on the server.

## 4. Launch Sequence (the Deployment)

The release manager or the `DEVOPS` role performs the deployment according to a predefined protocol:

- [ ] **Database Migrations First:** always run schema, index, or content migrations first (`alembic upgrade head`) before the new code goes live. Migrations must be backward-compatible!
- [ ] **The Flip (rolling update / blue-green):** start new containers (e.g. via `docker compose build` & `up -d` or Nginx switchover), wait for health checks, then stop the old version.
- [ ] **In-Field Verification (post-live check):** immediately after go-live, run a short "happy path" check on production (e.g. test login).

## 5. Monitoring & Fallback (the Post-Flight Phase)

The release is not finished when the code is "up".

- [ ] **Hypercare:** for the first 15–60 minutes after the release, proactively monitor the dashboards (logs, Sentry) for a rise in error rates (5xx).
- [ ] **Rollback Protocol:** does everyone know how to press the "undo" button in an emergency?
  1. Immediately: `git revert HEAD`
  2. Trigger redeploy.
  3. Analyze & fix: never "quick-fix" directly on prod.

> [!TIP]
> **No Friday Deployments:** deployments should happen at times when the team is fully available the next day to solve "day 2" problems.
