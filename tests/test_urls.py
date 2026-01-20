import re

import pytest
from fastapi.testclient import TestClient


def test_create_short_url_returns_201_and_short_id(client: TestClient) -> None:
    response = client.post("/", json={"url": "https://example.com/some/long/path"})
    assert response.status_code == 201
    data = response.json()
    assert "short_id" in data
    assert isinstance(data["short_id"], str)
    assert len(data["short_id"]) > 0
    # URL-safe: alphanumeric, - and _
    assert re.fullmatch(r"[A-Za-z0-9_-]+", data["short_id"])


def test_get_short_id_redirects_to_original_url(client: TestClient) -> None:
    create = client.post("/", json={"url": "https://example.com/target"})
    assert create.status_code == 201
    short_id = create.json()["short_id"]

    response = client.get(f"/{short_id}", follow_redirects=False)
    assert response.status_code == 307
    assert response.headers["location"] == "https://example.com/target"


def test_get_nonexistent_short_id_returns_404(client: TestClient) -> None:
    response = client.get("/nonexistent123")
    assert response.status_code == 404


def test_create_with_invalid_url_returns_422(client: TestClient) -> None:
    response = client.post("/", json={"url": "not-a-url"})
    assert response.status_code == 422


def test_create_with_missing_url_returns_422(client: TestClient) -> None:
    response = client.post("/", json={})
    assert response.status_code == 422


def test_create_with_non_http_scheme_returns_422(client: TestClient) -> None:
    response = client.post("/", json={"url": "ftp://example.com/file"})
    assert response.status_code == 422
