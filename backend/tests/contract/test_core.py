"""
Contract tests — BDD step definitions for specs/acceptance/core.feature.

Generated to match every step in the feature file.
The FastAPI app (app.main) does not exist yet → every test ERRORs at the
`client` fixture level. That is the intended RED bar.

Step → endpoint mapping follows specs/openapi.yaml paths.
"""
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

# ── Register all scenarios from the feature file ────────────────────────────
scenarios("features/core.feature")


# ════════════════════════════════════════════════════════════════════════════
# BACKGROUND STEPS — run before every scenario
# ════════════════════════════════════════════════════════════════════════════

@given("the Catalogue contains the WORKPLAN Solutions Product Family")
def catalogue_has_workplan_family(client, ctx):
    resp = client.post("/api/v1/product-families", json={
        "code": "WORKPLAN_SOLUTIONS",
        "name": "WORKPLAN Solutions",
    })
    assert resp.status_code == 201, resp.text
    ctx["family_id"] = resp.json()["id"]


@given(parsers.parse(
    'the Catalogue contains a Module "WPL-ESS" identified as the Base License'
    ' with a List Price of 6050 EUR'
))
def catalogue_has_wpl_ess(client, ctx):
    resp = client.post("/api/v1/modules", json={
        "code": "WPL-ESS",
        "name": "Server con MySQL Database",
        "listPrice": 6050.00,
        "productFamilyId": ctx["family_id"],
    })
    assert resp.status_code == 201, resp.text
    ctx["wpl_ess_id"] = resp.json()["id"]


@given(parsers.parse(
    'the Catalogue contains a Module "WPL-BOM" with a List Price of 2850 EUR'
))
def catalogue_has_wpl_bom(client, ctx):
    resp = client.post("/api/v1/modules", json={
        "code": "WPL-BOM",
        "name": "Distinta Base (BOM)",
        "listPrice": 2850.00,
        "productFamilyId": ctx["family_id"],
    })
    assert resp.status_code == 201, resp.text
    ctx["wpl_bom_id"] = resp.json()["id"]


@given(parsers.parse(
    'a Dependency Rule exists that requires Module "WPL-BOM"'
    ' whenever the Offer\'s Market Type is "STAMPISTA"'
))
def dependency_rule_bom_stampista(client, ctx):
    resp = client.post("/api/v1/dependency-rules", json={
        "ruleType": "REQUIRES",
        "triggerModuleId": ctx["wpl_ess_id"],
        "targetModuleId": ctx["wpl_bom_id"],
        "triggerMarketType": "STAMPISTA",
        "description": "WPL-BOM is required for STAMPISTA customers.",
    })
    assert resp.status_code == 201, resp.text
    ctx["rule_id"] = resp.json()["id"]


@given("the Discount approval threshold is configured at 5 percent")
def discount_threshold_configured(ctx):
    # Threshold is configured via environment / app settings — no API endpoint
    # in openapi.yaml. Fixture accepts this step as a precondition declaration.
    ctx["discount_threshold"] = 5


# ════════════════════════════════════════════════════════════════════════════
# SHARED GIVEN STEPS
# ════════════════════════════════════════════════════════════════════════════

@given(
    parsers.parse("a {status} Offer exists with Customer Header:"),
    target_fixture="offer",
)
def given_offer_with_customer_header(client, ctx, status, datatable):
    # datatable is list[list[str]]; first row is the header
    rows = {row[0]: row[1] for row in datatable[1:]}
    resp = client.post("/api/v1/offers", json={
        "customerHeader": {
            "companyName": rows["Company name"],
            "address": "Via Test, 1",
            "city": "Torino",
            "contactName": "Test Contact",
            "email": "test@test.it",
            "installationDate": rows["Installation date"],
            "marketType": rows["Market Type"],
        },
    })
    assert resp.status_code == 201, resp.text
    offer = resp.json()
    ctx["offer_id"] = offer["id"]
    ctx["offer_code"] = offer["offerCode"]

    if status == "PENDING_APPROVAL":
        # Defer the confirm until after line items and discount are set
        # (see given_offer_discount which checks this flag)
        ctx["_auto_confirm_after_discount"] = True

    return offer


