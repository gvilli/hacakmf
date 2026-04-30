import uuid

from pydantic import Field

from app.enums import DependencyRuleType, MarketType
from app.schemas import ApiBase


class ProductFamilyRead(ApiBase):
    id: uuid.UUID
    code: str
    name: str
    description: str | None = None


class ProductFamilyCreate(ApiBase):
    code: str
    name: str
    description: str | None = None


ProductFamilyUpdate = ProductFamilyCreate


class ModuleRead(ApiBase):
    id: uuid.UUID
    code: str
    name: str
    list_price: float
    product_family_id: uuid.UUID
    description: str | None = None


class ModuleCreate(ApiBase):
    code: str
    name: str
    list_price: float = Field(ge=0)
    product_family_id: uuid.UUID
    description: str | None = None


ModuleUpdate = ModuleCreate


class DependencyRuleRead(ApiBase):
    id: uuid.UUID
    rule_type: DependencyRuleType
    trigger_module_id: uuid.UUID
    target_module_id: uuid.UUID | None = None
    trigger_market_type: MarketType | None = None
    description: str | None = None


class DependencyRuleCreate(ApiBase):
    rule_type: DependencyRuleType
    trigger_module_id: uuid.UUID
    target_module_id: uuid.UUID | None = None
    trigger_market_type: MarketType | None = None
    description: str | None = None


DependencyRuleUpdate = DependencyRuleCreate
