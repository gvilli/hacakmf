---
description: Weekly recap — phase 2 of the daily close-out. Not a separate ritual. Only invoked when the cadence heuristic in daily_close_out.md yields weekly_due == true.
---

# Weekly Recap (Conditional, as Phase 2 of the Daily)

Owner: [`14_CHIEF_OF_STAFF`](../roles/14_CHIEF_OF_STAFF.md). Executed **not** standalone but as the second phase of [`daily_close_out.md`](daily_close_out.md), whenever its §5 heuristic yields `weekly_due = true`.

> **Rule:** weekly is not a weekday, it is a state. Triggers in `memory/_meta/cadence.json`. The recap stays **cheap and reproducible** — it aggregates only the last 5–10 daily files plus git/ADR signals, does **no** fresh research.

## Inputs

- The last 5–10 daily files from `memory/daily/*.md` (depending on `days_since_last_weekly` + buffer week).
- Today's harvester JSON (contains today's data).
- `memory/decisions.md` — ADR diff since the last weekly.
- The last `memory/weekly/YYYY-WW.md` (for previous-week trend comparison).
- `agent_inbox/` — current PENDING entries.

## Output

- `memory/weekly/YYYY-WW.md` (ISO week schema, e.g. `2026-W17.md`).
- Updated `memory/_meta/cadence.json` (fields `weekly.last_run`, `weekly.last_file`, `weekly.last_iso_week`, `daily.runs_since_weekly = 0`).
- Optional: inbox messages `type: WEEKLY_RETRO_INPUT` to roles whose retro entry is missing.

## Step 1 — Aggregate Data

The agent loads the relevant dailies (window: `max(7, days_since_last_weekly)` calendar days backward) and counts per role:

- Summed commit types (feat/fix/refactor/chore/docs/perf/test/hotfix).
- Coverage trend (start of week vs. end of week, backend + frontend).
- SonarQube Quality-Gate history (PASS days / ERROR days / streaks).
- Cognitive-complexity drift: top 10 files with the largest positive or negative Δ (if a baseline file is maintained).
- CVE backlog: new count, fixed count, oldest open (p50/p90 age).
- Perf-budget breaches: count + total duration.
- Hotfixes merged + post-mortem status.
- Week ADRs (index lines from `decisions.md`).
- Inbox throughput: PENDING start vs. PENDING end, oldest open.

## Step 2 — Write the Template

