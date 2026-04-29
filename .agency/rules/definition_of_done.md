# Definition of Done (DoD)

This **Definition of Done** is the binding contract between management and the development team. A task, feature, or bugfix is considered "done" only when **all** of the following criteria are met and confirmed by the quality auditor.

## 1. Code Quality & Architecture

- [ ] **Tools as truth:** external QA tools (`Ruff`, `ESLint`, `SonarQube`) are the incorruptible truth. When they emit red errors or warnings, the claim "it works" is false. The build must be 100 % green.
- [ ] **Code review:** the code has been reviewed and "APPROVED" by at least one peer (another developer or `QA_ENGINEER`) — **after** the tools are green.
- [ ] **Architectural Laws:** the principles from `rules/architectural_laws.md` (e.g. Service Layer Pattern, no "magic") have been strictly observed.
- [ ] **Technical debt:** the Scout Rule has been applied. Nearby old code was cleaned up without inappropriately blowing the ticket scope.

## 2. Testing & Verification

- [ ] **Plan-Mode TDD documented:** the task has an approved plan (`backend/docs/plan_*.md` or `frontend/docs/plan_*.md`) containing the table *endpoint/component → service method → domain rules → unit test cases → integration test cases → fixtures*. Plans without test columns are not valid plans.
- [ ] **Negative paths covered:** for every happy path there is at least one test for a realistic negative path (validation error, 404, forbidden state transition, auth error).
- [ ] **Unit/Integration tests:** new features have matching tests. Refactoring has not broken existing tests, or they have been updated accordingly.
- [ ] **Coverage gate ≥ 70 %:** line coverage on new code is at least 70 % (SonarQube or `pytest-cov` measurement). Below 70 % the task is not done.
- [ ] **Contract tests green:** all contract tests generated from `specs/acceptance/core.feature` run green.
- [ ] **Green CI:** the Continuous Integration pipeline (GitHub Actions / GitLab CI) has passed green.
- [ ] **Local verification:** the feature has been manually tested successfully locally or on a staging environment. No errors in the browser console or the backend logs.

## 3. Documentation

- [ ] **Code documentation:** complex business logic is explained via comments or docstrings. "Why?" rather than "what?".
- [ ] **API specs:** when endpoints have been added/changed, the API documentation (Swagger/OpenAPI) is up to date. `specs/openapi.yaml` remains Spectral-green.
- [ ] **Glossary compliance:** new identifiers in code, UI, tests, or commits are anchored in the glossary. If a new term is needed, it was added to `specs/glossary.md` *first*.
- [ ] **Project context:** for larger architecture or system decisions, an ADR (Architecture Decision Record) has been created in `memory/decisions.md`.
- [ ] **NOSONAR justification required:** every `# NOSONAR` / `// NOSONAR` comment carries a justification readable in code (false positive or deliberate trade-off). Unjustified NOSONAR entries are treated as an open defect — agents tend to suppress warnings rather than fix them, and this rule catches that.

## 4. Business & Management Alignment

- [ ] **Acceptance criteria:** all acceptance criteria defined by the Product Owner in the ticket are demonstrably met.
- [ ] **PO sign-off:** the Product Owner has accepted the feature on the staging environment (or confirmed asynchronously via video/Loom).
- [ ] **No regressions:** the new feature has no obvious negative effects on the existing system (performance, styling regressions).

> [!CAUTION]
> "Almost done, just need to write the tests" means: the task is **NOT DONE**. There is no 99 % done.

## 5. Phase DoD

- [ ] **Phase 1:** before the transition into Phase 2, `rules/spec_phase_dod.md` applies additionally (7 mandatory artifacts + `phase1-spec-frozen` tag). The criteria described above apply **in addition**, not instead.
