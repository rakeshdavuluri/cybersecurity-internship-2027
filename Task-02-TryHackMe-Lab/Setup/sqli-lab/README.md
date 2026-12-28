# SQL Injection Demonstration Lab

## Overview
A local educational application demonstrating
vulnerable and secure SQL query handling.

## Requirements
- Kali Linux
- Python 3
- SQLite

## Installation
No additional Python packages required.

## Run the Application

```bash
python3 sqli_demo.py

## Normal Login

Username: student
Password: demo123

Expected:
- Vulnerable login: SUCCESS
- Secure login: SUCCESS

## SQL Injection Demonstration

Username: ' OR '1'='1' -- 
Password: anything

Expected:
- Vulnerable login: SUCCESS
- Secure login: FAILED

## Learning Objectives

- Understand SQL injection.
- Identify unsafe SQL query construction.
- Understand parameterized queries.
- Learn SQL injection prevention.

## Safety

Run this demonstration only in the local
training environment.

Do not use these techniques on unauthorized systems.
