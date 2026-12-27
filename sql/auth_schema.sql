CREATE TABLE roles (
    id SERIAL PRIMARY KEY,
    role_name VARCHAR(30) UNIQUE NOT NULL
);

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    employee_id INTEGER UNIQUE NOT NULL
        REFERENCES employees(id),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role_id INTEGER NOT NULL REFERENCES roles(id),
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO roles (role_name)
VALUES ('EMPLOYEE'), ('HR'), ('ADMIN')
ON CONFLICT (role_name) DO NOTHING;

CREATE INDEX idx_users_role ON users(role_id);
