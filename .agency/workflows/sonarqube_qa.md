---
description: Run static code analysis and security audits via SonarQube and resolve findings using AI.
---

# SonarQube QA Audit (headless)

This workflow defines the process for static code analysis and security audits in the "Blueprint Agency" repository. SonarQube runs in the `docker-compose` stack under the `qa` profile. **No UI interaction is needed:** bootstrap (admin password, project, token) happens via REST API through [`scripts/sonarqube-bootstrap.sh`](../../scripts/sonarqube-bootstrap.sh).

## 1. Prerequisites

SonarQube is memory-intensive (often >2 GB RAM). Only start QA services when an audit is deliberately being performed.

- [`sonar-project.properties`](../../sonar-project.properties) in the repo root (project key `blueprint-agency`, sources `backend`, `frontend`).
- `.env` from [`.env.example`](../../.env.example) with **`SONAR_ADMIN_PASSWORD`** (SonarQube password policy: at least 12 characters, upper- and lowercase letter, digit, special character).

## 2. Start the Stack and Scan (No UI)

**Recommended (one command):** starts the QA containers if needed, runs bootstrap, and starts the scanner.

```bash
./scripts/sonar-scan.sh --with-up
```

**Variant (containers already running):**

```bash
docker compose --profile qa up -d sonarqube sonarqube-db
./scripts/sonar-scan.sh
```

The bootstrap script waits for `/api/system/status` (**UP**), sets the password from default `admin`/`admin` to `SONAR_ADMIN_PASSWORD`, creates the project (idempotent), and writes an analysis token to **`.env.sonar.local`** (gitignored). The scanner container mounts the repo at `/usr/src` and uses [`sonar-project.properties`](../../sonar-project.properties).

Bootstrap only (no scan), e.g. for CI steps:

```bash
./scripts/sonarqube-bootstrap.sh
```

## 3. Review Results

Optional: dashboard at `http://127.0.0.1:9000` — purely informational, not required for the flow.

## 4. Fix Findings (AI Auto-Fix)

When security hotspots, code smells, or bugs are reported, the **[04_QA_ENGINEER](../roles/04_QA_ENGINEER.md)** role takes over.

**Rule:** do not work through findings blindly by hand; use the local agent.

1. Copy issues from the SonarQube UI **or** use the relevant output from the scanner log.
2. Master prompt for the editor agent:

   > "SonarQube reported the following findings: [FINDINGS]. Analyze the affected files and fix them according to our tech-stack rules. Prioritize security hotspots and briefly explain the refactoring."

3. Review commits and repeat the scan until the Quality Gate passes.

## 5. Release Resources

`docker compose down` would typically stop **the entire** compose stack (including the app Postgres). Stop only the QA services:

```bash
docker compose stop sonarqube sonarqube-db
```
