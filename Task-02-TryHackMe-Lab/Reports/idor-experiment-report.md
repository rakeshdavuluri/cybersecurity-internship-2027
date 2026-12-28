# IDOR Experiment Report

## Experiment
Challenge 02 - Broken Access Control (IDOR)

## Environment
- Kali Linux
- Python 3.13.3
- Flask 3.1.0
- Local training application

## Objective
Demonstrate insecure direct object reference
and compare vulnerable and secure authorization.

## Fictional Users
- Alice: User ID 101
- Bob: User ID 102
- Current simulated user: Alice

## Test Results

### Test 1: Alice accesses her own profile
Endpoint: /vulnerable/profile/101
Result: Access allowed.

### Test 2: Alice accesses Bob's profile
Endpoint: /vulnerable/profile/102
Result: Access allowed without ownership verification.

### Test 3: Alice accesses Bob's profile securely
Endpoint: /secure/profile/102
Result: HTTP 403 Forbidden.

## Vulnerability Explanation
The vulnerable endpoint checks whether the requested
user exists but does not verify ownership.

## Security Impact
Unauthorized users could access private information
belonging to other users.

## Remediation
Implement server-side object-level authorization
checks for every resource request.

## Conclusion
The experiment demonstrates why authentication
alone is insufficient without proper authorization.
