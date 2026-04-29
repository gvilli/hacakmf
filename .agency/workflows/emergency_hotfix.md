# 🚨 Emergency Hotfix Protocol

**Goal:** structured, safe, and fast action when critical production errors occur (e.g. server down, data loss), without endangering the overall architecture long-term.

This "fast path" workflow simulates day-to-day operations and the tension between developer reaction speed and QA's quality demands.

## 1. Triage & Alerting (the first 10 minutes)

- **Identification:** which service is affected? Are users / customers acutely blocked?
- **Architect Inbox:** send a message via `.agency/agent_inbox/` to the `ARCHITECT` and, if needed, `DEVOPS` to declare "Code Red".
- **Bypass permission:** a hotfix may interrupt the regular sprint plan. **Exception:** `rules/definition_of_done.md` (DoD) may be **temporarily relaxed** for the duration of the fix (e.g. "tests will follow in the next sprint").

## 2. The Fix (Execution)

- Create a branch `hotfix/YYYY-MM-DD-short-description`.
- The fix must be isolated and as minimal as possible. **No refactorings during a hotfix!**
- **Architecture check:** the fix must not fundamentally violate `rules/architectural_laws.md`.

## 3. Deployment & Validation

- **Safety First:** is there a rollback strategy if the hotfix makes things worse?
- **Peer Review:** at least one other developer or the `QA_ENGINEER` must look over the code via the inbox. If no one is available, the "break-glass" policy applies (self-review + direct deployment once `DEVOPS` gives the green light).
- **Monitoring:** after merging into main, the system must be actively monitored for regressions for 30 minutes (logs, metrics).

## 4. Mandatory Post-Mortem (Mandatory Follow-Up)

- **A post-mortem is mandatory after every emergency hotfix!**
- **Goal:** find root cause and prevent future incidents.
- **Process:**
  - Why did the error occur? (e.g. "third-party API change was not caught")
  - Why was it not found during testing? (e.g. "mock in the test did not reflect reality")
  - **Action Items:** create tickets in the backlog (technical debt, missing tests, improve alerting).

> [!CAUTION]
> Whoever skips the post-mortem has not closed the hotfix. Technical debt from hotfixes must be paid down with priority, otherwise the system will collapse long-term.
