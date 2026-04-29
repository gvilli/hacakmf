# Architecture Decision Records (ADRs)

> Long-term memory for **every** non-trivial decision regarding architecture, stack, budget, convention, or process. ADRs are **never overwritten**, only set to `superseded` and replaced by a successor.
> **Owner:** `00_ARCHITECT` · **Mandatory triggers:** DoD §3 (code documentation), Law 9 (complexity-budget exception), refactor rules (behavior break), security baseline (CVE acceptance), phase transitions.

## Index (newest first)

| ID | Date | Title | Status | Superseded by |
|---|---|---|---|---|
| ADR-0005 | 2026-04-29 | Phase 1 (Spec) frozen — Sales Configurator App | `accepted` | — |
| ADR-0004 | 2026-04-24 | Project skills layer (`.cursor/skills/*`) as third agent-guidance tier | `accepted` | — |
| ADR-0003 | 2026-04-24 | Rolling weekly as phase 2 of the daily + `14_CHIEF_OF_STAFF` + shadow mode | `accepted` | — |
| ADR-0002 | 2026-04-24 | Law 9 (complexity budget) + `.cursor/rules/*.mdc` enforcement | `accepted` | — |
| ADR-0001 | 2026-04-24 | Two-layer architecture for agent guidance (AGENTS.md + `.cursor/rules/`) | `accepted` | — |

---

## ADR Template (Copy Template)

```markdown
## ADR-XXXX — <Concise Title>

- **Date:** YYYY-MM-DD
- **Status:** `proposed` / `accepted` / `superseded` / `deprecated` / `rejected`
- **Owner:** `<ROLE>` (e.g. `00_ARCHITECT`)
- **Stakeholders:** `<list of involved roles>`
- **Trigger:** `<What caused the decision? e.g. "Complexity-budget violation in pricing.py", "Feature X needs a new bounded context", "CVE-2026-XXXX in lib Y">`

### Context

What happened? Which problem are we solving? Which constraints apply?
(Prose, max. 10 lines. No solutions here.)

### Decision

What is being decided, concretely? (One to three sentences, active voice. "We use …", "We refrain from …".)

### Consequences

**Positive:**
- …

**Negative / Trade-offs:**
- …

**Open follow-up tasks:**
- [ ] Ticket/issue link — owner — deadline

### Alternatives

Which options were rejected — and why exactly?
- **Option A:** … — rejected because …
- **Option B:** … — rejected because …

### References

- Laws affected: `architectural_laws.md §X`
- Related ADRs: ADR-YYYY
- Code reference: `path/to/file.py:L123`
- External source: <URL or paper>
```

---

## Special ADR Types (Quick Reference)

### Complexity-Budget Exception (Law 9)

Whenever a function/file is allowed to exceed the budget from `rules/complexity_budget.md`, an ADR is **mandatory**. Additional required fields:

- **Budget type:** `Cognitive Complexity` / `Cyclomatic` / `LOC` / `Fan-Out` / `Nesting` / `Params`
- **Actual vs. budget:** `23 > 15`
- **Pay-down plan:** sprint & owner for the reduction
- **Expiry date:** by when must the exception disappear?

### Behavior Break on Refactor (refactoring_rules.md)

- **Affected API:** endpoint/signature
- **SemVer bump:** `major` / `minor`
- **Migration path:** for consumers
- **Announcement window:** ≥ 1 sprint

### CVE Acceptance (security_baseline.md)

When a HIGH/CRITICAL CVE cannot be fixed temporarily:

- **CVE ID:** CVE-XXXX-YYYYY
- **CVSS:** X.Y
- **Mitigation strategy:** network isolation / WAF rule / …
- **Escalation deadline:** at most 14 days until fix or replacement

### Phase Transition (`phase1-spec-frozen` etc.)

- **Artifact check:** list of 7 mandatory artifacts green
- **Sign-off chain:** authors + QA + PO signed off (see `spec_phase_dod.md`)
- **Commit tag set:** yes/no + SHA

---

## ADR-0005 — Phase 1 (Spec) Frozen — Sales Configurator App

- **Date:** 2026-04-29
- **Status:** `accepted`
- **Owner:** `00_ARCHITECT`
- **Stakeholders:** `11_DOMAIN_RESEARCHER`, `12_BDD_ANALYST`, `13_DESIGN_TRANSLATOR`, `04_QA_ENGINEER`, `09_PRODUCT_OWNER`
- **Trigger:** all seven Phase-1 artifacts green, sign-off chain complete (specs/SIGNOFF.md)

