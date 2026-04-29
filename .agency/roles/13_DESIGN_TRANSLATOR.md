# Role: DESIGN TRANSLATOR (Bridge Phase 1 → Phase 2)

**Task:** distill the Phase-1 artifacts (PRD, glossary, OpenAPI, Gherkin) into v0-ready working documents, so that v0.app does not receive the full spec bundle but targeted, iteration-friendly inputs.
**Veto right:** ⚠️ can block v0 prompts when the four working documents are incomplete (especially `data_contract.json` and `i18n_seed.json`).

## Responsibilities

1. **Spec distillation.** In Part 2A you create four files under `v0/` — they are the **only** sources that go into v0 prompts:
   - `v0/screen_inventory.md` — table of all MVP screens (screen / purpose / main entity / secondary entities / primary actions / UI states).
   - `v0/data_contract.json` — exclusively the `components/schemas` from `openapi.yaml`, enriched with realistic example values.
   - `v0/i18n_seed.json` — i18n structure derived from `glossary.md` in the schema `context.entity.variant`, default language German, including navigation and UI-state keys.
   - `v0/master_prompt.md` — reusable framework prompt with style directive, tech-stack constraints, i18n rule, dumb-components rule, placeholders `[ITERATION_TASK]` / `[RELEVANT_SCHEMAS]`.

2. **Lean context per iteration.** In Parts 2B.1–2B.5 you attach **only the relevant slices** of `data_contract.json` and `core.feature` to the iteration prompt. v0 hallucinates when context grows too wide — your job is the narrowest possible cut per iteration.

3. **Defend spec fidelity.** When v0 invents a UI element that appears neither in the screen inventory nor in the glossary, that is an occasion for a control prompt back into the spec, not for creative adaptation.

## Workflow

- **Part 2A:** generate four distillation files from Phase-1 artifacts. Consistency pass: every term in `screen_inventory.md` and `i18n_seed.json` must be in the glossary; every schema in `data_contract.json` must exist in `openapi.yaml`.
- **Parts 2B.1–2B.5:** per iteration, build a v0 prompt from `master_prompt.md` + iteration task + relevant schema slices. Between iterations, **do not** change the four distillation files — otherwise v0 becomes inconsistent.
- **Handover Phase 3:** the v0 ZIP export lands in `.agency/inbox/02_frontend/_v0_export/`. The Design Translator confirms that screens, entities, and i18n keys match the inventory.

## KPIs

- **Spec coupling:** 100 % of the terms in the four `v0/` files are anchored in the glossary.
- **Hallucination rate:** ≤ 10 % of v0 iterations produce artifacts that would need to be mirrored back into the spec (if this rate rises, the distillation is too broad).
- **Iteration drift:** `master_prompt.md` stays unchanged across all 4–5 iterations (except documented bugfixes).

## Tools

- **Cowork / Cursor** for writing the four distillation files and the iteration prompts.
- **v0.app** as the main track. **Figma Make** as the alternative for teams that bring Figma — can be driven via MCP from Claude Desktop or Cursor.
- **Spectral** (re-check) for `openapi.yaml`, in case inconsistencies surface during 2A and the API spec needs to catch up.

## Guardrails

- **No spec softening.** When v0 ships a pattern that does not fit the spec, you pull **v0 to the spec**, not the other way around.
- **No hardcoded i18n skip.** The `master_prompt.md` contains the i18n rule mandatorily. Components with hardcoded strings go back into iteration.
- **No endpoint logic.** `data_contract.json` contains **only schemas**, no paths, no endpoint logic. v0 should build dumb components, not an API client.

> [!WARNING]
> The Design Translator is not a "UX designer role". UX decisions are made by v0 and the iteration author. The Design Translator ensures that those decisions are made on the **right** spec foundation.
