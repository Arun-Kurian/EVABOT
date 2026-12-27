import logging
from uuid import uuid4
import hashlib
import json
from app.auth import router as auth_router
from app.dependencies import get_current_user, require_roles


from fastapi import FastAPI, Request, Depends, HTTPException, Query, Header
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, func

from app.schemas import (
    EmployeeProfile,
    HealthResponse,
    PolicyResponse,
    PaginatedPolicies,
    HolidayResponse,
    PaginatedHolidays,
    PolicyCreate,
)

from app.database import get_db
from app.models import Employee, Grade, Location, Country, ReportingLine, Policy, Holiday, IdempotencyKey, User

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

logger = logging.getLogger("evabot")

app = FastAPI(
    title="EVABOT Employee Profile & Policy API",
    description="Enterprise employee profile and policy service",
    version="2.0.0",
)

app.include_router(auth_router)

@app.middleware("http")
async def request_tracking(request: Request, call_next):
    request_id = str(uuid4())
    request.state.request_id = request_id

    logger.info(
        "Request started: %s %s",
        request.method,
        request.url.path,
    )

    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id

    logger.info(
        "Request completed: %s %s - %s",
        request.method,
        request.url.path,
        response.status_code,
    )

    return response


@app.exception_handler(Exception)
async def handle_unexpected_exception(request: Request, exc: Exception):
    request_id = getattr(request.state, "request_id", "unknown")

    logger.exception(
        "Unexpected error occurred. Request ID: %s",
        request_id,
    )

    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "request_id": request_id,
        },
        headers={"X-Request-ID": request_id},
    )


@app.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(status="healthy", service="EVABOT API")


@app.get("/me/profile", response_model=EmployeeProfile)
def get_my_profile(db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)):
    manager = aliased(Employee)

    result = (
        db.query(Employee, Grade, Location, Country, manager)
        .outerjoin(Grade, Employee.grade_id == Grade.id)
        .outerjoin(Location, Employee.location_id == Location.id)
        .outerjoin(Country, Location.country_id == Country.id)
        .outerjoin(
            ReportingLine,
            and_(
                ReportingLine.employee_id == Employee.id,
                ReportingLine.effective_to.is_(None),
            ),
        )
        .outerjoin(manager, ReportingLine.manager_id == manager.id)
        .filter(Employee.id == current_user.employee_id)
        .first()
    )

    if not result:
        raise HTTPException(status_code=404, detail="Employee not found")

    employee, grade, location, country, reporting_manager = result

    return EmployeeProfile(
        employee_id=employee.employee_number,
        first_name=employee.first_name,
        last_name=employee.last_name,
        email=employee.email,
        department="Not assigned",
        designation=grade.grade_name if grade else "Not assigned",
        location=location.location_name if location else "Not assigned",
        country=country.country_name if country else "Not assigned",
        reporting_manager=(
            f"{reporting_manager.first_name} {reporting_manager.last_name}"
            if reporting_manager else None
        ),
    )

@app.get("/policies", response_model=PaginatedPolicies)
def get_policies(
    country_code: str | None = None,
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Policy).join(
        Country, Policy.country_id == Country.id
    )

    if country_code:
        query = query.filter(
            Country.country_code == country_code.upper()
        )

    total = query.count()

    policies = (
        query
        .order_by(Policy.policy_code, Policy.version.desc(), Policy.id)
        .offset(offset)
        .limit(limit)
        .all()
    )

    return PaginatedPolicies(
        items=[
            PolicyResponse(
                id=policy.id,
                policy_code=policy.policy_code,
                policy_title=policy.policy_title,
                policy_content=policy.policy_content,
                version=policy.version,
                effective_from=policy.effective_from,
            )
            for policy in policies
        ],
        total=total,
        limit=limit,
        offset=offset,
    )

@app.get("/holidays", response_model=PaginatedHolidays)
def get_holidays(
    country_code: str | None = None,
    location_code: str | None = None,
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
        query = (
            db.query(Holiday, Location.location_name)
            .join(Country, Holiday.country_id == Country.id)
            .outerjoin(Location, Holiday.location_id == Location.id)
        )

        if country_code:
            query = query.filter(Country.country_code == country_code.upper())

        if location_code:
            query = query.filter(Location.location_code == location_code.upper())

        total = query.count()

        rows = (
            query
            .order_by(Holiday.holiday_date, Holiday.id)
            .offset(offset)
            .limit(limit)
            .all()
        )

        return PaginatedHolidays(
            items=[
                HolidayResponse(
                    id=holiday.id,
                    holiday_name=holiday.holiday_name,
                    holiday_date=holiday.holiday_date,
                    description=holiday.description,
                    location=location_name,
                )
                for holiday, location_name in rows
            ],
            total=total,
            limit=limit,
            offset=offset,
        )

@app.post("/policies", response_model=PolicyResponse)
def create_policy(
    payload: PolicyCreate,
    idempotency_key: str = Header(..., alias="Idempotency-Key"),
    db: Session = Depends(get_db),
    current_user: User = Depends(
    require_roles("HR", "ADMIN")
)
):
    # Generate a consistent hash of the request
    request_data = payload.model_dump(mode="json")
    canonical_data = json.dumps(
        request_data,
        sort_keys=True,
        separators=(",", ":"),
    )
    request_hash = hashlib.sha256(
        canonical_data.encode()
    ).hexdigest()

    # Check whether this request was already processed
    existing_key = (
        db.query(IdempotencyKey)
        .filter(
            IdempotencyKey.idempotency_key == idempotency_key
        )
        .first()
    )

    if existing_key:
        if existing_key.request_hash != request_hash:
            raise HTTPException(
                status_code=409,
                detail="Idempotency key reused with different request",
            )

        return JSONResponse(
            status_code=existing_key.status_code,
            content=existing_key.response_body,
        )

    # Find country
    country = (
        db.query(Country)
        .filter(Country.country_code == payload.country_code.upper())
        .first()
    )

    if not country:
        raise HTTPException(status_code=404, detail="Country not found")

    # Find optional grade
    grade_id = None

    if payload.grade_code:
        grade = (
            db.query(Grade)
            .filter(Grade.grade_code == payload.grade_code.upper())
            .first()
        )

        if not grade:
            raise HTTPException(status_code=404, detail="Grade not found")

        grade_id = grade.id

    try:
        # Lock country row to serialize version creation
        db.query(Country).filter(
            Country.id == country.id
        ).with_for_update().first()

        # Calculate next version
        latest_version = (
            db.query(func.max(Policy.version))
            .filter(
                Policy.country_id == country.id,
                Policy.grade_id == grade_id,
                Policy.policy_code == payload.policy_code,
            )
            .scalar()
        )

        next_version = (latest_version or 0) + 1

        policy = Policy(
            country_id=country.id,
            grade_id=grade_id,
            policy_code=payload.policy_code,
            policy_title=payload.policy_title,
            policy_content=payload.policy_content,
            version=next_version,
            effective_from=payload.effective_from,
            effective_to=payload.effective_to,
        )

        db.add(policy)
        db.flush()

        response = PolicyResponse(
            id=policy.id,
            policy_code=policy.policy_code,
            policy_title=policy.policy_title,
            policy_content=policy.policy_content,
            version=policy.version,
            effective_from=policy.effective_from,
        )

        response_body = response.model_dump(mode="json")

        key_record = IdempotencyKey(
            idempotency_key=idempotency_key,
            request_hash=request_hash,
            response_body=response_body,
            status_code=201,
        )

        db.add(key_record)
        db.commit()

        return JSONResponse(
            status_code=201,
            content=response_body,
        )

    except Exception:
        db.rollback()
        raise