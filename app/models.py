from sqlalchemy import (
    Column, Integer, String, Text, Date, DateTime,
    ForeignKey, CheckConstraint, UniqueConstraint,
    func, Boolean,
)
from sqlalchemy.dialects.postgresql import JSONB

from app.database import Base


class Country(Base):
    __tablename__ = "countries"

    id = Column(Integer, primary_key=True)
    country_code = Column(String(3), unique=True, nullable=False)
    country_name = Column(String(100), nullable=False)


class Grade(Base):
    __tablename__ = "grades"

    id = Column(Integer, primary_key=True)
    grade_code = Column(String(20), unique=True, nullable=False)
    grade_name = Column(String(100), nullable=False)


class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True)
    country_id = Column(Integer, ForeignKey("countries.id"), nullable=False)
    location_code = Column(String(20), unique=True, nullable=False)
    location_name = Column(String(100), nullable=False)
    city = Column(String(100), nullable=False)


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)
    employee_number = Column(String(30), unique=True, nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    grade_id = Column(Integer, ForeignKey("grades.id"))
    location_id = Column(Integer, ForeignKey("locations.id"))
    hire_date = Column(Date, nullable=False)
    employment_status = Column(String(20), nullable=False, default="ACTIVE")
    created_at = Column(DateTime, server_default=func.now())

    __table_args__ = (
        CheckConstraint(
            "employment_status IN ('ACTIVE', 'INACTIVE', 'ON_LEAVE')",
            name="valid_employment_status"
        ),
    )


class ReportingLine(Base):
    __tablename__ = "reporting_lines"

    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    manager_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    effective_from = Column(Date, nullable=False)
    effective_to = Column(Date)

    __table_args__ = (
        CheckConstraint("employee_id <> manager_id", name="no_self_reporting"),
        CheckConstraint(
            "effective_to IS NULL OR effective_to >= effective_from",
            name="valid_reporting_dates"
        ),
    )


class Policy(Base):
    __tablename__ = "policies"

    id = Column(Integer, primary_key=True)
    country_id = Column(Integer, ForeignKey("countries.id"), nullable=False)
    grade_id = Column(Integer, ForeignKey("grades.id"))
    policy_code = Column(String(30), nullable=False)
    policy_title = Column(String(200), nullable=False)
    policy_content = Column(Text, nullable=False)
    version = Column(Integer, nullable=False, default=1)
    effective_from = Column(Date, nullable=False)
    effective_to = Column(Date)
    created_at = Column(DateTime, server_default=func.now())

    __table_args__ = (
        CheckConstraint("version > 0", name="valid_policy_version"),
        CheckConstraint(
            "effective_to IS NULL OR effective_to >= effective_from",
            name="valid_policy_dates"
        ),
        UniqueConstraint(
            "country_id", "grade_id", "policy_code", "version",
            name="unique_policy_version"
        ),
    )


class Holiday(Base):
    __tablename__ = "holidays"

    id = Column(Integer, primary_key=True)
    country_id = Column(Integer, ForeignKey("countries.id"), nullable=False)
    location_id = Column(Integer, ForeignKey("locations.id"))
    holiday_name = Column(String(150), nullable=False)
    holiday_date = Column(Date, nullable=False)
    description = Column(Text)


class IdempotencyKey(Base):
    __tablename__ = "idempotency_keys"

    id = Column(Integer, primary_key=True)
    idempotency_key = Column(String(255), unique=True, nullable=False)
    request_hash = Column(String(64), nullable=False)
    response_body = Column(JSONB)
    status_code = Column(Integer)
    created_at = Column(DateTime, server_default=func.now())

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    role_name = Column(String(30), unique=True, nullable=False)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        unique=True,
        nullable=False
    )
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(Text, nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
