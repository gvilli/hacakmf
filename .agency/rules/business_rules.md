# Business Rules (Template)

This file defines the **non-negotiable business rules**. These rules drive architecture and tests.

## Format

Every rule should have an ID, a title, and a description.

### BR-001: [Example] Data Sovereignty

- **Rule:** data must never be physically deleted ("soft delete").
- **Rationale:** audit requirements and recoverability.
- **Tech impact:** all tables need `deleted_at`; queries must filter.

### BR-002: [Example] Multi-Tenancy

- **Rule:** a user must never see another tenant's data.
- **Rationale:** privacy and security.
- **Tech impact:** `tenant_id` on all tables, Row Level Security (RLS), or middleware checks.

### BR-003: [Example] Currency

- **Rule:** all monetary amounts are calculated with 4 decimal places but displayed with 2.
- **Rationale:** minimize rounding differences.
- **Tech impact:** `DECIMAL(19,4)` in DB, `Money` class in code.

---

_Add your project-specific business rules here._
