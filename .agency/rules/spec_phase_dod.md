# Definition of Done — Phase 1 (Spec Phase)

This contract governs the transition from the **discovery/spec phase** (Phase 1) into the **UI phase** (Phase 2). Without full fulfillment, no line of v0 code, no `v0` prompt, and no backend scaffold may come into existence.

> The `ARCHITECT` approves. The `PRODUCT_OWNER` signs off on the business scope. The `QA_ENGINEER` signs off on completeness.

## 1. The 7 Mandatory Artifacts

The following files must exist in the repo and each meet the minimum criteria.

### 1.1 `specs/north_star.md`

- [ ] Exactly **two sentences**: sentence 1 describes the target user + the concrete benefit; sentence 2 names the hardest constraint.
- [ ] Contains **no** technology words (no DB, no framework, no UI-library name).

### 1.2 `research/sources.md`

- [ ] At least **5 entries**, split into *internal* (your own documents, interview notes, tickets) and *external* (competitors, public articles, standards).
- [ ] Every entry: link or file path + one-line purpose ("What for?").

### 1.3 `research/findings.md`

- [ ] Exactly **three sections**: *what are competitors doing*, *where do users feel friction*, *how do users speak*.
- [ ] **Every statement** carries an evidence anchor (URL, ticket ID, file:line). Statements without an anchor are struck.
- [ ] Max length: one A4 page. More is a symptom of missing distillation.
- [ ] Owner: `11_DOMAIN_RESEARCHER`.

### 1.4 `specs/glossary.md`

- [ ] Contains a **Mermaid context map diagram** (≥ 2 bounded contexts, at least one relationship between them).
- [ ] **10–15 terms** with: definition (one sentence), bounded context, deliberately rejected synonyms.
- [ ] Mermaid block is syntactically valid (rendering test).

### 1.5 `specs/prd.md`

- [ ] Sections: *scope*, *out of scope*, *3 core flows*, *open questions* (≥ 3).
- [ ] Scope references exclusively terms from `glossary.md`.
- [ ] Owner: `09_PRODUCT_OWNER` (content) + `11_DOMAIN_RESEARCHER` (language).

### 1.6 `specs/openapi.yaml`

- [ ] Contains all endpoints of the 3 core flows (happy + relevant error cases).
- [ ] `components/schemas` complete — every entity mentioned in the flow is also modeled as a schema.
- [ ] Spectral lint **green** (`npx @stoplight/spectral-cli lint specs/openapi.yaml`).

### 1.7 `specs/acceptance/core.feature`

- [ ] **At least 2 scenarios**: a happy path + a realistic negative path.
- [ ] **No implementation details** (no "the system calls the database", no SQL, no framework word).
- [ ] Vocabulary exclusively from `glossary.md`. Unknown terms break the DoD.
- [ ] Owner: `12_BDD_ANALYST`.

## 2. Stretch Goal (Nice to Have, Not a Blocker)

- [ ] Red contract-test stubs under `backend/tests/contract/`, generated via `pytest-bdd --generate-missing` from `core.feature`.

## 3. Sign-Off Chain

1. **Author sign-off:** the respective role (`11_DOMAIN_RESEARCHER`, `09_PRODUCT_OWNER`, `00_ARCHITECT`, `12_BDD_ANALYST`) acknowledges its artifact in `memory/decisions.md` as *Phase 1 released*.
2. **QA sign-off:** `04_QA_ENGINEER` spot-checks the seven artifacts against the criteria above and sets the final tick.
3. **PO sign-off:** `09_PRODUCT_OWNER` confirms in `memory/decisions.md`: *Phase-1 scope confirmed, Phase 2 may start.*

## 4. Commit Tag

After sign-off:

```bash
git tag phase1-spec-frozen
git push --tags
```

From this tag onward, changes to the 7 artifacts are considered **ADR-required** (`memory/decisions.md`). This protects the spec against creeping erosion in later phases.

> [!CAUTION]
> "90 % are done, we'll write the Gherkin scenarios in Phase 5 later" means: **Phase 1 is NOT DONE**. There is no 90 % phase close. Without a green spec, there is no v0.
