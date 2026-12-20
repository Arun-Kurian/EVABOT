from fastapi.testclient import TestClient

from app.main import app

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

    assert data["employee_id"] == "251197"
    assert data["first_name"] == "Arun"
    assert data["email"] == "arun.kurian@hgs.com"


def test_profile_response_contract():
    response = client.get("/me/profile")

    assert set(response.json().keys()) == {
        "employee_id",
        "first_name",
        "last_name",
        "email",
        "department",
        "designation",
    }


def test_unknown_endpoint():
    response = client.get("/unknown")

    assert response.status_code == 404

def test_health_includes_request_id():
    response = client.get("/health")

    assert response.status_code == 200
    assert "X-Request-ID" in response.headers


def test_profile_includes_request_id():
    response = client.get("/me/profile")

    assert response.status_code == 200
    assert response.headers["X-Request-ID"]

def test_unexpected_error_returns_safe_response(monkeypatch):
    from app import main
    from fastapi.testclient import TestClient

    def raise_error():
        raise RuntimeError("Database password leaked")

    monkeypatch.setitem(
        main.app.dependency_overrides,
        main.get_current_employee,
        raise_error,
    )

    test_client = TestClient(
        main.app,
        raise_server_exceptions=False,
    )

    response = test_client.get("/me/profile")

    assert response.status_code == 500
    assert response.json()["error"] == "Internal server error"
    assert "Database password leaked" not in response.text
    assert response.json()["request_id"]