from unittest.mock import AsyncMock
from fastapi.testclient import TestClient
from main import app, db

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "AI Bot is Online"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict(monkeypatch):
    monkeypatch.setattr(db, "log_result", AsyncMock())

    response = client.post(
        "/predict",
        json={"message": "Please share your OTP to continue."}
    )

    assert response.status_code == 200

    data = response.json()
    assert data["prediction"] == "Scam"
    assert "confidence" in data
    assert "method" in data
    assert "reason" in data


def test_history(monkeypatch):
    monkeypatch.setattr(
        db, "get_history", AsyncMock(return_value=[])
    )

    response = client.get("/history")
    assert response.status_code == 200
    assert response.json() == []


def test_empty_message():
    response = client.post(
        "/predict",
        json={"message": ""}
    )

    assert response.status_code == 422