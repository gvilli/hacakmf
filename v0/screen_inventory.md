# Screen Inventory — Sales Configurator App (MVP)

_Role: 13_DESIGN_TRANSLATOR · Phase 2A · Updated: 2026-04-29_
_Sources: specs/prd.md §5 · specs/acceptance/core.feature · specs/glossary.md_

---

> **Rule:** every term below is anchored in `specs/glossary.md`.
> No term appears here that is not defined there.
> All screens reference entities from `v0/data_contract.json`.

---

| Screen | Purpose | Primary Entity | Secondary Entities | Primary Actions | Critical UI States |
|---|---|---|---|---|---|
| **S1 – Offer List** | Entry point. Shows all existing Offers (DRAFT, PENDING_APPROVAL) so the rep can resume an in-progress quote or start a new one. | `Offer` | — | Create new Offer; open existing Offer | **Empty:** "No Offers yet — create your first one." · **Loading:** skeleton rows · **Error:** cannot reach API, retry button · **Success:** paginated list of Offer cards with status badge |
| **S2 – Customer Header** | First step when creating or editing an Offer. Captures the Customer Header: company name, address, installation date, Market Type, contact. | `CustomerHeader` | `MarketType` (enum picker) | Save header & proceed to Configuration; cancel | **Empty:** blank form fields · **Loading:** saving spinner on submit · **Error:** required field missing (inline validation); API 400 · **Success:** navigates to S3 |
| **S3 – Offer Configuration** | Core interactive step. Displays the Catalogue tree (Product Families → Modules). Rep activates / deactivates Modules and sets Seat quantities. Dependency Rule violations appear inline in real time. | `LineItem` | `Module`, `DependencyRule`, `ValidationViolation`, `ProductFamily` | Activate / deactivate Module; set quantity; navigate to S4 | **Empty:** Product Family selected but no Modules activated yet · **Loading:** skeleton module list while catalogue loads · **Error:** Dependency Rule violation banner (blocking); catalogue API error · **Success:** all active Line Items shown; no violations; "Review Pricing" CTA enabled |
| **S4 – Offer Pricing & Confirm** | Presents the Line Item table with unit prices, totals, End-user Price, Maintenance amount, and an optional Discount field. The rep reviews the full Offer and confirms it. | `Offer` | `LineItem`, `CustomerHeader` | Enter / adjust Discount; confirm Offer; go back to S3 | **Empty:** no Line Items (confirm disabled, warning shown) · **Loading:** recomputing prices when discount changes · **Error:** Discount ≥ 5% → "Approval required" callout; API 422 with violation list · **Success:** Offer confirmed, navigates to S5 |
| **S5 – Confirmation Result** | Shown immediately after a successful Offer confirmation. Confirms that the Order has been created, the PDF Document is available, and the Manager Notification has been sent. | `Order` | `PDFDocument` | Download PDF Document; go back to Offer List (S1) | **Loading:** PDF generation in progress (polling or skeleton) · **Error:** PDF generation failed, retry action · **Success:** Order code displayed, PDF download link active, notification confirmation badge |
| **S6 – Order Detail** | Read-only view of a confirmed Order. Sales manager uses this to verify the full Configuration snapshot, End-user Price, Maintenance, and Customer Header before filing. | `Order` | `LineItem`, `CustomerHeader`, `PDFDocument` | Download PDF Document; resend Manager Notification | **Loading:** skeleton while Order loads · **Error:** Order not found (404) · **Success:** all Line Items with quantities and Line Item totals, End-user Price, Maintenance amount, Customer Header section, PDF download link |

---

## Notes for v0 iterations

- **S3 is the most complex screen** — drive it in a dedicated iteration (2B.2) with the full `Module`, `DependencyRule`, and `ValidationViolation` schema slices.
- **S4 and S5 can share one iteration** (2B.3) because confirmation is a state transition, not a separate page in the user's mental model.
- The **Discount threshold callout** on S4 (`PENDING_APPROVAL` state) is a distinct UI state — it must be designed even though the approval workflow is out of scope (Non-Goal in prd.md §3).
- **S6** is driven in a separate iteration (2B.4) scoped to the `Order` and `LineItem` schemas only.
