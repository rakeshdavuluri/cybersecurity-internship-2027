
from flask import Flask, jsonify, make_response

app = Flask(__name__)

# Simulated training configuration.
# Never expose real secrets in an application.
TRAINING_CONFIG = {
    "application": "Security Training Lab",
    "environment": "development",
    "debug_mode": True,
    "database": "training_database",
    "secret_key": "DEMO-ONLY-NOT-A-REAL-SECRET"
}

@app.route("/")
def home():
    return """
    <h1>Security Misconfiguration Lab</h1>
    <p>Local security training application.</p>
    <a href="/vulnerable/config">View vulnerable configuration</a><br>
    <a href="/secure/config">View secure configuration</a>
    """

@app.route("/vulnerable/config")
def vulnerable_config():
    return jsonify(TRAINING_CONFIG)

@app.route("/secure/config")
def secure_config():
    safe_config = {
        "application": "Security Training Lab",
        "environment": "production",
        "debug_mode": False,
        "message": "Sensitive configuration is not exposed."
    }
    return jsonify(safe_config)

@app.route("/vulnerable/response")
def vulnerable_response():
    return make_response("Vulnerable response without security headers")

@app.route("/secure/response")
def secure_response():
    response = make_response("Secure response with security headers")
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    response.headers["Referrer-Policy"] = "no-referrer"
    return response

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5003, debug=False)
