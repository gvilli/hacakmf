---
name: complexity-budget-check
description: Run a local Law-9 complexity-budget check against the changed files before opening a PR. Executes Ruff, ESLint, SonarQube analysis (optional), and mutation tooling; compares against the hard gates in rules/complexity_budget.md; and emits a pass/fail verdict plus a ready-to-paste §6 table for the PR. Use when the user asks to check the complexity budget, verify Law 9 compliance, run the local gate, or validate metrics before pushing.
---

# Complexity-Budget Check

Owner role: **`04_QA_ENGINEER`** (enforcement); contributor (self-check).
SSOT: [`.agency/rules/complexity_budget.md`](../../../.agency/rules/complexity_budget.md) · Law 9 in [`.agency/rules/architectural_laws.md`](../../../.agency/rules/architectural_laws.md).

## When to Use

- Before every push on a `refactor/**` or `feat/**` branch.
- On demand: "is this function within budget?"
- As a preflight from `pr-draft` (§4.1 + §6).

## Hard Gates (Pass/Fail Matrix)

Copy this table and fill it. One red → PR rejected unless ADR §4a is filed.

| Metric | Limit | Measured | Verdict |
|---|---|---|---|
| Cognitive Complexity (per function) | ≤ 15 | | ✅/❌ |
| Cyclomatic Complexity (per function) | ≤ 10 | | ✅/❌ |
| Function LOC | ≤ 50 | | ✅/❌ |
| File LOC | ≤ 400 | | ✅/❌ |
| Nesting depth | ≤ 4 | | ✅/❌ |
| Parameter count (per function) | ≤ 5 | | ✅/❌ |
| Fan-Out (incoming deps per module) | ≤ 10 | | ✅/❌ |
| Duplicated lines % (file) | ≤ 3 % | | ✅/❌ |
| Coverage on changed lines | ≥ 70 % | | ✅/❌ |
| Mutation score on changed modules | ≥ 60 % | | ✅/❌ |

> Numbers are the hard gate. Soft ranges and per-project relaxations live in `complexity_budget.md` §3–§6.

## Step 1 — Identify Changed Files

```bash
CHANGED_PY=$(git diff --name-only --diff-filter=ACMR origin/main...HEAD -- 'backend/**/*.py')
CHANGED_TS=$(git diff --name-only --diff-filter=ACMR origin/main...HEAD -- 'frontend/**/*.ts' 'frontend/**/*.tsx')
echo "Python: $CHANGED_PY"
echo "TS:     $CHANGED_TS"
```

## Step 2 — Run the Linters

```bash
# Backend
ruff check $CHANGED_PY --select=C901,PLR0912,PLR0913,PLR0915
# Explanation of selected rules:
#   C901  McCabe cyclomatic complexity
#   PLR0912 too-many-branches
#   PLR0913 too-many-arguments
#   PLR0915 too-many-statements

# Frontend
npx eslint $CHANGED_TS --rule 'complexity: ["error", 10]' --rule 'max-lines-per-function: ["error", 50]'
```

Any rule output → map to the row in the hard-gate table.

## Step 3 — Run SonarQube (Cognitive Complexity)

SonarQube is the only source of truth for **cognitive** complexity (Ruff/ESLint report cyclomatic only):

```bash
./scripts/sonar-scan.sh           # headless, see sonar-scan skill
```

Then read the report:

- Backend: issues with rule `python:S3776` → cognitive complexity per function.
- Frontend: issues with rule `typescript:S3776` → cognitive complexity per function.

## Step 4 — Measure File / Function Size

```bash
# File LOC (non-blank, non-comment) — backend
for f in $CHANGED_PY; do
  loc=$(cloc --quiet --csv "$f" 2>/dev/null | tail -1 | awk -F, '{print $NF}')
  echo "$f: $loc LOC"
done

# Duplicated lines % — SonarQube only. Read from the sonar-scan report.
```

## Step 5 — Mutation Score (on Changed Modules Only)

```bash
# Backend
mutmut run --paths-to-mutate="$CHANGED_PY"
mutmut results | grep -E "killed|survived|total"

# Frontend
npx stryker run --mutate "$CHANGED_TS"
```

Target: **≥ 60 %** killed mutants on changed modules.

## Step 6 — Verdict & Output

Build the final verdict block:

```markdown
## Complexity-Budget Verdict — <branch> @ <SHA>

| Metric | Limit | Measured | Verdict |
|---|---|---|---|
| ... | ... | ... | ✅/❌ |

**Overall:** PASS | FAIL (<N> gates red)

**Required action if FAIL:**
1. Refactor the offending function(s) via `refactor-loop` skill, OR
2. File an ADR §4a via `adr-new` skill with:
   - Budget type: <metric>
   - Actual vs. budget: <N> > <limit>
   - Pay-down plan: sprint <N>
   - Expiry date: YYYY-MM-DD (≤ 3 sprints)
```

Paste this block into PR §6 if the PR is `type: refactor`, otherwise attach it in §8.

## Calibration Stages (from `complexity_budget.md` §6)

When legacy code is over budget, follow the stage that matches the overage:

| Overage | Stage | Action |
|---|---|---|
| ≤ 10 % | Stage A | Scout-rule pay-down in the same PR (Law 5). |
| 10 – 50 % | Stage B | Own ticket `type: refactor`, within current sprint. |
| > 50 % | Stage C | Strangler pattern + ADR §4a + §4b; min. 2 sprints. |

## Anti-Patterns

- ❌ **Running only Ruff/ESLint** — they miss cognitive complexity.
- ❌ **Ignoring "modified only" scope** — budget is enforced on the diff, not on the whole repo (avoid legacy-flood false alarms).
- ❌ **Disabling a gate locally** — do it via ADR §4a, not via `# noqa` without comment.
- ❌ **Mutation testing on untouched modules** — waste of CI minutes; scope to the diff.

## Related

- `.cursor/skills/refactor-loop` — natural next step when a gate is red.
- `.cursor/skills/adr-new` — to record Law-9 exceptions (§4a).
- `.cursor/skills/sonar-scan` — to get the authoritative cognitive-complexity numbers.
- `.cursor/skills/pr-draft` — consumes the §6 verdict produced here.
