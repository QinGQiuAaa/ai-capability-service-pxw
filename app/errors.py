from __future__ import annotations

from typing import Any


INVALID_REQUEST = "INVALID_REQUEST"
UNSUPPORTED_CAPABILITY = "UNSUPPORTED_CAPABILITY"
INTERNAL_ERROR = "INTERNAL_ERROR"


class AppError(Exception):
    def __init__(
        self,
        *,
        code: str,
        message: str,
        details: dict[str, Any] | None = None,
        status_code: int = 400,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details or {}
        self.status_code = status_code


def invalid_request(message: str, details: dict[str, Any] | None = None) -> AppError:
    return AppError(
        code=INVALID_REQUEST,
        message=message,
        details=details,
        status_code=400,
    )


def unsupported_capability(capability: str) -> AppError:
    return AppError(
        code=UNSUPPORTED_CAPABILITY,
        message=f"Unsupported capability: {capability}",
        details={"capability": capability},
        status_code=400,
    )


def internal_error() -> AppError:
    return AppError(
        code=INTERNAL_ERROR,
        message="Internal server error",
        details={},
        status_code=500,
    )

