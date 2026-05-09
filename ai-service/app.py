from flask import Flask, request, jsonify

print("UPDATED APP LOADED")

app = Flask(__name__)

# HEALTH
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "UP"
    })

# HOME
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "AI Risk Service Running"
    })

# DESCRIBE
@app.route("/describe", methods=["POST"])
def describe():

    data = request.get_json()

    risk = data.get("risk")

    if not risk:
        return jsonify({
            "success": False,
            "message": "Risk field required"
        }), 400

    return jsonify({
        "success": True,
        "data": {
            "ai_response": f"Risk detected: {risk}. This may impact business operations."
        }
    })

# RECOMMEND
@app.route("/recommend", methods=["POST"])
def recommend():

    data = request.get_json()

    risk = data.get("risk")

    return jsonify({
        "success": True,
        "recommendations": [
            {
                "action_type": "SECURITY",
                "description": "Enable MFA",
                "priority": "HIGH"
            },
            {
                "action_type": "MONITORING",
                "description": "Monitor suspicious activity",
                "priority": "MEDIUM"
            }
        ]
    })

# GENERATE REPORT
@app.route("/generate-report", methods=["POST"])
def generate_report():

    data = request.get_json()

    risk = data.get("risk")

    return jsonify({
        "success": True,
        "report": {
            "title": "Risk Assessment Report",
            "summary": f"The risk '{risk}' may affect business operations.",
            "recommendation": "Apply preventive controls immediately."
        }
    })

# RUN APP
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)