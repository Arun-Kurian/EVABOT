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
