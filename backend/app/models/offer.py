import uuid
from datetime import datetime, timezone
from typing import Any

from sqlalchemy import DateTime, Enum as SAEnum, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.enums import OfferStatus, OrderStatus
from app.models.base import UUIDBase
from app.models.catalogue import ModuleModel


def _now() -> datetime:
    return datetime.now(timezone.utc)


class OfferModel(UUIDBase):
    __tablename__ = "offers"

    offer_code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    status: Mapped[OfferStatus] = mapped_column(
        SAEnum(OfferStatus, name="offer_status", create_type=True), nullable=False
    )
    customer_header: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False)
    discount_pct: Mapped[float] = mapped_column(Numeric(5, 2), default=0, nullable=False)
    end_user_price: Mapped[float] = mapped_column(Numeric(12, 2), default=0, nullable=False)
    maintenance_amount: Mapped[float] = mapped_column(Numeric(12, 2), default=0, nullable=False)
    maintenance_months: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    validation_violations: Mapped[list[Any]] = mapped_column(
        JSONB, default=list, nullable=False
    )

    line_items: Mapped[list["LineItemModel"]] = relationship(
        "LineItemModel",
        back_populates="offer",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    order: Mapped["OrderModel | None"] = relationship(
        "OrderModel", back_populates="offer", uselist=False, lazy="noload"
    )


class LineItemModel(UUIDBase):
    __tablename__ = "line_items"

    offer_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("offers.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    module_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("modules.id", ondelete="RESTRICT"),
        nullable=False,
    )
    module_code: Mapped[str] = mapped_column(String(100), nullable=False)
    module_name: Mapped[str] = mapped_column(String(200), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    list_price: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    line_total: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)

    offer: Mapped["OfferModel"] = relationship("OfferModel", back_populates="line_items")
    module: Mapped["ModuleModel"] = relationship("ModuleModel", back_populates="line_items", lazy="noload")


class OrderModel(UUIDBase):
    __tablename__ = "orders"

    order_code: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    offer_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("offers.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    status: Mapped[OrderStatus] = mapped_column(
        SAEnum(OrderStatus, name="order_status", create_type=True), nullable=False
    )
    customer_header: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False)
    line_items: Mapped[list[Any]] = mapped_column(JSONB, nullable=False)
    end_user_price: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    maintenance_amount: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    pdf_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    notified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    confirmed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_now, nullable=False
    )

    offer: Mapped["OfferModel"] = relationship("OfferModel", back_populates="order")
