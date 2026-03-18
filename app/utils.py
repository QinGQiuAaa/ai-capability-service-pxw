from __future__ import annotations

import time
import uuid
from typing import Any

from app.errors import AppError
from app.schemas import ErrorDetail, ErrorResponse, ResponseMeta, SuccessData, SuccessResponse


def generate_request_id() -> str:
    return uuid.uuid4().hex


def build_meta(*, request_id: str, capability: str, started_at: float) -> ResponseMeta:
    elapsed_ms = max(int((time.perf_counter() - started_at) * 1000), 0)
    return ResponseMeta(
        request_id=request_id,
        capability=capability,
        elapsed_ms=elapsed_ms,
    )


def build_success_response(
    *,
    result: Any,
    request_id: str,
    capability: str,
    started_at: float,
) -> dict[str, Any]:
    response = SuccessResponse(
        ok=True,
        data=SuccessData(result=result),
        meta=build_meta(
            request_id=request_id,
            capability=capability,
            started_at=started_at,
        ),
    )
    return response.model_dump()


def build_error_response(
    *,
    error: AppError,
    request_id: str,
    capability: str,
    started_at: float,
) -> dict[str, Any]:
    response = ErrorResponse(
        ok=False,
        error=ErrorDetail(
            code=error.code,
            message=error.message,
            details=error.details,
        ),
        meta=build_meta(
            request_id=request_id,
            capability=capability,
            started_at=started_at,
        ),
    )
    return response.model_dump()

