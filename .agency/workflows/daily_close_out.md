---
description: Daily close-out (EOD) — collects harvester facts, writes the daily recap, evaluates the weekly trigger, and optionally invokes the weekly recap as a second phase. The only recurring ritual.
---

# Daily Close-Out (EOD)

Owner: [`14_CHIEF_OF_STAFF`](../roles/14_CHIEF_OF_STAFF.md). Once per working day, as the **last** run of the day.

> **Principle:** one ritual, two possible phases. Phase 1 (daily) always runs. Phase 2 (weekly recap) runs **in the same run**, when the heuristic from `memory/_meta/cadence.json` says so.

## Inputs

- `scripts/daily-harvest.sh` has been executed beforehand → `memory/daily/_harvest_YYYY-MM-DD.json` exists.
- `memory/_meta/cadence.json` is readable.
- `agent_inbox/` with current pending state.
- Today's git log (if a repo).

## Outputs

- `memory/daily/YYYY-MM-DD.md` (always).
- `memory/weekly/YYYY-WW.md` (only on weekly trigger — see `weekly_recap.md`).
- Updated `memory/_meta/cadence.json` (fields `daily.last_run`, `daily.last_file`, possibly `weekly.*`).
- 0..n inbox messages with `type: DAILY_SIGNAL` to the responsible roles.

## Step 1 — Start the Harvester

```bash
scripts/daily-harvest.sh
```

If any source is missing (git, SonarQube, coverage, pip-audit, npm audit, gh CLI), the script generates **no error** — affected fields land as `null` or `"unknown"` in the JSON. The agent marks these gaps as `N/A` in the daily file, **without** estimating.

## Step 2 — Check Shadow Mode

Read `cadence.json.shadow_mode.active`:

- **`true`** → the agent produces the daily draft **in the chat output**, writes **no** file, asks the human: *"Shall I write `memory/daily/YYYY-MM-DD.md` like this? [y/N]"* — steps 3+ follow only after explicit confirmation.
- **`false`** → steps 3+ run directly.

After the `shadow_mode.deactivate_on_or_after` date, shadow mode is automatically obsolete — the agent sets `active: false` and opens an inbox entry to `00_ARCHITECT` as an FYI (no ADR required, since `cadence.json` provides for this).

## Step 3 — Write the Daily File

Template for `memory/daily/YYYY-MM-DD.md`:

```markdown
# Daily Close-Out — YYYY-MM-DD

> ISO week: YYYY-WW · harvester: `memory/daily/_harvest_YYYY-MM-DD.json`

## 1. Facts (from harvester)

- **Commits today:** N (feat: a · fix: b · refactor: c · chore: d · docs: e · perf: f · test: g · hotfix: h)
- **Authors:** [list]
- **CI (main):** `success` / `failure` / `in_progress` / `unknown`
- **SonarQube Quality Gate:** `PASS` / `ERROR` / `unknown`
- **Coverage:** backend XX.X % · frontend YY.Y %
- **Security:** CVE HIGH = X (oldest: D days) · CRITICAL = Y
- **Inbox PENDING:** N (oldest: D days)
- **Doc session today:** yes/no
- **Day tags:** `hotfix_merged` / `adr_added` / `phase_tag_pushed` / `sprint_end_tag` (only name the true ones)

## 2. Status per Role (Synthesis)

For each active role 1–2 lines. Omit empty roles, **do not** fabricate.

- **ARCHITECT** — ADRs today: <list> · open RFCs: <N>
- **BACKEND** — endpoints merged: <N> · blockers: <...>
- **FRONTEND** — components merged: <N> · blockers: <...>
- **TEST_DEV** — coverage delta: <±X %> · flaky today: <N>
- **QA_ENGINEER** — rejects today: <N> · open review requests: <N>
- **JANITOR** — hotspots reduced: <N> · hotspots new: <N>
- **DEVOPS** — CI red time (min.): <N> · deploys today: <N>
- **SECURITY** — CVE triage: <status> · threat models: <N>
- **DOCS** — doc sessions: <link> · SSOT drift: <yes/no>
- **PRODUCT_OWNER** — sign-offs today: <N> · open acceptance criteria: <N>

## 3. Risks & Carry-Over

From inbox (PENDING > 24 h) and harvester signals:

- [ ] Risk / carry-over — owner — inbox ID

## 4. Tomorrow's Focus (max. 3)

1. ...
2. ...
3. ...

## 5. Weekly Check

- **days_since_last_weekly:** `<N>` (from `cadence.json` / harvester)
- **Hard trigger met:** yes/no — condition: <explanation>
- **Soft-override signals:** <list of applicable signals from `cadence.json.weekly_triggers.soft_override.signals`>
- **Decision:** `weekly_due = true/false`
- **Rationale:** <one-line sentence naming the triggering criterion>

<!-- When weekly_due == true -->
→ Weekly recap was executed as phase 2: [`memory/weekly/YYYY-WW.md`](../../weekly/YYYY-WW.md)
```

