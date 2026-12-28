# Challenge 04 - Authentication Security

## Difficulty
Medium

## Category
Web Application Security - Authentication

## Scenario
A web application provides a login system.
Students must examine password storage, login validation
and protection against repeated failed attempts.

## Learning Objectives
1. Understand password hashing.
2. Understand password verification.
3. Identify weak authentication practices.
4. Understand failed-login protection.

## Lab Environment
- Kali Linux
- Python 3
- Flask
- Werkzeug
- Firefox

## Application URL
http://127.0.0.1:5002

## Challenge Tasks
1. Start the authentication application.
2. Perform a successful login.
3. Test incorrect credentials.
4. Test repeated failed login attempts.
5. Observe temporary lockout behaviour.
6. Explain password hashing.

## Test Credentials
Username: student
Password: SecureLab@123

## Expected Results
- Correct credentials produce successful login.
- Incorrect credentials produce a generic error.
- Five failed attempts trigger temporary lockout.
- Password verification uses a secure hash.

## Hints
1. Examine password hashing.
2. Understand generate_password_hash().
3. Understand check_password_hash().
4. Observe failed-attempt counting.

## Remediation
- Store passwords using secure password hashing.
- Implement login throttling.
- Use generic authentication error messages.
- Monitor suspicious login activity.

## Safety
All testing must remain within the local training environment.

## Evidence
- Screenshots/auth-successful-login.png
- Screenshots/auth-invalid-login.png
- Screenshots/auth-account-lockout.png

## Completion Status
Completed.
