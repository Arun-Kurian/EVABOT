INSERT INTO countries (country_code, country_name) VALUES
('IND', 'India'),
('USA', 'United States'),
('GBR', 'United Kingdom');

INSERT INTO grades (grade_code, grade_name) VALUES
('G1', 'Associate'),
('G2', 'Senior Associate'),
('G3', 'Manager'),
('G4', 'Senior Manager');

INSERT INTO locations (country_id, location_code, location_name, city) VALUES
(1, 'BLR', 'Bangalore Office', 'Bengaluru'),
(1, 'MUM', 'Mumbai Office', 'Mumbai'),
(2, 'NYC', 'New York Office', 'New York'),
(2, 'SFO', 'San Francisco Office', 'San Francisco'),
(3, 'LON', 'London Office', 'London');

INSERT INTO employees
(employee_number, first_name, last_name, email, grade_id, location_id, hire_date)
VALUES
('EMP001', 'Arun', 'Kurian', 'arun@example.com', 4, 1, '2020-01-15'),
('EMP002', 'Priya', 'Sharma', 'priya@example.com', 3, 1, '2021-03-10'),
('EMP003', 'Rahul', 'Nair', 'rahul@example.com', 2, 1, '2022-06-20'),
('EMP004', 'Ananya', 'Rao', 'ananya@example.com', 1, 2, '2023-02-01'),
('EMP005', 'John', 'Smith', 'john@example.com', 4, 3, '2019-07-12'),
('EMP006', 'Emily', 'Davis', 'emily@example.com', 3, 3, '2021-09-05'),
('EMP007', 'Michael', 'Brown', 'michael@example.com', 2, 4, '2022-11-18'),
('EMP008', 'Sarah', 'Wilson', 'sarah@example.com', 1, 4, '2024-01-08'),
('EMP009', 'James', 'Taylor', 'james@example.com', 3, 5, '2020-05-25'),
('EMP010', 'Oliver', 'Jones', 'oliver@example.com', 1, 5, '2023-08-14');

INSERT INTO reporting_lines
(employee_id, manager_id, effective_from)
VALUES
(2, 1, '2021-03-10'),
(3, 2, '2022-06-20'),
(4, 2, '2023-02-01'),
(6, 5, '2021-09-05'),
(7, 6, '2022-11-18'),
(8, 6, '2024-01-08'),
(10, 9, '2023-08-14');

INSERT INTO policies
(country_id, grade_id, policy_code, policy_title, policy_content, version, effective_from)
VALUES
(1, NULL, 'LEAVE-IND', 'India Leave Policy', 'Annual leave entitlement follows company policy.', 1, '2026-01-01'),
(1, 3, 'WFH-IND-MGR', 'India Manager Remote Work Policy', 'Managers may work remotely subject to approval.', 1, '2026-01-01'),
(2, NULL, 'LEAVE-USA', 'USA Leave Policy', 'Leave entitlement follows applicable company policy.', 1, '2026-01-01'),
(3, NULL, 'LEAVE-UK', 'UK Leave Policy', 'Annual leave entitlement follows company policy.', 1, '2026-01-01');

INSERT INTO holidays
(country_id, location_id, holiday_name, holiday_date, description)
VALUES
(1, NULL, 'Republic Day', '2026-01-26', 'National holiday in India'),
(1, 1, 'Karnataka Rajyotsava', '2026-11-01', 'Regional holiday in Bengaluru'),
(2, NULL, 'Independence Day', '2026-07-04', 'National holiday in USA'),
(3, NULL, 'Christmas Day', '2026-12-25', 'Public holiday in UK');

-- Default application roles
INSERT INTO roles (role_name)
VALUES
('EMPLOYEE'),
('HR'),
('ADMIN');