### Context

The Sales Configurator App project completed its full Phase-1 spec work in a single discovery + specification session on 2026-04-29. The seven mandatory artifacts were produced sequentially: north star → sources → findings → glossary → PRD → OpenAPI → acceptance scenarios. All open questions from the discovery phase were answered by the Product Owner before the phase was closed.

Two minor deviations from the `spec_phase_dod.md` template were accepted:
1. `findings.md` section headings follow project-appropriate structure (F1: Current Workflow, F2: Product & Pricing, F3: Domain & Contexts) rather than the template headings (competitors / friction / vocabulary). Rationale: this is a first-party internal tool; the Excel baseline IS the "competitor", and the vocabulary is in the `[F1.6]` synonym table.
2. `findings.md` exceeds the 1-A4-page guideline. Rationale: rich internal source material (8 module .docx files + 3-sheet Excel configurator); distillation deferred to Phase-2 sprint planning.

### Decision

We mark the Phase-1 spec as frozen at commit `160a490` / tag `phase1-spec-frozen @ e3860af7`. From this commit forward:
- Phase 2 (UI) may start, using the `13_DESIGN_TRANSLATOR` v0-ready package.
- Any change to a frozen artifact requires a new ADR that supersedes ADR-0005.
- Two OpenAPI endpoints implied by `core.feature` (Scenarios 4 and 6) are not yet in `openapi.yaml` and must be added before the relevant acceptance tests go green: `POST /offers/{id}/approve-discount` and `POST /offers/{id}/reject-discount`.

### Consequences

**Positive:**
- Law 6 (Spec-First) is satisfied; Phase 2 has a legal start signal.
- All domain terms are pinned in `specs/glossary.md` — ubiquitous language is frozen.
- Spectral-green OpenAPI gives Phase-3 backend a contract to implement against.
- 8 BDD scenarios provide Phase-4 contract test stubs via `pytest-bdd --generate-missing`.

**Negative / Trade-offs:**
- Two missing OpenAPI endpoints (`approve-discount`, `reject-discount`) require a micro-spec update before Phase 4 contract tests for Scenarios 4 and 6 can run.
- `findings.md` length may slow onboarding; a compressed summary should be added at the top in Phase 2.

**Open follow-up tasks:**
- [ ] Add `POST /offers/{id}/approve-discount` and `POST /offers/{id}/reject-discount` to `specs/openapi.yaml` — owner `00_ARCHITECT` — before Phase 3 backend scaffold
- [ ] Add `internal` / `external` column to `research/sources.md` to meet the DoD formatting requirement exactly — owner `11_DOMAIN_RESEARCHER` — Phase 2 sprint 1
- [ ] Generate red contract-test stubs: `pytest-bdd --generate-missing specs/acceptance/core.feature` — owner `03_TEST_DEV` — Phase 4 Part 4A

### Artifact Check

| Artifact | Criterion | Result |
|---|---|---|
| `specs/north_star.md` | Two sentences, no tech words | ✅ |
| `research/sources.md` | ≥ 5 entries with path + purpose | ✅ |
| `research/findings.md` | 3 sections + evidence anchors | ✅ (headings adapted — accepted) |
| `specs/glossary.md` | Mermaid map + 10–15 terms | ✅ |
| `specs/prd.md` | Scope / out-of-scope / 3 flows / ≥3 questions | ✅ |
| `specs/openapi.yaml` | Spectral green | ✅ (exit 0) |
| `specs/acceptance/core.feature` | Happy + negative, no impl words | ✅ |

**Sign-off chain:** 6/6 collected (see `specs/SIGNOFF.md`).
**Commit tag set:** `phase1-spec-frozen @ e3860af7b13a5898cd1e84759684dd07e187e578`

### Alternatives

- **Close with findings.md gap unresolved:** rejected — the 3-section DoD check passes even with adapted headings; content is equivalent and project-appropriate.
- **Defer phase close until findings.md is condensed:** rejected — condensation is editorial work that does not block the UI design phase.

### References

- `specs/SIGNOFF.md` — sign-off table
- `specs_phase_dod.md` — DoD criteria
- `specs/acceptance/core.feature` §Scenario 4 + §Scenario 6 — implied missing endpoints
- Law 6 (`architectural_laws.md`) — Spec-First gate

---

## ADR-0001 — _Example_ (delete as soon as real ADRs exist)

