CREATE TABLE countries (
    id SERIAL PRIMARY KEY,
    country_code VARCHAR(3) UNIQUE NOT NULL,
    country_name VARCHAR(100) NOT NULL
);

CREATE TABLE grades (
    id SERIAL PRIMARY KEY,
    grade_code VARCHAR(20) UNIQUE NOT NULL,
    grade_name VARCHAR(100) NOT NULL
);

CREATE TABLE locations (
    id SERIAL PRIMARY KEY,
    country_id INTEGER NOT NULL REFERENCES countries(id),
    location_code VARCHAR(20) UNIQUE NOT NULL,
    location_name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL
);

CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    employee_number VARCHAR(30) UNIQUE NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    grade_id INTEGER REFERENCES grades(id),
    location_id INTEGER REFERENCES locations(id),
    hire_date DATE NOT NULL,
    employment_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT valid_employment_status
        CHECK (employment_status IN ('ACTIVE', 'INACTIVE', 'ON_LEAVE'))
);

CREATE TABLE reporting_lines (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER NOT NULL REFERENCES employees(id),
    manager_id INTEGER NOT NULL REFERENCES employees(id),
    effective_from DATE NOT NULL,
    effective_to DATE,
    CONSTRAINT no_self_reporting CHECK (employee_id <> manager_id),
    CONSTRAINT valid_reporting_dates
        CHECK (effective_to IS NULL OR effective_to >= effective_from)
);

CREATE TABLE policies (
    id SERIAL PRIMARY KEY,
    country_id INTEGER NOT NULL REFERENCES countries(id),
    grade_id INTEGER REFERENCES grades(id),
    policy_code VARCHAR(30) NOT NULL,
    policy_title VARCHAR(200) NOT NULL,
    policy_content TEXT NOT NULL,
    version INTEGER NOT NULL DEFAULT 1,
    effective_from DATE NOT NULL,
    effective_to DATE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT valid_policy_version CHECK (version > 0),
    CONSTRAINT valid_policy_dates
        CHECK (effective_to IS NULL OR effective_to >= effective_from),
    CONSTRAINT unique_policy_version
        UNIQUE (country_id, grade_id, policy_code, version)
);

CREATE TABLE holidays (
    id SERIAL PRIMARY KEY,
    country_id INTEGER NOT NULL REFERENCES countries(id),
    location_id INTEGER REFERENCES locations(id),
    holiday_name VARCHAR(150) NOT NULL,
    holiday_date DATE NOT NULL,
    description TEXT
);

CREATE TABLE idempotency_keys (
    id SERIAL PRIMARY KEY,
    idempotency_key VARCHAR(255) UNIQUE NOT NULL,
    request_hash VARCHAR(64) NOT NULL,
    response_body JSONB,
    status_code INTEGER,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for common filters, joins and pagination
CREATE INDEX idx_employees_location ON employees(location_id);
CREATE INDEX idx_employees_grade ON employees(grade_id);
CREATE INDEX idx_reporting_employee ON reporting_lines(employee_id);
CREATE INDEX idx_reporting_manager ON reporting_lines(manager_id);
CREATE INDEX idx_policies_country ON policies(country_id);
CREATE INDEX idx_holidays_country_date ON holidays(country_id, holiday_date);
CREATE INDEX idx_holidays_location ON holidays(location_id);

-- Authentication and authorization tables
CREATE TABLE roles (
    id SERIAL PRIMARY KEY,
    role_name VARCHAR(30) UNIQUE NOT NULL
);

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER UNIQUE NOT NULL REFERENCES employees(id),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role_id INTEGER NOT NULL REFERENCES roles(id),
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
