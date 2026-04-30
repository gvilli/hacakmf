import uuid

from sqlalchemy import desc, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.enums import OfferStatus, OrderStatus
from app.models.offer import LineItemModel, OfferModel, OrderModel


async def list_offers(
    db: AsyncSession, status: OfferStatus | None = None
) -> list[OfferModel]:
    stmt = select(OfferModel).order_by(desc(OfferModel.updated_at))
    if status is not None:
        stmt = stmt.where(OfferModel.status == status)
    result = await db.execute(stmt)
    return list(result.scalars().all())


async def get_offer(db: AsyncSession, offer_id: uuid.UUID) -> OfferModel | None:
    result = await db.execute(select(OfferModel).where(OfferModel.id == offer_id))
    return result.scalar_one_or_none()


async def create_offer(db: AsyncSession, offer: OfferModel) -> OfferModel:
    db.add(offer)
    await db.flush()
    await db.refresh(offer)
    return offer


async def delete_offer(db: AsyncSession, offer: OfferModel) -> None:
    await db.delete(offer)
    await db.flush()


async def count_offers_for_year(db: AsyncSession, year: int) -> int:
    result = await db.execute(
        select(func.count(OfferModel.id)).where(
            OfferModel.offer_code.like(f"AP-{year}-WP-%")
        )
    )
    return result.scalar_one()


async def get_line_item(
    db: AsyncSession, offer_id: uuid.UUID, item_id: uuid.UUID
) -> LineItemModel | None:
    result = await db.execute(
        select(LineItemModel).where(
            LineItemModel.id == item_id, LineItemModel.offer_id == offer_id
        )
    )
    return result.scalar_one_or_none()


async def create_line_item(db: AsyncSession, item: LineItemModel) -> LineItemModel:
    db.add(item)
    await db.flush()
    await db.refresh(item)
    return item


async def delete_line_item(db: AsyncSession, item: LineItemModel) -> None:
    await db.delete(item)
    await db.flush()


async def list_orders(
    db: AsyncSession, status: OrderStatus | None = None
) -> list[OrderModel]:
    stmt = select(OrderModel).order_by(desc(OrderModel.confirmed_at))
    if status is not None:
        stmt = stmt.where(OrderModel.status == status)
    result = await db.execute(stmt)
    return list(result.scalars().all())


async def get_order(db: AsyncSession, order_id: uuid.UUID) -> OrderModel | None:
    result = await db.execute(select(OrderModel).where(OrderModel.id == order_id))
    return result.scalar_one_or_none()


async def create_order(db: AsyncSession, order: OrderModel) -> OrderModel:
    db.add(order)
    await db.flush()
    await db.refresh(order)
    return order
