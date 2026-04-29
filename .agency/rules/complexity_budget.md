# Complexity Budget

> Anchored in `architectural_laws.md` §9. Measured values come **exclusively** from SonarQube, Ruff, and ESLint — not from self-assessments. A violation without an ADR = auto-reject by `04_QA_ENGINEER`.

## 1. Hard Gates (Mandatory for New and Changed Code)

| Metric | Budget | Measurement Tool | Reject Threshold |
|---|---|---|---|
| **Cognitive complexity** per function | ≤ **15** | SonarQube rule `python:S3776` / `typescript:S3776` | > 15 |
| **Cyclomatic complexity** per function | ≤ **10** | Ruff `C901` / ESLint `complexity` | > 10 |
| **Function length (LOC)** | ≤ **50** | SonarQube `S138` / ESLint `max-lines-per-function` | > 50 |
| **File LOC (excluding comments/imports)** | ≤ **400** | SonarQube `S104` / ESLint `max-lines` | > 400 |
| **Parameters per function** | ≤ **5** | Ruff `PLR0913` / ESLint `max-params` | > 5 |
| **Nesting depth** (`if` / `for` / `try`) | ≤ **3** | Ruff `PLR1702` / ESLint `max-depth` | > 3 |
| **Fan-out** (imports per file) | ≤ **20** | SonarQube `python:S1200` / ESLint `import/max-dependencies` | > 20 |
| **Duplicated lines (changed files)** | ≤ **3 %** | SonarQube duplication | > 3 % |
| **Coverage on new code** | ≥ **70 %** | `pytest-cov` / Vitest / SonarQube | < 70 % |
| **Mutation score on refactored code** | ≥ **60 %** | `mutmut` (Python) / `stryker` (JS/TS) | < 60 %, only on `type:refactor` |

These gates are **orthogonal** — every single violation blocks, not only the combination.

## 2. Soft Gates (Warnings, Trend Metrics)

These numbers are **not** merge blockers, but they flow into the Weekly Recap and into the `05_JANITOR`'s hotspot map.

| Metric | Soft Limit | Source |
|---|---|---|
| Coupling (efferent) per module | ≤ 25 | SonarQube |
| Cyclic dependencies | = 0 | SonarQube / `madge` (JS) |
| Class/module LOC (Python `.py`, React components `.tsx`) | ≤ 300 | SonarQube |
| Tests per module (guideline) | ≥ 5 | Counting |
| Comment density (productive code) | 5–20 % | SonarQube (too little = obscure, too much = compensating for unclarity) |

## 3. Exception Process (ADR Required)

A budget exception is **never granted verbally**. It requires an ADR in `memory/decisions.md` of type **"Complexity Budget exception"** with mandatory fields:

1. **Budget type** (e.g. `Cognitive complexity`)
2. **Actual vs. budget** (e.g. `23 > 15`)
3. **Rationale** — why reduction is not possible now (time pressure alone is not a rationale)
4. **Reduction plan** — concrete ticket/sprint slot with owner
5. **Expiry date** — max. 2 sprints; automatic re-review afterwards

The PR template §3/§6 and the QA checklist verify the existence of the ADR link.

## 4. Measurement Method

- **Per PR:** the SonarQube scan runs in CI (`scripts/sonar-scan.sh`). Deltas land in PR template §6 (refactor metrics). Missing table on `type:refactor` / `type:perf`: auto-reject.
- **Baseline:** one `sonar-baseline-report.json` is taken per repo (manually, checked in by `05_JANITOR` under `memory/_meta/sonar-baseline-<YYYY-MM-DD>.json`). Deltas are computed against this baseline.
- **Weekly:** the Weekly Recap (`workflows/weekly_recap.md`) aggregates drift values. Three consecutive "red" dailies on the same file automatically trigger a `REFACTOR_PROPOSAL` to `05_JANITOR`.

## 5. Relationship to Existing Rules

- **DoD §1** says "tools as truth" — this document provides the **numbers** behind that statement.
- **Law 5 (Scout Rule)** remains valid — Law 9 **tightens** it for over-budget files (mandatory step-down, not voluntary).
- **`refactoring_rules.md`** defines the **refactor contract**; this document defines the **thresholds** that trigger refactors.
- **SonarQube Quality Gate profile:** if values in this document and in the Quality Gate diverge, **this document wins**. `05_JANITOR` keeps the SonarQube profile in sync.

## 6. Calibration

The numbers above are **deliberately strict**. First measurement after introduction:

- If an existing file is ≤ 10 % over budget → fix in this sprint via the next PR that touches it (Scout Rule).
- If a file is > 10 % over budget → `REFACTOR_PROPOSAL` with hotspot score, planable in the next sprint.
- If a file is > 50 % over budget → ADR + Strangler Pattern (see `refactoring_rules.md` §4).

Changes to these budgets are **themselves** ADR-required (owner `00_ARCHITECT`, stakeholders `05_JANITOR` + `04_QA_ENGINEER`).
