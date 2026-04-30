import uuid
from datetime import date, datetime
from typing import Any

from pydantic import EmailStr, Field

from app.enums import MarketType, OfferStatus, OrderStatus
from app.schemas import ApiBase


class CustomerHeader(ApiBase):
    company_name: str
    address: str
    city: str
    contact_name: str
    phone: str | None = None
    email: EmailStr
    installation_date: date
    market_type: MarketType
    notes: str | None = None


class ValidationViolation(ApiBase):
    code: str
    message: str
    rule_id: uuid.UUID | None = None
    affected_module_ids: list[uuid.UUID] = Field(default_factory=list)


class LineItemRead(ApiBase):
    id: uuid.UUID
    module_id: uuid.UUID
    module_code: str
    module_name: str
    quantity: int
    list_price: float
    line_total: float


class LineItemRequest(ApiBase):
    module_id: uuid.UUID
    quantity: int = Field(ge=0)


class OfferRead(ApiBase):
    id: uuid.UUID
    offer_code: str
    status: OfferStatus
    customer_header: CustomerHeader
    line_items: list[LineItemRead] = Field(default_factory=list)
    discount_pct: float
    end_user_price: float
    maintenance_amount: float
    maintenance_months: int
    validation_violations: list[ValidationViolation] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime


class OfferCreate(ApiBase):
    customer_header: CustomerHeader
    discount_pct: float = Field(default=0, ge=0, le=100)


class OfferUpdate(ApiBase):
    customer_header: CustomerHeader | None = None
    discount_pct: float | None = Field(default=None, ge=0, le=100)


class OrderRead(ApiBase):
    id: uuid.UUID
    order_code: str
    offer_id: uuid.UUID
    status: OrderStatus
    customer_header: CustomerHeader
    line_items: list[dict[str, Any]] = Field(default_factory=list)
    end_user_price: float
    maintenance_amount: float
    pdf_url: str | None = None
    notified_at: datetime | None = None
    confirmed_at: datetime
    created_at: datetime
    updated_at: datetime

    def line_items_parsed(self) -> list[LineItemRead]:
        return [LineItemRead.model_validate(li) for li in self.line_items]
