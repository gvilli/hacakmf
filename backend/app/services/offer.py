import uuid
from datetime import date, datetime, timezone
from decimal import ROUND_HALF_UP, Decimal
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from app import repositories as repos
from app.config import settings
from app.enums import DependencyRuleType, OfferStatus, OrderStatus
from app.exceptions import not_found, unprocessable
from app.models.offer import LineItemModel, OfferModel, OrderModel
from app.schemas.offer import (
    LineItemRead,
    LineItemRequest,
    OfferCreate,
    OfferRead,
    OfferUpdate,
    OrderRead,
)


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _round(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _parse_install_date(customer_header: dict[str, Any]) -> date:
    raw = customer_header.get("installationDate", "")
    return date.fromisoformat(raw) if raw else date.today()


def _maintenance_months(install_date: date) -> int:
    return max(0, 12 - install_date.month)


def _recompute(offer: OfferModel) -> None:
    install_date = _parse_install_date(offer.customer_header)
    months = _maintenance_months(install_date)
    total_list = sum(
        Decimal(str(li.list_price)) * li.quantity for li in offer.line_items
    )
    end_user = _round(total_list * (Decimal(100) - Decimal(str(offer.discount_pct))) / Decimal(100))
    maint = _round(total_list * Decimal("0.18") * Decimal(months) / Decimal(12))

    offer.end_user_price = float(end_user)
    offer.maintenance_amount = float(maint)
    offer.maintenance_months = months


def _evaluate_rules(
    offer: OfferModel, rules: list[Any], module_codes: dict[uuid.UUID, str]
) -> list[dict[str, Any]]:
    active_ids = {li.module_id for li in offer.line_items if li.quantity > 0}
    market_type = offer.customer_header.get("marketType", "")
    violations: list[dict[str, Any]] = []

    for rule in rules:
        trigger_present = rule.trigger_module_id in active_ids
        market_matches = (
            rule.trigger_market_type is None
            or rule.trigger_market_type.value == market_type
        )
        if not (trigger_present and market_matches):
            continue

        if rule.rule_type == DependencyRuleType.REQUIRES and rule.target_module_id:
            if rule.target_module_id not in active_ids:
                target_code = module_codes.get(rule.target_module_id, str(rule.target_module_id))
                violations.append(
                    {
                        "code": "config.dependency.requires",
                        "message": (
                            f"Module {target_code} is required for Market Type {market_type}."
                        ),
                        "ruleId": str(rule.id),
                        "affectedModuleIds": [str(rule.target_module_id)],
                    }
                )
        elif rule.rule_type == DependencyRuleType.EXCLUDES and rule.target_module_id:
            if rule.target_module_id in active_ids:
                target_code = module_codes.get(rule.target_module_id, str(rule.target_module_id))
                trigger_code = module_codes.get(
                    rule.trigger_module_id, str(rule.trigger_module_id)
                )
                violations.append(
                    {
                        "code": "config.dependency.excludes",
                        "message": f"Module {target_code} cannot coexist with {trigger_code}.",
                        "ruleId": str(rule.id),
                        "affectedModuleIds": [
                            str(rule.trigger_module_id),
                            str(rule.target_module_id),
                        ],
                    }
                )
    return violations


async def _module_code_map(
    db: AsyncSession, rule_list: list[Any]
) -> dict[uuid.UUID, str]:
    ids = {r.trigger_module_id for r in rule_list} | {
        r.target_module_id for r in rule_list if r.target_module_id
    }
    if not ids:
        return {}
    modules = await repos.catalogue.list_modules(db)
    return {m.id: m.code for m in modules if m.id in ids}


async def _generate_offer_code(db: AsyncSession) -> str:
    year = _now().year
    count = await repos.offer.count_offers_for_year(db, year)
    return f"AP-{year}-WP-{count + 1:03d}"


def _snapshot_line_items(offer: OfferModel) -> list[dict[str, Any]]:
    return [
        LineItemRead.model_validate(li, from_attributes=True).model_dump(
            by_alias=True, mode="json"
        )
        for li in offer.line_items
    ]


async def _create_order(db: AsyncSession, offer: OfferModel) -> OrderModel:
    # Status is CONFIRMED (the business state); pdf_url and notified_at are
    # set immediately in the prototype to simulate synchronous PDF+notification.
    order = OrderModel(
        order_code=offer.offer_code,
        offer_id=offer.id,
        status=OrderStatus.CONFIRMED,
        customer_header=offer.customer_header,
        line_items=_snapshot_line_items(offer),
        end_user_price=offer.end_user_price,
        maintenance_amount=offer.maintenance_amount,
        pdf_url=f"https://configurator.veroproject.it/pdfs/{offer.offer_code}.pdf",
        notified_at=_now(),
        confirmed_at=_now(),
    )
    return await repos.offer.create_order(db, order)


# ── Offer CRUD ────────────────────────────────────────────────────────────────


async def list_offers(
    db: AsyncSession, status: OfferStatus | None = None
) -> list[OfferRead]:
    rows = await repos.offer.list_offers(db, status)
    return [OfferRead.model_validate(r) for r in rows]


async def get_offer(db: AsyncSession, offer_id: uuid.UUID) -> OfferRead:
    row = await repos.offer.get_offer(db, offer_id)
    if row is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    return OfferRead.model_validate(row)


async def create_offer(db: AsyncSession, body: OfferCreate) -> OfferRead:
    offer_code = await _generate_offer_code(db)
    header_dict = body.customer_header.model_dump(by_alias=True, mode="json")
    install_date = _parse_install_date(header_dict)
    months = _maintenance_months(install_date)
    row = OfferModel(
        offer_code=offer_code,
        status=OfferStatus.DRAFT,
        customer_header=header_dict,
        discount_pct=body.discount_pct,
        end_user_price=0.0,
        maintenance_amount=0.0,
        maintenance_months=months,
        validation_violations=[],
    )
    row = await repos.offer.create_offer(db, row)
    return OfferRead.model_validate(row)


async def update_offer(
    db: AsyncSession, offer_id: uuid.UUID, body: OfferUpdate
) -> OfferRead:
    row = await repos.offer.get_offer(db, offer_id)
    if row is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    if row.status != OfferStatus.DRAFT:
        raise unprocessable(f"Offer '{offer_id}' is not in DRAFT status.")
    if body.customer_header is not None:
        row.customer_header = body.customer_header.model_dump(by_alias=True, mode="json")
    if body.discount_pct is not None:
        row.discount_pct = body.discount_pct
    _recompute(row)
    await db.flush()
    await db.refresh(row)
    return OfferRead.model_validate(row)


async def delete_offer(db: AsyncSession, offer_id: uuid.UUID) -> None:
    row = await repos.offer.get_offer(db, offer_id)
    if row is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    if row.status != OfferStatus.DRAFT:
        raise unprocessable(f"Only DRAFT offers can be deleted.")
    await repos.offer.delete_offer(db, row)


# ── Line Items ────────────────────────────────────────────────────────────────


async def list_line_items(
    db: AsyncSession, offer_id: uuid.UUID
) -> list[LineItemRead]:
    row = await repos.offer.get_offer(db, offer_id)
    if row is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    return [LineItemRead.model_validate(li) for li in row.line_items]


async def add_line_item(
    db: AsyncSession, offer_id: uuid.UUID, body: LineItemRequest
) -> LineItemRead:
    offer = await repos.offer.get_offer(db, offer_id)
    if offer is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    if offer.status != OfferStatus.DRAFT:
        raise unprocessable(f"Offer '{offer_id}' is not in DRAFT status.")
    module = await repos.catalogue.get_module(db, body.module_id)
    if module is None:
        raise unprocessable(
            f"Module '{body.module_id}' is not available in the Catalogue.",
            violations=[
                {
                    "code": "catalogue.module.not_found",
                    "message": f"Module '{body.module_id}' is not available in the Catalogue.",
                }
            ],
        )
    list_price = Decimal(str(module.list_price))
    line_total = _round(list_price * body.quantity)
    item = LineItemModel(
        offer_id=offer_id,
        module_id=module.id,
        module_code=module.code,
        module_name=module.name,
        quantity=body.quantity,
        list_price=float(list_price),
        line_total=float(line_total),
    )
    item = await repos.offer.create_line_item(db, item)
    # Append directly to the loaded collection; re-querying returns the same
    # identity-map object and misses the newly flushed item.
    offer.line_items.append(item)  # type: ignore[union-attr]
    _recompute(offer)  # type: ignore[arg-type]
    await db.flush()
    # re-evaluate dependency rules
    rules = await repos.catalogue.list_dependency_rules(db)
    codes = await _module_code_map(db, rules)
    offer.validation_violations = _evaluate_rules(offer, rules, codes)  # type: ignore[arg-type]
    await db.flush()
    return LineItemRead.model_validate(item)


async def update_line_item(
    db: AsyncSession, offer_id: uuid.UUID, item_id: uuid.UUID, body: LineItemRequest
) -> LineItemRead:
    offer = await repos.offer.get_offer(db, offer_id)
    if offer is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    if offer.status != OfferStatus.DRAFT:
        raise unprocessable(f"Offer '{offer_id}' is not in DRAFT status.")
    item = await repos.offer.get_line_item(db, offer_id, item_id)
    if item is None:
        raise not_found(f"LineItem '{item_id}' not found in Offer '{offer_id}'.")
    list_price = Decimal(str(item.list_price))
    item.quantity = body.quantity
    item.line_total = float(_round(list_price * body.quantity))
    await db.flush()
    offer = await repos.offer.get_offer(db, offer_id)
    _recompute(offer)  # type: ignore[arg-type]
    await db.flush()
    rules = await repos.catalogue.list_dependency_rules(db)
    codes = await _module_code_map(db, rules)
    offer.validation_violations = _evaluate_rules(offer, rules, codes)  # type: ignore[arg-type]
    await db.flush()
    await db.refresh(item)
    return LineItemRead.model_validate(item)


async def delete_line_item(
    db: AsyncSession, offer_id: uuid.UUID, item_id: uuid.UUID
) -> None:
    offer = await repos.offer.get_offer(db, offer_id)
    if offer is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    item = await repos.offer.get_line_item(db, offer_id, item_id)
    if item is None:
        raise not_found(f"LineItem '{item_id}' not found in Offer '{offer_id}'.")
    await repos.offer.delete_line_item(db, item)
    offer = await repos.offer.get_offer(db, offer_id)
    _recompute(offer)  # type: ignore[arg-type]
    await db.flush()


# ── State Transitions ─────────────────────────────────────────────────────────


async def validate_offer(db: AsyncSession, offer_id: uuid.UUID) -> OfferRead:
    offer = await repos.offer.get_offer(db, offer_id)
    if offer is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    rules = await repos.catalogue.list_dependency_rules(db)
    codes = await _module_code_map(db, rules)
    offer.validation_violations = _evaluate_rules(offer, rules, codes)
    await db.flush()
    await db.refresh(offer)
    return OfferRead.model_validate(offer)


async def confirm_offer(db: AsyncSession, offer_id: uuid.UUID) -> OfferRead | OrderRead:
    offer = await repos.offer.get_offer(db, offer_id)
    if offer is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    if offer.status != OfferStatus.DRAFT:
        raise unprocessable(f"Offer '{offer_id}' is not in DRAFT status.")

    rules = await repos.catalogue.list_dependency_rules(db)
    codes = await _module_code_map(db, rules)
    violations = _evaluate_rules(offer, rules, codes)
    if violations:
        offer.validation_violations = violations
        await db.flush()
        raise unprocessable(
            f"Offer cannot be confirmed: {len(violations)} dependency rule violation(s) found.",
            violations=violations,
        )

    threshold = settings.discount_threshold_pct
    if float(offer.discount_pct) >= threshold:
        offer.status = OfferStatus.PENDING_APPROVAL
        await db.flush()
        await db.refresh(offer)
        return OfferRead.model_validate(offer)

    offer.status = OfferStatus.CONFIRMED
    await db.flush()
    order = await _create_order(db, offer)
    return OrderRead.model_validate(order)


async def approve_discount(db: AsyncSession, offer_id: uuid.UUID) -> OrderRead:
    offer = await repos.offer.get_offer(db, offer_id)
    if offer is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    if offer.status != OfferStatus.PENDING_APPROVAL:
        raise unprocessable(f"Offer '{offer_id}' is not in PENDING_APPROVAL status.")
    offer.status = OfferStatus.CONFIRMED
    await db.flush()
    order = await _create_order(db, offer)
    return OrderRead.model_validate(order)


async def reject_discount(db: AsyncSession, offer_id: uuid.UUID) -> OfferRead:
    offer = await repos.offer.get_offer(db, offer_id)
    if offer is None:
        raise not_found(f"Offer '{offer_id}' not found.")
    if offer.status != OfferStatus.PENDING_APPROVAL:
        raise unprocessable(f"Offer '{offer_id}' is not in PENDING_APPROVAL status.")
    offer.status = OfferStatus.DRAFT
    await db.flush()
    await db.refresh(offer)
    return OfferRead.model_validate(offer)


# ── Orders ────────────────────────────────────────────────────────────────────


async def list_orders(
    db: AsyncSession, status: OrderStatus | None = None
) -> list[OrderRead]:
    rows = await repos.offer.list_orders(db, status)
    return [OrderRead.model_validate(r) for r in rows]


async def get_order(db: AsyncSession, order_id: uuid.UUID) -> OrderRead:
    row = await repos.offer.get_order(db, order_id)
    if row is None:
        raise not_found(f"Order '{order_id}' not found.")
    return OrderRead.model_validate(row)


async def get_order_pdf(db: AsyncSession, order_id: uuid.UUID) -> tuple[bytes, str]:
    row = await repos.offer.get_order(db, order_id)
    if row is None:
        raise not_found(f"Order '{order_id}' not found.")
    stub_pdf = b"%PDF-1.4 stub"
    return stub_pdf, row.pdf_url or ""


async def resend_notification(db: AsyncSession, order_id: uuid.UUID) -> OrderRead:
    row = await repos.offer.get_order(db, order_id)
    if row is None:
        raise not_found(f"Order '{order_id}' not found.")
    row.notified_at = _now()
    row.status = OrderStatus.NOTIFIED
    await db.flush()
    await db.refresh(row)
    return OrderRead.model_validate(row)