- **Date:** 2026-04-24
- **Status:** `accepted`
- **Owner:** `00_ARCHITECT`
- **Stakeholders:** `00_ARCHITECT`, `04_QA_ENGINEER`, `05_JANITOR`
- **Trigger:** introducing the agent entry point ("root hinge" round)

### Context

The blueprint so far lacked a universal agent entry point (`AGENTS.md`), and the Cursor rules were not shaped as an enforceable layer (`.cursor/rules/*.mdc`). Agents discovered `.agency/rules/` only by accident, undermining the binding nature of the laws.

### Decision

We introduce a **two-layer architecture** for agent guidance:

1. `AGENTS.md` (root) as the universal entry point — readable for every agent platform.
2. `.cursor/rules/*.mdc` as the Cursor enforcement layer with `alwaysApply` or glob triggers, **without** duplicating the long-form laws.

Source hierarchy on conflict: `architectural_laws.md` > `definition_of_done.md` > role > workflow > ADR > `AGENTS.md`.

### Consequences

**Positive:**
- Every agent (Cursor, Claude Code, Aider, Copilot) has a deterministic entry point.
- `.agency/rules/` stays the single source of truth but is loaded automatically.
- Cost-efficient: the `.mdc` proxies are short and only reference.

**Negative / Trade-offs:**
- Maintenance in two places (`AGENTS.md` + `.mdc`) when laws change — mitigation: the short form in both files is intentionally minimal.

**Open follow-up tasks:**
- [ ] Round 2: `.cursor/rules/*.mdc` per area (backend/frontend/refactoring/complexity/spec) — owner `00_ARCHITECT`
- [ ] Maintain `memory/context.md` weekly — owner `08_DOCS`

### Alternatives

- **Everything in `.cursorrules` (deprecated):** rejected — Cursor-only and without glob triggers.
- **Only `AGENTS.md`, no `.mdc`:** rejected — Cursor then has no automatic enforcement layer.
- **Rules directly in `.cursor/rules/*.mdc` (duplication):** rejected — maintenance cost and drift risk.

### References

- `AGENTS.md`
- `CLAUDE.md`
- `.cursor/rules/00-always.mdc`
- `.agency/rules/architectural_laws.md`

---

## ADR-0002 — Law 9 (Complexity Budget) + `.cursor/rules/*.mdc` Enforcement

- **Date:** 2026-04-24
- **Status:** `accepted`
- **Owner:** `00_ARCHITECT`
- **Stakeholders:** `00_ARCHITECT`, `04_QA_ENGINEER`, `05_JANITOR`, `01_BACKEND`, `02_FRONTEND`
- **Trigger:** ongoing refactorings to reduce cognitive complexity without binding numbers and without an enforcement layer. PR template §6 referenced metrics that were formally defined nowhere.

### Context

The blueprint knew the scout rule (Law 5) and "Tools as Truth" (DoD §1), but **no hard numbers** for cognitive/cyclomatic complexity, function/file LOC, fan-out, or mutation score. Refactor PRs ran on "gut feeling". At the same time, `.agency/rules/` existed only as repo documentation and was loaded by Cursor only when the agent happened to touch it. Backend/frontend-specific guardrails existed as role text but not as an auto-attached enforcement layer. Phase-1 rules were not automatically loaded when working in `specs/`.

### Decision

Three linked measures that make sense only together:

1. **Law 9 in `architectural_laws.md`** — "Complexity budget is mandatory; overrun = reject without ADR; scout rule becomes a mandatory pay-down for over-budget files."
2. **Two new rule files** in `.agency/rules/`:
   - `complexity_budget.md` — concrete thresholds per metric + tool mapping + exception process + calibration stages.
   - `refactoring_rules.md` — refactor contract (scope isolation, behavior preservation, pinning-tests-first, micro-steps, mandatory metric delta, mutation score, strangler pattern).
3. **Five `.cursor/rules/*.mdc` proxies** as an enforcement layer (without duplicating the SSOT):
   - `backend-python.mdc` (globs: `backend/**/*.py`)
   - `frontend-ts.mdc` (globs: `frontend/**/*.{ts,tsx}`)
   - `complexity-budget.mdc` (globs: source files of both areas)
   - `refactoring.mdc` (on-demand via description match)
   - `spec-phase.mdc` (globs: `specs/**`, `research/**`, `v0/**`)

### Consequences

