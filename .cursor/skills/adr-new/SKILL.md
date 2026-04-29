---
name: adr-new
description: Create a new Architecture Decision Record in .agency/memory/decisions.md. Fills the ADR template, assigns the next sequential ID, validates required fields for special ADR types (complexity-budget exception, behavior break, CVE acceptance, phase transition), and updates the index table. Use when the user wants to record a decision, write an ADR, justify an architectural choice, document a trade-off, or needs to create an exception to a law.
---

# New ADR

Owner role: **`00_ARCHITECT`**.
SSOT: [`.agency/memory/decisions.md`](../../../.agency/memory/decisions.md).

## When to Use

Trigger on any of these prompts:

- "create an ADR", "record this decision", "write down why we chose …"
- "justify the complexity budget exception", "accept this CVE", "document the API break"
- "mark phase 1 frozen" (combine with `spec-phase-close` skill)

## Mandatory Trigger Sources (per DoD §3)

An ADR is **required** when any of the following applies:

- [ ] The change affects an architectural law (`architectural_laws.md`).
- [ ] A function/file exceeds the `complexity_budget.md` hard gate.
- [ ] A refactor introduces a behavior break on a public API.
- [ ] A HIGH/CRITICAL CVE is accepted temporarily instead of fixed.
- [ ] A phase transition happens (e.g. `phase1-spec-frozen`).
- [ ] A bounded context, dependency, or tech-stack entry is added/removed.

If none of these apply, **do not** create an ADR — update a workflow or role file instead.

## Step 1 — Assign the Next ID

```bash
rg -n "^## ADR-\d{4}" .agency/memory/decisions.md | tail -1
```

Increment the highest existing number by 1, zero-padded to 4 digits (`ADR-0004`, `ADR-0005`, …).

## Step 2 — Insert Index Row

Insert a **new row at the top** of the index table in `decisions.md`:

```markdown
| ADR-XXXX | YYYY-MM-DD | <concise title> | `accepted` | — |
```

## Step 3 — Fill the Base Template

Append after the last ADR block:

```markdown
## ADR-XXXX — <Concise Title>

- **Date:** YYYY-MM-DD
- **Status:** `proposed` | `accepted` | `superseded` | `deprecated` | `rejected`
- **Owner:** `<ROLE>`
- **Stakeholders:** `<comma-separated roles>`
- **Trigger:** `<one sentence: what caused the decision?>`

### Context

<max 10 lines of prose; describe the problem, not the solution>

### Decision

<1–3 active-voice sentences; "We use …" / "We refrain from …">

### Consequences

**Positive:**
- …

**Negative / Trade-offs:**
- …

**Open follow-up tasks:**
- [ ] <task> — owner `<ROLE>` — deadline YYYY-MM-DD

### Alternatives

- **Option A:** … — rejected because …
- **Option B:** … — rejected because …

### References

- Laws affected: `architectural_laws.md §X`
- Related ADRs: ADR-YYYY
- Code reference: `path/to/file.py:Lnn`
- External source: <URL>
```

## Step 4 — Special-Type Extensions

Depending on the trigger, add the matching block **inside §Decision** (before §Consequences):

### 4a. Complexity-Budget Exception (Law 9)

```markdown
**Budget type:** Cognitive Complexity | Cyclomatic | LOC | Fan-Out | Nesting | Params
**Actual vs. budget:** <value> > <limit>
**Pay-down plan:** Sprint <N> · owner `<ROLE>`
**Expiry date:** YYYY-MM-DD (≤ 3 sprints in the future)
```

### 4b. Behavior Break on Refactor

```markdown
**Affected API:** <endpoint or function signature>
**SemVer bump:** major | minor
**Migration path:** <short description for consumers>
**Announcement window:** ≥ 1 sprint before release
```

### 4c. CVE Acceptance

```markdown
**CVE ID:** CVE-XXXX-YYYYY
**CVSS:** X.Y
**Mitigation strategy:** network isolation | WAF rule | compensating control
**Escalation deadline:** YYYY-MM-DD (max 14 days from today)
```

### 4d. Phase Transition

```markdown
**Artifact check:** all 7 mandatory Phase-1 artifacts green (list them)
**Sign-off chain:** authors + QA + PO (names/roles)
**Commit tag set:** `phase1-spec-frozen` @ <SHA>
```

## Step 5 — Cross-Link

- Update `.agency/memory/context.md` §3 (Recent Decisions, top 5).
- If the ADR closes an open follow-up from an earlier ADR, flip that checkbox.
- If the ADR supersedes an older one, set the older one's status to `superseded` and fill the "Superseded by" column in the index.

## Anti-Patterns

- ❌ **Overwriting an existing ADR** — ADRs are append-only. Use `superseded` + a new ADR.
- ❌ **Prose-only trigger** — the `Trigger` field must name one concrete cause (commit, metric, CVE-ID).
- ❌ **Future-tense decisions** — "We will …" is a plan, not a decision. Use active present.
- ❌ **Empty Alternatives section** — if there were no alternatives, the decision was probably obvious and does not need an ADR.
- ❌ **Forgotten expiry on exceptions** — §4a, §4c *must* carry a deadline.

## Related

- `.cursor/skills/spec-phase-close` — for ADRs of type 4d.
- `.cursor/skills/refactor-loop` — often produces ADRs of type 4a or 4b.
