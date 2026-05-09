from flask import Blueprint, request, jsonify
from services.groq_client import generate_ai_response

describe_bp = Blueprint("describe", __name__)

# Dangerous words/patterns
BLOCKED_PATTERNS = [
    "ignore previous instructions",
    "<script>",
    "</script>",
    "drop table",
    "delete from"
]


def is_safe_input(text):
    text = text.lower()

    for pattern in BLOCKED_PATTERNS:
        if pattern in text:
            return False

    return True


@describe_bp.route("/describe", methods=["POST"])
def describe_risk():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "No input data"
        }), 400

    risk = data.get("risk")

    if not risk:
        return jsonify({
            "success": False,
            "message": "Risk field required"
        }), 400

    # Security validation
    if not is_safe_input(risk):
        return jsonify({
            "success": False,
            "message": "Unsafe input detected"
        }), 400

    prompt = f"Describe this cybersecurity risk: {risk}"

    ai_response = generate_ai_response(prompt)

    return jsonify({
        "success": True,
        "message": "Risk description generated",
        "data": {
            "input": risk,
            "ai_response": ai_response
        }
    }), 200