```markdown
# Weekly Recap — YYYY-WW (MMM DD – MMM DD)

> Phase 2 of the daily from YYYY-MM-DD · triggering cause: `<e.g. days_since_last_weekly >= 7>`
> Window: `<N>` dailies · daily links: [YYYY-MM-DD](../daily/YYYY-MM-DD.md), …

## 1. Trends (Numbers vs. Previous Week)

| Metric | This week | Previous week | Δ |
|---|---|---|---|
| Coverage backend | XX.X % | YY.Y % | ±Z.Z |
| Coverage frontend | XX.X % | YY.Y % | ±Z.Z |
| SonarQube PASS days | N / 7 | N / 7 | ±Z |
| Cognitive complexity (max.) | X | Y | ±Z |
| Duplicated lines % (repo) | X % | Y % | ±Z % |
| Flaky tests (new) | N | N | ±Z |
| CVE HIGH open (p90 age) | D days | D days | ±Z |
| Perf budget breaches (p95) | N | N | ±Z |
| PR throughput (merged) | N | N | ±Z |
| Hotfixes | N | N | ±Z |

## 2. Decisions of the Week (ADRs)

- **ADR-XXXX** — short title — status — trigger hint
- …

(Full text in [`../decisions.md`](../decisions.md).)

## 3. Risk Heatmap

| Role | Status | Core signal |
|---|---|---|
| ARCHITECT | 🟢/🟡/🔴 | … |
| BACKEND | 🟢/🟡/🔴 | … |
| FRONTEND | 🟢/🟡/🔴 | … |
| TEST_DEV | 🟢/🟡/🔴 | … |
| QA_ENGINEER | 🟢/🟡/🔴 | … |
| JANITOR | 🟢/🟡/🔴 | … |
| DEVOPS | 🟢/🟡/🔴 | … |
| SECURITY | 🟢/🟡/🔴 | … |
| DOCS | 🟢/🟡/🔴 | … |
| PRODUCT_OWNER | 🟢/🟡/🔴 | … |

> **Color rule:** 🟢 = daily signals mostly fine · 🟡 = 1–2 dailies with open items · 🔴 = the escalation matrix fired ≥ 1 time in the week.

## 4. Carry-Over into the Next Period

All inbox PENDING entries that existed at the start of the week and were not completed:

- [ ] Carry-over — owner — age — inbox ID

## 5. Retro Input (One Sentence per Role)

The CHIEF OF STAFF collects **exactly one sentence** per role: *"What should we change next week?"*. If a role is missing, a `WEEKLY_RETRO_INPUT` entry is placed in the inbox (bump after 48 h).

- **ARCHITECT** — …
- **BACKEND** — …
- **FRONTEND** — …
- **TEST_DEV** — …
- **QA_ENGINEER** — …
- **JANITOR** — …
- **DEVOPS** — …
- **SECURITY** — …
- **DOCS** — …
- **PRODUCT_OWNER** — …

## 6. Commitments for the Next Period (max. 5)

1. …
2. …
3. …

## 7. Meta

- **Shadow mode:** `active` / `inactive`
- **Cadence state (after this recap):** `daily.runs_since_weekly = 0`, `weekly.last_run = YYYY-MM-DD`
- **Next weekly earliest:** `YYYY-MM-DD` (from `hard.min_days_since_last`)
- **Next weekly latest:** `YYYY-MM-DD` (from `hard.max_days_since_last`)
```

## Step 3 — Update Cadence

```jsonc
{
  "daily":  { "runs_since_weekly": 0 },
  "weekly": {
    "last_run": "YYYY-MM-DD",
    "last_file": "memory/weekly/YYYY-WW.md",
    "last_iso_week": "YYYY-WW"
  }
}
```

## Step 4 — Collect Retro Input

For every role that did not provide input in §5, an inbox entry:

```yaml
- id: "weekly-retro-YYYY-WW-<ROLE>"
  from: "CHIEF_OF_STAFF"
  type: "WEEKLY_RETRO_INPUT"
  payload:
    question: "One sentence: what should we change next week?"
    due_at: "<YYYY-MM-DD + 2 days>"
    append_to: "memory/weekly/YYYY-WW.md §5"
  status: "PENDING"
```

## Step 5 — Three-Red-Weeks Rule

When **the same file** appears as a complexity or Quality-Gate hotspot in three consecutive weekly recaps:

- Open a mandatory ADR (type "Strangler refactor" in `refactoring_rules.md` §4).
- `REFACTOR_PROPOSAL` with highest priority to `05_JANITOR`.
- Recap section 4 (carry-over) references the ADR explicitly.

## Step 6 — Shadow-Mode Handover

During the shadow-mode window (see `cadence.json.shadow_mode`), the weekly recap, like the daily, is only proposed, not written. The human confirms — only then do steps 3 + 4 run.

## Anti-Pattern

- ❌ **Prose instead of numbers** in §1 — no trend statement without a Δ column.
- ❌ **Heatmap without reference to the escalation matrix** — 🔴 only when daily signals actually fired.
- ❌ **Retro sentences invented by the agent** — missing inputs are requested, not hallucinated.
- ❌ **"Commitments" > 5** — a deliberate bound; everything else moves to carry-over.
- ❌ **Weekly without a matching daily** — today's daily file exists **before** the weekly and links it.

## Coupling

- **`daily_close_out.md`** = orchestrator, triggers this workflow conditionally.
- **`cadence.json`** = trigger SSOT + shadow-mode switch.
- **`memory/decisions.md`** = ADR source for §2.
- **Escalations** land in the inbox, not in the recap text itself (the recap is a state snapshot, not a tasking list).
