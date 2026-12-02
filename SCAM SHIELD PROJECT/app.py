
from flask import Flask, render_template, request, jsonify
from detector import analyze

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json(silent=True) or {}

    text = str(data.get("text", ""))[:5000]
    kind = data.get("kind", "message")

    if kind not in ("url", "message"):
        return jsonify({"error": "Invalid scan type"}), 400

    result = analyze(text, check_url=(kind == "url"))
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)