**Positive:**
- PR template §6 (refactor metrics) is now **substantively anchored** — the numbers have an SSOT.
- Every Cursor prompt in `backend/`, `frontend/`, and `specs/` carries the appropriate guardrails **automatically** in context.
- Refactor assignments activate the `refactoring.mdc` proxy via description match and force the contract (pinning-tests-first, micro-steps, metric delta).
- Phase-1 work automatically sees the 7-artifact criteria.
- No duplication: the `.mdc` proxies are short and link via `mdc:` to the SSOT.

**Negative / Trade-offs:**
- The numbers in `complexity_budget.md` are intentionally strict; legacy code will turn red in several places. Mitigation: calibration stages in §6 (≤ 10 % over budget via scout rule, > 10 % via ticket, > 50 % via strangler).
- Two places (SSOT + `.mdc`) for future changes — mitigation: the `.mdc` files hold only the numbers table and refer back for details.
- Mutation-testing infrastructure (`mutmut`, `stryker`) has to be set up — separate DevOps ticket.

**Open follow-up tasks:**
- [ ] Create `workflows/refactoring_loop.md` (operational SOP for hotspot map → pinning → plan → micro-refactor → delta → review) — owner `05_JANITOR`
- [ ] Upgrade `05_JANITOR` (role file currently 22 lines, enter owner status of the new rules) — owner `00_ARCHITECT`
- [ ] Align SonarQube Quality Gate profile with `complexity_budget.md` — owner `06_DEVOPS`
- [ ] Set up mutation-testing tooling (`mutmut` backend, `stryker` frontend) — owner `06_DEVOPS`
- [ ] First hotspot map (baseline) at `memory/_meta/sonar-baseline-2026-04-24.json` — owner `05_JANITOR`

### Alternatives

- **Only Law 9, no separate rule file:** rejected — numbers in the middle of the laws are hard to calibrate and force an ADR for every adjustment.
- **Rules directly in `.cursor/rules/*.mdc` (no SSOT in `.agency/rules/`):** rejected — would be Cursor-only, not portable to Claude Code / Aider / Copilot Agent.
- **Soft warnings instead of hard gates:** rejected — "red but merged" was the original defect that Law 9 is meant to fix.
- **A single `rules.mdc` proxy instead of five:** rejected — glob triggers per area are cheaper in context and more precise; refactoring as an on-demand skill is deliberately a different activation mode.

### References

- `.agency/rules/architectural_laws.md` (Law 9 new)
- `.agency/rules/complexity_budget.md`
- `.agency/rules/refactoring_rules.md`
- `.cursor/rules/backend-python.mdc`
- `.cursor/rules/frontend-ts.mdc`
- `.cursor/rules/complexity-budget.mdc`
- `.cursor/rules/refactoring.mdc`
- `.cursor/rules/spec-phase.mdc`
- `.github/pull_request_template.md` §3 + §6

---

## ADR-0003 — Rolling Weekly as Phase 2 of the Daily + `14_CHIEF_OF_STAFF` + Shadow Mode

- **Date:** 2026-04-24
- **Status:** `accepted`
- **Owner:** `00_ARCHITECT`
- **Stakeholders:** `14_CHIEF_OF_STAFF`, `08_DOCS`, `10_SCRUM_MASTER`, all executing roles (as signal sources)
- **Trigger:** decision that "weekly topics as part of the daily EOD" should be executed, instead of as a separate weekly ritual on a fixed day.

### Context

In the original draft there were two rituals: daily close-out (every day) and weekly recap (fixed day, e.g. Friday EOD). The effort doubled, and the fixed day was arbitrary — if it fell on a quiet day the recap ran empty; if a lot happened mid-week the recap came too late. The human decision-maker prefers **one** ritual that captures weekly topics "rollingly" and escalates exactly when it makes sense.

### Decision

Four measures that make sense only together:

1. **One ritual, two phases.** `daily_close_out.md` is the only recurring run. `weekly_recap.md` is a **procedure** that the same run executes **conditionally** when the heuristic yields `weekly_due = true`.
2. **Rolling heuristic, no fixed day.** Triggers in `cadence.json.weekly_triggers`:
   - **Hard trigger:** regular due date at `days_since_last_weekly >= 7`, hard cap at `>= 10` (prevents loops).
   - **Soft override:** starting at `days_since_last_weekly >= 5` when one of the signals fires (hotfix, ADR, Quality-Gate red streak, phase-transition day, CVE age ≥ 7, sprint-end day).
