---
name: daily-close-out
description: Run the end-of-day ritual for the Blueprint Agency. Executes the deterministic harvester, synthesizes per-role daily signals, evaluates whether a weekly recap is due, updates the cadence file, and routes escalations to the inbox. Use when the user asks for EOD, daily close-out, end of day, daily ritual, daily summary, or harvester run.
---

# Daily Close-Out

Owner role: **`14_CHIEF_OF_STAFF`**.
SSOT: [`.agency/workflows/daily_close_out.md`](../../../.agency/workflows/daily_close_out.md) · [`.agency/workflows/weekly_recap.md`](../../../.agency/workflows/weekly_recap.md).

## When to Use

Trigger this skill when any of these appear in the user's prompt:

- "daily close-out", "EOD", "end of day", "wrap up the day"
- "harvest the signals", "run the harvester"
- "is it time for a weekly?"

## Pre-Flight Checklist

Copy into the response and tick as you go:

```
Daily Close-Out Progress:
- [ ] Shadow mode state read from cadence.json
- [ ] Harvester executed (JSON facts collected)
- [ ] Per-role daily signals synthesized
- [ ] Weekly-trigger heuristic evaluated
- [ ] Daily file written to memory/daily/YYYY-MM-DD.md
- [ ] cadence.json updated (daily.last_run, runs_since_weekly++)
- [ ] If weekly_due == true: weekly recap phase executed
- [ ] Escalations routed to agent_inbox/
- [ ] context.md §7 updated
```

## Step 1 — Read Cadence State

```bash
cat .agency/memory/_meta/cadence.json
```

Branch on `shadow_mode.active`:

- `true` → write **proposal only**, ask human to confirm before `memory/daily/*.md` is persisted.
- `false` → write directly.

## Step 2 — Run Harvester

```bash
./scripts/daily-harvest.sh > /tmp/harvest-$(date +%F).json
```

If a metric source is missing, the harvester prints `null` / `"unknown"` — **never guess**.

## Step 3 — Synthesize Per-Role Signals

Build a table in the daily file with one row per role. Only the rows whose harvester-delta is non-zero get a non-empty cell. Template:

```markdown
## 3. Per-Role Signals

| Role | Signal | Evidence | Next action |
|---|---|---|---|
| `00_ARCHITECT` | — | — | — |
| `01_BACKEND` | e.g. coverage dropped 2.1 pp | harvest.json#/backend/coverage | inbox → TEST_DEV |
| `04_QA_ENGINEER` | Quality Gate: PASS → ERROR | sonar report | REFACTOR_PROPOSAL → JANITOR |
| … | … | … | … |
```

## Step 4 — Weekly-Trigger Heuristic

Evaluate in order; **stop at the first match**:

| Check | Result |
|---|---|
| `days_since_last_weekly >= 10` | hard-cap → `weekly_due = true` |
| `days_since_last_weekly >= 7` | regular due → `weekly_due = true` |
| `days_since_last_weekly >= 5` AND any soft signal¹ | override → `weekly_due = true` |
| else | `weekly_due = false` |

¹ Soft signals: hotfix merged today, new ADR, Quality-Gate ERROR streak ≥ 3 days, phase-transition tag set, open HIGH CVE age ≥ 7 days, sprint-end-day flag.

Record the exact trigger that fired in §5 of the daily file.

## Step 5 — Daily File Template

Write to `.agency/memory/daily/YYYY-MM-DD.md`:

```markdown
# Daily Close-Out — YYYY-MM-DD

## 1. Snapshot
- CI: <green|red> · Quality Gate: <PASS|ERROR>
- Coverage backend/frontend: X% / Y%
- Open HIGH CVE: N (oldest: D days)
- Perf p95 breaches: N
- Commits today: N (feat/fix/refactor/...)

## 2. What Happened
<2–4 bullets, facts only, no interpretation>

## 3. Per-Role Signals
<table from Step 3>

## 4. Escalations Routed
<inbox entries written, with IDs>

## 5. Weekly Evaluation
- days_since_last_weekly: N
- weekly_due: <true|false>
- trigger: <which heuristic row fired, or "none">

## 6. Meta
- shadow_mode.active: <true|false>
- harvester_version: <from cadence.json>
```

## Step 6 — Update Cadence

```jsonc
// Merge into .agency/memory/_meta/cadence.json:
{
  "daily": {
    "last_run": "YYYY-MM-DD",
    "last_file": "memory/daily/YYYY-MM-DD.md",
    "runs_since_weekly": N+1   // reset to 0 if weekly fired
  }
}
```

## Step 7 — Conditional Weekly Phase

If `weekly_due == true`, **immediately** follow [`.agency/workflows/weekly_recap.md`](../../../.agency/workflows/weekly_recap.md) without a new ritual:

1. Aggregate the last 5–10 dailies.
2. Write `memory/weekly/YYYY-WW.md` (ISO week).
3. Update `weekly.last_run`, `weekly.last_file`, `weekly.last_iso_week`.
4. Reset `daily.runs_since_weekly = 0`.
5. Send `WEEKLY_RETRO_INPUT` inbox entries for missing role sentences.

## Step 8 — Route Escalations

For every row in §3 whose "Next action" is non-empty, write an inbox entry:

```yaml
- id: "daily-YYYY-MM-DD-<short>"
  from: "CHIEF_OF_STAFF"
  to: "<TARGET_ROLE>"
  type: "DAILY_SIGNAL"
  payload:
    evidence: "<link/commit/report>"
    action: "<what the target role should do>"
    due_at: "<YYYY-MM-DD + 2 days>"
  status: "PENDING"
```

## Anti-Patterns

- ❌ **Inventing numbers** when the harvester returned `null` — leave the cell blank and flag the missing source.
- ❌ **Running the weekly on a fixed weekday** — the only trigger is the heuristic in Step 4.
- ❌ **Writing in shadow mode without confirmation** — show the draft and wait.
- ❌ **Bundling escalations into prose** — every action item is an inbox YAML entry with an ID.
- ❌ **Skipping cadence.json update** — without it, tomorrow's run will mis-evaluate.

## Related

- `.cursor/skills/adr-new` — triggered when §5 produces a decision-worthy event.
- `.cursor/skills/refactor-loop` — triggered when §3 flags a hotspot or Quality-Gate regression.
- `.cursor/skills/hotfix-triage` — triggered when §3 mentions a production incident.
