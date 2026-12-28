# XSS Experiment Report

## 1. Experiment Overview

**Experiment:** Cross-Site Scripting (XSS) Demonstration

**Difficulty:** Medium

**Environment:** Kali Linux

**Application:** Local Flask XSS Training Lab

**URL:** http://127.0.0.1:5001

## 2. Objective

To understand how Cross-Site Scripting occurs and compare vulnerable HTML rendering with secure output encoding.

## 3. Lab Setup

- Kali Linux
- Python 3
- Flask
- Firefox browser
- Localhost environment

## 4. Testing Procedure

1. Started the local Flask application.
2. Opened the application in Firefox.
3. Submitted harmless HTML input.
4. Compared vulnerable and secure rendering.
5. Tested a JavaScript event-handler payload.
6. Observed the difference between both rendering methods.

## 5. Test Cases and Results

### Test Case 1: HTML Injection

**Input:**

`<b>Hello XSS Lab</b>`

**Vulnerable result:** HTML was interpreted and displayed as bold text.

**Secure result:** HTML tags were displayed as plain text.

**Status:** Successful.

### Test Case 2: JavaScript Execution

**Input:**

`<img src="invalid-image" onerror="this.insertAdjacentText('afterend','JS-RAN')">`

**Vulnerable result:** The browser displayed JS-RAN after the image failed to load, confirming JavaScript execution.

**Secure result:** The payload was displayed as plain text.

**Status:** Successful.

## 6. Technical Analysis

The vulnerable section used the Jinja2 `safe` filter:

`{{ vulnerable_content|safe }}`

This disabled automatic HTML escaping and allowed the browser to interpret submitted HTML and execute the event handler.

The secure section used:

`{{ secure_content }}`

Jinja2 automatically escaped the submitted content, preventing the browser from interpreting it as executable HTML.

## 7. Security Impact

In a real application, an exploitable XSS vulnerability may allow an attacker to:

- Execute scripts in another user's browser.
- Modify page content.
- Perform actions within the victim's authenticated session.
- Steal sensitive information accessible to the page.

Actual impact depends on the application and its security controls.

## 8. Remediation

- Apply context-aware output encoding.
- Avoid rendering untrusted input with unsafe HTML filters.
- Sanitize HTML when user-generated HTML is genuinely required.
- Implement a suitable Content Security Policy.
- Validate and handle user input appropriately.

## 9. Conclusion

The experiment successfully demonstrated HTML injection and JavaScript execution in the vulnerable rendering section.

The secure rendering section displayed the same input as plain text through automatic output escaping.

This practical exercise helped demonstrate the cause, behaviour, impact, and prevention of Cross-Site Scripting.

## 10. Evidence

Screenshots to be added:

- Screenshot 1: Local XSS application.
- Screenshot 2: HTML injection comparison.
- Screenshot 3: JavaScript execution showing JS-RAN.
- Screenshot 4: Secure rendering comparison.
