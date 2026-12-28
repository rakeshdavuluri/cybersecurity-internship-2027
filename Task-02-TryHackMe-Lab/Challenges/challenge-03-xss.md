# Challenge 03 - Cross-Site Scripting (XSS)

## Difficulty
Medium

## Category
Web Application Security - XSS

## Scenario
A web application allows users to submit comments.
The application may display untrusted input unsafely.

## Learning Objectives
1. Understand reflected and stored XSS.
2. Identify unsafe HTML rendering.
3. Understand browser-side script execution.
4. Learn output encoding and sanitization.

## Challenge
Compare vulnerable and secure comment rendering
using harmless local test input.

## Hints
Hint 1: Understand how browsers interpret HTML.
Hint 2: Investigate how user input is displayed.
Hint 3: Use context-appropriate output encoding.

## Remediation
Escape untrusted output and use safe rendering APIs.

## Safety
Perform all testing in the local training environment.

## Practical Lab Implementation

### Environment
- Operating System: Kali Linux
- Framework: Python Flask
- Browser: Mozilla Firefox
- Application URL: http://127.0.0.1:5001

### Practical Tasks

1. Start the local Flask XSS application.
2. Open the application in Firefox.
3. Submit harmless HTML input.
4. Compare vulnerable and secure rendering.
5. Test JavaScript execution using a local event-handler payload.
6. Observe the difference between both rendering methods.

### Test Case 1: HTML Injection

Input:

`<b>Hello XSS Lab</b>`

Expected results:
- Vulnerable rendering interprets the HTML.
- Secure rendering displays the HTML tags as text.

### Test Case 2: JavaScript Execution

Input:

`<img src="invalid-image" onerror="this.insertAdjacentText('afterend','JS-RAN')">`

Expected results:
- Vulnerable rendering executes the event handler.
- Secure rendering displays the payload as text.

### Learning Outcome

Students learn how unsafe HTML rendering can lead to XSS and how automatic output encoding helps prevent it.

### Evidence

- Screenshots/xss-html-injection.png
- Screenshots/xss-javascript-execution.png

### Completion Status

The local XSS demonstration has been implemented and tested successfully.
