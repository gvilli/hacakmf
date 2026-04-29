# core.feature — Core Flow #1: Configure and confirm an Offer
#
# Role: 12_BDD_ANALYST
# Sources: specs/prd.md §5 Core Flow #1 · specs/openapi.yaml · specs/glossary.md
# Language rule: every domain word is a glossary.md term or its documented synonym.
# Implementation rule: no line refers to storage, internal calls, or framework details.
# Error codes: 422 maps to components/responses/422UnprocessableEntity in openapi.yaml.

Feature: Configure and confirm an Offer
  As a Sales rep
  I want to build a Configuration for a customer and confirm it as an Order
  So that I receive a PDF Document and the Sales manager receives a Manager Notification

  # Background describes pre-existing Catalogue state visible to any API client.
  # It does NOT describe how that state was created (no seeding, no procedures).
  Background:
    Given the Catalogue contains the WORKPLAN Solutions Product Family
    And the Catalogue contains a Module "WPL-ESS" identified as the Base License with a List Price of 6050 EUR
    And the Catalogue contains a Module "WPL-BOM" with a List Price of 2850 EUR
    And a Dependency Rule exists that requires Module "WPL-BOM" whenever the Offer's Market Type is "STAMPISTA"
    And the Discount approval threshold is configured at 5 percent

  # ── Scenario 1: Happy path ────────────────────────────────────────────────
  # The Sales rep builds a complete, rule-compliant Configuration and confirms
  # the Offer. Every observable output must be verifiable by an API client.

  Scenario: Sales rep confirms a rule-compliant Offer and receives a PDF Document
    Given a DRAFT Offer exists with Customer Header:
      | Field            | Value                  |
      | Company name     | Gallicchio Stampi Srl  |
      | Market Type      | STAMPISTA              |
      | Installation date| 2025-06-01             |
    And the Offer's Configuration contains the following Line Items:
      | Module Code | Quantity |
      | WPL-ESS     | 1        |
      | WPL-BOM     | 1        |
    And the Offer has a Discount of 3 percent
    When the Sales rep confirms the Offer
    Then a new Order is visible to the API client
    And the Order carries the same offer code as the source Offer
    And the Order status is "CONFIRMED"
    And the Order's End-user Price equals the sum of all Line Item totals reduced by the 3 percent Discount
    And the Order's Maintenance amount equals 18 percent of the total List Price pro-rated for the months remaining until 31 December
    And a PDF Document is available for the Order
    And a Manager Notification containing the PDF Document is sent

  # ── Scenario 2: Negative path — Dependency Rule violation ─────────────────
  # The most common real-world error: the Sales rep omits WPL-BOM for a
  # STAMPISTA customer. The Offer must not confirm, and every omission must be
  # named explicitly so the rep can correct it without guessing.

  Scenario: Sales rep cannot confirm an Offer that violates a Dependency Rule
    Given a DRAFT Offer exists with Customer Header:
      | Field            | Value                  |
      | Company name     | Gallicchio Stampi Srl  |
      | Market Type      | STAMPISTA              |
      | Installation date| 2025-06-01             |
    And the Offer's Configuration contains the following Line Items:
      | Module Code | Quantity |
      | WPL-ESS     | 1        |
    But the Offer's Configuration does NOT contain a Line Item for Module "WPL-BOM"
    When the Sales rep confirms the Offer
    Then the API client receives a 422 response
    And the response body contains a Dependency Rule violation for Module "WPL-BOM"
    And the violation message states that Module "WPL-BOM" is required for Market Type "STAMPISTA"
    And the Offer status remains "DRAFT"
    And no Order is visible to the API client
    And no PDF Document is generated
    And no Manager Notification is sent

  # ── Scenario 3: Negative path — Discount above approval threshold ─────────
  # Second most common real-world error: the Sales rep sets a Discount at or
  # above the threshold without expecting the approval gate to fire.
  # Observable: the Offer does NOT become CONFIRMED and no Order appears yet.

  Scenario: Offer with Discount at or above the approval threshold is not immediately confirmed
    Given a DRAFT Offer exists with Customer Header:
      | Field            | Value                  |
      | Company name     | Gallicchio Stampi Srl  |
      | Market Type      | STAMPISTA              |
      | Installation date| 2025-06-01             |
    And the Offer's Configuration contains the following Line Items:
      | Module Code | Quantity |
      | WPL-ESS     | 1        |
      | WPL-BOM     | 1        |
    And the Offer has a Discount of 5 percent
    When the Sales rep confirms the Offer
    Then the Offer status becomes "PENDING_APPROVAL"
    And no Order is visible to the API client
    And a Manager Notification is sent to request approval for the Discount

  # ── Scenario 4: Discount approval ────────────────────────────────────────
  # The Sales manager approves the pending Discount via the link in the
  # Manager Notification. The Offer then follows the normal confirmation path.
  #
  # ⚠ ARCHITECT NOTE: this scenario implies a state-transition endpoint
  # POST /offers/{offerId}/approve-discount that is NOT yet in openapi.yaml.
  # Add it before Phase 2 begins.

  Scenario: Sales manager approves a pending Discount and Order is created
    Given a PENDING_APPROVAL Offer exists with Customer Header:
      | Field            | Value                  |
      | Company name     | Gallicchio Stampi Srl  |
      | Market Type      | STAMPISTA              |
      | Installation date| 2025-06-01             |
    And the Offer's Configuration contains the following Line Items:
      | Module Code | Quantity |
      | WPL-ESS     | 1        |
      | WPL-BOM     | 1        |
    And the Offer has a Discount of 5 percent
    When the Sales manager approves the Discount
    Then the Offer status becomes "CONFIRMED"
    And a new Order is visible to the API client with the same offer code
    And the Order's End-user Price reflects the approved 5 percent Discount
    And a PDF Document is generated for the Order
    And a Manager Notification containing the PDF Document is sent

  # ── Scenario 5: Dismissed Module ─────────────────────────────────────────
  # A Module that has been removed from the Catalogue can no longer be added
  # to an Offer. The Offer Configuration must remain unchanged.
  # "Dismissed Module" = a Module absent from the Catalogue.
  # Observable: the API client receives a 422; the Offer is not modified.

  Scenario: Sales rep cannot add a Line Item for a Module absent from the Catalogue
    Given a DRAFT Offer exists with Customer Header:
      | Field            | Value                  |
      | Company name     | Gallicchio Stampi Srl  |
      | Market Type      | STAMPISTA              |
      | Installation date| 2025-06-01             |
    And the Offer's Configuration contains a Line Item for Module "WPL-ESS" with quantity 1
    And Module "WPL-SM" is NOT present in the Catalogue
    When the Sales rep adds a Line Item for Module "WPL-SM"
    Then the API client receives a 422 response
    And the response body states that Module "WPL-SM" is not available in the Catalogue
    And the Offer's Configuration still contains exactly one Line Item

  # ── Scenario 6: Discount refusal ─────────────────────────────────────────
  # The Sales manager refuses the Discount. The Offer returns to DRAFT so the
  # Sales rep can lower the Discount and re-confirm without losing the
  # Configuration.
  #
  # ⚠ ARCHITECT NOTE: this scenario implies a state-transition endpoint
  # POST /offers/{offerId}/reject-discount that is NOT yet in openapi.yaml.
  # Add it before Phase 2 begins.

  Scenario: Sales manager refuses a Discount and Offer returns to DRAFT
    Given a PENDING_APPROVAL Offer exists with Customer Header:
      | Field            | Value                  |
      | Company name     | Gallicchio Stampi Srl  |
      | Market Type      | STAMPISTA              |
      | Installation date| 2025-06-01             |
    And the Offer's Configuration contains the following Line Items:
      | Module Code | Quantity |
      | WPL-ESS     | 1        |
      | WPL-BOM     | 1        |
    And the Offer has a Discount of 5 percent
    When the Sales manager refuses the Discount
    Then the Offer status returns to "DRAFT"
    And the Offer's Configuration is unchanged
    And the Offer's Line Items are unchanged
    And no Order is visible to the API client
    And no PDF Document is generated

  # ── Scenario 7: Sales manager reviews the Order ───────────────────────────
  # After receiving the Manager Notification the Sales manager views the full
  # Order to verify its content before filing it.
  # Maps to: GET /orders/{orderId} and GET /orders/{orderId}/pdf in openapi.yaml.

  Scenario: Sales manager views all Order details after receiving a Manager Notification
    Given a confirmed Order exists with offer code "AP-2025-WP-042"
    And the Order's Customer Header identifies "Gallicchio Stampi Srl" with Market Type "STAMPISTA"
    And the Order's Configuration snapshot contains the following Line Items:
      | Module Code | Quantity | Line Item total |
      | WPL-ESS     | 1        | 6050.00 EUR     |
      | WPL-BOM     | 1        | 2850.00 EUR     |
    And a Manager Notification has been sent for the Order
    When the Sales manager views the Order
    Then the Sales manager can see all Line Items with their quantities and Line Item totals
    And the Sales manager can see the End-user Price for the Order
    And the Sales manager can see the Maintenance amount for the Order
    And the Sales manager can see the Customer Header including Market Type
    And a PDF Document is available for download

  # ── Scenario 8: Maintenance computation ──────────────────────────────────
  # The Maintenance amount on the Offer is observable immediately after Line
  # Items are added. This scenario pins the business rule:
  #   Maintenance = total List Price × 18% × (months after installation to 31 Dec / 12)
  # Concrete instance: installation 2025-05-01 → 7 months (Jun–Dec)
  #   (6050 + 2850) × 0.18 × 7/12 = 8900 × 0.105 = 934.50 EUR

  Scenario: Maintenance amount reflects 18% of total List Price pro-rated to December 31
    Given a DRAFT Offer exists with Customer Header:
      | Field            | Value      |
      | Company name     | Test Co    |
      | Market Type      | STAMPISTA  |
      | Installation date| 2025-05-01 |
    And the Offer's Configuration contains the following Line Items:
      | Module Code | Quantity | List Price  |
      | WPL-ESS     | 1        | 6050.00 EUR |
      | WPL-BOM     | 1        | 2850.00 EUR |
    When the Sales rep views the Offer
    Then the Offer's Maintenance amount is 934.50 EUR
    And the Offer's End-user Price equals 8900.00 EUR
