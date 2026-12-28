
# INSTRUCTOR GUIDE
## Web Application Security Training Lab

**Project:** TryHackMe-Style Web Application Security Lab  
**Platform:** Kali Linux  
**Difficulty:** Beginner to Intermediate  
**Modules:** 5

---

# 1. Instructor Overview

This guide provides instructors with the technical
information required to conduct the five practical
web application security exercises.

Each module includes:
- Learning objectives.
- Technical explanation.
- Practical demonstration.
- Expected results.
- Hints.
- Remediation guidance.
- Evaluation points.

All demonstrations must be conducted in the local
training environment.

# 2. Module 1: SQL Injection

## Objective
Understand how unsafe SQL query construction
allows user input to modify query logic.

## Technical Explanation
SQL Injection occurs when untrusted input is directly
combined with SQL statements.

## Demonstration
Application:
Setup/sqli-lab/sqli_demo.py

Test credentials:
Username: student
Password: demo123

SQL injection test input:

Username:
' OR '1'='1' --

Password:
anything

## Expected Results
- Vulnerable login: SUCCESS
- Secure login: FAILED

## Explanation
The vulnerable function constructs SQL using string
concatenation.

The secure function uses parameterized queries.

## Remediation
Use prepared statements and parameterized queries.

# 3. Module 2: IDOR

## Objective
Understand broken object-level authorization.

## Technical Explanation
IDOR occurs when an application exposes an object
through an identifier without checking whether the
requesting user is authorized to access it.

## Demonstration
Application:
Setup/idor-lab/idor_demo.py

Endpoints:

/vulnerable/profile/101
/vulnerable/profile/102
/secure/profile/102

## Expected Results
- Vulnerable profile 101: Alice's profile.
- Vulnerable profile 102: Bob's profile.
- Secure profile 102: Access denied.

## Explanation
The vulnerable endpoint does not verify ownership.
The secure endpoint checks the current user's identity.

## Remediation
Implement server-side object-level authorization
for every protected resource.

# 4. Module 3: Cross-Site Scripting

## Objective
Understand unsafe HTML rendering and output encoding.

## Technical Explanation
XSS allows untrusted content to be interpreted
as executable browser content.

## Demonstration
Application:
Setup/xss-lab/xss_demo.py

HTML test:

<b>Hello XSS Lab</b>

JavaScript execution test:

<img src="invalid-image"
onerror="this.insertAdjacentText('afterend','JS-RAN')">

## Expected Results
- Vulnerable section interprets HTML.
- Vulnerable section executes the event handler.
- Secure section displays the payload as text.

## Explanation
The vulnerable rendering uses the Jinja2 safe filter.
The secure rendering uses automatic HTML escaping.

## Remediation
Use context-aware output encoding and safe rendering.
Sanitize HTML when user-generated HTML is required.

# 5. Module 4: Authentication Security

## Objective
Understand password hashing and repeated
failed-login protection.

## Technical Explanation
Password hashing protects stored credentials.
Login throttling helps reduce repeated guessing attempts.

## Demonstration
Application:
Setup/auth-lab/auth_demo.py

Training credentials:

Username: student
Password: SecureLab@123

## Expected Results
- Correct credentials: Login successful.
- Incorrect credentials: Generic error.
- Five failed attempts: Temporary lockout.

## Explanation
The application uses:
- generate_password_hash()
- check_password_hash()

A simple in-memory counter tracks failed attempts.

## Remediation
Use appropriate password hashing, persistent
rate limiting, secure sessions and monitoring.

# 6. Module 5: Security Misconfiguration

## Objective
Identify configuration exposure and missing
HTTP security headers.

## Demonstration
Application:
Setup/misconfiguration-lab/misconfig_demo.py

Endpoints:

/vulnerable/config
/secure/config
/vulnerable/response
/secure/response

## Expected Results
- Vulnerable configuration exposes simulated details.
- Secure configuration limits returned information.
- Vulnerable response lacks selected security headers.
- Secure response includes selected security headers.

## Explanation
Security headers provide additional browser-side
protections.

The secure endpoint demonstrates:
- X-Content-Type-Options
- X-Frame-Options
- Content-Security-Policy
- Referrer-Policy

## Remediation
Avoid exposing sensitive configuration, disable
debug mode in production and configure appropriate
security headers.

# 7. Common Student Mistakes

1. Running an application from the wrong directory.
2. Using an incorrect localhost port.
3. Closing the terminal running the Flask server.
4. Confusing authentication with authorization.
5. Assuming HTML rendering always means JavaScript execution.
6. Failing to compare vulnerable and secure responses.
7. Capturing screenshots without visible test results.

# 8. Evaluation Guidance

Evaluate students based on:

- Understanding of the vulnerability.
- Correct practical execution.
- Interpretation of test results.
- Knowledge of remediation.
- Quality of technical reporting.
- Evidence screenshots.

# 9. Instructor Safety Notes

- Use only the local training applications.
- Never expose vulnerable applications publicly.
- Use synthetic training data.
- Do not use real credentials.
- Explain limitations of simplified demonstrations.
- Keep instructor solutions separate from student materials.

# 10. Conclusion

This guide supports instructors in delivering
a structured introduction to five common web
application security topics.

**End of Instructor Guide**
