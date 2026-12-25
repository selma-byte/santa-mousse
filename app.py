
from flask import Flask, render_template, request, jsonify
from main import analyze_url

app = Flask(__name__)


def get_risk_level(score):
    if score >= 7:
        return "HIGH"
    elif score >= 3:
        return "MEDIUM"
    return "LOW"


def get_recommendation(risk):
    recommendations = {
        "HIGH": [
            "Do not open or interact with this link.",
            "Never enter personal or financial information.",
            "Verify the offer through an official website."
        ],
        "MEDIUM": [
            "Be cautious before visiting this website.",
            "Check the sender and the destination domain.",
            "Do not share sensitive information."
        ],
        "LOW": [
            "No major warning signs were detected.",
            "Still verify the website before trusting it."
        ]
    }
    return recommendations[risk]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    url = data.get("url", "").strip()

    if not url:
        return jsonify({"error": "Please enter a URL to investigate."}), 400

    if len(url) > 2048:
        return jsonify({"error": "The URL is too long."}), 400

    score, findings, categories = analyze_url(url)
    risk = get_risk_level(score)

    return jsonify({
        "url": url,
        "score": score,
        "risk": risk,
        "categories": categories,
        "findings": [
            {"points": points, "message": message}
            for points, message in findings
        ],
        "recommendations": get_recommendation(risk)
    })


if __name__ == "__main__":
    app.run(debug=True)
