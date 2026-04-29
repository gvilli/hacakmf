# Project Context — Single Source of Truth

> **Single Source of Truth** for the **current** project state. Every non-trivial change starts here.
> **Owner:** `08_DOCS` (curator) · **Update cycle:** at every daily close-out and every ADR, at minimum · **Form:** terse; avoid prose.

## 0. Last Updated

- **Date:** YYYY-MM-DD
- **By:** `<ROLE>` (`<initials or agent ID>`)
- **Reason:** `<Daily Close-Out | ADR | Phase-Transition | Manual>`

## 1. Project Snapshot

| Field | Value |
|---|---|
| **Phase** | `Phase 1 (Spec)` / `Phase 2 (UI)` / `Phase 3 (Backend)` / `Phase 4 (Integrate)` / `Phase 5 (Harden)` |
| **Phase tag** | `phase1-spec-frozen` set? yes/no |
| **Current sprint** | `Sprint X (start – end)` or `N/A` |
| **North-Star status** | Two-sentence goal picture green/red, path: `specs/north_star.md` |
| **Quality Gate (SonarQube)** | `PASS` / `ERROR` / `N/A` |
| **CI status (main)** | `green` / `red` / `N/A` |
| **Coverage backend / frontend** | `XX%` / `YY%` |

## 2. Active WIP (Work in Progress)

| Task / Branch | Role(s) | Status | Blocker |
|---|---|---|---|
| `feature/…` | `BACKEND` + `TEST_DEV` | Plan / Implementation / Review | — |
| `refactor/…` | `JANITOR` | Pinning tests / Refactor / Metric delta | — |

## 3. Recent Decisions (Top 5 ADRs)

Chronologically descending, pointer to `memory/decisions.md`.

- **ADR-0004** — project skills layer (`.cursor/skills/*`) as third agent-guidance tier — `2026-04-24` — `accepted`
- **ADR-0003** — rolling weekly as phase 2 of the daily (no fixed day) + `14_CHIEF_OF_STAFF` role + shadow-mode default — `2026-04-24` — `accepted`
- **ADR-0002** — Law 9 (complexity budget) + `.cursor/rules/*.mdc` enforcement — `2026-04-24` — `accepted`
- **ADR-0001** — two-layer architecture for agent guidance (AGENTS.md + `.cursor/rules/`) — `2026-04-24` — `accepted`

## 4. Known Risks

| Risk | Impact | Owner | Mitigation |
|---|---|---|---|
| Example: SonarQube Quality Gate red on `backend/services/pricing.py` | HIGH | `JANITOR` | `REFACTOR_PROPOSAL` in inbox, sprint slot reserved |
| Example: HIGH CVE in `cryptography` (open for 3 days) | HIGH | `SECURITY` | `CVE_TRIAGE` inbox open |

## 5. Open Questions (Decision Backlog)

- [ ] Question — addressee (`ROLE`) — deadline — context/link

## 6. Phase Artifacts (Phase 1 Checklist)

As long as phase 1 is active — green/red:

- [ ] `specs/north_star.md`
- [ ] `research/sources.md` (≥ 5 entries, internal/external)
- [ ] `research/findings.md` (3 sections, evidence anchors)
- [ ] `specs/glossary.md` (Mermaid context map + 10–15 terms)
- [ ] `specs/prd.md` (scope, out-of-scope, 3 core flows, ≥3 open questions)
- [ ] `specs/openapi.yaml` (Spectral green)
- [ ] `specs/acceptance/core.feature` (happy + negative)

## 7. Cadence State (Meta)

- **Last daily close-out:** `—` (see `memory/_meta/cadence.json` → `daily.last_run`)
- **Last weekly recap:** `—` (see `memory/_meta/cadence.json` → `weekly.last_run`)
- **Active ritual:** **only** the daily (EOD) — the weekly recap is phase 2 of the same run whenever the heuristic in `cadence.json.weekly_triggers` fires.
- **Shadow mode:** currently `active = true` until `2026-05-08` — no automatic writes, proposals only.
- **SOPs:** [`workflows/daily_close_out.md`](../workflows/daily_close_out.md) · [`workflows/weekly_recap.md`](../workflows/weekly_recap.md)
- **Owner:** [`14_CHIEF_OF_STAFF`](../roles/14_CHIEF_OF_STAFF.md)

---

> **Maintenance rule:** this file is not a history — only the **current** state. Everything past goes to `memory/decisions.md` (ADRs) or `memory/daily/` (dailies). If this file goes longer than 7 days without an update, the blueprint is considered **stale** — `08_DOCS` gets an inbox entry.