3. **New role `14_CHIEF_OF_STAFF`** as ritual master — without code veto, but with escalation rights. Responsible for harvester run, daily synthesis, weekly evaluation, cadence maintenance, inbox escalations. Clearly delimited from `08_DOCS` (SSOT curation) and `10_SCRUM_MASTER` (human ceremonies).
4. **Shadow mode as default** for 14 days (until `2026-05-08`): in shadow mode the agent writes **no** daily/weekly files, but shows the draft for human confirmation. Calibrates the heuristic before automation.

Additionally: **deterministic harvester** (`scripts/daily-harvest.sh`) delivers hard facts as JSON so the agent does not hallucinate. Missing sources → `null` / `"unknown"`, never guessed.

### Consequences

**Positive:**
- Only one ritual to maintain, but with the full trend scope of the weekly whenever needed.
- Weekly fires deterministically and explainably (trigger is named transparently in the daily file §5).
- No empty weeklies on quiet days, no late weeklies during hotfix weeks.
- Separation "harvester (facts) vs. agent (synthesis)" is testable and debuggable.
- Shadow mode allows risk-free calibration.

**Negative / Trade-offs:**
- The daily file becomes slightly longer through the §5 section (a few lines) even when the weekly does not fire.
- Filesystem-based cadence (`cadence.json`) requires conflict awareness during parallel runs — mitigation: only the CHIEF OF STAFF writes to the file, other roles read.
- Harvester script is bash — on Windows only via WSL. Accepted: the dev setup is Unix-leaning anyway.
- Shadow mode delays automation by 14 days. Accepted against the risk of miscalibration.

**Open follow-up tasks:**
- [ ] Set up a Cursor `end-of-session` hook (via the `create-hook` skill), calling `scripts/daily-harvest.sh` and opening the workflow. — owner `06_DEVOPS`
- [ ] After 14 days: evaluate shadow-mode deactivation and set the flag `shadow_mode.active = false` + ADR "Shadow-Mode Exit". — owner `14_CHIEF_OF_STAFF`
- [ ] Extend the harvester with project-specific metrics (perf p95 from Grafana, mutation score from Stryker/mutmut reports) as soon as `scalability_rules.md` and mutation tooling are in place. — owner `06_DEVOPS`
- [ ] Formalize inbox templates `DAILY_SIGNAL` + `WEEKLY_RETRO_INPUT` (e.g. YAML schema). — owner `14_CHIEF_OF_STAFF`

### Alternatives

- **Fixed-day weekly (Friday / Monday):** rejected — arbitrary; leads to empty or late recaps.
- **Two separate workflows without trigger coupling:** rejected — duplicate ritual overhead without added value.
- **Weekly fully as a section in the daily file:** rejected — the weekly structure (trends, heatmap, retro, commitments) is too rich; a separate file preserves readability and enables separate linkability.
- **Straight to production without shadow mode:** rejected — the heuristic is new; wrong triggers would be costly (file junk, inbox noise).
- **Cron instead of a Cursor hook:** deferred — can be revisited in a later ADR once script stability is proven.

### References

- `.agency/roles/14_CHIEF_OF_STAFF.md`
- `.agency/workflows/daily_close_out.md`
- `.agency/workflows/weekly_recap.md`
- `.agency/memory/_meta/cadence.json`
- `scripts/daily-harvest.sh`
- `.agency/memory/context.md` §7
- ADR-0001 (agent-guidance layers) — prerequisite
- ADR-0002 (Law 9 + `.cursor/rules/*.mdc`) — provides hard facts for harvester signals

---

## ADR-0004 — Project Skills Layer (`.cursor/skills/*`) as Third Agent-Guidance Tier

- **Date:** 2026-04-24
- **Status:** `accepted`
- **Owner:** `00_ARCHITECT`
- **Stakeholders:** `00_ARCHITECT`, `04_QA_ENGINEER`, `05_JANITOR`, `06_DEVOPS`, `07_SECURITY`, `14_CHIEF_OF_STAFF`
- **Trigger:** the blueprint had a two-layer agent guidance (AGENTS.md + `.cursor/rules/*.mdc`, ADR-0001), but no **procedural** layer. Rules tell the agent what not to do; skills tell the agent how to do X step by step. Workflows in `.agency/workflows/` were human-readable, not agent-triggerable via description match.

### Context

ADR-0001 introduced `AGENTS.md` (index) and `.cursor/rules/*.mdc` (auto-attached guardrails via `alwaysApply` / globs). Both layers are excellent at prevention, but neither activates a **playbook** when the agent actually has to execute a multi-step SOP. Concrete pain points:

