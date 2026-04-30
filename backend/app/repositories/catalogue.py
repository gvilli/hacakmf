import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.catalogue import DependencyRuleModel, ModuleModel, ProductFamilyModel


async def list_product_families(db: AsyncSession) -> list[ProductFamilyModel]:
    result = await db.execute(select(ProductFamilyModel))
    return list(result.scalars().all())


async def get_product_family(db: AsyncSession, pf_id: uuid.UUID) -> ProductFamilyModel | None:
    result = await db.execute(
        select(ProductFamilyModel).where(ProductFamilyModel.id == pf_id)
    )
    return result.scalar_one_or_none()


async def get_product_family_by_code(db: AsyncSession, code: str) -> ProductFamilyModel | None:
    result = await db.execute(
        select(ProductFamilyModel).where(ProductFamilyModel.code == code)
    )
    return result.scalar_one_or_none()


async def create_product_family(db: AsyncSession, pf: ProductFamilyModel) -> ProductFamilyModel:
    db.add(pf)
    await db.flush()
    await db.refresh(pf)
    return pf


async def delete_product_family(db: AsyncSession, pf: ProductFamilyModel) -> None:
    await db.delete(pf)
    await db.flush()


async def list_modules(
    db: AsyncSession, product_family_id: uuid.UUID | None = None
) -> list[ModuleModel]:
    stmt = select(ModuleModel)
    if product_family_id is not None:
        stmt = stmt.where(ModuleModel.product_family_id == product_family_id)
    result = await db.execute(stmt)
    return list(result.scalars().all())


async def get_module(db: AsyncSession, module_id: uuid.UUID) -> ModuleModel | None:
    result = await db.execute(select(ModuleModel).where(ModuleModel.id == module_id))
    return result.scalar_one_or_none()


async def get_module_by_code(db: AsyncSession, code: str) -> ModuleModel | None:
    result = await db.execute(select(ModuleModel).where(ModuleModel.code == code))
    return result.scalar_one_or_none()


async def create_module(db: AsyncSession, module: ModuleModel) -> ModuleModel:
    db.add(module)
    await db.flush()
    await db.refresh(module)
    return module


async def delete_module(db: AsyncSession, module: ModuleModel) -> None:
    await db.delete(module)
    await db.flush()


async def list_dependency_rules(
    db: AsyncSession, trigger_module_id: uuid.UUID | None = None
) -> list[DependencyRuleModel]:
    stmt = select(DependencyRuleModel)
    if trigger_module_id is not None:
        stmt = stmt.where(DependencyRuleModel.trigger_module_id == trigger_module_id)
    result = await db.execute(stmt)
    return list(result.scalars().all())


async def get_dependency_rule(db: AsyncSession, rule_id: uuid.UUID) -> DependencyRuleModel | None:
    result = await db.execute(
        select(DependencyRuleModel).where(DependencyRuleModel.id == rule_id)
    )
    return result.scalar_one_or_none()


async def create_dependency_rule(
    db: AsyncSession, rule: DependencyRuleModel
) -> DependencyRuleModel:
    db.add(rule)
    await db.flush()
    await db.refresh(rule)
    return rule


async def delete_dependency_rule(db: AsyncSession, rule: DependencyRuleModel) -> None:
    await db.delete(rule)
    await db.flush()
