# EVABOT – SQL Performance Notes

## Database
- PostgreSQL 18
- SQLAlchemy ORM
- Connection pooling with pool_pre_ping=True

## Index strategy

| Index | Purpose |
|---|---|
| idx_employees_location | Employee location filtering |
| idx_employees_grade | Employee grade filtering |
| idx_reporting_employee | Employee reporting-line lookup |
| idx_reporting_manager | Manager reporting lookup |
| idx_policies_country | Country policy filtering |
| idx_holidays_country_date | Country holiday filtering and sorting |
| idx_holidays_location | Location holiday filtering |

## Query analysis

Use EXPLAIN ANALYZE to inspect execution plans and actual query timings.

### Employee profile
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM employees
WHERE employee_number = 'EMP001';

### Reporting manager
EXPLAIN (ANALYZE, BUFFERS)
SELECT m.first_name, m.last_name
FROM reporting_lines r
JOIN employees m ON r.manager_id = m.id
WHERE r.employee_id = 2 AND r.effective_to IS NULL;

### Policies
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM policies
WHERE country_id = 1
ORDER BY policy_code
LIMIT 10 OFFSET 0;

### Holidays
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM holidays
WHERE country_id = 1
ORDER BY holiday_date
LIMIT 10 OFFSET 0;

## Performance considerations
1. Pagination limits response size.
2. Indexes support common filtering and joins.
3. Connection pooling reduces repeated connection setup.
4. EXPLAIN ANALYZE helps identify expensive queries.
5. Index overhead should be considered when optimizing writes.
6. Benchmark timings depend on data volume and hardware.

## Benchmarking
Record actual execution times and buffer statistics from the target environment. No unmeasured performance figures are claimed.
