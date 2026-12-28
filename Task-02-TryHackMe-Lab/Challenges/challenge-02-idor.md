# Challenge 02 - Broken Access Control (IDOR)

## Difficulty
Medium

## Category
Broken Access Control

## Scenario
A web application allows users to view their profiles
using unique numeric identifiers.

## Learning Objectives
1. Understand IDOR.
2. Understand object-level authorization.
3. Identify insecure access-control decisions.
4. Learn server-side authorization checks.

## Challenge
Investigate whether a user can access another
user's profile by changing the object identifier.

## Hints
Hint 1: Understand how profile identifiers work.
Hint 2: Authentication does not automatically mean authorization.
Hint 3: Verify user ownership on the server.

## Remediation
Implement server-side authorization checks
for every requested resource.

## Safety
Use only fictional accounts in the local training lab.
