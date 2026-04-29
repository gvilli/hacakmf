# Pull Request

> Read [`AGENTS.md`](../AGENTS.md) and [`.agency/rules/definition_of_done.md`](../.agency/rules/definition_of_done.md) before opening this PR.
> **Tools as Truth:** this PR only enters review when Ruff, ESLint, and SonarQube are green.

## 1. Context & Motivation

<!-- What is being changed and why? Which ticket/spec/ADR? Link it. -->

- **Related spec / ticket:** <!-- e.g. specs/prd.md §X, TICKET-123 -->
- **Related ADR(s):** <!-- e.g. ADR-0042, or "new ADR included in this PR" -->

## 2. PR Type (check exactly one)

- [ ] `feat` — new feature
- [ ] `fix` — bugfix
- [ ] `refactor` — behavior-preserving change, no feature mix (see §6)
- [ ] `perf` — performance optimization (fill §7)
- [ ] `docs` — documentation only
- [ ] `chore` — build/deps/tooling
- [ ] `test` — tests only
- [ ] `hotfix` — emergency hotfix (workflows/emergency_hotfix.md; post-mortem planned)

## 3. Laws Affected (from `architectural_laws.md`)

- [ ] Law 1 — Separation of Concerns (router thin, services hold logic)
- [ ] Law 2 — Explicit > Implicit (typing, naming)
- [ ] Law 3 — Performance First (no N+1, pagination, indexes)
- [ ] Law 4 — Security by Design (input validation, least privilege)
- [ ] Law 5 — Scout Rule (small cleanup moves nearby)
- [ ] Law 6 — Spec-First (phase transition affected? → sign-off chain)
- [ ] Law 7 — Plan-Mode TDD (link plan file below)
- [ ] Law 8 — Observability (`structlog`, stable error codes)
- [ ] Law 9 — Complexity Budget (fill §6 if limits are affected)

**Plan file (Law 7):** <!-- backend/docs/plan_*.md or frontend/docs/plan_*.md -->

## 4. Definition of Done — Checklist

### 4.1 Code Quality & Architecture

- [ ] **Tools green:** Ruff / ESLint / SonarQube Quality Gate = `PASS`
- [ ] **Architectural laws** respected (see §3)
- [ ] **Scout rule** applied (no new hotspots introduced)
- [ ] **No `any` / `Any`**, no `print` / `console.log` in main code
- [ ] **NOSONAR / noqa** — if used, every suppression includes a justifying comment

### 4.2 Testing & Verification

- [ ] Plan file with test table & negative paths exists and is approved
- [ ] **Coverage gate ≥ 70%** on new code (SonarQube / pytest-cov)
- [ ] **Contract tests** from `specs/acceptance/core.feature` green
- [ ] **Negative paths** at least one test per happy path
- [ ] CI pipeline green
- [ ] Locally / on staging manually verified, no console errors

### 4.3 Documentation

- [ ] **Glossary fidelity:** new domain terms first in `specs/glossary.md`
- [ ] **API specs** updated (`specs/openapi.yaml` Spectral green) if endpoints affected
- [ ] **ADR** in `.agency/memory/decisions.md` if architecture/budget/stack relevant
- [ ] **`.agency/memory/context.md`** updated if WIP / phase / risks change

### 4.4 Business & Management

- [ ] Ticket acceptance criteria demonstrably fulfilled
- [ ] PO sign-off obtained (for features)
- [ ] No visible regressions

## 5. Security

- [ ] **Auth/Authz** checked (tenant isolation, IDOR, rate limit)
- [ ] **Input validation** (Zod/Pydantic) everywhere at the boundary
- [ ] **SCA** — no **new** HIGH/CRITICAL CVEs (`pip-audit` / `npm audit`)
- [ ] **Secret scan** green (Gitleaks / `ruff` S105)
- [ ] **Threat model** updated if PII / auth / bounded context affected — path:

<!-- specs/threat_models/<feature>.md -->

## 6. Refactor Metrics (**Mandatory for `type:refactor`**)

> Without this table, a refactor PR is automatically rejected.

| Metric | Before | After | Δ |
|---|---|---|---|
| Cognitive complexity (max. function) | | | |
| Cyclomatic complexity (max. function) | | | |
| File LOC (max.) | | | |
| Duplicated lines % | | | |
| Coverage % | | | |
| Mutation score % (on changed modules) | | | |

- [ ] **Behavior-preserving** — public API unchanged (or ADR + SemVer bump, see §3)
- [ ] **Pinning tests** present (coverage ≥ 70% on touched code)
- [ ] **No feature changes** included in this PR
- [ ] **Micro-steps** — diff ≤ ~300 LOC (otherwise strangler pattern + ADR)

## 7. Performance (**Mandatory for `type:perf` or API/query changes**)

| Endpoint / Path | Baseline p95 | New p95 | Δ | Budget |
|---|---|---|---|---|
| | | | | `< 300 ms` |

- [ ] **Perf budget** from `scalability_rules.md` respected (≤ 5 % regression)
- [ ] **Load test** executed (k6 / Locust), artifact linked
- [ ] **Explain plan** attached if >3 joins or complex aggregations

## 8. Manual Review Notes

<!--
- Particularly critical spots?
- Where should the reviewer do a desk-check?
- Risk level: LOW / MEDIUM / HIGH
-->

## 9. Review Request (Inbox Mirror)

<!-- If a review was mirrored via .agency/agent_inbox/, reference it here -->

```yaml
id: "pr-XXX"
from: "<ROLE>"
type: "REVIEW_REQUEST"
payload:
  url: "<PR-URL>"
  focus: "<focus>"
  risk_level: "LOW | MEDIUM | HIGH"
status: "PENDING"
```

---

> **Gatekeeper:** `04_QA_ENGINEER` blocks on missing mandatory fields (§6 for refactor, §7 for perf, §5 for sensitive routes). No niceness approvals.
