---
name: hotfix-triage
description: Execute the emergency hotfix protocol when a production incident is declared. Guides through triage, minimal-diff fix, break-glass peer review, safe deployment with rollback, 30-minute monitoring, and the mandatory post-mortem. Use when the user mentions production outage, code red, hotfix, emergency, server down, customers blocked, or prod incident.
---

# Hotfix Triage

Owner role: **`06_DEVOPS`** (execution); `00_ARCHITECT` (approval); `07_SECURITY` (if security-related).
SSOT: [`.agency/workflows/emergency_hotfix.md`](../../../.agency/workflows/emergency_hotfix.md).

## When to Use

Trigger on:

- "production is down", "server 500s", "customers can't log in"
- "we need a hotfix", "declare Code Red"
- "revert the last release"

## The 10-Minute Triage Protocol

```
Hotfix Triage Progress:
- [ ] Incident acknowledged (timestamp UTC)
- [ ] Blast radius identified (users/revenue/data)
- [ ] Code Red declared via inbox → ARCHITECT + DEVOPS
- [ ] DoD relaxation scope agreed (tests deferred? how long?)
- [ ] Branch hotfix/YYYY-MM-DD-<slug> created
- [ ] Minimal-diff fix committed (no refactor, no cleanup)
- [ ] Peer-review OR break-glass log entry
- [ ] Rollback plan confirmed
- [ ] Deployed (migrations first if any)
- [ ] 30-minute hypercare window started
- [ ] Post-mortem scheduled (within 48h)
```

## Step 1 — Declare Code Red

Write **immediately** (even before investigating the root cause):

```yaml
- id: "cr-<YYYY-MM-DD-HHMM>"
  from: "<REPORTER_ROLE>"
  to: "ARCHITECT"
  type: "CODE_RED"
  payload:
    severity: "CRITICAL | HIGH"
    affected_service: "<api|frontend|payments|...>"
    user_impact: "<one sentence>"
    first_detected_utc: "<timestamp>"
    incident_commander: "<ROLE>"
  status: "PENDING"
```

CC `DEVOPS`. If security-related, CC `SECURITY` as well.

## Step 2 — Scope the Relaxation

The DoD may be relaxed, **not** abandoned. Agree and record:

| DoD item | Relaxed? | Deferred to |
|---|---|---|
| Coverage ≥ 70 % on new code | ✅ | next sprint |
| Plan file | ❌ — must exist even if 3 lines | — |
| SonarQube green | ❌ — mandatory | — |
| Contract tests | ✅ | next sprint |
| ADR (if arch affected) | ❌ — mandatory | — |
| Post-mortem | ❌ — mandatory within 48h | — |

## Step 3 — Minimal-Diff Fix

Rules for the fix commit:

- One problem, one commit.
- **No refactorings.** No variable renames. No "while we're at it" cleanups.
- **No architectural law violations.** If the fastest fix breaks a law, stop and file an ADR first.
- Diff should be ≤ 50 LOC. Bigger = wrong approach, bigger = requires formal plan.

```bash
git checkout -b hotfix/$(date +%F)-<short-slug>
# ... minimal edits ...
git commit -m "fix(<area>): <one-line root cause> — Code Red cr-<ID>"
```

## Step 4 — Peer Review or Break-Glass

**Normal path:** at least one peer or `QA_ENGINEER` reviews through the inbox, response time target < 15 min.

**Break-glass path** (use only if no reviewer reachable within 15 min):

- Author performs documented self-review (`git diff` with written rationale).
- `DEVOPS` gives explicit green light in the Code-Red thread.
- The break-glass event is logged in `memory/_meta/break_glass_log.md` with timestamp, reason, and reviewer-absence evidence.

## Step 5 — Deploy Safely

Follow `workflows/release_management.md` §4 in compressed form:

1. **Migrations first** if any (must be backward-compatible).
2. **Flip via rolling update**, observe health checks.
3. **In-field verification**: hit the affected path with a synthetic check (not the real user).
4. **Rollback command ready** in the shell, not just in your head:
   ```bash
   # copy-paste ready before deployment starts
   git revert <hotfix-SHA> && <redeploy command>
   ```

## Step 6 — Hypercare (30 Minutes Minimum)

Watch in real time:

- Error rate (5xx) — target: back to baseline within 5 min.
- Latency p95 — no new regression.
- Business KPI most affected by the bug (login success, checkout conversion, ...).
- Customer-facing channels (support queue, status page).

If any indicator stays red after 15 min → execute rollback. Never "let's wait a bit longer".

## Step 7 — Post-Mortem (within 48h)

Write to `memory/post_mortems/YYYY-MM-DD-<slug>.md`. Template:

```markdown
# Post-Mortem — <incident slug>

- **Incident ID:** cr-<ID>
- **Severity:** CRITICAL | HIGH
- **Duration:** <minutes until resolved>
- **User impact:** <scope + numbers>
- **Commander:** <ROLE>

## Timeline (UTC)
- HH:MM first detection
- HH:MM Code Red declared
- HH:MM fix committed
- HH:MM deployed
- HH:MM baseline restored

## Root Cause
<technical cause, one paragraph>

## Why the tests did not catch it
<honest answer; "no test existed" is valid but generates a follow-up ticket>

## Action Items (tracked as tickets)
- [ ] TECH-DEBT-<N>: add missing test — owner <ROLE> — due <sprint>
- [ ] MON-<N>: add alert on <metric> — owner DEVOPS — due <sprint>
- [ ] ADR if architectural — owner ARCHITECT

## Blameless Notes
<what went well; what would have helped>
```

## Anti-Patterns

- ❌ **"Quick fix directly on main"** — always go through a `hotfix/*` branch.
- ❌ **Skipping the post-mortem because "we're busy"** — a hotfix without a post-mortem is not done.
- ❌ **Refactoring inside the hotfix** — ships twice the risk.
- ❌ **Deploying without the rollback command on screen** — panic will delete it from memory.
- ❌ **Silent break-glass** — every bypass event is logged, or it did not happen.

## Related

- `.cursor/skills/adr-new` — for law-breaking emergency decisions.
- `.cursor/skills/pr-draft` — hotfix PR still follows the template (§9 references Code Red).
- `.cursor/skills/release-checklist` — hypercare section overlaps.