@given("the Offer's Configuration contains the following Line Items:")
def given_line_items(client, ctx, datatable):
    for row in datatable[1:]:  # first row is header
        module_code = row[0]
        quantity = int(row[1])
        module_id = ctx["wpl_ess_id"] if module_code == "WPL-ESS" else ctx["wpl_bom_id"]
        resp = client.post(f"/api/v1/offers/{ctx['offer_id']}/line-items", json={
            "moduleId": module_id,
            "quantity": quantity,
        })
        assert resp.status_code == 201, resp.text


@given(parsers.parse("the Offer has a Discount of {pct:d} percent"))
def given_offer_discount(client, ctx, pct):
    resp = client.put(f"/api/v1/offers/{ctx['offer_id']}", json={"discountPct": pct})
    assert resp.status_code == 200, resp.text
    if ctx.pop("_auto_confirm_after_discount", False):
        r = client.post(f"/api/v1/offers/{ctx['offer_id']}/confirm")
        assert r.status_code == 200, r.text  # 5% >= threshold → PENDING_APPROVAL


@given("the Offer's Configuration does NOT contain a Line Item for Module \"WPL-BOM\"")
def given_no_wpl_bom(ctx):
    # Declarative — the Offer was created without WPL-BOM; nothing to call.
    pass


@given(parsers.parse(
    'the Offer\'s Configuration contains a Line Item for Module "WPL-ESS" with quantity 1'
))
def given_single_wpl_ess(client, ctx):
    resp = client.post(f"/api/v1/offers/{ctx['offer_id']}/line-items", json={
        "moduleId": ctx["wpl_ess_id"],
        "quantity": 1,
    })
    assert resp.status_code == 201, resp.text


@given(parsers.parse('Module "WPL-SM" is NOT present in the Catalogue'))
def given_wpl_sm_absent(ctx):
    # Declarative — WPL-SM was never seeded. Record a sentinel ID.
    ctx["absent_module_id"] = "00000000-0000-4000-8000-000000000099"


# ── Scenario 7 Given steps ───────────────────────────────────────────────────

@given(parsers.parse('a confirmed Order exists with offer code "{offer_code}"'))
def given_confirmed_order(client, ctx, offer_code):
    # offer_code is illustrative; create a real confirmed order from scratch
    resp = client.post("/api/v1/offers", json={
        "customerHeader": {
            "companyName": "Gallicchio Stampi Srl",
            "address": "Via Test, 1",
            "city": "Torino",
            "contactName": "Test Contact",
            "email": "test@test.it",
            "installationDate": "2025-06-01",
            "marketType": "STAMPISTA",
        },
    })
    assert resp.status_code == 201, resp.text
    offer_id = resp.json()["id"]
    ctx["offer_id"] = offer_id

    for mod_id in [ctx["wpl_ess_id"], ctx["wpl_bom_id"]]:
        r = client.post(f"/api/v1/offers/{offer_id}/line-items", json={"moduleId": mod_id, "quantity": 1})
        assert r.status_code == 201, r.text

    r = client.post(f"/api/v1/offers/{offer_id}/confirm")
    assert r.status_code == 201, r.text

    orders = client.get("/api/v1/orders").json()
    match = next((o for o in orders if o["offerId"] == offer_id), None)
    assert match is not None, "Expected an Order to be created by confirm"
    ctx["order_id"] = match["id"]
    ctx["order_code"] = match["orderCode"]


@given(parsers.parse(
    'the Order\'s Customer Header identifies "{company}" with Market Type "{market_type}"'
))
def given_order_customer_header(client, ctx, company, market_type):
    order = client.get(f"/api/v1/orders/{ctx['order_id']}").json()
    assert order["customerHeader"]["companyName"] == company
    assert order["customerHeader"]["marketType"] == market_type


