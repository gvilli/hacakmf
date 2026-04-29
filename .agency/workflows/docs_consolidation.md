# 📚 Documentation Consolidation (the "Gardener" Workflow)

**Goal:** prevent documentation sprawl ("overgrowth") and fragmentation. In fast-growing projects, countless small `README.md` or `.md` files emerge that overlap in content or become outdated. This workflow establishes a regular pruning and consolidation of the knowledge base.

## 1. The "Docs Gardener" Role

Documentation is like a garden. If you do not tend it, it gets overgrown.

- Every sprint (or at least once a month), a team member (or e.g. the role `08_DOCS`) takes on the role of the "gardener".
- The pure authoring of docs happens continuously across all developers (e.g. as part of `definition_of_done.md`). _Consolidation_, however, requires a dedicated focus session.

## 2. The Consolidation Cycle (Audit)

### A. Identify Sprawl

Scan the documentation directories (e.g. `/docs`, `/memory`, `README.md` in sub-packages) once a month (or initially).
Look for:

- **Duplicates:** is the setup guide sitting in three different places?
- **Micro-Docs:** are there files with fewer than 10 lines that should really be a paragraph inside a larger document?
- **Orphans:** documents referring to features that have long since been deleted.

### B. "Folding" (Consolidation)

- **Merge:** take 3–4 separate Markdown files on the same topic (e.g. `dhl_api.md`, `dpd_api.md`, `shipping.md`) and consolidate them into a central master document (`shipping_integrations.md`), structured by unambiguous headings.
- **The Power of Links:** use Markdown links sensibly. Instead of copying text, link to the master document.
- **Single Source of Truth (SSOT):** ensure that core concepts (such as architectural decisions) exist in _one_ place only. All other places must only link.

### C. The Deprecation Protocol (the Tombstone)

Do not simply delete docs without comment. When you clean up old, outdated documents:

- Create a subfolder `_archive` or `deprecated/`.
- Add a clear banner at the top of the old document:

  ```markdown
  > [!WARNING]
  > **DEPRECATED (YYYY-MM-DD):** this document is outdated.
  > The current documentation lives here: [New Document](./master_doc.md)
  ```

- This prevents confusion for anyone who still has old links bookmarked, while preserving historical knowledge in case it is needed again.

## 3. Tool Integration ("Tools as the Truth" for Docs)

As with code review, the CI tools are the incorruptible truth for documentation too. A PR may only be merged when the docs build is green as well.

- [ ] **`markdownlint` (structure):** ensures that all Markdown files are formally correct (e.g. clean list nesting, consistent heading levels).
- [ ] **`lychee` (the link checker):** the most important guard against overgrowth. `lychee` checks every build for "dead links" (404 errors). If a new or old document refers to a deleted or moved file, the pipeline fails mandatorily.
- [ ] **`CSpell` (spelling):** a code-aware spell checker to preserve professional tone and prevent typos in method names or concepts.
- **Pre-commit hooks:** it is mandatory to run these tools (e.g. via `Husky` or `Lefthook`) locally before every commit to keep broken docs structures out of the review cycle in the first place.

_(Note: if you use Notion/Confluence instead of `.md` files, the architectural principles under point 2 stay identical, but the technical linters no longer apply.)_
