from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_all_holidays():
    response = client.get("/holidays")
    assert response.status_code == 200
    assert response.json()["total"] == 4


def test_filter_holidays_by_country():
    response = client.get("/holidays?country_code=IND")
    assert response.status_code == 200
    assert response.json()["total"] == 2


def test_holiday_pagination():
    response = client.get("/holidays?limit=2&offset=0")
    assert response.status_code == 200
    assert len(response.json()["items"]) == 2
    assert response.json()["limit"] == 2


def test_invalid_holiday_limit():
    response = client.get("/holidays?limit=200")
    assert response.status_code == 422
