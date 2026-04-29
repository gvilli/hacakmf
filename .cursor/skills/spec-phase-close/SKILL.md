---
name: spec-phase-close
description: Transition the project from Phase 1 (Spec) into Phase 2 (UI). Verifies the seven mandatory Phase-1 artifacts, collects the sign-off chain (authors + QA + PO), sets the phase1-spec-frozen commit tag, updates memory/context.md, and files the accompanying ADR. Use when the user wants to close phase 1, freeze the spec, mark phase 1 done, transition to UI phase, or set phase1-spec-frozen.
---

# Spec-Phase Close (Phase 1 → Phase 2)

Owner role: **`00_ARCHITECT`** (decision); `12_BDD_ANALYST`, `11_DOMAIN_RESEARCHER`, `13_DESIGN_TRANSLATOR` (co-authors).
SSOT: [`.agency/rules/spec_phase_dod.md`](../../../.agency/rules/spec_phase_dod.md) · Law 6.

## When to Use

Trigger on:

- "close phase 1", "spec is done", "freeze the spec"
- "can we start v0 / the UI?"
- "set phase1-spec-frozen"

**Hard rule:** no v0 prompt, no backend scaffold, no UI code may land on `main` before this skill finishes with a green verdict.

## Artifact Gate — All Seven Must Be Green

Copy and tick:

```
- [ ] specs/north_star.md              (two-sentence goal picture)
- [ ] research/sources.md              (≥ 5 entries, internal/external, cited)
- [ ] research/findings.md             (3 sections with evidence anchors)
- [ ] specs/glossary.md                (Mermaid context map + 10–15 terms)
- [ ] specs/prd.md                     (scope, out-of-scope, 3 core flows, ≥3 open questions)
- [ ] specs/openapi.yaml               (Spectral-green, no errors)
- [ ] specs/acceptance/core.feature    (Gherkin: happy + negative, ≥1 scenario each)
```

### Automated Verification

```bash
# OpenAPI linter
npx @stoplight/spectral-cli lint specs/openapi.yaml --fail-severity=error

# Gherkin sanity (at least one "Scenario:" in each .feature)
rg -c "^\s*Scenario:" specs/acceptance/*.feature

# Glossary must contain a Mermaid block
rg -q '```mermaid' specs/glossary.md && echo "glossary ok"
```

Any failure → halt and fix; do not proceed to sign-off.

## Step 1 — Sign-Off Chain

Collect acknowledgments in `specs/SIGNOFF.md` (create if missing):

```markdown
# Phase-1 Sign-Off — YYYY-MM-DD

| Role | Name / Agent-ID | Artifact reviewed | Date | OK |
|---|---|---|---|---|
| 11_DOMAIN_RESEARCHER | … | research/* | YYYY-MM-DD | ✅ |
| 12_BDD_ANALYST       | … | acceptance/core.feature | YYYY-MM-DD | ✅ |
| 13_DESIGN_TRANSLATOR | … | prd.md + glossary.md | YYYY-MM-DD | ✅ |
| 00_ARCHITECT         | … | openapi.yaml + north_star.md | YYYY-MM-DD | ✅ |
| 04_QA_ENGINEER       | … | all artifacts | YYYY-MM-DD | ✅ |
| 09_PRODUCT_OWNER     | … | prd.md + north_star.md | YYYY-MM-DD | ✅ |
```

All six rows must carry ✅ before Step 2.

## Step 2 — Set the Commit Tag

```bash
git tag -a phase1-spec-frozen -m "Phase 1 (spec) frozen — all 7 artifacts green, 6 sign-offs collected"
git push origin phase1-spec-frozen
```

Record the resulting SHA.

## Step 3 — File the Phase-Transition ADR

Invoke the `adr-new` skill (type 4d). Minimum fields:

```markdown
## ADR-XXXX — Phase 1 (Spec) Frozen

- **Date:** YYYY-MM-DD
- **Status:** accepted
- **Owner:** 00_ARCHITECT
- **Stakeholders:** 11_DOMAIN_RESEARCHER, 12_BDD_ANALYST, 13_DESIGN_TRANSLATOR, 04_QA_ENGINEER, 09_PRODUCT_OWNER
- **Trigger:** all seven Phase-1 artifacts green, sign-off chain complete

### Decision
We mark the Phase-1 spec as frozen. From this commit forward:
- Phase-2 (UI) may start, using only the `13_DESIGN_TRANSLATOR` v0-ready package.
- Any change to a frozen artifact requires a new ADR and a micro-release of the spec.

**Artifact check:** all 7 mandatory Phase-1 artifacts green.
**Sign-off chain:** 6/6 collected (see specs/SIGNOFF.md).
**Commit tag set:** phase1-spec-frozen @ <SHA>
```

## Step 4 — Update `memory/context.md`

Update §1 and §7:

```markdown
| **Phase** | Phase 2 (UI) |
| **Phase tag** | phase1-spec-frozen @ <SHA> ✅ |
```

Clear §6 (Phase Artifacts) by moving it to a collapsed `<details>` block — Phase 2 gets its own checklist.

## Step 5 — Broadcast via Inbox

```yaml
- id: "phase1-frozen-<SHA-short>"
  from: "00_ARCHITECT"
  to: "ALL"
  type: "PHASE_TRANSITION"
  payload:
    from_phase: "Phase 1 (Spec)"
    to_phase: "Phase 2 (UI)"
    adr: "ADR-XXXX"
    commit: "<SHA>"
    start_artifacts: "v0-ready package by 13_DESIGN_TRANSLATOR"
  status: "PENDING"
```

## Anti-Patterns

- ❌ **Starting v0/UI before tag exists** — discarding the gate defeats Law 6.
- ❌ **Sign-off by the same role that authored** — author ≠ reviewer.
- ❌ **"Green by inspection"** — Spectral/Gherkin must be run automatedly; screenshots do not count.
- ❌ **Skipping ADR** — phase transitions are always ADR-worthy.
- ❌ **Unfreezing silently** — a retroactive edit to `specs/*` after the tag requires a new ADR that supersedes ADR-XXXX.

## Related

- `.cursor/skills/adr-new` — §4d template used in Step 3.
- `.cursor/rules/spec-phase.mdc` — auto-attached guardrails during Phase 1.
