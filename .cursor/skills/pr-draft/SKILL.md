---
name: pr-draft
description: Fill the Blueprint Agency pull request template correctly. Assigns the PR type, maps affected architectural laws, completes the Definition-of-Done checklist, and enforces the mandatory metric tables for refactor (§6) and perf (§7) PRs. Use when the user wants to open a PR, draft a pull request, prepare a merge request, or when the user mentions PR template, DoD checklist, or pr body.
---

# PR Draft

Owner: **contributor** (any role opening a PR).
SSOT: [`.github/pull_request_template.md`](../../../.github/pull_request_template.md) · [`.agency/rules/definition_of_done.md`](../../../.agency/rules/definition_of_done.md) · [`AGENTS.md`](../../../AGENTS.md).

## When to Use

Trigger on any of these prompts:

- "open a PR", "draft the pull request", "fill the PR body"
- "ready to merge, write the description"
- "what goes in §6 for a refactor PR?"

## PR-Type Decision Tree

Tick exactly one in §2 of the template:

```
Does the diff change observable behavior?
├── Yes, new user-visible capability ................. feat
├── Yes, fixes wrong behavior ........................ fix  (or hotfix if prod-down)
└── No, behavior preserved
    ├── Improves latency / throughput ................ perf   → §7 mandatory
    ├── Improves internal structure only ............. refactor → §6 mandatory
    ├── Only deps/build/tooling ...................... chore
    ├── Only tests .................................. test
    └── Only docs ................................... docs
```

## §3 Laws Mapping — Quick Heuristic

Tick a law when the diff **could plausibly** violate it, not only when it does:

| You touched … | Tick |
|---|---|
| A router/controller file | 1 |
| A type annotation, naming, or public signature | 2 |
| A SQL query, loop over DB results, or pagination code | 3 |
| Auth, tokens, input parsing, or external calls | 4 |
| Any file (scout moves live here) | 5 |
| `specs/**`, `research/**`, `v0/**` | 6 |
| Added new business logic | 7 (plan-file link mandatory) |
| Logging, error codes, metrics | 8 |
| A function/file crossed into new metric territory | 9 |

## Full-Body Template (Fill from Top to Bottom)

```markdown
## 1. Context & Motivation
<1–2 sentences: what and why>

- Related spec / ticket: <link>
- Related ADR(s): <ADR-XXXX or "new ADR in this PR">

## 2. PR Type
- [x] <one of feat/fix/refactor/perf/docs/chore/test/hotfix>

## 3. Laws Affected
- [ ] Law N — …  (only the ones that actually apply)

Plan file (Law 7): <path or N/A>

## 4. Definition of Done
### 4.1 Code Quality & Architecture
- [ ] Tools green (Ruff / ESLint / SonarQube Quality Gate = PASS)
- [ ] Architectural laws respected
- [ ] Scout rule applied
- [ ] No any/Any, no print/console.log
- [ ] NOSONAR/noqa each justified inline

### 4.2 Testing & Verification
- [ ] Plan file with test table & negative paths exists
- [ ] Coverage ≥ 70% on new code
- [ ] Contract tests from specs/acceptance/core.feature green
- [ ] Negative paths ≥ 1 per happy path
- [ ] CI pipeline green
- [ ] Staging verified, no console errors

### 4.3 Documentation
- [ ] Glossary fidelity (new terms in specs/glossary.md first)
- [ ] API specs updated (openapi.yaml Spectral green) if endpoints affected
- [ ] ADR filed if arch/budget/stack relevant
- [ ] context.md updated if WIP/phase/risk changed

### 4.4 Business & Management
- [ ] Acceptance criteria met
- [ ] PO sign-off (for features)
- [ ] No visible regressions

## 5. Security
- [ ] Auth/Authz checked
- [ ] Input validation at the boundary
- [ ] SCA clean (no new HIGH/CRITICAL CVEs)
- [ ] Secret scan green
- [ ] Threat model updated (if applicable) → path: <link>

## 6. Refactor Metrics  (only if type: refactor)
| Metric | Before | After | Δ |
|---|---|---|---|
| Cognitive complexity (max function) | | | |
| Cyclomatic complexity (max function) | | | |
| File LOC (max) | | | |
| Duplicated lines % | | | |
| Coverage % | | | |
| Mutation score % | | | |

- [ ] Behavior-preserving
- [ ] Pinning tests present (coverage ≥ 70%)
- [ ] No feature changes in this PR
- [ ] Micro-steps (diff ≤ ~300 LOC)

## 7. Performance  (only if type: perf OR API/query change)
| Endpoint | Baseline p95 | New p95 | Δ | Budget |
|---|---|---|---|---|
| <path> | <ms> | <ms> | <±%> | < 300 ms |

- [ ] Perf budget respected (≤ 5% regression)
- [ ] Load test executed (k6/Locust), artifact linked
- [ ] Explain-plan attached if complex queries

## 8. Manual Review Notes
<critical spots, desk-check targets, risk level LOW/MEDIUM/HIGH>

## 9. Review Request (Inbox Mirror)
\`\`\`yaml
id: "pr-XXX"
from: "<ROLE>"
type: "REVIEW_REQUEST"
payload:
  url: "<PR-URL>"
  focus: "<focus>"
  risk_level: "LOW | MEDIUM | HIGH"
status: "PENDING"
\`\`\`
```

## Hard Gates — PR Will Be Auto-Rejected If …

- `type: refactor` and §6 table empty or has a regression without ADR §4a.
- `type: perf` and §7 table empty or shows >5 % regression.
- `type: hotfix` and §9 lists no post-mortem follow-up.
- §5 SCA box unchecked on a PR that touches `package.json`, `requirements*.txt`, or `pyproject.toml`.
- §4.3 ADR box unchecked on a PR that touches `.agency/rules/**` or introduces a new bounded context.

## Anti-Patterns

- ❌ **"Minor refactor included in a feature PR"** — split, or remove it.
- ❌ **Unticked §3 laws** — ticking is mandatory, even if only Law 5.
- ❌ **Freeform review request** — §9 must be a YAML block with a unique `id`.
- ❌ **Coverage claim without SonarQube link** — every number needs a report URL.

## Related

- `.cursor/skills/refactor-loop` — prepares §6 data before this skill is invoked.
- `.cursor/skills/complexity-budget-check` — runs the §4.1 tool gates locally.
- `.cursor/skills/adr-new` — invoked when §3 or §6 surfaces a decision.
