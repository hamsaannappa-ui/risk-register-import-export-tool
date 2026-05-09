from flask import Blueprint, request

from services.sanitizer import sanitize_input
from services.groq_client import generate_ai_response
from services.logger import logger

from utils.response_helper import (
    success_response,
    error_response
)

mitigation_bp = Blueprint("mitigation", __name__)


@mitigation_bp.route("/mitigation", methods=["POST"])
def mitigation():

    try:
        logger.info("Mitigation endpoint called")

        data = request.get_json()

        if not data:

            return error_response(
                "Request body missing",
                400
            )

        text = data.get("text")

        sanitized = sanitize_input(text)

        if sanitized is None:

            return error_response(
                "Invalid or unsafe input",
                400
            )

        with open(
            "prompts/mitigation_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:

            prompt_template = file.read()

        final_prompt = prompt_template.replace(
            "{text}",
            sanitized
        )

        ai_response = generate_ai_response(
            final_prompt
        )

        return success_response(
            "Mitigation generated",
            {
                "input": sanitized,
                "ai_response": ai_response
            },
            200
        )

    except Exception as e:

        logger.error(str(e))

        return error_response(
            "Internal server error",
            500
        )