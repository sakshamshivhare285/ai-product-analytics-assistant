from fastapi.testclient import TestClient

from app.api import routes
from app.main import app

client = TestClient(app)


def test_health_endpoint_returns_200():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_conversion_endpoint_returns_correct_result():
    response = client.post(
        "/conversion",
        json={
            "subscribers": 10000,
            "visitors": 200000,
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "metric": "conversion_rate",
        "value": 5.0,
        "unit": "percent",
    }


def test_conversion_endpoint_rejects_invalid_business_logic():
    response = client.post(
        "/conversion",
        json={
            "subscribers": 12000,
            "visitors": 10000,
        },
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Subscribers cannot exceed visitors."


def test_conversion_endpoint_rejects_string_subscribers():
    response = client.post(
        "/conversion",
        json={
            "subscribers": "1500",
            "visitors": 10000,
        },
    )

    assert response.status_code == 422

    error = response.json()["detail"][0]

    assert error["type"] == "int_type"
    assert error["loc"] == ["body", "subscribers"]


def test_conversion_endpoint_returns_500_for_invalid_response(monkeypatch):
    def invalid_conversion(*, subscribers: int, visitors: int):
        return "five"

    monkeypatch.setattr(
        routes,
        "calculate_conversion",
        invalid_conversion,
    )


    test_client = TestClient(
        app,
        raise_server_exceptions=False,
    )

    response = test_client.post(
        "/conversion",
        json={
            "subscribers": 10000,
            "visitors": 200000,
        },
    )

    assert response.status_code == 500
