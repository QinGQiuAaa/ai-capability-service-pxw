from __future__ import annotations

from json import JSONDecodeError
import time
from typing import Any

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from app.errors import AppError, internal_error, invalid_request
from app.schemas import CapabilityRunRequest
from app.services import run_capability
from app.utils import build_error_response, build_success_response, generate_request_id


router = APIRouter(prefix="/v1/capabilities", tags=["capabilities"])


@router.post("/run")
async def run_capability_endpoint(request: Request) -> JSONResponse:
    started_at = time.perf_counter()
    request_id = generate_request_id()
    capability = ""

    try:
        body: Any = await request.json()
        if not isinstance(body, dict):
            raise invalid_request("Request body must be a JSON object")

        raw_request_id = body.get("request_id")
        if isinstance(raw_request_id, str) and raw_request_id:
            request_id = raw_request_id

        raw_capability = body.get("capability")
        if isinstance(raw_capability, str):
            capability = raw_capability.strip()

        payload = CapabilityRunRequest.model_validate(body)
        request_id = payload.request_id or request_id
        capability = payload.capability

        result = run_capability(payload.capability, payload.input)
        return JSONResponse(
            status_code=200,
            content=build_success_response(
                result=result,
                request_id=request_id,
                capability=capability,
                started_at=started_at,
            ),
        )
    except (JSONDecodeError, ValidationError) as exc:
        error = invalid_request(
            "Invalid request payload",
            details={"validation_error": exc.errors()} if isinstance(exc, ValidationError) else {},
        )
        return JSONResponse(
            status_code=error.status_code,
            content=build_error_response(
                error=error,
                request_id=request_id,
                capability=capability,
                started_at=started_at,
            ),
        )
    except AppError as exc:
        return JSONResponse(
            status_code=exc.status_code,
            content=build_error_response(
                error=exc,
                request_id=request_id,
                capability=capability,
                started_at=started_at,
            ),
        )
    except Exception:
        error = internal_error()
        return JSONResponse(
            status_code=error.status_code,
            content=build_error_response(
                error=error,
                request_id=request_id,
                capability=capability,
                started_at=started_at,
            ),
        )

