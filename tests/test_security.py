from fastapi.testclient import TestClient

from app.main import app
from app.config import settings


client = TestClient(app)


def test_missing_api_key(monkeypatch):

    monkeypatch.setattr(
        settings, "api_key", "test-secret"
    )

    response = client.get("/")

    assert response.status_code == 401


def test_invalid_api_key(monkeypatch):

    monkeypatch.setattr(
        settings, "api_key", "test-secret"
    )

    response = client.get(
        "/",
        headers={"X-API-Key": "wrong-key"}
    )

    assert response.status_code == 401


def test_valid_api_key(monkeypatch):

    monkeypatch.setattr(
        settings, "api_key", "test-secret"
    )

    response = client.get(
        "/",
        headers={"X-API-Key": "test-secret"}
    )

    assert response.status_code == 200


def test_unconfigured_security(monkeypatch):

    monkeypatch.setattr(settings, "api_key", "")

    response = client.get("/")

    assert response.status_code == 503