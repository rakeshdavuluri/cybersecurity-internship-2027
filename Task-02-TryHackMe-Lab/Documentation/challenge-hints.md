
# CHALLENGE HINTS
## Web Application Security Training Lab

These hints help students progress without immediately
revealing the complete solutions.

---

# Challenge 01: SQL Injection

### Hint 1
Understand how SQL queries are constructed.

### Hint 2
Look for unsafe string concatenation.

### Hint 3
Compare the vulnerable function with the
parameterized query implementation.

### Hint 4
Observe how the database interprets the supplied input.

# Challenge 02: IDOR

### Hint 1
Understand how application objects are identified.

### Hint 2
Compare the profile endpoints for different user IDs.

### Hint 3
Check whether the server verifies resource ownership.

### Hint 4
Remember that authentication does not automatically
provide authorization.

# Challenge 03: Cross-Site Scripting

### Hint 1
Understand how browsers interpret HTML.

### Hint 2
Compare vulnerable and secure rendering.

### Hint 3
Examine the Jinja2 safe filter.

### Hint 4
Learn how automatic output escaping protects content.

# Challenge 04: Authentication Security

### Hint 1
Understand password hashing.

### Hint 2
Find the password verification function.

### Hint 3
Observe how failed login attempts are counted.

### Hint 4
Understand why repeated login attempts require protection.

# Challenge 05: Security Misconfiguration

### Hint 1
Inspect the application configuration endpoint.

### Hint 2
Compare vulnerable and secure responses.

### Hint 3
Use Firefox Developer Tools to inspect HTTP headers.

### Hint 4
Understand the purpose of browser security headers.

---

## Instructor Note

Hints should be provided progressively.
Students should attempt each exercise independently
before receiving the next hint.
