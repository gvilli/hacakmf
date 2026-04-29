---
name: release-checklist
description: Run the Blueprint Agency release procedure for production deployments. Covers the Iron Pipeline CI gates, pre-flight freeze and PO sign-off, environment parity and secrets handling, the launch sequence (migrations first, rolling flip, in-field verification), and hypercare monitoring with a prepared rollback. Use when the user mentions release, deploy to prod, go-live, launch, cut a release, or release candidate.
---

# Release Checklist

Owner role: **`06_DEVOPS`** (execution); `09_PRODUCT_OWNER` (sign-off); `00_ARCHITECT` (escalation).
SSOT: [`.agency/workflows/release_management.md`](../../../.agency/workflows/release_management.md).

## When to Use

Trigger on:

- "ship v2.3.0", "deploy to prod", "cut a release"
- "go-live tonight", "ready for launch"
- "is the release candidate green?"

**Hard rule:** no Friday deployments unless the team is explicitly on-call Saturday.

## Five Phases, One Checklist

```
Release Progress:
Phase 1 — Gates
  - [ ] Ruff + ESLint clean
  - [ ] Unit + integration tests green
  - [ ] Docker + Next.js build green
  - [ ] SonarQube Quality Gate = PASS

Phase 2 — Pre-flight
  - [ ] release/vX.Y.Z branch created, code freeze announced
  - [ ] Staging smoke-test passed
  - [ ] PO sign-off documented in ticket

Phase 3 — Environment parity
  - [ ] .env drift vs .env.example verified
  - [ ] Secrets present in secret manager (no commits, no screenshots)
  - [ ] Feature flags set to intended states

Phase 4 — Launch
  - [ ] Migrations run (backward-compatible)
  - [ ] Rolling flip / blue-green done
  - [ ] Health checks passing
  - [ ] In-field happy-path verified

Phase 5 — Hypercare
  - [ ] Dashboards watched 15–60 min
  - [ ] Rollback command on screen
  - [ ] Post-release note in memory/releases/YYYY-MM-DD.md
```

## Phase 1 — The Gates (CI Iron Pipeline)

Every gate must be green on the **release candidate SHA**, not on `main`'s latest commit:

```bash
# Grab the candidate SHA
CAND=$(git rev-parse release/vX.Y.Z)

# Re-verify locally (mirror of CI)
ruff check backend/
(cd frontend && npm run lint)
pytest -q
(cd frontend && npm test -- --run)
docker build -t blueprint-backend backend/
(cd frontend && npm run build)
./scripts/sonar-scan.sh
```

If any gate is red → release **halts**. Do not override with "but we need it today".

## Phase 2 — Pre-Flight

### Code Freeze

```bash
git checkout -b release/vX.Y.Z
git push -u origin release/vX.Y.Z
# announce via inbox:
```

```yaml
- id: "freeze-vX.Y.Z"
  from: "DEVOPS"
  to: "ALL"
  type: "CODE_FREEZE"
  payload:
    branch: "release/vX.Y.Z"
    window: "YYYY-MM-DD HH:MM → YYYY-MM-DD HH:MM"
    exception_rule: "bugfixes only, PR must reference this freeze ID"
  status: "PENDING"
```

### PO Sign-Off

Required in the release ticket. Minimum content:

```markdown
**PO sign-off — vX.Y.Z — YYYY-MM-DD**
I verified the acceptance criteria of epics: EPIC-123, EPIC-124.
Go/No-Go: GO
Signed: <PO name / agent ID>
```

No informal "looks good" accepted. If it is not in the ticket, it did not happen.

## Phase 3 — Environment Parity & Secrets

```bash
# Diff .env.example vs .env.prod (ignoring values)
diff <(grep -oE '^[A-Z_]+=' .env.example | sort) \
     <(grep -oE '^[A-Z_]+=' /path/to/.env.prod | sort)
```

Any delta → resolve before Phase 4.

**Secret hygiene:**
- `.env` must stay in `.gitignore`.
- Prod secrets come from a secret manager, never from Slack / screenshots.
- Rotate secrets on release if any collaborator has left since the last release.

## Phase 4 — Launch Sequence

Exact order — no shortcuts:

1. **Migrations first**
   ```bash
   alembic upgrade head
   ```
   Migrations must be backward-compatible (old code must run against new schema for the rollout window).

2. **The flip**
   ```bash
   docker compose build && docker compose up -d
   # or: blue-green switchover at the load balancer
   ```
   Wait for health checks to report healthy for all instances.

3. **In-field verification**
   Run the synthetic happy-path (login, one core flow, one write path). Never call "done" on the basis of the health check alone.

## Phase 5 — Hypercare (15–60 Minutes)

Keep all of these open, **actively watched**:

- Application error rate (5xx / exception count).
- Latency p95 per endpoint.
- Business KPIs (orders/min, login success, …).
- Logs (tail with the release tag filter).

**Have the rollback command pasted in your terminal, not in your mind:**

```bash
# Pre-typed before Phase 4 starts:
git revert <RELEASE_SHA> && <redeploy command>
# or, blue-green:
<switch LB back to blue environment>
```

If error rate does not return to baseline within **10 minutes** → rollback. Never "let's wait and see".

## Post-Release Note

Create `.agency/memory/releases/YYYY-MM-DD-vX.Y.Z.md`:

```markdown
# Release vX.Y.Z — YYYY-MM-DD

- **Release manager:** <ROLE>
- **PO sign-off:** <ticket-link>
- **Commit:** <SHA>
- **Window:** HH:MM → HH:MM UTC
- **Migrations:** <none | list>
- **Feature flags changed:** <list>
- **Hypercare outcome:** clean | <1 incident, see cr-ID>
- **Metrics delta:** p95 <±ms>, error rate <±%>
- **Follow-ups:** <tickets>
```

Link it from `memory/context.md` if any known risk was resolved by this release.

## Anti-Patterns

- ❌ **Friday deploys** without weekend on-call.
- ❌ **"Quick hotfix while we're at it"** — mixing hotfix + feature release doubles the blast radius.
- ❌ **Code-based secrets** — if a secret is in the diff, rotate it and start over.
- ❌ **Skipping PO sign-off "because the epic was approved last sprint"** — sign-off is per release.
- ❌ **Rollback via manual DB edits** — always go through the migration chain.

## Related

- `.cursor/skills/hotfix-triage` — when hypercare detects a regression.
- `.cursor/skills/sonar-scan` — prerequisite for Phase 1.
- `.cursor/skills/pr-draft` — release-note PRs still follow the template.