## Step 4 — Evaluate the Weekly Trigger Heuristic

Rule (deterministic, from `cadence.json.weekly_triggers`):

```
hard_trigger =
       days_since_last_weekly >= weekly_triggers.hard.max_days_since_last
    OR days_since_last_weekly >= weekly_triggers.hard.min_days_since_last

soft_trigger =
       days_since_last_weekly >= weekly_triggers.soft_override.min_days_for_override
   AND ANY_OF(harvester signals matches weekly_triggers.soft_override.signals)

weekly_due = hard_trigger OR soft_trigger
```

Signals come from the harvester:

| Signal (cadence.json) | Harvester field |
|---|---|
| `hotfix_merged_since_last` | `git.hotfix_merged_today` (plus historical from dailies) |
| `quality_gate_red_streak_gte_2` | `sonar.red_streak_days >= 2` |
| `adr_added_since_last` | `git.adr_added_today` (plus historical) |
| `phase_transition_tag_pushed` | `git.phase_tag_pushed_today` |
| `cve_high_age_days_gte_7` | `security.cve_high_age_days >= 7` |
| `sprint_end_tag_pushed` | `git.sprint_end_tag_today` |

The agent evaluates transparently and writes the deciding trigger into §5 of the daily file.

## Step 5 — Phase 2 (Conditional): Weekly Recap

If `weekly_due == true`, the agent invokes the workflow [`weekly_recap.md`](weekly_recap.md) **in the same run**, with the same harvester data plus the last 5–10 daily files as context.

Output: `memory/weekly/YYYY-WW.md`.

## Step 6 — Update Cadence

```jsonc
{
  "daily": {
    "last_run": "YYYY-MM-DD",
    "last_file": "memory/daily/YYYY-MM-DD.md",
    "runs_since_weekly": <N+1 or reset to 0 when weekly ran>
  },
  "weekly": {
    "last_run": "<YYYY-MM-DD if weekly ran, otherwise unchanged>",
    "last_file": "<path if weekly ran, otherwise unchanged>",
    "last_iso_week": "<YYYY-WW if weekly ran>"
  }
}
```

In shadow mode, the file is only written after human confirmation — then also update `cadence.json`.

## Step 7 — Send Escalations

For every harvester signal that matches the escalation matrix in `roles/14_CHIEF_OF_STAFF.md`, a YAML message is appended to `agent_inbox/<ROLE>.yml`:

```yaml
- id: "daily-signal-YYYY-MM-DD-<slug>"
  from: "CHIEF_OF_STAFF"
  type: "DAILY_SIGNAL"
  payload:
    summary: "<one-line finding>"
    source: "memory/daily/YYYY-MM-DD.md"
    severity: "LOW | MEDIUM | HIGH"
  status: "PENDING"
```

Avoid duplicate escalations — if the same finding is already PENDING in the inbox, only bump the `id` entry.

## Step 8 — Nudge `memory/context.md`

If the daily changes something in the project snapshot (phase, sprint, WIP, known risks, top-5 ADRs), the CHIEF OF STAFF sends an inbox message `type: DAILY_SIGNAL` to `08_DOCS` with a concrete update request for `context.md`. No direct writes there — ownership stays with `08_DOCS`.

## Step 9 — Clean Up

- Harvester JSONs older than `cadence.json.harvester.retention_days` are deleted (`find .agency/memory/daily/ -name "_harvest_*.json" -mtime +30 -delete`).
- Markdowns (`YYYY-MM-DD.md`, `YYYY-WW.md`) **never** deleted — they are the memory.

## Common Mistakes (Anti-Pattern)

- ❌ **Numbers estimated** because the harvester doesn't provide them → `N/A` is correct, estimation is wrong.
- ❌ **Role section invented** because "it must look full" → simply omit empty roles.
- ❌ **Weekly forced** even though the heuristic says `false` → the rule is deterministic; the agent must not override it.
- ❌ **`context.md` written directly** → ownership `08_DOCS`; nudge via inbox.
- ❌ **ADR missed** on cadence change → every shift of trigger values in `cadence.json` is ADR-required (see `roles/14_CHIEF_OF_STAFF.md` RoE 6).

## Manual Invocation (Without Hook/Cron)

```bash
scripts/daily-harvest.sh
# Then invoke Cursor/Claude Code with:
#   "Execute workflows/daily_close_out.md for today. Harvester: memory/daily/_harvest_YYYY-MM-DD.json."
```

## Coupling

- **`cadence.json`** = SSOT for triggers.
- **`weekly_recap.md`** = phase-2 procedure.
- **`14_CHIEF_OF_STAFF`** = execution owner.
- **`08_DOCS`** = owner of the context SSOT, nudged from the daily.
- **Escalations** go through `.agency/agent_inbox/`, not through code reviews.
