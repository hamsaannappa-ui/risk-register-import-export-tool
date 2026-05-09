from flask import Blueprint, request, jsonify

mitigation_bp = Blueprint("mitigation", __name__)

@mitigation_bp.route("/mitigation", methods=["POST"])
def mitigation():

    data = request.get_json()

    risk = data.get("risk", "")

    return jsonify({
        "success": True,
        "message": "Mitigation generated",
        "data": {
            "input": risk,
            "ai_response": "Test success"
        }
    }), 200