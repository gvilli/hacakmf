# Refactoring Rules

> The binding contract for every PR with `type:refactor`. Anchored in `architectural_laws.md` §5 + §9. Numbers live in `rules/complexity_budget.md`, process in `workflows/refactoring_loop.md` (TBD).
> Owner: `05_JANITOR`. Veto: `04_QA_ENGINEER`.

## 1. Absolute Rules (No Exceptions Without an ADR)

### 1.1 Scope Isolation

- PR type is exactly `type:refactor` (PR template §2). Feature mix in the same PR = auto-reject.
- Bugfixes at the touched site are **not a refactor** — they get their own `type:fix` PR.
- Documentation describing the refactor may ride along.

### 1.2 Behavior Preservation

- Public interface (HTTP endpoint, function signature of exported symbols, DB schema, env variables) remains unchanged.
- **Exception** only with an ADR in `memory/decisions.md` of type "Behavior break during refactor" + SemVer `major` bump + migration path + announcement window ≥ 1 sprint.
- When in doubt: behavior break → back into plan mode, ADR, then two PRs (first additive, then tear down).

### 1.3 Safety Net Before Refactor (Pinning Tests)

- Coverage on the touched code **before** the refactor ≥ **70 %**. If it is lower: **first** write pinning / characterization tests (pair with `03_TEST_DEV`), **then** refactor.
- Pinning tests document the **existing** behavior (including quirks) — not the desired one. Corrections happen in separate `type:fix` PRs.
- The red-green cycle remains mandatory: tests must be green **before every** refactor commit.

### 1.4 Micro-Steps

- Diff per PR **≤ ~300 LOC net** (removed + added logic lines; pure renames count softly).
- One commit = one refactor move from the Fowler catalogue (Extract Method, Inline Variable, Replace Conditional with Polymorphism, Decompose Conditional, Move Function, …).
- The commit message carries the move name: `refactor(pricing): extract method calculateMargin`.
- Tests green after **every** commit — no "intermediate red" commits.

### 1.5 Metric Delta Required

- Before and after the refactor, a SonarQube scan is taken; the delta table lands in PR template §6.
- Minimum requirement **for every** refactor PR: cognitive complexity, cyclomatic complexity, max. file LOC, duplicated lines %, coverage %.
- `type:refactor` **without** a metric delta table: auto-reject by `04_QA_ENGINEER`.

### 1.6 Mutation Score on Refactored Modules

- Mutation score ≥ **60 %** (see `complexity_budget.md` §1) on the changed modules. Measured with `mutmut` (Python) / `stryker` (JS/TS).
- Exception only for pure layout refactor (rename / move without logic touch) — must be justified in the PR body.

### 1.7 Performance Budget

- The refactor must **not** increase API latency p95 by more than 5 % against baseline (baseline from `scalability_rules.md`, TBD).
- On database touch points: explain plan **before** and **after** in the PR body (or linked as an artifact).

## 2. Process Rules

### 2.1 Hotspot Identification (Who Is Allowed to Refactor?)

A refactor is **legitimate** if at least one of the following applies:

1. The file appears on `05_JANITOR`'s hotspot map (SonarQube issues × git churn).
2. The Scout Rule path (Law 5 / §9) — the PR author has touched the file anyway and lowers complexity by one notch.
3. An accumulated ticket/ADR explicitly calls for the rebuild (Strangler Pattern, see §4).

Refactors **without** these three sources are ad-hoc work and are rejected — even if they "look nice".

### 2.2 Plan Mode

- For every refactor > 1 commit **or** > 1 file: plan per Law 7 in `backend/docs/plan_refactor_*.md` or `frontend/docs/plan_refactor_*.md`.
- The plan contains: baseline metrics, planned Fowler moves (per commit), pinning test list, expected metric deltas, abort criteria.
- ARCHITECT "GO" before execution.

### 2.3 Review Roles

- Reviewers: `04_QA_ENGINEER` (mandatory) + the area owner (BACKEND/FRONTEND).
- Escalation to `00_ARCHITECT` for behavior-break risk or budget exception.

## 3. Forbidden Moves

- **Big-bang rewrite.** Completely replacing a file in one PR (even with green tests). → Strangler Pattern (§4).
- **Refactor without tests.** If coverage < 70 %, the refactor is not the first step — the tests are (§1.3).
- **"Drive-by formatter".** Autoformat + logic change in one commit makes reviews unreadable. → Two commits, autoformat first, in its own `chore` commit.
- **Dead-code removal inside a feature PR.** → `chore` PR.
- **NOSONAR / `# noqa` instead of a fix.** Suppression instead of remediation is not a refactor, it is a regression. Justified suppression is **only** admissible for documented false positives (see DoD §3, NOSONAR justification requirement).

## 4. Strangler Pattern (for Large Rebuilds)

When a module is so deeply over budget that micro-steps are not enough:

1. **Create an ADR** — type "Strangler refactor" with target architecture, cuts, and order.
2. **Introduce a facade** — a new module next to the old one; new callers go against the facade.
3. **Migrate step by step** — redirect one caller per PR; the old module stays functional.
4. **Remove the old module** — only after **all** callers have migrated. Removal is its own `chore` PR.
5. **Metric deltas** are measured **per step**; the ADR summarizes the total delta table at the end.

## 5. Metrics for the Weekly Recap

Each week `05_JANITOR` delivers three numbers to the Weekly Recap:

- **Hotspots reduced** (number of files that moved from red to green)
- **Hotspots newly introduced** (files that newly fell over budget)
- **Avg. metric delta** per refactor PR this week (cognitive complexity net)

After three consecutive red weeks on the same file: mandatory ADR + check the Strangler option.

## 6. Scope Boundary

- **Law 5 (Scout Rule)** ≠ a full refactor. Scout moves are small clean-up steps *inside* a feature PR and have **no** metric delta requirement — as long as they do not violate the budget.
- **`complexity_budget.md`** provides the **thresholds**; this document provides the **procedure** when they are violated.
- **`workflows/refactoring_loop.md`** (TBD) is the operational SOP (hotspot map → pinning → plan → micro-refactor → metric delta → review → merge).
