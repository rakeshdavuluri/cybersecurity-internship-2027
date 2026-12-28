
# CHALLENGE SOLUTIONS
## Instructor Reference

This document contains the expected solutions for
the five local training challenges.

Do not distribute this document before students
complete their attempts.

---

# 1. SQL Injection

### Vulnerability
Unsafe SQL string concatenation.

### Test
Username: ' OR '1'='1' --
Password: anything

### Expected Result
Vulnerable login succeeds while parameterized
login fails.

### Solution
Use parameterized SQL queries.

# 2. IDOR

### Vulnerability
Missing object-level authorization.

### Test
Compare:

/vulnerable/profile/101
/vulnerable/profile/102
/secure/profile/102

### Expected Result
The vulnerable endpoint returns another user's
profile. The secure endpoint denies access.

### Solution
Verify that the authenticated user is authorized
to access the requested resource.

# 3. Cross-Site Scripting

### Vulnerability
Unsafe HTML rendering.

### Test
Submit harmless HTML and the local JavaScript
event-handler test from the challenge.

### Expected Result
The vulnerable section interprets the HTML and
executes the event handler. The secure section
displays the payload as text.

### Solution
Use automatic output escaping and context-aware
encoding. Avoid unsafe HTML rendering.

# 4. Authentication Security

### Vulnerability
The exercise demonstrates authentication controls,
including password hashing and failed-attempt protection.

### Test
Username: student
Password: SecureLab@123

Then submit incorrect credentials five times.

### Expected Result
Valid login succeeds. Repeated failures trigger
the demonstration lockout.

### Solution
Use secure password hashing, suitable login
throttling and secure session management.

# 5. Security Misconfiguration

### Vulnerability
Simulated configuration exposure and missing
selected HTTP security headers.

### Test
Compare the vulnerable and secure endpoints.

### Expected Result
The vulnerable endpoint exposes simulated details
and omits selected headers. The secure endpoint
limits the information and adds the headers.

### Solution
Protect configuration data and apply suitable
security headers.

---

## Important Limitations

These solutions apply to the simplified local
training applications. They are educational examples,
not complete production security implementations.
