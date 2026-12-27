from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def policy_payload():
    return {
        "country_code": "IND",
        "policy_code": "TEST_POLICY",
        "policy_title": "Test Policy",
        "policy_content": "Testing policy creation",
        "effective_from": "2026-12-26"
    }


def test_create_policy():
    response = client.post(
        "/policies",
        json=policy_payload(),
        headers={"Idempotency-Key": "test-key-001"},
    )

    assert response.status_code == 201
    assert response.json()["version"] == 1


def test_idempotent_request():
    headers = {"Idempotency-Key": "test-key-002"}

    first = client.post(
        "/policies",
        json=policy_payload(),
        headers=headers,
    )

    second = client.post(
        "/policies",
        json=policy_payload(),
        headers=headers,
    )

    assert first.status_code == 201
    assert second.status_code == 201
    assert first.json() == second.json()


def test_idempotency_key_reuse_with_different_payload():
    headers = {"Idempotency-Key": "test-key-003"}

    first = client.post(
        "/policies",
        json=policy_payload(),
        headers=headers,
    )

    changed_payload = policy_payload()
    changed_payload["policy_title"] = "Different Policy"

    second = client.post(
        "/policies",
        json=changed_payload,
        headers=headers,
    )

    assert first.status_code == 201
    assert second.status_code == 409

def test_policy_version_increments():
    first_payload = policy_payload()
    first_payload["policy_code"] = "VERSION_TEST"

    second_payload = policy_payload()
    second_payload["policy_code"] = "VERSION_TEST"
    second_payload["policy_title"] = "Updated Test Policy"

    first = client.post(
        "/policies",
        json=first_payload,
        headers={"Idempotency-Key": "version-test-001"},
    )

    second = client.post(
        "/policies",
        json=second_payload,
        headers={"Idempotency-Key": "version-test-002"},
    )

    assert first.status_code == 201
    assert second.status_code == 201
    assert first.json()["version"] == 1
    assert second.json()["version"] == 2