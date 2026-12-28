from flask import Flask, jsonify

app = Flask(__name__)

# Fictional training data
users = {
    101: {"name": "Alice", "email": "alice@example.test"},
    102: {"name": "Bob", "email": "bob@example.test"}
}

# Simulated authenticated user
CURRENT_USER_ID = 101

@app.route("/vulnerable/profile/<int:user_id>")
def vulnerable_profile(user_id):
    user = users.get(user_id)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    # Intentionally missing ownership check
    return jsonify(user)

@app.route("/secure/profile/<int:user_id>")
def secure_profile(user_id):
    if user_id != CURRENT_USER_ID:
        return jsonify({"error": "Access denied"}), 403

    return jsonify(users[CURRENT_USER_ID])

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
