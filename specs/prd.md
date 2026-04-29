# Product Requirements Document — Sales Configurator App

_Phase 1 · Owner: 09_PRODUCT_OWNER · Updated: 2026-04-29_
_Sources: `specs/north_star.md` · `research/findings.md` · `specs/glossary.md`_

---

## 1. North Star

A small app that lets commercial people configure product options and modules directly at the customer, so that sales reps and sales managers get immediate feedback when a configuration is completed and an instant notification when the order is confirmed. The app is done when a sales rep can complete a full order at the customer — activating all modules and verifying cross-dependencies — in under 5 minutes, receiving a PDF of the order at the end of the process while the same PDF is automatically emailed to the manager for approval.

---

## 2. In Scope

- **Catalogue browser** — Product Families (WORKPLAN Solutions, Workxplore 3D, Quick Monitor), their Modules, List Prices, and Dependency Rules, managed in a structured catalogue.
- **Guided Configuration** — real-time Dependency Rule enforcement as the rep activates or deactivates Modules; violations block Offer confirmation.
- **Customer Header capture** — company name, address, installation date, Market Type, and contact fields per Offer.
- **Pricing computation** — automatic End-user Price and Maintenance calculation per Line Item and for the Offer total; optional Discount field with a configurable approval threshold (default 5%): discounts below the threshold confirm immediately; discounts at or above it require manager authorisation before the Order is confirmed.
- **Delivery** — PDF Document generation on Order confirmation and Manager Notification via email.

---

## 3. Non-Goals

- **No ERP write-back** — ERP integration is explicitly deferred to a future phase; the PDF Document is the only output artefact. No Order data is pushed to any external system.
- **No in-app approval workflow** — the manager cannot approve or reject an Order inside the app; Manager Notification is email + PDF only, with no reply or status tracked.
- **No authentication or user management** — the app will not verify rep or manager identity; access control is out of scope for Phase 1.
- **No offline mode** — the app requires connectivity at the customer site; no local caching or sync mechanism is built.
- **No discount approval UI** — when a Discount meets or exceeds the threshold, the app requests approval via the existing Manager Notification channel (email); there is no dedicated in-app approval screen or approval-status tracking within the app.

---

## 4. Success Metrics

1. **Time-to-Order ≤ 5 min** — a sales rep completes a full Offer (blank Offer → confirmed Order → PDF Document received) in under five minutes, measured end-to-end in a QA walkthrough on both target form factors: laptop and mobile.
2. **Zero line-item discrepancy** — every Line Item, End-user Price, and Maintenance value in the PDF Document matches the saved Configuration exactly, verified by automated test against a reference Order fixture.

---

## 5. Core Flows

**Flow 1 — Configure a WORKPLAN Offer and confirm the Order**
- **Actor:** Sales rep · **Trigger:** Rep opens a new blank Offer on-site with the customer.
- **Steps:** (1) Rep fills in the Customer Header, selecting Market Type. (2) Rep selects the WORKPLAN Solutions Product Family → Base License is auto-activated as the first Line Item. (3) Rep activates Modules and sets Seat count; Dependency Rules validate each change in real time. (4) Rep enters optional Discount; End-user Price and Maintenance recompute immediately. (5) Rep confirms → Offer becomes an Order.
- **Success:** PDF Document is generated; Manager Notification is sent; rep holds the PDF within the 5-minute window.
- **Failure:** One or more Dependency Rules are violated → Offer confirmation is blocked; each violation is surfaced to the rep before resubmission.

**Flow 2 — Add Quick Monitor to an in-progress Offer**
- **Actor:** Sales rep · **Trigger:** Customer requests CNC machine interconnection during the Configuration session.
- **Steps:** (1) Rep selects the Quick Monitor Product Family within the open Offer. (2) Rep picks the CNC-type Module matching the customer's machines. (3) Rep enters machine count → QM-INTMA Line Item quantity is auto-set to match. (4) Dependency Rule for Fagor fires if QM-FAG is selected, requiring VP-INFAG. (5) End-user Price and Maintenance update to include Quick Monitor Line Items.
- **Success:** Quick Monitor Line Items appear in the Offer summary and in the PDF Document.
- **Failure:** Machine count is missing → Dependency Rule blocks confirmation; rep is prompted to enter the count before proceeding.

**Flow 3 — Manager receives the Order notification**
- **Actor:** Sales manager · **Trigger:** Manager Notification email arrives after the rep confirms an Order.
- **Steps:** (1) Manager receives the email with the PDF Document attached. (2) Manager reviews Line Items, End-user Price, Maintenance, and Customer Header in the PDF. (3) No in-app action is available or required in Phase 1.
- **Success:** Manager holds the complete PDF within minutes of Order confirmation; no manual forwarding by the rep is needed.
- **Failure:** Email delivery fails → rep is alerted; rep can resend the Manager Notification or forward the PDF manually.

---

## 6. Open Questions

_All questions resolved as of 2026-04-29. No open items remain._

| # | Question | Resolution |
|---|---|---|
| Q1 | Discount control — cap and approval? | Discounts < 5% (configurable threshold) confirm immediately; ≥ 5% require manager authorisation. `[F3.8]` |
| Q2 | Market Type — fixed list or free text? | Fixed enumeration; Dependency Rules may be keyed to it automatically. `[F3.9]` |
| Q3 | Offer code — app-generated or manual? | Automatically generated by the app. `[F3.10]` |