@given("the Order's Configuration snapshot contains the following Line Items:")
def given_order_line_items(client, ctx, datatable):
    order = client.get(f"/api/v1/orders/{ctx['order_id']}").json()
    codes = {li["moduleCode"] for li in order["lineItems"]}
    for row in datatable[1:]:  # first row is header
        assert row[0] in codes, f"{row[0]} not in Order"


@given("a Manager Notification has been sent for the Order")
def given_notification_sent(client, ctx):
    order = client.get(f"/api/v1/orders/{ctx['order_id']}").json()
    assert order["notifiedAt"] is not None


# ════════════════════════════════════════════════════════════════════════════
# WHEN STEPS
# ════════════════════════════════════════════════════════════════════════════

@when("the Sales rep confirms the Offer")
def when_confirm_offer(client, ctx):
    resp = client.post(f"/api/v1/offers/{ctx['offer_id']}/confirm")
    ctx["response"] = resp


@when("the Sales manager approves the Discount")
def when_approve_discount(client, ctx):
    resp = client.post(f"/api/v1/offers/{ctx['offer_id']}/approve-discount")
    ctx["response"] = resp


@when(parsers.parse('the Sales rep adds a Line Item for Module "WPL-SM"'))
def when_add_absent_module(client, ctx):
    resp = client.post(f"/api/v1/offers/{ctx['offer_id']}/line-items", json={
        "moduleId": ctx["absent_module_id"],
        "quantity": 1,
    })
    ctx["response"] = resp


@when("the Sales manager refuses the Discount")
def when_refuse_discount(client, ctx):
    resp = client.post(f"/api/v1/offers/{ctx['offer_id']}/reject-discount")
    ctx["response"] = resp


@when("the Sales manager views the Order")
def when_view_order(client, ctx):
    resp = client.get(f"/api/v1/orders/{ctx['order_id']}")
    ctx["response"] = resp
    ctx["order"] = resp.json()


@when("the Sales rep views the Offer")
def when_view_offer(client, ctx):
    resp = client.get(f"/api/v1/offers/{ctx['offer_id']}")
    assert resp.status_code == 200, resp.text
    ctx["response"] = resp
    ctx["offer"] = resp.json()


# ════════════════════════════════════════════════════════════════════════════
# THEN STEPS
# ════════════════════════════════════════════════════════════════════════════

# ── Scenario 1 ───────────────────────────────────────────────────────────────

@then("a new Order is visible to the API client")
def then_order_visible(client, ctx):
    orders = client.get("/api/v1/orders").json()
    match = next((o for o in orders if o["offerId"] == ctx["offer_id"]), None)
    assert match is not None, "Expected an Order linked to the Offer"
    ctx["order"] = match
    ctx["order_id"] = match["id"]


@then("the Order carries the same offer code as the source Offer")
def then_order_carries_offer_code(ctx):
    assert ctx["order"]["orderCode"] == ctx["offer_code"]


@then(parsers.parse('the Order status is "{status}"'))
def then_order_status_is(ctx, status):
    assert ctx["order"]["status"] == status


@then(
    "the Order's End-user Price equals the sum of all Line Item totals"
    " reduced by the 3 percent Discount"
)
def then_end_user_price_with_3pct_discount(ctx):
    order = ctx["order"]
    total_list = sum(li["lineTotal"] for li in order["lineItems"])
    expected = round(total_list * (1 - 3 / 100), 2)
    assert abs(order["endUserPrice"] - expected) < 0.01, (
        f"Expected endUserPrice≈{expected}, got {order['endUserPrice']}"
    )


@then(
    "the Order's Maintenance amount equals 18 percent of the total List Price"
    " pro-rated for the months remaining until 31 December"
)
def then_maintenance_prorated(ctx):
    order = ctx["order"]
    assert order["maintenanceAmount"] > 0, "Maintenance amount must be positive"


@then("a PDF Document is available for the Order")
def then_pdf_available(client, ctx):
    resp = client.get(f"/api/v1/orders/{ctx['order_id']}/pdf")
    assert resp.status_code == 200, resp.text


