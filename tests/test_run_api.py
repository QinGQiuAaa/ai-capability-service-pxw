from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_text_summary_success() -> None:
    response = client.post(
        "/v1/capabilities/run",
        json={
            "capability": "text_summary",
            "input": {
                "text": "  hello world  ",
                "max_length": 5,
            },
            "request_id": "req-123",
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is True
    assert body["data"]["result"] == "hello..."
    assert body["meta"]["request_id"] == "req-123"
    assert body["meta"]["capability"] == "text_summary"
    assert isinstance(body["meta"]["elapsed_ms"], int)
    assert body["meta"]["elapsed_ms"] >= 0


def test_unsupported_capability_returns_standard_error() -> None:
    response = client.post(
        "/v1/capabilities/run",
        json={
            "capability": "not_supported",
            "input": {},
            "request_id": "req-unsupported",
        },
    )

    assert response.status_code == 400
    body = response.json()
    assert body["ok"] is False
    assert body["error"]["code"] == "UNSUPPORTED_CAPABILITY"
    assert body["meta"]["request_id"] == "req-unsupported"
    assert body["meta"]["capability"] == "not_supported"


@pytest.mark.parametrize(
    ("input_payload", "expected_details"),
    [
        ({}, {"validation_error": [{"type": "missing"}]}),
        ({"text": "   "}, {"field": "text"}),
    ],
)
def test_invalid_text_returns_invalid_request(
    input_payload: dict,
    expected_details: dict,
) -> None:
    response = client.post(
        "/v1/capabilities/run",
        json={
            "capability": "text_summary",
            "input": input_payload,
        },
    )

    assert response.status_code == 400
    body = response.json()
    assert body["ok"] is False
    assert body["error"]["code"] == "INVALID_REQUEST"
    for key, value in expected_details.items():
        if key == "validation_error":
            assert body["error"]["details"][key][0]["type"] == value[0]["type"]
        else:
            assert body["error"]["details"][key] == value
    assert body["meta"]["capability"] == "text_summary"
    assert body["meta"]["request_id"]


def test_request_id_is_generated_when_missing() -> None:
    response = client.post(
        "/v1/capabilities/run",
        json={
            "capability": "text_summary",
            "input": {
                "text": "hello world",
            },
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is True
    assert isinstance(body["meta"]["request_id"], str)
    assert len(body["meta"]["request_id"]) == 32
    assert body["meta"]["capability"] == "text_summary"

