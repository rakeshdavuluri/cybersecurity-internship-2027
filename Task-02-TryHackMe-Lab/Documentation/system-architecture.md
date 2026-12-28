# System Architecture
## Web Application Security Training Lab

## 1. Overview

The project provides five independent web application
security exercises hosted in a local Kali Linux environment.

## 2. Architecture Components

### User Layer
- Student
- Instructor
- Firefox Browser
- Burp Suite Community Edition

### Application Layer
- SQL Injection Lab
- IDOR Lab
- XSS Lab
- Authentication Security Lab
- Security Misconfiguration Lab

### Technology Layer
- Python 3
- Flask
- SQLite
- Werkzeug
- Docker
- OWASP Juice Shop

### Evidence and Documentation Layer
- Challenge Documents
- Student Manual
- Instructor Guide
- Hints and Solutions
- Experiment Reports
- Screenshots

## 3. Application Ports

| Module | Port |
|---|---:|
| SQL Injection | Local Python application |
| IDOR | 5000 |
| XSS | 5001 |
| Authentication | 5002 |
| Security Misconfiguration | 5003 |
| OWASP Juice Shop | 3000 |

## 4. Architecture Flow

Student
  |
  v
Firefox Browser
  |
  v
Local Training Environment
  |
  +-- SQL Injection Lab
  |
  +-- IDOR Lab
  |
  +-- XSS Lab
  |
  +-- Authentication Lab
  |
  +-- Security Misconfiguration Lab
  |
  +-- OWASP Juice Shop
  |
  v
Testing and Observation
  |
  v
Evidence Collection
  |
  v
Experiment Reports

## 5. Security Design

- Training applications use localhost binding.
- Synthetic data is used.
- Vulnerable examples are intentionally isolated.
- Testing is limited to educational environments.
- Evidence is maintained separately from application code.

## 6. Conclusion

The architecture separates the training applications,
testing environment and documentation resources to
support structured practical cybersecurity learning.
