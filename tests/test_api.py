from fastapi.testclient import TestClient

from app.main import app
from app.database import get_db

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "EVABOT API",
    }


def test_profile_endpoint():
    response = client.get("/me/profile")

    assert response.status_code == 200

    data = response.json()

    assert data["employee_id"] == "EMP001"
    assert data["first_name"] == "Arun"
    assert data["last_name"] == "Kurian"
    assert data["email"] == "arun@example.com"
    assert data["designation"] == "Senior Manager"
    assert data["location"] == "Bangalore Office"
    assert data["country"] == "India"
    assert data["reporting_manager"] is None


def test_profile_response_contract():
    response = client.get("/me/profile")

    assert set(response.json().keys()) == {
        "employee_id",
        "first_name",
        "last_name",
        "email",
        "department",
        "designation",
        "location",
        "country",
        "reporting_manager",
    }


def test_unknown_endpoint():
    response = client.get("/unknown")

    assert response.status_code == 404


def test_health_includes_request_id():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.headers["X-Request-ID"]


def test_profile_includes_request_id():
    response = client.get("/me/profile")

    assert response.status_code == 200
    assert response.headers["X-Request-ID"]


def test_unexpected_error_returns_safe_response():
    original_overrides = app.dependency_overrides.copy()

    def raise_error():
        raise RuntimeError("Database password leaked")

    app.dependency_overrides[get_db] = raise_error

    try:
        test_client = TestClient(
            app,
            raise_server_exceptions=False,
        )

        response = test_client.get("/me/profile")

        assert response.status_code == 500
        assert response.json()["error"] == "Internal server error"
        assert "Database password leaked" not in response.text

    finally:
        app.dependency_overrides.clear()
        app.dependency_overrides.update(original_overrides)