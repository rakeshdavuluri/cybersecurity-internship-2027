# SQL Injection Experiment Report

## Experiment
Challenge 01 - SQL Injection

## Environment
- Kali Linux
- Python 3.13.3
- SQLite
- Local training application

## Objective
Compare vulnerable SQL query construction
with secure parameterized query handling.

## Test Input
Username: ' OR '1'='1' -- 
Password: anything

## Observed Results
- Vulnerable login: SUCCESS
- Secure login: FAILED

## Analysis
The vulnerable function concatenates user input
directly into an SQL query.

The crafted input changes the SQL condition
and comments out the password condition.

The secure function uses parameterized queries,
so the input is treated as ordinary data.

## Security Impact
Unsafe SQL construction can allow unauthorized
access and potentially expose or modify database data.

## Remediation
Use parameterized queries and avoid
concatenating untrusted input into SQL statements.

## Conclusion
The experiment demonstrates why parameterized
queries are essential for SQL injection prevention.
