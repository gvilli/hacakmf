---
name: refactor-loop
description: Run a behavior-preserving refactor loop on a complexity hotspot. Guides through hotspot identification, pinning-tests-first, micro-steps (≤ 300 LOC diff), per-step metric delta, mutation score verification, and the strangler pattern for files that exceed the hard budget by more than 50%. Use when the user asks to refactor, extract method, reduce complexity, rename, apply strangler, clean up a hotspot, or address a code smell.
---

# Refactor Loop

Owner role: **`05_JANITOR`**.
SSOT: [`.agency/rules/refactoring_rules.md`](../../../.agency/rules/refactoring_rules.md) · [`.agency/rules/complexity_budget.md`](../../../.agency/rules/complexity_budget.md) · Law 5 + Law 9.

## When to Use

Trigger on any of these prompts:

- "refactor <file>", "extract this method", "reduce cognitive complexity"
- "this is a hotspot", "strangler pattern", "rename across the module"
- Scout-Rule moves during a feature PR count too, but keep them ≤ 10 % of the diff.

## Hard Rules (Non-Negotiable)

1. **No feature changes in the same PR.** `type: refactor` is mutually exclusive with `type: feat`.
2. **Public API is preserved** — else it is a behavior break and requires an ADR via `adr-new` (§4b).
3. **Pinning tests first.** Before the first line is refactored, tests around the target must reach ≥ 70 % line coverage of touched code.
4. **Diff ≤ ~300 LOC per PR.** Larger = mandatory strangler pattern + ADR.
5. **Metric delta is mandatory** in PR template §6. Without the table → auto-reject.

## Workflow Checklist

```
Refactor Loop Progress:
- [ ] Hotspot identified and linked to SonarQube report
- [ ] Baseline metrics captured (Before column)
- [ ] Pinning tests added (coverage ≥ 70% on touched lines)
- [ ] Refactor plan drafted (list of micro-steps)
- [ ] Each micro-step: small diff, tests green, commit
- [ ] Post metrics captured (After column)
- [ ] Metric delta ≥ target OR ADR filed (Law 9 exception)
- [ ] Mutation score ≥ 60% on changed modules
- [ ] PR opened with pr-draft skill, §6 filled
```

## Step 1 — Identify the Hotspot

```bash
# SonarQube report (must already be green-red-analyzed, see sonar-scan skill)
rg -l "sonar.*<file-or-rule-id>" .agency/memory/_meta/ 2>/dev/null
```

A valid hotspot has **at least one** of:

- Cognitive Complexity > 15 on a function.
- Cyclomatic Complexity > 10 on a function.
- File LOC > 400.
- Duplicated Lines % > 3 in the file.
- Fan-Out > 10 incoming dependencies.

If none is true, the "refactor" is cosmetic → reclassify as `type: chore`.

## Step 2 — Capture Baseline

Fill the **Before** column of the PR template §6 **now** (not later):

| Metric | Before |
|---|---|
| Cognitive complexity (max. function) | |
| Cyclomatic complexity (max. function) | |
| File LOC (max.) | |
| Duplicated lines % | |
| Coverage % | |
| Mutation score % (on changed modules) | |

Save the snapshot as `memory/_meta/refactor-<YYYY-MM-DD>-<slug>-before.json`.

## Step 3 — Pinning Tests First

Add **characterisation tests** (not unit tests of the intended future shape). Their job: freeze current behavior, including current bugs. They will be deleted only when the refactor is finished and proper unit tests exist.

```python
# Example (backend): backend/tests/pin_pricing.py
def test_pin_pricing_current_behavior_on_tier_3():
    assert calculate_price(tier=3, qty=10) == 274.50  # current buggy output; documented
```

Run and confirm **coverage ≥ 70 %** on the lines you will touch:

```bash
pytest --cov=<module> --cov-report=term-missing backend/tests/pin_<slug>.py
```

## Step 4 — Micro-Step Plan

Draft the plan as a checklist in the PR description. Each step is one commit and ≤ ~60 LOC. Examples of valid steps:

1. Extract guard clauses (invert early returns).
2. Extract one helper method per responsibility.
3. Replace nested conditionals with lookup table.
4. Inline dead variables.
5. Introduce parameter object to drop argument count < 5.
6. Split file if two unrelated concerns surface.

**Invalid steps:** "also fix the bug", "also rename the module", "also add the new feature" — file those as separate PRs.

## Step 5 — Execute, Step by Step

After every step:

```bash
ruff check <touched paths> && pytest -q   # backend
npm run lint && npm test -- --run          # frontend
```

If red, **revert to the last green commit** instead of patching. Never carry half-done steps forward.

## Step 6 — Capture After + Delta

Refill the **After** and **Δ** columns of PR §6 from the same SonarQube run:

| Metric | Before | After | Δ |
|---|---|---|---|
| Cognitive complexity (max. function) | 23 | 11 | −12 ✅ |
| Cyclomatic complexity (max. function) | 14 | 7 | −7 ✅ |
| File LOC (max.) | 512 | 380 | −132 ✅ |
| Duplicated lines % | 4.8 | 1.2 | −3.6 ✅ |
| Coverage % | 68 | 82 | +14 ✅ |
| Mutation score % | — | 64 | new ✅ |

**Acceptance rule:** at least one metric must improve, **none** may regress, and all After values must meet the budget in `complexity_budget.md`. Regression → block PR or file ADR §4a.

## Step 7 — Mutation Score Gate

```bash
# backend
mutmut run --paths-to-mutate=<refactored paths>
mutmut results

# frontend
npx stryker run --mutate "<refactored paths>"
```

Target: **≥ 60 %** on changed modules. If below, the pinning tests are weak — add more before merging.

## Step 8 — Strangler Pattern (when step 1 hotspot is >50 % over budget)

Do not refactor in place. Instead:

1. Introduce a new module `<name>_v2` alongside the old one.
2. Re-route callers one by one (one call site per PR).
3. Delete the old module only when call-site count reaches zero.
4. File an ADR (§4b) describing the migration window.

## Anti-Patterns

- ❌ **"Refactor while fixing a bug"** — separate PRs, separate types.
- ❌ **No Before snapshot** — After numbers without Before are unprovable.
- ❌ **Pinning tests written in the target shape** — they must characterize current behavior.
- ❌ **Big-bang rewrite** — if diff > 300 LOC, stop and use the strangler.
- ❌ **`git stash` across steps** — commit every green state; stash hides broken intermediate states.

## Related

- `.cursor/skills/complexity-budget-check` — run before Step 2 and after Step 6.
- `.cursor/skills/adr-new` — needed for strangler (§4b) and budget exceptions (§4a).
- `.cursor/skills/pr-draft` — fills §6 from the Before/After tables above.
