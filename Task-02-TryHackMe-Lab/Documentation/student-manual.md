
# STUDENT MANUAL
## Web Application Security Training Lab

**Project:** TryHackMe-Style Web Application Security Lab  
**Platform:** Kali Linux  
**Difficulty:** Beginner to Intermediate  
**Modules:** 5  
**Environment:** Localhost Training Environment

---

# 1. Introduction

Welcome to the Web Application Security Training Lab.

This project provides practical exercises to help students
understand common web application vulnerabilities.

Students will work with intentionally vulnerable local
applications and compare insecure behaviour with secure
implementations.

All exercises are designed for educational purposes.

# 2. Learning Objectives

After completing this training, students should be able to:

1. Understand SQL Injection vulnerabilities.
2. Identify Insecure Direct Object References (IDOR).
3. Understand Cross-Site Scripting (XSS).
4. Explain secure authentication practices.
5. Identify common security misconfigurations.
6. Understand basic vulnerability remediation.
7. Analyse application behaviour using browser tools.

# 3. Prerequisites

Students should have:

- Basic computer knowledge.
- Basic understanding of web applications.
- Familiarity with Python fundamentals.
- Basic knowledge of HTTP requests and responses.
- Kali Linux or another compatible Linux environment.

# 4. Tools and Technologies

| Tool | Purpose |
|---|---|
| Kali Linux | Training operating system |
| Python 3 | Application development |
| Flask | Local web applications |
| SQLite | SQL Injection demonstration |
| Firefox | Browser testing |
| Burp Suite Community | HTTP traffic inspection |
| Docker | OWASP Juice Shop environment |

# 5. Lab Installation and Setup

## Step 1: Prepare Kali Linux

Update the package list:

sudo apt update

## Step 2: Check Python

python3 --version

## Step 3: Check Flask

python3 -m pip show flask

If Flask is unavailable, install it in a dedicated virtual
environment using pip.

## Step 4: Navigate to the project

cd ~/Cybersecurity-Internship/Task-02-TryHackMe-Lab

## Step 5: Start the required application

Each practical module has its own Python application.

Navigate to the corresponding Setup folder and run
the application using Python 3.

# 6. Training Modules

## Module 1: SQL Injection

**Difficulty:** Easy

**Objective:** Understand how unsafe SQL queries can
allow input to alter database query logic.

Students will:
- Examine vulnerable SQL query construction.
- Perform a normal login test.
- Compare vulnerable and parameterized queries.
- Understand SQL injection prevention.

**Application:** Setup/sqli-lab/sqli_demo.py

## Module 2: IDOR

**Difficulty:** Medium

**Objective:** Understand broken object-level access control.

Students will:
- Examine profile access endpoints.
- Compare access to different user records.
- Identify missing ownership checks.
- Understand authorization controls.

**Application:** Setup/idor-lab/idor_demo.py

## Module 3: Cross-Site Scripting

**Difficulty:** Medium

**Objective:** Understand unsafe HTML rendering and
JavaScript execution.

Students will:
- Submit harmless HTML input.
- Compare vulnerable and secure rendering.
- Observe a local JavaScript execution demonstration.
- Understand automatic output escaping.

**Application:** Setup/xss-lab/xss_demo.py

## Module 4: Authentication Security

**Difficulty:** Medium

**Objective:** Understand secure password handling
and failed-login protection.

Students will:
- Perform successful authentication.
- Test incorrect credentials.
- Understand password hashing.
- Observe repeated failed-login protection.

**Application:** Setup/auth-lab/auth_demo.py

## Module 5: Security Misconfiguration

**Difficulty:** Medium

**Objective:** Identify insecure configuration and
missing HTTP security headers.

Students will:
- Inspect simulated configuration exposure.
- Compare vulnerable and secure endpoints.
- Inspect HTTP response headers.
- Understand security-header protections.

**Application:** Setup/misconfiguration-lab/misconfig_demo.py

# 7. Evidence Collection

Students should record their observations and capture
screenshots during each exercise.

Evidence should include:

- Application interface.
- Test inputs.
- Observed vulnerable behaviour.
- Secure implementation comparison.
- Final test results.

Screenshots should be stored in the Screenshots folder.

# 8. Reporting Requirements

For every module, students should document:

1. Experiment objective.
2. Environment and tools.
3. Testing procedure.
4. Test inputs.
5. Expected results.
6. Actual observations.
7. Security impact.
8. Remediation.
9. Conclusion.
10. Supporting screenshots.

# 9. Safety Guidelines

- Perform all exercises only in the provided local lab.
- Do not test public websites without authorization.
- Do not use real credentials or personal information.
- Do not expose training applications to public networks.
- Keep intentionally vulnerable applications isolated.
- Stop the application after completing the exercise.

# 10. Assessment Criteria

| Assessment area | Weight |
|---|---:|
| Technical understanding | 20% |
| Practical execution | 30% |
| Vulnerability analysis | 20% |
| Remediation knowledge | 15% |
| Documentation and evidence | 15% |
| Total | 100% |

# 11. Expected Learning Outcome

Students should be able to identify common web application
security weaknesses, demonstrate their behaviour in a
controlled environment and explain appropriate remediation.

# 12. Conclusion

This training lab provides a practical introduction to
web application security testing.

By completing all five modules, students gain experience
with vulnerability identification, secure coding concepts,
testing methodology and technical reporting.

**End of Student Manual**
