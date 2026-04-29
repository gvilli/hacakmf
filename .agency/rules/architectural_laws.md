# 🏛️ Architectural Laws (Universal)

These laws are non-negotiable. Violations lead to code rot and technical debt.

## 1. Separation of Concerns

- **API layer (router):** accepts the request, validates input, calls the service, returns the response. **No business logic.** (<10 lines).
- **Service layer:** contains all business logic. Has no knowledge of request/response objects. Works with domain models / Pydantic schemas.
- **Data layer (repository/ORM):** encapsulates database access.

## 2. Explicit > Implicit

- **No "magic":** avoid framework features that hide behavior.
- **Typing:** Python (type hints) and TypeScript are mandatory. `Any` is forbidden.
- **Naming:** `getUserById(id)` is better than `get(id)`.

## 3. Performance First

- **N+1:** database queries inside loops are forbidden. Use eager loading (`selectinload`) or batching.
- **Pagination:** list APIs must be paginated (limit/offset).
- **Indexes:** database columns that are filtered on need indexes.

## 4. Security by Design

- **Input validation:** never trust the frontend. Validate everything (Zod/Pydantic).
- **Output encoding:** sanitize HTML output (XSS prevention).
- **Least privilege:** the database user gets only what is required. API keys have scopes.

## 5. The Scout Rule

"Leave the code cleaner than you found it."
When you touch a file, refactor small things (variable names, types), but don't rewrite without a ticket.

## 6. Spec-First (Phase 1 Binds All Subsequent Phases)

- **No code without `phase1-spec-frozen`.** As long as the 7 mandatory artifacts from `rules/spec_phase_dod.md` are not signed off, neither v0 UI nor backend scaffold comes into existence.
- **The glossary is language law.** Every identifier in code, UI, tests, and commits must trace back to a term in the glossary. New terms land in the glossary first, then in the code.
- **Gherkin is the acceptance contract.** What is not observably described in `specs/acceptance/core.feature` is not an acceptance criterion — and must not produce a green status for any ticket.

## 7. Plan-Mode TDD (No Code Without Plan + Tests)

- **Plan before implementation.** Every backend or frontend task starts in the agent's plan mode (Cursor Plan, Claude Code Plan, Aider `--architect`). The plan is persisted as Markdown under `backend/docs/plan_*.md` or `frontend/docs/plan_*.md`.
- **The plan contains tests.** The plan lists, per endpoint/component, the table *endpoint/component → service method → domain rules → unit test cases → integration test cases → fixtures*. A plan without test columns is rejected by `TEST_DEV`.
- **Negative paths are mandatory.** The plan names at least one realistic negative path for each happy path (validation error, 404, forbidden state transition, auth error). Missing negative paths: back to plan mode.
- **Plan approval first, then code.** The `ARCHITECT` (or a delegated peer) approves the plan with a "GO" comment. The agent does not generate implementation code before that.

## 8. Observability Required

- **Structured logs.** Backend logs go through `structlog` (JSON format outside dev), frontend errors land in `console.error` with a context object. No `print`, no `console.log` in main code.
- **Errors carry codes.** Every error case from `core.feature` has a stable string code (e.g. `capacity_exceeded`). This code appears identically in the API response, frontend toast, and test assertion — not in three variants.

## 9. Complexity Budget

- **The budget is mandatory.** Every new or changed function, file, and module respects the hard upper bounds from `rules/complexity_budget.md` (cognitive/cyclomatic complexity, LOC, fan-out, nesting, parameters). Measurement is performed by SonarQube and the language-specific linters — the number in the tool is what counts, not self-assessment.
- **Budget exceedance = reject.** If a commit exceeds a budget, `04_QA_ENGINEER` blocks the merge. An exception requires an ADR in `memory/decisions.md` (type "Complexity Budget exception" with actual value, reduction plan, and expiry date). Without an ADR: no merge.
- **Scout Rule tightened (vs. Law 5).** Whoever touches a file that is already over budget **reduces** complexity by at least one notch (extract a function, remove a branch, reduce a fan-out). Whoever raises it is making a measurable defect worse — that is not a "small refactor", it is a regression.
- **Refactor PRs are the counterforce.** Hotspot reduction follows `rules/refactoring_rules.md` and the loop in `workflows/refactoring_loop.md` (hotspot identification via SonarQube issues × git churn → pinning tests → micro-refactor → metric delta → review gate).
