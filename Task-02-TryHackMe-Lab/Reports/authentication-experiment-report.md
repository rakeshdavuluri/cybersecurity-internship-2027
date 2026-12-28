# Authentication Security Experiment Report

## 1. Overview
Experiment: Authentication Security
Environment: Kali Linux
Framework: Python Flask
Application URL: http://127.0.0.1:5002

## 2. Objective
To understand password hashing, login validation and
protection against repeated failed authentication attempts.

## 3. Tools Used
- Kali Linux
- Python 3
- Flask
- Werkzeug
- Firefox

## 4. Test Cases

### Test 1: Successful Login
Username: student
Password: SecureLab@123

Expected result: Login successful.

### Test 2: Invalid Password
Username: student
Password: wrong123

Expected result: Invalid username or password.

### Test 3: Invalid Username
Username: admin
Password: admin123

Expected result: Invalid username or password.

### Test 4: Repeated Failed Login
Performed five unsuccessful login attempts
using the student username.

Expected result: Temporary account lockout.

## 5. Technical Analysis

The application uses generate_password_hash()
to store a hashed password.

The check_password_hash() function verifies
the submitted password against the stored hash.

Failed login attempts are counted and a temporary
lockout is triggered after five failures.

## 6. Security Impact

Weak authentication can expose accounts to
unauthorized access and password-guessing attacks.

## 7. Recommendations
- Store passwords using secure password hashing.
- Implement appropriate login throttling.
- Use generic authentication error messages.
- Monitor suspicious login attempts.
- Use secure session management and HTTPS.

## 8. Conclusion

The experiment demonstrated password hashing,
authentication validation and protection against
repeated failed login attempts.

## 9. Evidence
- Screenshots/auth-successful-login.png
- Screenshots/auth-invalid-login.png
- Screenshots/auth-account-lockout.png
