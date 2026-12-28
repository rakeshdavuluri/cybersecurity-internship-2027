from flask import Flask, request, render_template_string
from markupsafe import escape

app = Flask(__name__)

PAGE = """
<h2>Local XSS Training Lab</h2>

<h3>Vulnerable rendering</h3>
<div>{{ vulnerable_content|safe }}</div>

<h3>Secure rendering</h3>
<div>{{ secure_content }}</div>

<form method="POST">
    <input name="comment" placeholder="Enter a comment">
    <button type="submit">Submit</button>
</form>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    comment = ""
    if request.method == "POST":
        comment = request.form.get("comment", "")

    return render_template_string(
        PAGE,
        vulnerable_content=comment,
        secure_content=comment
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
