# Project Context — Sales Configurator App

_Last updated: 2026-04-29_
_Owner: Matteo Freddi (matteo.freddi@veroproject.it)_

This file captures all work produced during the discovery session on 2026-04-29. It is the running export of decisions, source material, and open questions so anything we've done can be carried into the next session or shared with the team.

---

## 1. Discovery Q&A

### Q1 — Core task of the app
**Answer:** Help commercial people (sales reps) configure product options and modules while they are on-site at the customer.

### Q2 — Target audience and their benefit
**Audience:** Sales reps and sales managers.

**Today's pain:** They currently have to write the configuration into an Excel file by hand.

**Benefits of the new app:**
1. Immediate feedback the moment a configuration is completed.
2. Immediate notification to the sales manager when the order is confirmed.

### Q3 — Single observable success criterion
A sales rep can complete a full order at the customer — activating all required modules and verifying cross-dependencies between products — in **under 5 minutes**. At the end of the process, the rep receives a **PDF of the order**, and the **same PDF is automatically emailed to the manager for approval**.

---

## 2. North Star (final, two sentences)

> A small app that lets commercial people configure product options and modules directly at the customer, so that sales reps and sales managers get immediate feedback when a configuration is completed and an instant notification when the order is confirmed. The app is done when a sales rep can complete a full order at the customer — activating all modules and verifying cross-dependencies — in under 5 minutes, receiving a PDF of the order at the end of the process while the same PDF is automatically emailed to the manager for approval.

Stored at: `specs/north_star.md`

---

## 3. Implicit functional requirements derived from the North Star

These are not yet validated with you — they're derived from your answers and listed here so we can confirm or correct them in the next session.

- Product catalogue with **modules** that can be activated/deactivated per product.
- **Cross-dependency engine** that validates combinations of modules/products in real time (the "immediate feedback" benefit).
- Order assembly flow optimised for completion **in under 5 minutes** on whatever device the rep uses at the customer site (likely tablet/laptop — to be confirmed).
- **PDF generation** of the final order.
- **Email delivery** of the PDF to the assigned sales manager, with an approval workflow hook.
- **Manager notification channel** when an order is confirmed (email at minimum; possibly in-app as well — to be confirmed).
- Replacement (or eventual deprecation) of the current **Excel-based workflow**.

---

## 4. Open questions for the next session

1. **Domain for public-artefacts research** — your last message contained the literal placeholder `[DOMAIN_SHORT]`. Best guess: CPQ (Configure-Price-Quote) for B2B sales. Need confirmation, ideally with industry vertical (e.g., industrial machinery, telecom, automotive, software licensing, furniture, etc.).
2. **Project folder access** — the folder `\\wsl.localhost\Ubuntu\home\mulettodev1\hacakmf` lives on WSL and cannot be mounted via the Cowork directory picker (UNC paths unsupported). Workaround: copy the folder under a Windows path (e.g., `C:\Users\matteo.freddi\Documents\hacakmf`) and re-share it.
3. **Target device(s)** — tablet, laptop, phone, all of the above? Affects the 5-minute success criterion.
4. **Online vs. offline** — does the rep always have connectivity at the customer site, or do we need an offline-capable configurator?
5. **Authentication / user management** — how are reps and managers identified? SSO? Existing CRM/ERP integration?
6. **Source of product & module data** — is there an existing master catalogue (PIM, ERP, spreadsheet) that the app must read from?
7. **Approval workflow detail** — does manager approval gate order submission to ERP, or is the email purely informational?

---

## 5. Status of pending requests

### Request: Scan project folder for source material
**Status:** Blocked.
**Reason:** WSL/UNC path could not be mounted (`\\wsl.localhost\Ubuntu\home\mulettodev1\hacakmf`).
**Next step:** User to copy the folder to a Windows path and re-share it, or provide an alternative Windows path.

### Request: Web search for public artefacts in `[DOMAIN_SHORT]`
**Status:** Blocked.
**Reason:** Domain placeholder was not filled in.
**Next step:** User to specify the actual domain (industry/vertical) so the search can target the right OpenAPI specs, help-centre content, GitHub repos, and trade forums.

---

## 6. Files produced this session

- `specs/north_star.md` — final two-sentence north star.
- `specs/context.md` — this file.

---

## 7. Repository conventions noticed

From `CLAUDE.md` at the repository root:
- The Single Source of Truth for AI agents in this repo is `AGENTS.md`.
- Project state lives in `.agency/memory/context.md`.
- Architectural laws (Laws 1–9, non-negotiable) live in `.agency/rules/architectural_laws.md`.
- Roles are under `.agency/roles/`, workflows under `.agency/workflows/`.

These were noted but **not yet read** in this session. They should be loaded at the start of the next working session before any implementation work begins.
