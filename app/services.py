from __future__ import annotations

from collections.abc import Callable
from typing import Any

from pydantic import ValidationError

from app.errors import AppError, invalid_request, unsupported_capability
from app.schemas import TextSummaryInput, TextWordCountInput


def text_summary(raw_input: dict[str, Any]) -> str:
    payload = TextSummaryInput.model_validate(raw_input)
    text = payload.text.strip()

    if not text:
        raise invalid_request(
            "input.text must not be empty",
            details={"field": "text"},
        )

    if len(text) <= payload.max_length:
        return text

    return f"{text[: payload.max_length]}..."


def text_word_count(raw_input: dict[str, Any]) -> int:
    payload = TextWordCountInput.model_validate(raw_input)
    return len(payload.text.strip().split()) if payload.text.strip() else 0


CAPABILITY_HANDLERS: dict[str, Callable[[dict[str, Any]], Any]] = {
    "text_summary": text_summary,
    "text_word_count": text_word_count,
}


def run_capability(capability: str, raw_input: dict[str, Any]) -> Any:
    handler = CAPABILITY_HANDLERS.get(capability)
    if handler is None:
        raise unsupported_capability(capability)

    try:
        return handler(raw_input)
    except ValidationError as exc:
        raise invalid_request(
            "Invalid input payload",
            details={"validation_error": exc.errors()},
        ) from exc
    except AppError:
        raise

