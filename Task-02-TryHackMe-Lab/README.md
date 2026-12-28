# Web Application Security Training Lab

**Cybersecurity Internship - Task 02**

## Project Overview
A local TryHackMe-style cybersecurity training environment built using Python, Flask, SQLite and OWASP Juice Shop.

## Learning Modules
1. SQL Injection
2. Insecure Direct Object Reference (IDOR)
3. Cross-Site Scripting (XSS)
4. Authentication Security
5. Security Misconfiguration

## Technologies
- Kali Linux
- Python 3
- Flask and Werkzeug
- SQLite
- Docker
- OWASP Juice Shop
- Burp Suite Community Edition

## Installation
Create a virtual environment:
`python3 -m venv venv`

Activate it:
`source venv/bin/activate`

Install dependencies:
`pip install -r requirements.txt`

## Run the Modules
- SQLi: `python3 Setup/sqli-lab/sqli_demo.py`
- IDOR: `python3 Setup/idor-lab/idor_demo.py` (port 5000)
- XSS: `python3 Setup/xss-lab/xss_demo.py` (port 5001)
- Authentication: `python3 Setup/auth-lab/auth_demo.py` (port 5002)
- Misconfiguration: `python3 Setup/misconfiguration-lab/misconfig_demo.py` (port 5003)

## Documentation and Evidence
See the Challenges, Documentation, Hints, Solutions, Reports and Screenshots folders.

## Safety
For local educational use only. Test external systems only with explicit authorization. Keep vulnerable applications restricted to localhost.

## Project Status
Five practical modules and supporting documentation have been created. Final validation and GitHub submission preparation are in progress.
