# Plan 4B — Backend Service Layer: Endpoint → Test Matrix

Source: `specs/openapi.yaml` (all 32 paths) + 2 missing endpoints flagged in `specs/acceptance/core.feature`.

---

## Endpoint → Test Matrix

| Endpoint | Service method | Domain rules | Unit test cases | Integration test cases | Fixtures |
|---|---|---|---|---|---|
| **GET /product-families** | `catalogue_service.list_product_families()` | Pure read; no auth | Returns `[]` when table empty; returns all rows | `200` array of ProductFamily; seeded rows visible | `db_session` |
| **POST /product-families** | `catalogue_service.create_product_family(body)` | `code` unique; `name` required | Raises 400 if name missing; raises 422 if code duplicate; returns created entity | `201` with id; `400` missing name; `422` duplicate code | `db_session` |
| **GET /product-families/{id}** | `catalogue_service.get_product_family(id)` | Must exist | Raises 404 if id unknown | `200`; `404` | `db_session`, `product_family` |
| **PUT /product-families/{id}** | `catalogue_service.update_product_family(id, body)` | Must exist; code unique among others | Raises 404; raises 422 on code collision; updates all fields | `200` updated; `404`; `422` code collision | `db_session`, `product_family` |
| **DELETE /product-families/{id}** | `catalogue_service.delete_product_family(id)` | Must exist; cascades to Modules | Raises 404; cascade deletes child modules | `204`; `404`; child modules absent after delete | `db_session`, `product_family`, `module` |
| **GET /modules** | `catalogue_service.list_modules(productFamilyId?)` | Optional filter | Returns all; returns filtered subset; `[]` when none | `200` unfiltered; `200` filtered by familyId | `db_session`, `product_family`, `module_ess`, `module_bom` |
| **POST /modules** | `catalogue_service.create_module(body)` | `code` unique; `productFamilyId` must exist; `listPrice ≥ 0` | Raises 422 unknown family; raises 422 duplicate code; raises 400 negative price; creates | `201`; `400` missing code; `422` unknown family; `422` duplicate code | `db_session`, `product_family` |
| **GET /modules/{id}** | `catalogue_service.get_module(id)` | Must exist | Raises 404 | `200`; `404` | `db_session`, `module` |
| **PUT /modules/{id}** | `catalogue_service.update_module(id, body)` | Must exist; code unique among others; family must exist; `listPrice ≥ 0` | Raises 404; raises 422 code collision; raises 400 negative price | `200` updated; `404`; `422` | `db_session`, `module`, `product_family` |
| **DELETE /modules/{id}** | `catalogue_service.delete_module(id)` | Must exist | Raises 404; removes | `204`; `404` | `db_session`, `module` |
| **GET /dependency-rules** | `catalogue_service.list_dependency_rules(triggerModuleId?)` | Optional filter | Returns all; returns filtered | `200` unfiltered; `200` filtered | `db_session`, `dependency_rule` |
| **POST /dependency-rules** | `catalogue_service.create_dependency_rule(body)` | `triggerModuleId` must exist; `targetModuleId` must exist if provided; `ruleType` is enum | Raises 422 unknown trigger; raises 422 unknown target; creates | `201`; `400` missing ruleType; `422` unknown module | `db_session`, `module_ess`, `module_bom` |
| **GET /dependency-rules/{id}** | `catalogue_service.get_dependency_rule(id)` | Must exist | Raises 404 | `200`; `404` | `db_session`, `dependency_rule` |
| **PUT /dependency-rules/{id}** | `catalogue_service.update_dependency_rule(id, body)` | Must exist; modules must exist if provided | Raises 404; updates | `200`; `404`; `422` | `db_session`, `dependency_rule` |
| **DELETE /dependency-rules/{id}** | `catalogue_service.delete_dependency_rule(id)` | Must exist | Raises 404; removes | `204`; `404` | `db_session`, `dependency_rule` |
| **GET /offers** | `offer_service.list_offers(status?)` | Optional filter; reverse-chrono order | Returns `[]` when none; filtered by status; ordered by `updatedAt` desc | `200` array; `200` filtered; `[]` (not 404) when empty | `db_session`, `draft_offer`, `pending_offer` |
| **POST /offers** | `offer_service.create_offer(body)` | Status=DRAFT; `offerCode` auto-generated (`AP-YYYY-WP-NNN`); `discountPct` defaults 0; `maintenanceMonths` = months from installationDate to Dec 31; `endUserPrice`=0 (no items yet) | offerCode format matches regex; status is DRAFT; maintenanceMonths correct for Jun install (=7); defaults applied | `201`; `400` missing `customerHeader`; `400` missing required header fields | `db_session` |
| **GET /offers/{offerId}** | `offer_service.get_offer(id)` | Must exist; includes lineItems + validationViolations | Raises 404; returns full offer with nested items | `200` full Offer; `404` | `db_session`, `draft_offer_with_items` |
| **PUT /offers/{offerId}** | `offer_service.update_offer(id, body)` | Only DRAFT editable (422 if CONFIRMED/PENDING_APPROVAL); recomputes `endUserPrice` on discountPct change; recomputes `maintenanceAmount`+`maintenanceMonths` on installationDate change | Raises 404; raises 422 if not DRAFT; endUserPrice recomputed correctly; maintenanceAmount recomputed correctly | `200` with recomputed prices; `404`; `422` if CONFIRMED; `400` invalid field | `db_session`, `draft_offer`, `confirmed_offer` |
| **DELETE /offers/{offerId}** | `offer_service.delete_offer(id)` | Only DRAFT deletable (422 otherwise); must exist | Raises 404; raises 422 if not DRAFT; deletes | `204`; `404`; `422` if CONFIRMED | `db_session`, `draft_offer`, `confirmed_offer` |
| **GET /offers/{offerId}/line-items** | `offer_service.list_line_items(offer_id)` | Offer must exist | Raises 404 if offer missing; returns items | `200` array; `404` | `db_session`, `draft_offer_with_items` |
| **POST /offers/{offerId}/line-items** | `offer_service.add_line_item(offer_id, body)` | Module must exist in Catalogue (422 if absent — **Scenario 5**); offer must be DRAFT; `listPrice` snapshot at selection time; `lineTotal = listPrice × quantity`; recomputes Offer `endUserPrice`+`maintenanceAmount`; re-evaluates DependencyRules → updates `validationViolations` | Raises 422 absent module; raises 422 offer not DRAFT; listPrice snapshotted; lineTotal computed; endUserPrice updated; validationViolations updated after add | `201` LineItem; Offer endUserPrice updated; `404` offer; `422` absent module (**Scenario 5**); `422` offer not DRAFT | `db_session`, `draft_offer`, `module_ess`, `module_bom`, `dependency_rule_stampista` |
| **PUT /offers/{offerId}/line-items/{itemId}** | `offer_service.update_line_item(offer_id, item_id, body)` | Offer+item must exist; offer must be DRAFT; recomputes lineTotal, endUserPrice; re-evaluates DependencyRules | Raises 404; raises 422 if not DRAFT; lineTotal recomputed; DependencyRules re-evaluated | `200`; `404`; `422` not DRAFT | `db_session`, `draft_offer_with_items` |
| **DELETE /offers/{offerId}/line-items/{itemId}** | `offer_service.delete_line_item(offer_id, item_id)` | Offer+item must exist; recomputes Offer prices after removal | Raises 404; endUserPrice recomputed after removal | `204`; `404` | `db_session`, `draft_offer_with_items` |
| **POST /offers/{offerId}/validate** | `offer_service.validate_offer(offer_id)` | Runs all DependencyRules; populates `validationViolations`; does **not** change status; always `200` (violations are in body, not HTTP 422) | Empty violations when config valid; violations populated when WPL-BOM missing for STAMPISTA; REQUIRES / EXCLUDES rules each tested | `200` Offer with violations (Scenario 2 setup); `200` empty violations (Scenario 1 setup); `404` | `db_session`, `draft_offer_with_items`, `dependency_rule_stampista` |
| **POST /offers/{offerId}/confirm** | `offer_service.confirm_offer(offer_id)` — **most complex** | **[DR-1]** DependencyRule violation → 422 with violations list (**Scenario 2**); **[DR-2]** `discountPct < 5%` → CONFIRMED + create Order (**Scenario 1**); **[DR-3]** `discountPct ≥ 5%` → PENDING_APPROVAL, no Order (**Scenario 3**); **[DR-4]** Offer must be DRAFT; **[DR-5]** Order = immutable snapshot; **[DR-6]** triggers PDF generation; **[DR-7]** triggers Manager Notification | 3% discount → returns Order; 5% discount → PENDING_APPROVAL, no Order; missing WPL-BOM STAMPISTA → 422 with violation; already CONFIRMED → 422; endUserPrice = sum(lineTotal)×(1−disc/100); maintenanceAmount = totalListPrice×0.18×months/12 | `201` Order (**Scenario 1**); `422` violations (**Scenario 2**); Offer PENDING_APPROVAL (**Scenario 3**); `404`; `422` already CONFIRMED | `db_session`, `draft_offer_with_items`, `dependency_rule_stampista`, `discount_threshold_5pct` |
| **POST /offers/{offerId}/approve-discount** ⚠️ _missing from openapi.yaml_ | `offer_service.approve_discount(offer_id)` | Offer must be PENDING_APPROVAL (422 otherwise); transitions to CONFIRMED; creates Order; triggers PDF + notification (**Scenario 4**) | Raises 422 if not PENDING_APPROVAL; creates Order; Order has correct endUserPrice with approved discount; notification sent | Offer status CONFIRMED; Order visible; pdfUrl + notifiedAt set; `422` if not PENDING_APPROVAL | `db_session`, `pending_approval_offer_with_items` |
| **POST /offers/{offerId}/reject-discount** ⚠️ _missing from openapi.yaml_ | `offer_service.reject_discount(offer_id)` | Offer must be PENDING_APPROVAL (422 otherwise); transitions back to DRAFT; config unchanged; no Order created (**Scenario 6**) | Raises 422 if not PENDING_APPROVAL; status returns to DRAFT; lineItems unchanged | Offer DRAFT; lineItems count unchanged; no Order in GET /orders; `422` if not PENDING_APPROVAL | `db_session`, `pending_approval_offer_with_items` |
| **GET /orders** | `order_service.list_orders(status?)` | Reverse-chrono; optional filter | Returns `[]` when none; filtered by status; ordered by `confirmedAt` desc | `200` array; `200` filtered; `[]` when none | `db_session`, `confirmed_order`, `notified_order` |
| **GET /orders/{orderId}** | `order_service.get_order(id)` | Must exist; returns immutable snapshot with all lineItems | Raises 404; returns complete Order | `200` full Order (**Scenario 7**); `404` | `db_session`, `confirmed_order` |
| **GET /orders/{orderId}/pdf** | `order_service.get_order_pdf(id)` | Must exist; 422 if status is CONFIRMED (PDF not ready yet); 200 binary when PDF_GENERATED or NOTIFIED | Raises 404; raises 422 if PDF not ready; returns bytes | `200` PDF binary; `404`; `422` PDF not ready | `db_session`, `notified_order`, `confirmed_order_no_pdf` |
| **POST /orders/{orderId}/notify** | `order_service.resend_notification(id)` | Idempotent; updates `notifiedAt` on each call; order must exist | Updates notifiedAt; safe to call N times; raises 404 | `200` updated Order; `notifiedAt` changes on second call; `404` | `db_session`, `confirmed_order` |

