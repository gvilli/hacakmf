---
name: sonar-scan
description: Run the headless SonarQube Quality Gate scan against backend/ and frontend/, interpret findings, and drive an AI-assisted fix loop. Handles bootstrap via scripts/sonarqube-bootstrap.sh, triggers the scanner via scripts/sonar-scan.sh, and resolves security hotspots / code smells / bugs in order of priority until the Quality Gate flips to PASS. Use when the user mentions sonar, sonarqube, quality gate, static analysis, code smells, security hotspots, or wants to run an audit.
---

# SonarQube Scan (Headless)

Owner role: **`04_QA_ENGINEER`** (gate owner); `06_DEVOPS` (infra).
SSOT: [`.agency/workflows/sonarqube_qa.md`](../../../.agency/workflows/sonarqube_qa.md).

## When to Use

Trigger on:

- "run sonar", "check the quality gate", "why is sonar red?"
- "resolve the new code smells", "fix security hotspots"
- before opening a PR with `pr-draft` skill when §4.1 requires a PASS.

## Prerequisites

- `.env` contains `SONAR_ADMIN_PASSWORD` (SonarQube policy: ≥ 12 chars, upper + lower + digit + special).
- `sonar-project.properties` exists in repo root with key `blueprint-agency`.
- Backend coverage report at `backend/coverage.xml`, frontend at `frontend/coverage/lcov.info`.

## Quick Path (One Command)

```bash
./scripts/sonar-scan.sh --with-up
```

This starts QA containers (profile `qa`) if needed, runs bootstrap (idempotent), writes the analysis token to `.env.sonar.local`, and runs the scanner.

## Expanded Path (Containers Already Running)

```bash
docker compose --profile qa up -d sonarqube sonarqube-db
./scripts/sonarqube-bootstrap.sh   # idempotent
./scripts/sonar-scan.sh
```

## Step 1 — Read the Verdict

After the scanner finishes, parse the scanner log for the Quality Gate status:

- `PASS` → you're done. Paste the SHA + timestamp into PR §4.1.
- `ERROR` → continue with Step 2.

## Step 2 — Prioritize Findings

Work in this order (highest impact first):

| Severity | Category | Action |
|---|---|---|
| BLOCKER | Bug | Fix now; do not proceed to lower severities. |
| CRITICAL | Security Hotspot | Inspect; mark safe or file an ADR (type 4c if CVE-related). |
| CRITICAL | Bug / Vulnerability | Fix now. |
| MAJOR | Code Smell (Cognitive Complexity, Duplication) | Feed into `refactor-loop` skill. |
| MINOR | Code Smell | Batch into a scout-rule PR. |
| INFO | Code Smell | Only if touched by the current diff. |

**Never** work through lower severities while BLOCKER/CRITICAL remain open — Quality Gate stays red regardless.

## Step 3 — AI-Driven Fix Loop

For each finding batch, use this master prompt with the editor agent:

```text
SonarQube reported the following findings on the <branch> branch:

<paste: rule ID, file:line, message, severity>

Context:
- Repo root: <path>
- Tech stack rules: .agency/rules/tech_stack_rules.md
- Complexity budget: .agency/rules/complexity_budget.md
- Refactor contract: .agency/rules/refactoring_rules.md

Tasks:
1. For each finding, analyze the affected code and propose a fix that respects our rules.
2. Prioritize Security Hotspots (mark safe with justification OR patch).
3. If the fix would exceed ~60 LOC or break a public signature, STOP and ask for the refactor-loop skill instead.
4. For every fix, briefly state the rule ID you resolved and why the fix is correct (not just "SonarQube says so").
```

Commit each fix atomically with a message that references the rule ID:

```bash
git commit -m "fix(sonar): resolve python:S3776 in backend/services/pricing.py (cognitive complexity 23 → 11)"
```

## Step 4 — Re-Scan Until Green

```bash
./scripts/sonar-scan.sh
```

Repeat Step 2–3 until the Quality Gate reports `PASS`. Hard cap: **3 iterations**. If after 3 loops the gate is still red, escalate via inbox:

```yaml
- id: "sonar-block-<branch>-<date>"
  from: "QA_ENGINEER"
  to: "ARCHITECT"
  type: "QUALITY_GATE_ESCALATION"
  payload:
    branch: "<name>"
    iterations: 3
    remaining_findings: "<summary>"
    proposed_path: "refactor-loop | ADR §4a | split into multiple PRs"
  status: "PENDING"
```

## Step 5 — Suppression Discipline

When you genuinely must suppress a finding, attach a justifying comment **on the same line**:

```python
# NOSONAR(python:S3776): delegates to well-tested state machine; see ADR-0042
def handle_event(event): ...
```

```typescript
// NOSONAR(typescript:S3776): finite state table, cognitive complexity is structural
function reducer(state, action) { ... }
```

Bare `# noqa` or `// eslint-disable-next-line` without a rule ID and reason → auto-reject in PR §4.1.

## Step 6 — Release Resources

Stop **only** the QA services; leaving the full compose stack untouched:

```bash
docker compose stop sonarqube sonarqube-db
```

Never `docker compose down` during an active audit — it tears down the app Postgres too.

## Anti-Patterns

- ❌ **UI-driven audits** — the dashboard is informational; the scanner log and the API are the truth.
- ❌ **Bulk "mark as false positive"** — each suppression requires a line-local comment with rule ID + reason.
- ❌ **Fixing MINOR before CRITICAL** — the gate stays red; MINOR cleanup is wasted effort until CRITICAL is green.
- ❌ **Running scan without fresh coverage reports** — Quality Gate on new code requires coverage inputs.

## Related

- `.cursor/skills/complexity-budget-check` — consumes cognitive-complexity numbers from this scan.
- `.cursor/skills/refactor-loop` — natural next step for MAJOR code smells.
- `.cursor/skills/pr-draft` — §4.1 requires a green result.
- `.cursor/skills/adr-new` — §4c for CVE-related suppressions; §4a for budget exceptions.
