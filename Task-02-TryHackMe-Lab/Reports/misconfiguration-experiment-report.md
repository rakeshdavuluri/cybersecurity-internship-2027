# Security Misconfiguration Experiment Report

## 1. Experiment Overview

**Experiment:** Security Misconfiguration Demonstration

**Environment:** Kali Linux  
**Framework:** Python Flask  
**Browser:** Mozilla Firefox  
**Application:** Local Security Misconfiguration Lab  
**URL:** http://127.0.0.1:5003

## 2. Objective

To identify common security misconfigurations, understand information disclosure and compare HTTP responses with and without selected security headers.

## 3. Tools Used

- Kali Linux
- Python 3
- Flask
- Mozilla Firefox Developer Tools
- HTTP Network Inspector

## 4. Test Cases and Results

### Test 1: Exposed Configuration

**Endpoint:** `/vulnerable/config`

**Observation:** The endpoint exposed simulated application configuration, including the development environment and debug-mode setting.

**Result:** Successful demonstration of information disclosure.

### Test 2: Secure Configuration

**Endpoint:** `/secure/config`

**Observation:** The endpoint returned limited configuration information without exposing the simulated secret key.

**Result:** Secure configuration comparison successful.

### Test 3: Missing Security Headers

**Endpoint:** `/vulnerable/response`

**Observation:** The response did not contain the four selected security headers.

**Result:** Missing security-header protections identified.

### Test 4: Secure Response Headers

**Endpoint:** `/secure/response`

**Observation:** The response included:

- X-Content-Type-Options: nosniff
- X-Frame-Options: DENY
- Content-Security-Policy: default-src 'self'
- Referrer-Policy: no-referrer

**Result:** Security-header implementation verified.

## 5. Technical Analysis

The vulnerable configuration endpoint demonstrated how exposing internal application details can provide unnecessary information to an attacker.

The secure configuration endpoint returned only intended information.

The vulnerable response omitted selected HTTP security headers, while the secure response included additional browser-side protections.

## 6. Security Impact

Security misconfiguration may result in:

- Unnecessary information disclosure.
- Increased exposure to browser-based attacks.
- Weaker protection against clickjacking.
- Greater risk from unsafe resource loading.
- Exposure of sensitive configuration details.

Actual impact depends on the application and its deployment.

## 7. Remediation

- Disable debug mode in production.
- Never expose sensitive configuration values.
- Apply appropriate HTTP security headers.
- Restrict access to administrative endpoints.
- Review application configuration regularly.
- Follow secure deployment practices.

## 8. Conclusion

The experiment successfully demonstrated simulated information disclosure and missing security headers.

The comparison between vulnerable and secure endpoints helped explain how secure configuration and appropriate HTTP response headers improve application security.

## 9. Evidence

- Screenshots/misconfig-exposed-config.png
- Screenshots/misconfig-secure-config.png
- Screenshots/misconfig-missing-headers.png
- Screenshots/misconfig-secure-headers.png

## 10. Safety

All testing was performed against a locally hosted educational application at 127.0.0.1.
