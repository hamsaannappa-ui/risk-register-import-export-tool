from flask import Blueprint, request, jsonify
import logging
import services.groq_client as groq_client

review_bp = Blueprint("review", __name__)

logger = logging.getLogger("ai_service")


@review_bp.route("/review", methods=["POST"])
def review_risk():

    logger.info("Review endpoint called")

    data = request.get_json()

    if not data:
        return jsonify({"error": "Missing request body"}), 400

    risk = data.get("risk") or data.get("text")

    if not risk:
        return jsonify({"error": "Risk text is required"}), 400

    prompt = f"Review the cybersecurity risk: {risk}"

    ai_response = groq_client.generate_ai_response(prompt)

    return jsonify({
        "success": True,
        "message": "Risk review generated",
        "data": {
            "input": risk,
            "ai_response": ai_response
        }
    }), 200