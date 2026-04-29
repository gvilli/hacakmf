# Project Skills — Index

Project-scoped agent skills for the Blueprint Agency. Every skill under `.cursor/skills/<name>/SKILL.md` is auto-discoverable by Cursor and injects its description into the system prompt so the agent can decide when to follow it.

> **SSOT reminder.** Skills are **procedural** (how to do X step-by-step). They are **not** a duplicate of `.agency/rules/*` (what is forbidden) or `.agency/workflows/*` (human-readable playbooks). Every skill below links back to its source of truth in `.agency/`.

## Skill Portfolio

| # | Skill | Trigger terms | Owner role | SSOT link |
|---|---|---|---|---|
| 1 | [`daily-close-out`](daily-close-out/SKILL.md) | eod, daily close-out, end of day, harvester | `14_CHIEF_OF_STAFF` | [`workflows/daily_close_out.md`](../../.agency/workflows/daily_close_out.md) |
| 2 | [`adr-new`](adr-new/SKILL.md) | new ADR, architecture decision, record decision | `00_ARCHITECT` | [`memory/decisions.md`](../../.agency/memory/decisions.md) |
| 3 | [`refactor-loop`](refactor-loop/SKILL.md) | refactor, hotspot, extract method, reduce complexity | `05_JANITOR` | [`rules/refactoring_rules.md`](../../.agency/rules/refactoring_rules.md) |
| 4 | [`pr-draft`](pr-draft/SKILL.md) | open PR, pull request template, fill PR | contributor | [`.github/pull_request_template.md`](../../.github/pull_request_template.md) |
| 5 | [`complexity-budget-check`](complexity-budget-check/SKILL.md) | complexity budget, Law 9, cognitive complexity check | `04_QA_ENGINEER` | [`rules/complexity_budget.md`](../../.agency/rules/complexity_budget.md) |
| 6 | [`spec-phase-close`](spec-phase-close/SKILL.md) | phase 1 done, spec frozen, phase transition | `00_ARCHITECT` | [`rules/spec_phase_dod.md`](../../.agency/rules/spec_phase_dod.md) |
| 7 | [`hotfix-triage`](hotfix-triage/SKILL.md) | production down, code red, hotfix, emergency | `06_DEVOPS` | [`workflows/emergency_hotfix.md`](../../.agency/workflows/emergency_hotfix.md) |
| 8 | [`release-checklist`](release-checklist/SKILL.md) | release, deploy, go-live, launch | `06_DEVOPS` | [`workflows/release_management.md`](../../.agency/workflows/release_management.md) |
| 9 | [`sonar-scan`](sonar-scan/SKILL.md) | sonarqube, quality gate, static analysis | `04_QA_ENGINEER` | [`workflows/sonarqube_qa.md`](../../.agency/workflows/sonarqube_qa.md) |
| 10 | [`pentest-run`](pentest-run/SKILL.md) | pentest, security audit, nmap, vulnerability scan | `07_SECURITY` | [`workflows/penetration_test.md`](../../.agency/workflows/penetration_test.md) |

## Self-Contained Authoring Rule

Each `SKILL.md` in this directory is **self-contained**: it carries its own checklist, template(s), and script references inline. When the SSOT changes (e.g. a new law, a tightened complexity budget), the owner role of the affected workflow is responsible for updating both the `.agency/` source **and** the corresponding skill.

## How Skills Differ from `.cursor/rules/*.mdc`

| Aspect | `.cursor/rules/*.mdc` | `.cursor/skills/*/SKILL.md` |
|---|---|---|
| Purpose | Guardrails — what **not** to do | Procedures — **how** to do X |
| Activation | `alwaysApply` or glob-matched | Description match (trigger terms in user prompt) |
| Style | Short, declarative, list of "must / must not" | Step-by-step playbook with templates and scripts |
| Owner file | `.agency/rules/*` | `.agency/workflows/*` or `.agency/rules/*` |

## Adding a New Skill

1. Read [`~/.cursor/skills-cursor/create-skill/SKILL.md`](file:///Users/bigred/.cursor/skills-cursor/create-skill/SKILL.md) (built-in meta-skill).
2. Place the directory at `.cursor/skills/<kebab-case-name>/SKILL.md`.
3. Keep the body under ~250 lines. Link back to the SSOT in `.agency/`.
4. Record the new skill in an ADR if it introduces a new procedural contract.
