from typing import Any

from fastapi import Request
from fastapi.responses import JSONResponse

_BASE = "https://configurator.veroproject.it/problems"


class AppError(Exception):
    def __init__(
        self,
        status_code: int,
        error_type: str,
        title: str,
        detail: str,
        violations: list[dict[str, Any]] | None = None,
    ) -> None:
        self.status_code = status_code
        self.error_type = error_type
        self.title = title
        self.detail = detail
        self.violations = violations


def problem_response(
    status_code: int,
    error_type: str,
    title: str,
    detail: str,
    violations: list[dict[str, Any]] | None = None,
) -> JSONResponse:
    body: dict[str, Any] = {
        "type": f"{_BASE}/{error_type}",
        "title": title,
        "status": status_code,
        "detail": detail,
    }
    if violations:
        body["violations"] = violations
    return JSONResponse(content=body, status_code=status_code, media_type="application/problem+json")


def not_found(detail: str) -> AppError:
    return AppError(404, "not-found", "Not Found", detail)


def bad_request(detail: str) -> AppError:
    return AppError(400, "bad-request", "Bad Request", detail)


def unprocessable(detail: str, violations: list[dict[str, Any]] | None = None) -> AppError:
    return AppError(422, "validation-error", "Validation Error", detail, violations)


async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    return problem_response(
        exc.status_code, exc.error_type, exc.title, exc.detail, exc.violations
    )
