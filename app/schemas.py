from datetime import date
from pydantic import BaseModel, ConfigDict


class HealthResponse(BaseModel):
    status: str
    service: str


class EmployeeProfile(BaseModel):
    model_config = ConfigDict(extra="forbid")

    employee_id: str
    first_name: str
    last_name: str
    email: str
    department: str
    designation: str
    location: str
    country: str
    reporting_manager: str | None = None


class PolicyResponse(BaseModel):
    id: int
    policy_code: str
    policy_title: str
    policy_content: str
    version: int
    effective_from: date


class HolidayResponse(BaseModel):
    id: int
    holiday_name: str
    holiday_date: date
    description: str | None = None
    location: str | None = None


class PaginatedPolicies(BaseModel):
    items: list[PolicyResponse]
    total: int
    limit: int
    offset: int


class PaginatedHolidays(BaseModel):
    items: list[HolidayResponse]
    total: int
    limit: int
    offset: int

class PolicyCreate(BaseModel):
    country_code: str
    grade_code: str | None = None
    policy_code: str
    policy_title: str
    policy_content: str
    effective_from: date
    effective_to: date | None = None

class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: int
    email: str
    role: str