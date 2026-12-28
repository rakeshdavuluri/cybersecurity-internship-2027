
# Challenge 05 - Security Misconfiguration

## Difficulty
Medium

## Category
Web Application Security - Security Misconfiguration

## Scenario
A web application has insecure configuration settings
and does not implement appropriate security headers.

Students must identify the weaknesses and compare
vulnerable and secure configurations.

## Learning Objectives
1. Understand security misconfiguration.
2. Identify information disclosure.
3. Understand HTTP security headers.
4. Learn secure configuration practices.

## Lab Environment
- Kali Linux
- Python 3
- Flask
- Mozilla Firefox
- Firefox Developer Tools

## Application URL
http://127.0.0.1:5003

## Challenge Tasks
1. Start the local Flask application.
2. Inspect the vulnerable configuration endpoint.
3. Compare it with the secure configuration endpoint.
4. Inspect HTTP response headers.
5. Identify missing security protections.
6. Explain the purpose of the selected security headers.

## Test Case 1: Exposed Configuration
Endpoint: /vulnerable/config

Expected result:
Simulated application configuration is exposed.

## Test Case 2: Secure Configuration
Endpoint: /secure/config

Expected result:
Sensitive simulated configuration values are not exposed.

## Test Case 3: Missing Security Headers
Endpoint: /vulnerable/response

Expected result:
The four selected security headers are absent.

## Test Case 4: Secure Response Headers
Endpoint: /secure/response

Expected result:
The response includes:
- X-Content-Type-Options
- X-Frame-Options
- Content-Security-Policy
- Referrer-Policy

## Hints
1. Inspect the JSON response.
2. Compare vulnerable and secure endpoints.
3. Open Firefox Developer Tools.
4. Inspect Network and Response Headers.
5. Research the purpose of each security header.

## Remediation
- Disable debug mode in production.
- Never expose sensitive configuration values.
- Apply suitable HTTP security headers.
- Restrict access to administrative endpoints.
- Review application configurations regularly.

## Safety
All testing must remain within the local training environment.

## Evidence
- Screenshots/misconfig-exposed-config.png
- Screenshots/misconfig-secure-config.png
- Screenshots/misconfig-missing-headers.png
- Screenshots/misconfig-secure-headers.png

## Completion Status
Completed.

All four practical tests were performed in the local
training environment. Evidence screenshots and the
experiment report were saved.