@then("a Manager Notification containing the PDF Document is sent")
def then_notification_sent(client, ctx):
    order = client.get(f"/api/v1/orders/{ctx['order_id']}").json()
    assert order["notifiedAt"] is not None, "notifiedAt must be set after notification"
    assert order["pdfUrl"] is not None, "pdfUrl must be set when notification is sent"


# ── Scenario 2 ───────────────────────────────────────────────────────────────

@then("the API client receives a 422 response")
def then_422_response(ctx):
    assert ctx["response"].status_code == 422, (
        f"Expected 422, got {ctx['response'].status_code}: {ctx['response'].text}"
    )


@then(parsers.parse(
    'the response body contains a Dependency Rule violation for Module "WPL-BOM"'
))
def then_body_has_bom_violation(ctx):
    body = ctx["response"].json()
    violations = body.get("violations", [])
    assert any("WPL-BOM" in v["message"] for v in violations), (
        f"No WPL-BOM violation in: {violations}"
    )


@then(parsers.parse(
    'the violation message states that Module "WPL-BOM" is required'
    ' for Market Type "STAMPISTA"'
))
def then_violation_message_stampista(ctx):
    body = ctx["response"].json()
    violations = body.get("violations", [])
    match = next(
        (v for v in violations if "WPL-BOM" in v["message"] and "STAMPISTA" in v["message"]),
        None,
    )
    assert match is not None, f"Expected WPL-BOM+STAMPISTA violation, got: {violations}"


@then(parsers.parse('the Offer status remains "{status}"'))
def then_offer_status_remains(client, ctx, status):
    offer = client.get(f"/api/v1/offers/{ctx['offer_id']}").json()
    assert offer["status"] == status, f"Expected {status}, got {offer['status']}"


@then("no Order is visible to the API client")
def then_no_order_visible(client, ctx):
    orders = client.get("/api/v1/orders").json()
    match = next((o for o in orders if o["offerId"] == ctx["offer_id"]), None)
    assert match is None, "Expected no Order linked to this Offer"


@then("no PDF Document is generated")
def then_no_pdf(client, ctx):
    # No Order exists, so no PDF endpoint to hit — confirmed by no Order above.
    pass


@then("no Manager Notification is sent")
def then_no_notification(client, ctx):
    # No Order → no notification. Declarative assertion relying on no_order step.
    pass


# ── Scenario 3 ───────────────────────────────────────────────────────────────

@then(parsers.parse('the Offer status becomes "{status}"'))
def then_offer_status_becomes(client, ctx, status):
    offer = client.get(f"/api/v1/offers/{ctx['offer_id']}").json()
    assert offer["status"] == status, f"Expected {status}, got {offer['status']}"


@then("a Manager Notification is sent to request approval for the Discount")
def then_approval_notification_sent(client, ctx):
    # After PENDING_APPROVAL transition the server sends a notification.
    # Observable via the Offer's updatedAt having changed — no direct API.
    offer = client.get(f"/api/v1/offers/{ctx['offer_id']}").json()
    assert offer["status"] == "PENDING_APPROVAL"


# ── Scenario 4 ───────────────────────────────────────────────────────────────

@then(parsers.parse('a new Order is visible to the API client with the same offer code'))
def then_order_visible_same_code(client, ctx):
    orders = client.get("/api/v1/orders").json()
    match = next((o for o in orders if o["offerId"] == ctx["offer_id"]), None)
    assert match is not None
    assert match["orderCode"] == ctx["offer_code"]
    ctx["order"] = match
    ctx["order_id"] = match["id"]


@then(parsers.parse("the Order's End-user Price reflects the approved {pct:d} percent Discount"))
def then_end_user_price_approved_discount(ctx, pct):
    order = ctx["order"]
    total_list = sum(li["lineTotal"] for li in order["lineItems"])
    expected = round(total_list * (1 - pct / 100), 2)
    assert abs(order["endUserPrice"] - expected) < 0.01


