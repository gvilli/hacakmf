import uuid
from typing import Annotated

from fastapi import APIRouter, Depends
from starlette.status import HTTP_201_CREATED, HTTP_204_NO_CONTENT

from app.api.deps import get_db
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
from app.services import catalogue as svc

router = APIRouter()
DB = Annotated[object, Depends(get_db)]


# ── Product Families ──────────────────────────────────────────────────────────

@router.get("/product-families", response_model=list[ProductFamilyRead], tags=["catalogue"])
async def list_product_families(db: DB) -> list[ProductFamilyRead]:
    return await svc.list_product_families(db)  # type: ignore[arg-type]


@router.post("/product-families", response_model=ProductFamilyRead, status_code=HTTP_201_CREATED, tags=["catalogue"])
async def create_product_family(body: ProductFamilyCreate, db: DB) -> ProductFamilyRead:
    return await svc.create_product_family(db, body)  # type: ignore[arg-type]


@router.get("/product-families/{product_family_id}", response_model=ProductFamilyRead, tags=["catalogue"])
async def get_product_family(product_family_id: uuid.UUID, db: DB) -> ProductFamilyRead:
    return await svc.get_product_family(db, product_family_id)  # type: ignore[arg-type]


@router.put("/product-families/{product_family_id}", response_model=ProductFamilyRead, tags=["catalogue"])
async def update_product_family(product_family_id: uuid.UUID, body: ProductFamilyUpdate, db: DB) -> ProductFamilyRead:
    return await svc.update_product_family(db, product_family_id, body)  # type: ignore[arg-type]


@router.delete("/product-families/{product_family_id}", status_code=HTTP_204_NO_CONTENT, tags=["catalogue"])
async def delete_product_family(product_family_id: uuid.UUID, db: DB) -> None:
    await svc.delete_product_family(db, product_family_id)  # type: ignore[arg-type]


# ── Modules ───────────────────────────────────────────────────────────────────

@router.get("/modules", response_model=list[ModuleRead], tags=["catalogue"])
async def list_modules(db: DB, product_family_id: uuid.UUID | None = None) -> list[ModuleRead]:
    return await svc.list_modules(db, product_family_id)  # type: ignore[arg-type]


@router.post("/modules", response_model=ModuleRead, status_code=HTTP_201_CREATED, tags=["catalogue"])
async def create_module(body: ModuleCreate, db: DB) -> ModuleRead:
    return await svc.create_module(db, body)  # type: ignore[arg-type]


@router.get("/modules/{module_id}", response_model=ModuleRead, tags=["catalogue"])
async def get_module(module_id: uuid.UUID, db: DB) -> ModuleRead:
    return await svc.get_module(db, module_id)  # type: ignore[arg-type]


@router.put("/modules/{module_id}", response_model=ModuleRead, tags=["catalogue"])
async def update_module(module_id: uuid.UUID, body: ModuleUpdate, db: DB) -> ModuleRead:
    return await svc.update_module(db, module_id, body)  # type: ignore[arg-type]


@router.delete("/modules/{module_id}", status_code=HTTP_204_NO_CONTENT, tags=["catalogue"])
async def delete_module(module_id: uuid.UUID, db: DB) -> None:
    await svc.delete_module(db, module_id)  # type: ignore[arg-type]


# ── Dependency Rules ──────────────────────────────────────────────────────────

@router.get("/dependency-rules", response_model=list[DependencyRuleRead], tags=["catalogue"])
async def list_dependency_rules(db: DB, trigger_module_id: uuid.UUID | None = None) -> list[DependencyRuleRead]:
    return await svc.list_dependency_rules(db, trigger_module_id)  # type: ignore[arg-type]


@router.post("/dependency-rules", response_model=DependencyRuleRead, status_code=HTTP_201_CREATED, tags=["catalogue"])
async def create_dependency_rule(body: DependencyRuleCreate, db: DB) -> DependencyRuleRead:
    return await svc.create_dependency_rule(db, body)  # type: ignore[arg-type]


@router.get("/dependency-rules/{rule_id}", response_model=DependencyRuleRead, tags=["catalogue"])
async def get_dependency_rule(rule_id: uuid.UUID, db: DB) -> DependencyRuleRead:
    return await svc.get_dependency_rule(db, rule_id)  # type: ignore[arg-type]


@router.put("/dependency-rules/{rule_id}", response_model=DependencyRuleRead, tags=["catalogue"])
async def update_dependency_rule(rule_id: uuid.UUID, body: DependencyRuleUpdate, db: DB) -> DependencyRuleRead:
    return await svc.update_dependency_rule(db, rule_id, body)  # type: ignore[arg-type]


@router.delete("/dependency-rules/{rule_id}", status_code=HTTP_204_NO_CONTENT, tags=["catalogue"])
async def delete_dependency_rule(rule_id: uuid.UUID, db: DB) -> None:
    await svc.delete_dependency_rule(db, rule_id)  # type: ignore[arg-type]
