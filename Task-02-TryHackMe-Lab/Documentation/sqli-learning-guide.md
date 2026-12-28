
# SQL Injection - Learning Guide

## 1. What is SQL Injection?
SQL Injection occurs when untrusted input is
incorrectly included in an SQL query.

## 2. Why does it happen?
- Unsafe string concatenation.
- Missing parameterized queries.
- Inadequate input handling.

## 3. Security Impact
- Unauthorized data access.
- Authentication bypass.
- Data modification or deletion.
- Exposure of sensitive information.

## 4. Vulnerable Query Example

```sql
SELECT * FROM users
WHERE username = 'USER_INPUT'
AND password = 'PASSWORD_INPUT';
