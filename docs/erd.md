# EVABOT – HR Database ERD

## Database
PostgreSQL 18

## Tables

1. countries
2. grades
3. locations
4. employees
5. reporting_lines
6. policies
7. holidays
8. idempotency_keys

## Relationships

- One country has multiple locations.
- One grade can be assigned to multiple employees.
- One location can have multiple employees.
- Employees can have reporting relationships with other employees.
- Policies can apply to a country and optionally a grade.
- Holidays can apply to a country and optionally a specific location.
- Idempotency keys prevent duplicate write operations.

## Important Design Decisions

- Primary keys use generated identifiers.
- Foreign keys maintain referential integrity.
- Employee emails and employee numbers are unique.
- Reporting lines support effective dates.
- Employees cannot report to themselves.
- Policies support versioning and effective dates.
- Holidays use DATE data types.
- Idempotency records store request hashes and responses.
- Indexes will support filtering, joins and pagination.

## Reporting Manager

The reporting manager is retrieved using a self-join
between employees and reporting_lines.

The API returns the manager's full name rather than
exposing the manager's internal database ID.