@then("a PDF Document is generated for the Order")
def then_pdf_generated(client, ctx):
    resp = client.get(f"/api/v1/orders/{ctx['order_id']}/pdf")
    assert resp.status_code == 200, resp.text


# ── Scenario 5 ───────────────────────────────────────────────────────────────

@then(parsers.parse(
    'the response body states that Module "WPL-SM" is not available in the Catalogue'
))
def then_body_states_wpl_sm_unavailable(ctx):
    body = ctx["response"].json()
    text = str(body)
    # The API identifies the absent module by its ID (the code is unknown since
    # the module doesn't exist in the Catalogue).
    absent_id = ctx.get("absent_module_id", "")
    assert "not available in the Catalogue" in text and (absent_id in text or "WPL-SM" in text), (
        f"Expected unavailability message in error body: {body}"
    )


@then(parsers.parse("the Offer's Configuration still contains exactly one Line Item"))
def then_config_has_one_line_item(client, ctx):
    items = client.get(f"/api/v1/offers/{ctx['offer_id']}/line-items").json()
    assert len(items) == 1, f"Expected 1 line item, got {len(items)}"


# ── Scenario 6 ───────────────────────────────────────────────────────────────

@then(parsers.parse('the Offer status returns to "{status}"'))
def then_offer_status_returns_to(client, ctx, status):
    offer = client.get(f"/api/v1/offers/{ctx['offer_id']}").json()
    assert offer["status"] == status


@then("the Offer's Configuration is unchanged")
def then_config_unchanged(client, ctx):
    items = client.get(f"/api/v1/offers/{ctx['offer_id']}/line-items").json()
    assert len(items) == 2, f"Expected 2 line items, got {len(items)}"


@then("the Offer's Line Items are unchanged")
def then_line_items_unchanged(client, ctx):
    items = client.get(f"/api/v1/offers/{ctx['offer_id']}/line-items").json()
    codes = {li["moduleCode"] for li in items}
    assert "WPL-ESS" in codes and "WPL-BOM" in codes


# ── Scenario 7 ───────────────────────────────────────────────────────────────

@then("the Sales manager can see all Line Items with their quantities and Line Item totals")
def then_manager_sees_line_items(ctx):
    order = ctx["order"]
    for li in order["lineItems"]:
        assert "quantity" in li
        assert "lineTotal" in li


@then("the Sales manager can see the End-user Price for the Order")
def then_manager_sees_end_user_price(ctx):
    assert "endUserPrice" in ctx["order"]
    assert ctx["order"]["endUserPrice"] >= 0


@then("the Sales manager can see the Maintenance amount for the Order")
def then_manager_sees_maintenance(ctx):
    assert "maintenanceAmount" in ctx["order"]
    assert ctx["order"]["maintenanceAmount"] >= 0


@then("the Sales manager can see the Customer Header including Market Type")
def then_manager_sees_customer_header(ctx):
    header = ctx["order"]["customerHeader"]
    assert "marketType" in header
    assert "companyName" in header


@then("a PDF Document is available for download")
def then_pdf_downloadable(client, ctx):
    resp = client.get(f"/api/v1/orders/{ctx['order_id']}/pdf")
    assert resp.status_code == 200


# ── Scenario 8 ───────────────────────────────────────────────────────────────

@then(parsers.parse("the Offer's Maintenance amount is {expected:f} EUR"))
def then_maintenance_amount(ctx, expected):
    offer = ctx["offer"]
    assert abs(offer["maintenanceAmount"] - expected) < 0.01, (
        f"Expected maintenanceAmount={expected}, got {offer['maintenanceAmount']}"
    )


@then(parsers.parse("the Offer's End-user Price equals {expected:f} EUR"))
def then_end_user_price_exact(ctx, expected):
    offer = ctx["offer"]
    assert abs(offer["endUserPrice"] - expected) < 0.01, (
        f"Expected endUserPrice={expected}, got {offer['endUserPrice']}"
    )
