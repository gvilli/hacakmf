import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Enum as SAEnum, ForeignKey, Numeric, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.enums import DependencyRuleType, MarketType
from app.models.base import UUIDBase

if TYPE_CHECKING:
    from app.models.offer import LineItemModel


class ProductFamilyModel(UUIDBase):
    __tablename__ = "product_families"

    code: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    modules: Mapped[list["ModuleModel"]] = relationship(
        "ModuleModel",
        back_populates="product_family",
        cascade="all, delete-orphan",
        lazy="noload",
    )


class ModuleModel(UUIDBase):
    __tablename__ = "modules"

    code: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    list_price: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
    product_family_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("product_families.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    product_family: Mapped["ProductFamilyModel"] = relationship(
        "ProductFamilyModel", back_populates="modules", lazy="noload"
    )
    line_items: Mapped[list["LineItemModel"]] = relationship(
        "LineItemModel", back_populates="module", lazy="noload"
    )


class DependencyRuleModel(UUIDBase):
    __tablename__ = "dependency_rules"

    rule_type: Mapped[DependencyRuleType] = mapped_column(
        SAEnum(DependencyRuleType, name="dependency_rule_type", create_type=True), nullable=False
    )
    trigger_module_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("modules.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    target_module_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("modules.id", ondelete="SET NULL"),
        nullable=True,
    )
    trigger_market_type: Mapped[MarketType | None] = mapped_column(
        SAEnum(MarketType, name="market_type", create_type=True), nullable=True
    )
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    trigger_module: Mapped["ModuleModel"] = relationship(
        "ModuleModel",
        foreign_keys=[trigger_module_id],
        lazy="noload",
    )
    target_module: Mapped["ModuleModel | None"] = relationship(
        "ModuleModel",
        foreign_keys=[target_module_id],
        lazy="noload",
    )
