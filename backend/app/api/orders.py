import uuid
from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import Response

from app.api.deps import get_db
from app.enums import OrderStatus
from app.schemas.offer import OrderRead
from app.services import offer as svc

router = APIRouter()
DB = Annotated[object, Depends(get_db)]


@router.get("/orders", response_model=list[OrderRead], tags=["orders"])
async def list_orders(db: DB, status: OrderStatus | None = None) -> list[OrderRead]:
    return await svc.list_orders(db, status)  # type: ignore[arg-type]


@router.get("/orders/{order_id}", response_model=OrderRead, tags=["orders"])
async def get_order(order_id: uuid.UUID, db: DB) -> OrderRead:
    return await svc.get_order(db, order_id)  # type: ignore[arg-type]


@router.get("/orders/{order_id}/pdf", tags=["orders"])
async def get_order_pdf(order_id: uuid.UUID, db: DB) -> Response:
    pdf_bytes, _ = await svc.get_order_pdf(db, order_id)  # type: ignore[arg-type]
    return Response(content=pdf_bytes, media_type="application/pdf")


@router.post("/orders/{order_id}/notify", response_model=OrderRead, tags=["orders"])
async def resend_notification(order_id: uuid.UUID, db: DB) -> OrderRead:
    return await svc.resend_notification(db, order_id)  # type: ignore[arg-type]
