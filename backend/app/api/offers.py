import uuid
from typing import Annotated, Any

from fastapi import APIRouter, Depends, Response
from starlette.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT

from app.api.deps import get_db
from app.enums import OfferStatus
from app.schemas.offer import LineItemRead, LineItemRequest, OfferCreate, OfferRead, OfferUpdate, OrderRead
from app.services import offer as svc

router = APIRouter()
DB = Annotated[object, Depends(get_db)]


@router.get("/offers", response_model=list[OfferRead], tags=["offers"])
async def list_offers(db: DB, status: OfferStatus | None = None) -> list[OfferRead]:
    return await svc.list_offers(db, status)  # type: ignore[arg-type]


@router.post("/offers", response_model=OfferRead, status_code=HTTP_201_CREATED, tags=["offers"])
async def create_offer(body: OfferCreate, db: DB) -> OfferRead:
    return await svc.create_offer(db, body)  # type: ignore[arg-type]


@router.get("/offers/{offer_id}", response_model=OfferRead, tags=["offers"])
async def get_offer(offer_id: uuid.UUID, db: DB) -> OfferRead:
    return await svc.get_offer(db, offer_id)  # type: ignore[arg-type]


@router.put("/offers/{offer_id}", response_model=OfferRead, tags=["offers"])
async def update_offer(offer_id: uuid.UUID, body: OfferUpdate, db: DB) -> OfferRead:
    return await svc.update_offer(db, offer_id, body)  # type: ignore[arg-type]


@router.delete("/offers/{offer_id}", status_code=HTTP_204_NO_CONTENT, tags=["offers"])
async def delete_offer(offer_id: uuid.UUID, db: DB) -> None:
    await svc.delete_offer(db, offer_id)  # type: ignore[arg-type]


@router.get("/offers/{offer_id}/line-items", response_model=list[LineItemRead], tags=["offers"])
async def list_line_items(offer_id: uuid.UUID, db: DB) -> list[LineItemRead]:
    return await svc.list_line_items(db, offer_id)  # type: ignore[arg-type]


@router.post("/offers/{offer_id}/line-items", response_model=LineItemRead, status_code=HTTP_201_CREATED, tags=["offers"])
async def add_line_item(offer_id: uuid.UUID, body: LineItemRequest, db: DB) -> LineItemRead:
    return await svc.add_line_item(db, offer_id, body)  # type: ignore[arg-type]


@router.put("/offers/{offer_id}/line-items/{line_item_id}", response_model=LineItemRead, tags=["offers"])
async def update_line_item(offer_id: uuid.UUID, line_item_id: uuid.UUID, body: LineItemRequest, db: DB) -> LineItemRead:
    return await svc.update_line_item(db, offer_id, line_item_id, body)  # type: ignore[arg-type]


@router.delete("/offers/{offer_id}/line-items/{line_item_id}", status_code=HTTP_204_NO_CONTENT, tags=["offers"])
async def delete_line_item(offer_id: uuid.UUID, line_item_id: uuid.UUID, db: DB) -> None:
    await svc.delete_line_item(db, offer_id, line_item_id)  # type: ignore[arg-type]


@router.post("/offers/{offer_id}/validate", response_model=OfferRead, tags=["offers"])
async def validate_offer(offer_id: uuid.UUID, db: DB) -> OfferRead:
    return await svc.validate_offer(db, offer_id)  # type: ignore[arg-type]


@router.post("/offers/{offer_id}/confirm", tags=["offers"])
async def confirm_offer(offer_id: uuid.UUID, response: Response, db: DB) -> Any:
    result = await svc.confirm_offer(db, offer_id)  # type: ignore[arg-type]
    response.status_code = HTTP_201_CREATED if isinstance(result, OrderRead) else HTTP_200_OK
    return result


@router.post("/offers/{offer_id}/approve-discount", response_model=OrderRead, status_code=HTTP_201_CREATED, tags=["offers"])
async def approve_discount(offer_id: uuid.UUID, db: DB) -> OrderRead:
    return await svc.approve_discount(db, offer_id)  # type: ignore[arg-type]


@router.post("/offers/{offer_id}/reject-discount", response_model=OfferRead, tags=["offers"])
async def reject_discount(offer_id: uuid.UUID, db: DB) -> OfferRead:
    return await svc.reject_discount(db, offer_id)  # type: ignore[arg-type]
