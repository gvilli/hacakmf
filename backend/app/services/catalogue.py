import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app import repositories as repos
from app.exceptions import bad_request, not_found, unprocessable
from app.models.catalogue import DependencyRuleModel, ModuleModel, ProductFamilyModel
from app.schemas.catalogue import (
    DependencyRuleCreate,
    DependencyRuleRead,
    DependencyRuleUpdate,
    ModuleCreate,
    ModuleRead,
    ModuleUpdate,
    ProductFamilyCreate,
    ProductFamilyRead,
    ProductFamilyUpdate,
)


# ── Product Families ──────────────────────────────────────────────────────────


async def list_product_families(db: AsyncSession) -> list[ProductFamilyRead]:
    rows = await repos.catalogue.list_product_families(db)
    return [ProductFamilyRead.model_validate(r) for r in rows]


async def get_product_family(db: AsyncSession, pf_id: uuid.UUID) -> ProductFamilyRead:
    row = await repos.catalogue.get_product_family(db, pf_id)
    if row is None:
        raise not_found(f"ProductFamily '{pf_id}' not found.")
    return ProductFamilyRead.model_validate(row)


async def create_product_family(
    db: AsyncSession, body: ProductFamilyCreate
) -> ProductFamilyRead:
    if await repos.catalogue.get_product_family_by_code(db, body.code):
        raise unprocessable(f"ProductFamily with code '{body.code}' already exists.")
    row = ProductFamilyModel(code=body.code, name=body.name, description=body.description)
    row = await repos.catalogue.create_product_family(db, row)
    return ProductFamilyRead.model_validate(row)


async def update_product_family(
    db: AsyncSession, pf_id: uuid.UUID, body: ProductFamilyUpdate
) -> ProductFamilyRead:
    row = await repos.catalogue.get_product_family(db, pf_id)
    if row is None:
        raise not_found(f"ProductFamily '{pf_id}' not found.")
    existing = await repos.catalogue.get_product_family_by_code(db, body.code)
    if existing and existing.id != pf_id:
        raise unprocessable(f"ProductFamily with code '{body.code}' already exists.")
    row.code = body.code
    row.name = body.name
    row.description = body.description
    await db.flush()
    await db.refresh(row)
    return ProductFamilyRead.model_validate(row)


async def delete_product_family(db: AsyncSession, pf_id: uuid.UUID) -> None:
    row = await repos.catalogue.get_product_family(db, pf_id)
    if row is None:
        raise not_found(f"ProductFamily '{pf_id}' not found.")
    await repos.catalogue.delete_product_family(db, row)


# ── Modules ───────────────────────────────────────────────────────────────────


async def list_modules(
    db: AsyncSession, product_family_id: uuid.UUID | None = None
) -> list[ModuleRead]:
    rows = await repos.catalogue.list_modules(db, product_family_id)
    return [ModuleRead.model_validate(r) for r in rows]


async def get_module(db: AsyncSession, module_id: uuid.UUID) -> ModuleRead:
    row = await repos.catalogue.get_module(db, module_id)
    if row is None:
        raise not_found(f"Module '{module_id}' not found.")
    return ModuleRead.model_validate(row)


async def create_module(db: AsyncSession, body: ModuleCreate) -> ModuleRead:
    if await repos.catalogue.get_product_family(db, body.product_family_id) is None:
        raise unprocessable(f"ProductFamily '{body.product_family_id}' not found.")
    if await repos.catalogue.get_module_by_code(db, body.code):
        raise unprocessable(f"Module with code '{body.code}' already exists.")
    row = ModuleModel(
        code=body.code,
        name=body.name,
        list_price=body.list_price,
        product_family_id=body.product_family_id,
        description=body.description,
    )
    row = await repos.catalogue.create_module(db, row)
    return ModuleRead.model_validate(row)


async def update_module(
    db: AsyncSession, module_id: uuid.UUID, body: ModuleUpdate
) -> ModuleRead:
    row = await repos.catalogue.get_module(db, module_id)
    if row is None:
        raise not_found(f"Module '{module_id}' not found.")
    if await repos.catalogue.get_product_family(db, body.product_family_id) is None:
        raise unprocessable(f"ProductFamily '{body.product_family_id}' not found.")
    existing = await repos.catalogue.get_module_by_code(db, body.code)
    if existing and existing.id != module_id:
        raise unprocessable(f"Module with code '{body.code}' already exists.")
    row.code = body.code
    row.name = body.name
    row.list_price = body.list_price
    row.product_family_id = body.product_family_id
    row.description = body.description
    await db.flush()
    await db.refresh(row)
    return ModuleRead.model_validate(row)


async def delete_module(db: AsyncSession, module_id: uuid.UUID) -> None:
    row = await repos.catalogue.get_module(db, module_id)
    if row is None:
        raise not_found(f"Module '{module_id}' not found.")
    await repos.catalogue.delete_module(db, row)


# ── Dependency Rules ──────────────────────────────────────────────────────────


async def list_dependency_rules(
    db: AsyncSession, trigger_module_id: uuid.UUID | None = None
) -> list[DependencyRuleRead]:
    rows = await repos.catalogue.list_dependency_rules(db, trigger_module_id)
    return [DependencyRuleRead.model_validate(r) for r in rows]


async def get_dependency_rule(db: AsyncSession, rule_id: uuid.UUID) -> DependencyRuleRead:
    row = await repos.catalogue.get_dependency_rule(db, rule_id)
    if row is None:
        raise not_found(f"DependencyRule '{rule_id}' not found.")
    return DependencyRuleRead.model_validate(row)


async def create_dependency_rule(
    db: AsyncSession, body: DependencyRuleCreate
) -> DependencyRuleRead:
    if await repos.catalogue.get_module(db, body.trigger_module_id) is None:
        raise unprocessable(f"Module '{body.trigger_module_id}' not found.")
    if body.target_module_id and await repos.catalogue.get_module(db, body.target_module_id) is None:
        raise unprocessable(f"Module '{body.target_module_id}' not found.")
    row = DependencyRuleModel(
        rule_type=body.rule_type,
        trigger_module_id=body.trigger_module_id,
        target_module_id=body.target_module_id,
        trigger_market_type=body.trigger_market_type,
        description=body.description,
    )
    row = await repos.catalogue.create_dependency_rule(db, row)
    return DependencyRuleRead.model_validate(row)


async def update_dependency_rule(
    db: AsyncSession, rule_id: uuid.UUID, body: DependencyRuleUpdate
) -> DependencyRuleRead:
    row = await repos.catalogue.get_dependency_rule(db, rule_id)
    if row is None:
        raise not_found(f"DependencyRule '{rule_id}' not found.")
    if await repos.catalogue.get_module(db, body.trigger_module_id) is None:
        raise unprocessable(f"Module '{body.trigger_module_id}' not found.")
    if body.target_module_id and await repos.catalogue.get_module(db, body.target_module_id) is None:
        raise unprocessable(f"Module '{body.target_module_id}' not found.")
    row.rule_type = body.rule_type
    row.trigger_module_id = body.trigger_module_id
    row.target_module_id = body.target_module_id
    row.trigger_market_type = body.trigger_market_type
    row.description = body.description
    await db.flush()
    await db.refresh(row)
    return DependencyRuleRead.model_validate(row)


async def delete_dependency_rule(db: AsyncSession, rule_id: uuid.UUID) -> None:
    row = await repos.catalogue.get_dependency_rule(db, rule_id)
    if row is None:
        raise not_found(f"DependencyRule '{rule_id}' not found.")
    await repos.catalogue.delete_dependency_rule(db, row)
