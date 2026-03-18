from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class CapabilityRunRequest(BaseModel):
    capability: str
    input: dict[str, Any]
    request_id: str | None = None

    model_config = ConfigDict(extra="forbid")

    @field_validator("capability")
    @classmethod
    def validate_capability(cls, value: str) -> str:
        normalized = value.strip()
        if not normalized:
            raise ValueError("capability must not be empty")
        return normalized


class TextSummaryInput(BaseModel):
    text: str
    max_length: int = Field(default=120, ge=1)

    model_config = ConfigDict(extra="forbid")


class TextWordCountInput(BaseModel):
    text: str

    model_config = ConfigDict(extra="forbid")


class ResponseMeta(BaseModel):
    request_id: str
    capability: str
    elapsed_ms: int


class SuccessData(BaseModel):
    result: Any


class SuccessResponse(BaseModel):
    ok: Literal[True]
    data: SuccessData
    meta: ResponseMeta


class ErrorDetail(BaseModel):
    code: str
    message: str
    details: dict[str, Any] = Field(default_factory=dict)


class ErrorResponse(BaseModel):
    ok: Literal[False]
    error: ErrorDetail
    meta: ResponseMeta

