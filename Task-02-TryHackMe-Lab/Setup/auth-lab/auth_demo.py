
from flask import Flask, request, render_template_string
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Training account with a securely hashed password
USERNAME = "student"
PASSWORD_HASH = generate_password_hash("SecureLab@123")

failed_attempts = {}
MAX_ATTEMPTS = 5

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Authentication Security Lab</title>
</head>
<body>
    <h1>Authentication Security Lab</h1>
    <p>Local training application</p>

    <form method="POST">
        <label>Username:</label>
        <input name="username" required><br><br>

        <label>Password:</label>
        <input name="password" type="password" required><br><br>

        <button type="submit">Login</button>
    </form>

    <h3>Result</h3>
    <p>{{ message }}</p>

    <p>Failed attempts: {{ attempts }} / {{ maximum }}</p>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        attempts = failed_attempts.get(username, 0)

        if attempts >= MAX_ATTEMPTS:
            message = "Account temporarily locked due to repeated failures."

        elif username == USERNAME and check_password_hash(
            PASSWORD_HASH, password
        ):
            failed_attempts[username] = 0
            message = "Login successful!"

        else:
            failed_attempts[username] = attempts + 1
            message = "Invalid username or password."

        attempts = failed_attempts.get(username, 0)
    else:
        attempts = 0

    return render_template_string(
        PAGE,
        message=message,
        attempts=attempts,
        maximum=MAX_ATTEMPTS
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=False)
