from types import SimpleNamespace

from app.main import app
from app.dependencies import get_current_user
from app.database import SessionLocal
from app.models import Employee, Role


def override_get_current_user():
    db = SessionLocal()

    try:
        employee = db.query(Employee).filter(
            Employee.employee_number == "EMP001"
        ).first()

        role = db.query(Role).filter(
            Role.role_name == "ADMIN"
        ).first()

        if not employee or not role:
            raise RuntimeError("Test employee or ADMIN role missing")

        return SimpleNamespace(
            id=1,
            employee_id=employee.id,
            role_id=role.id,
            email=employee.email,
            is_active=True
        )
    finally:
        db.close()


app.dependency_overrides[get_current_user] = override_get_current_user

import pytest
from app.models import Policy, IdempotencyKey


def clean_policy_test_data():
    db = SessionLocal()
    try:
        db.query(IdempotencyKey).filter(
            IdempotencyKey.idempotency_key.in_([
                "test-key-001",
                "test-key-002",
                "test-key-003",
                "version-test-001",
                "version-test-002",
            ])
        ).delete(synchronize_session=False)

        db.query(Policy).filter(
            Policy.policy_code.in_(["TEST_POLICY", "VERSION_TEST"])
        ).delete(synchronize_session=False)

        db.commit()
    finally:
        db.close()


@pytest.fixture(autouse=True)
def cleanup_policy_test_data_fixture():
    clean_policy_test_data()
    yield
    clean_policy_test_data()
