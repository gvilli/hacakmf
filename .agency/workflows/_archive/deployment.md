> [!WARNING] DEPRECATED
> This document is outdated.
> The content has been consolidated and moved into the master document [release_management.md](../release_management.md). Please read there instead.

# 🚀 The Iron Pipeline (Deployment Workflow)

**Goal:** Zero Downtime, Zero Surprises.

## 1. The Gates (CI/CD)

Before every merge into `main` or deployment, these checks must be green:

### A. Linting Gate

- **Backend:** `ruff check app/ tests/` (Python)
- **Frontend:** `npm run lint` (ESLint)
- **Formatting:** code must be formatted (`ruff format --check`, `prettier --check`)

### B. Testing Gate

- **Unit tests:** `pytest tests/unit` / `npm run test:unit`
- **Integration tests:** `pytest tests/integration` (against a test DB)
- **E2E tests:** optional, but recommended for critical flows (e.g. checkout)

### C. Build Gate

- **Backend:** Docker image build (`docker build .`)
- **Frontend:** Next.js build (`npm run build`) — catches type errors & dead links

---

## 2. Environment Parity

**Law:** "What doesn't run locally won't run in prod either."
**Law:** "What runs locally may still break in prod."

| Feature      | Local (Dev)             | Production                         |
| :----------- | :---------------------- | :--------------------------------- |
| **Database** | Docker container        | Managed DB / dedicated volume      |
| **API URL**  | `http://localhost:8000` | `https://api.example.com`          |
| **Auth**     | Mock / relaxed          | Strict (JWT/OAuth)                 |
| **Logs**     | Console                 | Aggregated (ELK, CloudWatch, file) |

---

## 3. Deployment Strategy (Blue/Green or Rolling)

### Docker Compose (Simple)

1. `git pull`
2. `docker compose build`
3. `docker compose up -d` (recreates containers)
4. `docker image prune -f` (cleanup)

### Zero Downtime (Advanced)

Use NGINX as a load balancer:

1. Start `backend-blue` (new version).
2. Wait for the health check (`/health`).
3. Switch NGINX traffic to `backend-blue`.
4. Stop `backend-green` (old version).

---

## 4. Rollback Protocol

When the deployment failed (5xx errors, critical bugs):

1. **Immediately:** `git revert HEAD` (revert commit).
2. **Redeploy:** trigger the pipeline again.
3. **Analyze:** inspect logs, write a post-mortem.
4. **Fix:** first fix, then redeploy. **Never** "quick fixes" directly on prod.

---

## 5. Secrets Management

- **Prod:** `.env` file on the server (protected, `chmod 600`) or secret manager (AWS/Vault).
- **Repo:** `.env.example` contains keys but NO values.
- **Commit:** `.env` is in `.gitignore`. **Never** commit secrets!
