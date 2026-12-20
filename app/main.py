import logging
from uuid import uuid4

from fastapi import FastAPI, Request, Depends
from fastapi.responses import JSONResponse


from app.data import CURRENT_EMPLOYEE
from app.schemas import EmployeeProfile, HealthResponse


# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

logger = logging.getLogger("evabot")

app = FastAPI(
    title="EVABOT Employee Profile & Policy API",
    description="Enterprise employee profile and policy service",
    version="1.0.0",
)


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
async def handle_unexpected_exception(
    request: Request,
    exc: Exception,
):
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
    return HealthResponse(
        status="healthy",
        service="EVABOT API",
    )

def get_current_employee():
    return CURRENT_EMPLOYEE

@app.get("/me/profile", response_model=EmployeeProfile)
def get_my_profile(
    employee: EmployeeProfile = Depends(get_current_employee),
):
    """Return the synthetic demo employee profile."""
    return employee