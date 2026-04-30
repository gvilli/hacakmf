import structlog
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.catalogue import router as catalogue_router
from app.api.offers import router as offers_router
from app.api.orders import router as orders_router
from app.exceptions import AppError, app_error_handler

log = structlog.get_logger()

app = FastAPI(
    title="Sales Configurator API",
    version="0.1.0",
    description=(
        "REST API for the Vero Project Sales Configurator app. "
        "Terminology follows specs/glossary.md."
    ),
    docs_url="/docs",
    openapi_url="/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(AppError, app_error_handler)  # type: ignore[arg-type]

_PREFIX = "/api/v1"
app.include_router(catalogue_router, prefix=_PREFIX)
app.include_router(offers_router, prefix=_PREFIX)
app.include_router(orders_router, prefix=_PREFIX)


@app.get("/health", tags=["meta"])
async def health() -> dict[str, str]:
    return {"status": "ok"}
