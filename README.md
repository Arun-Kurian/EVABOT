# EVABOT – Employee Profile & Policy API

## 1. Project Overview

EVABOT is a lightweight enterprise Employee Profile and Policy API developed using FastAPI and Pydantic.

The project demonstrates REST API development, request tracking, structured logging, response validation, exception handling, and automated testing.

It serves as the foundation for a future employee service platform with authentication, authorization, and database integration.

## 2. Features

- Employee profile retrieval.
- API health monitoring.
- Pydantic-based request and response contracts.
- Unique request ID tracking.
- Structured application logging.
- Centralized exception handling.
- Safe error responses.
- Automated API testing using pytest.
- Interactive API documentation using Swagger UI.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API framework |
| Pydantic | Data validation |
| Uvicorn | ASGI application server |
| Pytest | Automated testing |
| HTTPX | API testing client |

## 4. Project Structure

```text
EVABOT/
├── app/
│   ├── main.py
│   ├── schemas.py
│   └── data.py
├── tests/
│   └── test_api.py
├── docs/
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

### Clone the repository

```bash
git clone <repository-url>
cd EVABOT
```

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## 6. API Endpoints


| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API health |
| GET | `/me/profile` | Retrieves synthetic employee profile |
| GET | `/docs` | Interactive Swagger documentation |

## 7. API Documentation

FastAPI automatically generates interactive API documentation.

Swagger UI:

`http://127.0.0.1:8000/docs`

ReDoc:

`http://127.0.0.1:8000/redoc`

## 8. Testing

The project uses pytest and FastAPI TestClient for automated API testing.

Run the complete test suite:

```bash
pytest -v
```

Current test coverage includes:

- Health endpoint validation.
- Employee profile endpoint validation.
- Response contract validation.
- Unknown endpoint handling.
- Request ID verification.
- Safe unexpected-error handling.

## 9. Security Considerations

- Employee information is synthetic.
- The current profile endpoint uses a fixed demo identity.
- Authentication and authorization are not implemented.
- Unexpected errors return generic client-facing messages.
- Request IDs support application troubleshooting.

## 10. Technical Decisions

- FastAPI provides lightweight REST API development.
- Pydantic ensures structured response validation.
- Middleware supports request ID tracking.
- Centralized exception handling prevents internal error details from leaking through unexpected-error responses.
- Pytest enables repeatable automated testing.

## 11. Future Enhancements

The following features are planned for subsequent development phases:

1. JWT-based authentication.
2. Role-based access control.
3. SQLite database integration.
4. Employee CRUD operations.
5. Employee policy management.
6. Improved test coverage.
7. Docker containerization.
8. CI/CD pipeline integration.

## 12. Project Status

**Phase 1 – API Foundation: Implemented**

The current implementation provides the foundational employee API, request tracking, structured logging, error handling, and automated tests.

Database persistence, authentication, authorization, and policy-management capabilities remain future enhancements.

## Week 2 – EVABOT Employee Profile & Policy API

### Technology
- Python and FastAPI
- PostgreSQL 18
- SQLAlchemy ORM
- Pydantic
- JWT authentication
- Argon2 password hashing
- Pytest
- Postman

### Features
- Employee profile retrieval through GET /me/profile
- Country-based policy retrieval with pagination
- Holiday retrieval with country and location filters
- Policy creation with idempotency keys
- Automatic policy version increments
- JWT-based authentication
- Role-based authorization for policy creation
- Request ID tracking and safe exception responses

### Database setup

Create the PostgreSQL database and execute:

```bash
psql -d evabot_db -f sql/schema.sql
psql -d evabot_db -f sql/seed.sql