- The daily close-out / weekly recap procedure (ADR-0003) existed only as a human workflow file; no Cursor activation hook when a user said "run the EOD".
- Refactor loops (ADR-0002, open follow-up: `workflows/refactoring_loop.md`) had no machine-triggerable entry point.
- The PR template §6 (refactor metrics) required discipline that no rule could enforce procedurally — only a step-by-step skill can.
- Hotfix triage, release checklist, SonarQube scan and pentest runs are all existing workflows, but the agent had no "skill" that the user could invoke via natural-language triggers.

### Decision

Introduce **`.cursor/skills/`** as a project-scoped third layer in the agent-guidance architecture:

1. **Self-contained SKILL.md per procedure** — each carries its own inline checklist, template, and script references, **plus** a pointer back to the SSOT in `.agency/`. This survives context fragmentation better than link-only skills and makes Cursor's description-match activation more useful.
2. **Initial portfolio of 10 skills** covering the critical recurring procedures:
   - `daily-close-out`, `adr-new`, `refactor-loop`, `pr-draft`, `complexity-budget-check`, `spec-phase-close`, `hotfix-triage`, `release-checklist`, `sonar-scan`, `pentest-run`.
3. **Activation model:** description matching (not `alwaysApply`, not globs). Each description names WHAT + WHEN with trigger terms.
4. **Ownership:** each skill names a role owner in `.agency/roles/`; that role is responsible for keeping the skill and the underlying SSOT in sync.
5. **Source hierarchy update:** `architectural_laws.md` > `definition_of_done.md` > role > workflow > ADR > `.cursor/skills/*` > `AGENTS.md`. Skills are procedurally binding (agent must follow them once activated), but never override a law or a workflow SSOT.

### Consequences

**Positive:**
- Every recurring high-stakes procedure now has a deterministic agent entry point.
- The PR template, DoD, and complexity budget gain procedural enforcement: the agent now knows **how** to fill §6, not only that §6 exists.
- Cursor's description-match discovery means the right skill surfaces without the user having to name the file.
- Training use case (the reason for the English translation) is strengthened: skills are the ideal didactic unit for "watch the agent follow the SOP".
- Bridges the existing open follow-ups from ADR-0002 (refactor loop SOP) and ADR-0003 (daily ritual automation).

**Negative / Trade-offs:**
- Maintenance cost: 10 additional Markdown files. Mitigation: skills link back to the SSOT in `.agency/`, and the owner role is responsible for dual-updates.
- Self-contained style introduces controlled redundancy with `.agency/workflows/*`. Accepted consciously — context fragmentation in long agent sessions makes link-only skills brittle.
- Risk of skill sprawl. Mitigation: every new skill requires an ADR addendum; the README index is the only public surface.

**Open follow-up tasks:**
- [ ] Validate in a shadow-mode run that `daily-close-out` actually triggers from natural language EOD prompts. — owner `14_CHIEF_OF_STAFF`
- [ ] Fold the existing `workflows/refactoring_loop.md` (TBD in ADR-0002) into the `refactor-loop` skill SSOT — the skill already covers the operative SOP; the workflow file can become a short pointer. — owner `05_JANITOR`
- [ ] Once a new skill is added, append a row to `AGENTS.md` §10 and to `.cursor/skills/README.md`. — owner `00_ARCHITECT`
- [ ] Calibrate description strings after 2 weeks of use: which skills fire too often / never? — owner `14_CHIEF_OF_STAFF`

### Alternatives

- **Only workflows, no skills:** rejected — workflows are human-readable and never auto-activate in Cursor.
- **Skills as `alwaysApply`:** rejected — would flood context with unrelated procedures and contradict the "description match" discovery model.
- **Personal skills under `~/.cursor/skills/`:** rejected for this portfolio — the blueprint is used in international training and must ship skills inside the repository.
- **Skills that only link to `.agency/workflows/` without inline content:** rejected — agent context gets fragmented over long sessions, and missing inline checklists force the agent to re-fetch; the cost of mild redundancy is lower than the cost of brittle activation.

### References

- `.cursor/skills/README.md`
- `.cursor/skills/*/SKILL.md` (10 skills)
- `AGENTS.md` §10
- ADR-0001 (two-layer guidance — prerequisite)
- ADR-0002 (Law 9 + `.cursor/rules/*.mdc` — the preventive layer this ADR complements)
- ADR-0003 (daily/weekly ritual — the `daily-close-out` skill operationalizes this)
