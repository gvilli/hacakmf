# Project Context — Single Source of Truth

> **Single Source of Truth** for the **current** project state. Every non-trivial change starts here.
> **Owner:** `08_DOCS` (curator) · **Update cycle:** at every daily close-out and every ADR, at minimum · **Form:** terse; avoid prose.

## 0. Last Updated

- **Date:** 2026-04-29
- **By:** `00_ARCHITECT` (`claude-sonnet-4-6`)
- **Reason:** Phase-Transition — Phase 1 frozen, Phase 2 begins

## 1. Project Snapshot

| Field | Value |
|---|---|
| **Phase** | `Phase 2 (UI)` |
| **Phase tag** | `phase1-spec-frozen @ e3860af7` ✅ |
| **Current sprint** | `N/A` |
| **North-Star status** | ✅ green — `specs/north_star.md` |
| **Quality Gate (SonarQube)** | `N/A` |
| **CI status (main)** | `N/A` |
| **Coverage backend / frontend** | `N/A` / `N/A` |

## 2. Active WIP (Work in Progress)

| Task / Branch | Role(s) | Status | Blocker |
|---|---|---|---|
| Phase 2 kickoff: v0-ready UI package | `13_DESIGN_TRANSLATOR` | Not started | — |
| Add `POST /offers/{id}/approve-discount` + `reject-discount` to OpenAPI | `00_ARCHITECT` | Not started | — |

## 3. Recent Decisions (Top 5 ADRs)

Chronologically descending, pointer to `memory/decisions.md`.

- **ADR-0005** — Phase 1 (Spec) Frozen — Sales Configurator App — `2026-04-29` — `accepted`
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

## 6. Phase Artifacts

<details>
<summary>Phase 1 (Spec) — FROZEN ✅ — tag <code>phase1-spec-frozen @ e3860af7</code> — signed off 2026-04-29</summary>

- [x] `specs/north_star.md`
- [x] `research/sources.md` (10 entries)
- [x] `research/findings.md` (3 sections, evidence anchors [F1.1]–[F3.10])
- [x] `specs/glossary.md` (Mermaid 3-context map + 15 terms)
- [x] `specs/prd.md` (scope, out-of-scope, 3 core flows, 5 questions resolved)
- [x] `specs/openapi.yaml` (Spectral green — 0 errors, 0 warnings)
- [x] `specs/acceptance/core.feature` (8 scenarios: 2 happy, 6 negative/edge)

</details>

**Phase 2 (UI) Artifacts** — checklist TBD by `13_DESIGN_TRANSLATOR`

## 7. Cadence State (Meta)

- **Last daily close-out:** `—` (see `memory/_meta/cadence.json` → `daily.last_run`)
- **Last weekly recap:** `—` (see `memory/_meta/cadence.json` → `weekly.last_run`)
- **Active ritual:** **only** the daily (EOD) — the weekly recap is phase 2 of the same run whenever the heuristic in `cadence.json.weekly_triggers` fires.
- **Shadow mode:** currently `active = true` until `2026-05-08` — no automatic writes, proposals only.
- **SOPs:** [`workflows/daily_close_out.md`](../workflows/daily_close_out.md) · [`workflows/weekly_recap.md`](../workflows/weekly_recap.md)
- **Owner:** [`14_CHIEF_OF_STAFF`](../roles/14_CHIEF_OF_STAFF.md)

---

> **Maintenance rule:** this file is not a history — only the **current** state. Everything past goes to `memory/decisions.md` (ADRs) or `memory/daily/` (dailies). If this file goes longer than 7 days without an update, the blueprint is considered **stale** — `08_DOCS` gets an inbox entry.