---

## Fixture catalogue

| Fixture | Scope | Description |
|---|---|---|
| `db_session` | function | Fresh in-memory SQLite, Alembic-migrated, rolled back after each test |
| `client` | function | `TestClient(app)` wrapping the FastAPI ASGI app |
| `product_family` | function | One seeded `WORKPLAN_SOLUTIONS` ProductFamily |
| `module_ess` | function | `WPL-ESS` module, listPrice 6 050, linked to `product_family` |
| `module_bom` | function | `WPL-BOM` module, listPrice 2 850, linked to `product_family` |
| `dependency_rule_stampista` | function | REQUIRES rule: STAMPISTA market type → WPL-BOM |
| `discount_threshold_5pct` | function | App-settings override: threshold = 5 % |
| `draft_offer` | function | DRAFT Offer, Gallicchio Stampi Srl, STAMPISTA, installationDate 2025-06-01 |
| `draft_offer_with_items` | function | `draft_offer` + WPL-ESS + WPL-BOM line items |
| `pending_approval_offer_with_items` | function | PENDING_APPROVAL offer (5 % discount applied then confirmed) + items |
| `confirmed_offer` | function | CONFIRMED offer (already transitioned) |
| `confirmed_order` | function | Order in CONFIRMED state, pdfUrl null |
| `notified_order` | function | Order in NOTIFIED state, pdfUrl set, notifiedAt set |
| `confirmed_order_no_pdf` | function | Order in CONFIRMED state (PDF generation not yet run) |

---

## Notes

- ⚠️ `approve-discount` and `reject-discount` are **not in openapi.yaml** — add them before Phase 3 implementation (ADR-0005 follow-up).
- `confirm_offer` is the critical path — covers DR-1 through DR-7, maps to BDD Scenarios 1, 2, 3.
- `maintenanceMonths` boundary: `totalListPrice × 0.18 × maintenanceMonths / 12`. Pinned by Scenario 8 (install 2025-05-01 → 7 months → 934.50 = 8900 × 0.18 × 7/12). Exact rule: count installation month + remaining months to December inclusive.
- All error responses use RFC 7807 `application/problem+json` (`ProblemDetails` schema).
